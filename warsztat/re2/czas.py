# układa wypowiedzi: przycina pauzy, liczy czasy scen i napisów
import json,subprocess,re,numpy as np,librosa,os
SR=16000;FR={**json.load(open('fr_n4.json')),**json.load(open('fr_n7.json')),**json.load(open('fr_n9.json')),**json.load(open('fr_sty.json')),**json.load(open('fr_kr.json')),**json.load(open('fr_n5.json')),**(json.load(open('fr_n6.json')) if os.path.exists('fr_n6.json') else {})}
for i,j,x in[('k01',5,'1900'),('k01',6,'zł netto. Kvora:'),('k11',2,'Baza w Biznes Polska:'),('k11',3,'1900 zł za rok.')]:FR[i][j][3]=x
SP=json.loads(subprocess.check_output(['node','-e','console.log(JSON.stringify(require("./spec.js")))']))
SRC={'n1':'../sty/n1.mp3','n2':'../sty/n2.mp3','n3':'../sty/n3.mp3','n5':'../sty/n5.mp3','n6':'../sty/n6.mp3','n4':'../hist/n4.mp3','n7':'../sty/n7.mp3','n9':'../sty/n9.mp3','vo':'../reels/vo/v.mp3','vo1':'../reels/vo1/v.mp3','vo2':'../reels/vo2/v.mp3','v':'../reels/v.mp3'}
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
N6=[('Sto czterdzieści sześć drzew','146 drzew'),('sto czterdzieści sześć','146'),('sto sześćdziesiąt dwa tysiące','162 tysiące'),('dwadzieścia cztery i pół','24,5'),('sto dwadzieścia siedem tysięcy','127 tysięcy'),('Dwieście szesnaście','216 tysięcy'),('Milion sześćset','1,6 miliona'),('jedenaście i pół','11,5'),('milion czterysta tysięcy','1,4 miliona'),('trzysta siedemdziesiąt cztery tysiące','374 tysiące'),('ponad dwieście trzydzieści tysięcy','ponad 230 tysięcy'),('sto czterdzieści siedem','147'),('ponad sześćset','ponad 600'),('sześćset dwadzieścia pięć tysięcy','625 tysięcy'),('czterdzieści cztery tysiące','44 tysiące'),('pięćset osiemdziesiąt tysięcy','580 tysięcy'),('Za dwadzieścia cztery','Za 24'),('siedemset sześćdziesiąt pięć','765'),('dwieście dwa tysiące','202 tysiące'),('Trzysta dwadzieścia siedem','327'),('dziewięćdziesiąt sześć','96'),('Czternaście','14'),('Ponad piętnaście milionów','Ponad 15 milionów'),('ponad dwieście tysięcy','ponad 200 tysięcy'),('ponad siedemset tysięcy','ponad 700 tysięcy'),('Jedenaście ofert','11 ofert'),('sto dwadzieścia tysięcy','120 tysięcy'),('Druga: sześćset','Druga: 600'),('Sto tysięcy?','100 tysięcy?'),('Dwieście?','200?'),('ponad czterysta tysięcy','ponad 400 tysięcy'),('na sześćdziesiąt kursów','na 60 kursów'),('Sześćdziesiąt.','60.'),('sto pięćdziesiąt stron','150 stron'),('dwieście stron','200 stron'),('sto stron','100 stron'),('dwanaście załączników','12 załączników')]
def dig(t,m=0):
    if m:
        for a,b in N6:t=t.replace(a,b)
    for a,b in N:t=t.replace(a,b)
    return t[0].upper()+t[1:] if t[:1].islower() and False else t
O=[];TX={}
def build(id_,sc,gp,ex=0):
    t=.05;S=[];clips=[];cap=[]
    for n,(k,ph,p) in enumerate(sc):
        a0=0 if n==0 else t;q=[];t=a0+(.05 if n==0 else .06)
        for x in ph:
            i,j=(x.split(':')+[None])[:2] if isinstance(x,str) else (id_,x);s,a,b,tx=FR[i][int(j)]
            a1,b1=edge(s,a,b);L=b1-a1;clips.append([s,round(a1,3),round(b1,3),round(t,3)]);q.append(dict(a=round(t-a0,3),b=round(t-a0+L,3),s=tx));cap.append([round(t,3),round(t+L,3),dig(tx,s=='n6')]);t+=L+gp
        mn=1.7 if not ph else .85
        if k=='end':t=max(t+.35,a0+1.7)+ex
        elif n==len(sc)-1:t+=.45
        t=max(t,a0+mn,a0+p.get('mn',0));p=dict(p)
        if n==len(sc)-1 and k=='bot':p['last']=1
        S.append(dict(k=k,p=p,a=round(a0,3),d=round(t-a0,3),q=q))
    return dict(id=id_,dur=round(t*30)/30,s=S,cap=cap,cl=clips)
for id_,sc in SP.items():
    if id_[0]=='m' and len(id_)==3:
        if id_ not in FR:continue
        n=sum(len(x[1]) for x in sc);g=.18
        for _ in range(3):   # pauzy tak, żeby rolka miała około 25 s
            o=build(id_,sc,g);g=min(.46,max(.1,g+(25-o['dur'])/n))
        o=build(id_,sc,g);O.append(build(id_,sc,g,min(1.1,max(0,24.6-o['dur']))))
    else:O.append(build(id_,sc,GP.get(id_[0]+str(len(id_)),.05)))
json.dump(O,open('os.json','w'),ensure_ascii=False);open('os.js','w').write('window.OS_='+json.dumps(O,ensure_ascii=False))
for o in O:print(o['id'],o['dur'].__round__(1),' '.join(f"{s['k']}:{s['d']:.1f}" for s in o['s']))
print(len(O),sum(o['dur'] for o in O))
