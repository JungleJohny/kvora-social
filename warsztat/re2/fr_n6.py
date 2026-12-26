import json,re,sys
sys.path.insert(0,'../m50');from teksty import T
from difflib import SequenceMatcher as SM
nm=lambda s:re.sub(r'[^a-ząćęłńóśźż0-9]','',s.lower())
seg=[x for b in json.load(open('../sty/n6.json')) for x in b]
sen=[(i,j,x.strip()) for i,k,t in T for j,x in enumerate(re.findall(r'[^.?!]+[.?!]+',t))]
print('zdań',len(sen),'segmentów',len(seg))
# DP: grupy zdań <-> grupy segmentów (1..4 na 1..4)
W={'14':'czternaście'};S,G=len(sen),len(seg);INF=1e9
R=[('zero','0'),('sto sześćdziesiąt dwa tysiące','162000'),('dwadzieścia cztery i pół','24,5'),('sto dwadzieścia siedem tysięcy','127000'),('dwieście szesnaście','216'),('milion sześćset','1,6 miliona'),('jedenaście i pół','11,5'),('milion czterysta tysięcy','1400000'),('trzysta siedemdziesiąt cztery tysiące','374000'),('ponad dwieście trzydzieści tysięcy','ponad 230000'),('sto czterdzieści siedem','147'),('sto czterdzieści sześć','146'),('ponad sześćset','ponad 600'),('sześćset dwadzieścia pięć tysięcy','625000'),('sto dwadzieścia tysięcy','120000'),('czterdzieści cztery tysiące','44000'),('pięćset osiemdziesiąt tysięcy','580000'),('dwadzieścia cztery','24'),('siedemset sześćdziesiąt pięć','765'),('dwieście dwa tysiące','202000'),('trzysta dwadzieścia siedem','327'),('dziewięćdziesiąt sześć','96'),('sto dwadzieścia stron','120 stron'),('sto pięćdziesiąt','150'),('czterysta tysięcy','400000'),('sześćset tysięcy','600000'),('dwieście tysięcy','200000'),('siedemset tysięcy','700000'),('milion sto tysięcy','1100000'),('sześćdziesiąt','60'),('trzydzieści','30'),('sześćset','600'),('dwieście','200'),('sto tysięcy','100000'),('czternaście','14'),('piętnaście','15'),('dziewięć','9'),('dziesięć','10'),('osiem','8'),('siedem','7'),('sześć','6'),('pięć','5'),('cztery','4'),('sto ','100 ')]
def cv(x):
    x=x.lower()
    for p,q in R:x=x.replace(p,q)
    return nm(re.sub(r'(?<=\d) (?=\d{3})','',x).replace(' tysięcy','000').replace(' tysiące','000') if re.search(r'\d (tysięcy|tysiące)',x) else re.sub(r'(?<=\d)[ .](?=\d{3})','',x))
a=[cv(x[2]) for x in sen];b=[cv(x[2]) for x in seg]
D={(0,0):(0,None)}
for s in range(S+1):
    lo=max(0,int(s*G/S)-25);hi=min(G,int(s*G/S)+25)
    for g in range(lo,hi+1):
        if (s,g) not in D:continue
        c0=D[(s,g)][0]
        for ds in range(1,6):
            if s+ds>S or sen[s+ds-1][0]!=sen[s][0]:break
            A=''.join(a[s:s+ds])
            for dg in range(1,4):
                if g+dg>G:break
                if ds>1 and dg>1:continue
                B=''.join(b[g:g+dg]);r=SM(None,A,B,False).ratio();c=c0+(1-r)*max(6,len(A))+.4*(ds-1)+.4*(dg-1)
                k=(s+ds,g+dg)
                if k not in D or c<D[k][0]:D[k]=(c,(s,g))
k=(S,G);print('koszt',round(D[k][0],1));P=[]
while k!=(0,0):p=D[k][1];P.append((p,k));k=p
O={}
for (s0,g0),(s1,g1) in reversed(P):
    x0,x1=seg[g0][0],seg[g1-1][1];A=''.join(a[s0:s1]);B=''.join(b[g0:g1]);r=SM(None,A,B,False).ratio()
    L=[len(x)+3 for x in a[s0:s1]];tot=sum(L);acc=0
    for q in range(s0,s1):
        u=x0+(x1-x0)*acc/tot;acc+=L[q-s0];v=x0+(x1-x0)*acc/tot;i,j,t=sen[q];O.setdefault(i,[]).append(['n6',round(u,2),round(v,2),t])
    if r<.62 or s1-s0>1:print(sen[s0][0],s0,'zd',s1-s0,'seg',g1-g0,round(r,2),'|',' '.join(x[2] for x in sen[s0:s1]),'|',' '.join(x[2] for x in seg[g0:g1]),f'{x0:.1f}-{x1:.1f}')
json.dump(O,open('fr_n6.json','w'),ensure_ascii=False)
assert all(len(O[i])==len(re.findall(r'[^.?!]+[.?!]+',t)) for i,_,t in T)
