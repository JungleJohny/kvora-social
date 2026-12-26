# układa wypowiedzi: przycina pauzy, liczy czasy scen i napisów
import json,subprocess,re,numpy as np,librosa,os
SR=16000;FR={**json.load(open('fr_sty.json')),**json.load(open('fr_kr.json')),**json.load(open('fr_n5.json'))}
for i,j,x in[('k01',5,'1900'),('k01',6,'zł netto. Kvora:'),('k11',2,'Baza w Biznes Polska:'),('k11',3,'1900 zł za rok.')]:FR[i][j][3]=x
SP=json.loads(subprocess.check_output(['node','-e','console.log(JSON.stringify(require("./spec.js")))']))
SRC={'n1':'../sty/n1.mp3','n2':'../sty/n2.mp3','n3':'../sty/n3.mp3','n5':'../sty/n5.mp3','vo':'../reels/vo/v.mp3','vo1':'../reels/vo1/v.mp3','vo2':'../reels/vo2/v.mp3','v':'../reels/v.mp3'}
GP={'n3':.3};Y={};EN={}
def en(s):
    if s not in EN:
        y,_=librosa.load(SRC[s],sr=SR);h=160;n=len(y)//h;e=np.sqrt((y[:n*h].reshape(n,h)**2).mean(1));EN[s]=e/np.percentile(e,95)
    return EN[s]
ST={}
for v in FR.values():
    for s,a,b,_ in v:ST.setdefault(s,[]).append(a)
for s in ST:ST[s]=sorted(ST[s])
def edge(s,a,b):
    e=en(s);nx=min([x for x in ST[s] if x>a+.05] or [b+1]);lim=min(b+.7,nx-.02) if nx>b-.15 else b+.1;i=int(max(a+.1,b-.25)*100);q=0
    while i<int(lim*100) and i<len(e):
        q=q+1 if e[i]<.045 else 0
        if q>=9:i-=6;break
        i+=1
    j=int(a*100)
    k=0
    while k<18 and j>0 and e[j]>.05:j-=1;k+=1
    return j/100-.02,max(i/100,a+.25)
N=[('sześćdziesiąt procent','60%'),('trzydzieści procent','30%'),('pięć procent','5%'),('najwyżej trzydzieści','najwyżej 30'),('do sześćdziesięciu','do 60'),('czterdzieści.','40%.'),('tysiąc trzysta','1300'),('Tysiąc trzysta','1300'),('około czterdziestu miliardów','około 40 miliardów'),('około czterdziestu sekund','około 40 sekund'),('pięciuset milionów','500 milionów'),('pięćdziesiąt milionów','50 milionów'),('sześciuset dziesięciu tysięcy akcji po jednym jenie','610 tysięcy akcji po 1 jenie'),('sześćset dziesięć tysięcy','610 tysięcy'),('jedną akcję','1 akcję'),('sto dwadzieścia stron','120 stron'),('dwa tysiące jedenastym','2011'),('dziewięć lat','9 lat'),('cztery tygodnie','4 tygodnie'),('dwustu przetargów','200 przetargów'),('od pięciuset dwudziestu dziewięciu miesięcznie','od 529 zł miesięcznie'),('od dziewięciuset złotych','od 900 zł'),('Trzy razy dwa tysiące w Oferencie to sześć tysięcy złotych','3 × 2000 w Oferencie to 6000 zł'),('dwa tysiące złotych','2000 zł'),('dwa tysiące za rok','2000 za rok'),('tysiąc dziewięćset','1900'),('Dwadzieścia dni','20 dni'),('dwadzieścia dni','20 dni'),('dwadzieścia sekund','20 sekund'),('trzydzieści sześć branż','36 branż'),('zero złotych','0 zł'),('siódma trzydzieści','7:30'),('pięć milionów','5 milionów'),('osiem aplikacji','8 aplikacji'),('dziesięć minut','10 minut'),('do dziesiątej','do 10:00'),('dziesiąta jeden','10:01'),('trzy dni','3 dni'),('sześć miesięcy','6 miesięcy'),('Wyjątkowo dziesięć','Wyjątkowo 10%')]
def dig(t):
    for a,b in N:t=t.replace(a,b)
    return t[0].upper()+t[1:] if t[:1].islower() and False else t
O=[];TX={}
for id_,sc in SP.items():
    t=.05;S=[];clips=[];cap=[]
    for n,(k,ph,p) in enumerate(sc):
        a0=0 if n==0 else t;q=[];t=a0+(.05 if n==0 else .06)
        for x in ph:
            i,j=(x.split(':')+[None])[:2] if isinstance(x,str) else (id_,x);s,a,b,tx=FR[i][int(j)]
            a1,b1=edge(s,a,b);L=b1-a1;clips.append([s,round(a1,3),round(b1,3),round(t,3)]);q.append(dict(a=round(t-a0,3),b=round(t-a0+L,3),s=tx));cap.append([round(t,3),round(t+L,3),dig(tx)]);t+=L+GP.get(id_[0]+str(len(id_)),.05)
        mn=1.7 if not ph else .85
        if k=='end':t=max(t+.35,a0+1.7)
        elif n==len(sc)-1:t+=.45
        t=max(t,a0+mn,a0+p.get('mn',0));p=dict(p)
        if n==len(sc)-1 and k=='bot':p['last']=1
        S.append(dict(k=k,p=p,a=round(a0,3),d=round(t-a0,3),q=q))
    O.append(dict(id=id_,dur=round(t*30)/30,s=S,cap=cap,cl=clips))
json.dump(O,open('os.json','w'),ensure_ascii=False);open('os.js','w').write('window.OS_='+json.dumps(O,ensure_ascii=False))
for o in O:print(o['id'],o['dur'].__round__(1),' '.join(f"{s['k']}:{s['d']:.1f}" for s in o['s']))
print(len(O),sum(o['dur'] for o in O))
