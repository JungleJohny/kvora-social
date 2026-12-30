"""Układa czasy pod lektora: seg.json (zdania z czasami) + PL (kotwice scen) -> glos.js i glos.json"""
import json,re
SEG=json.load(open('seg.json'));ID=['ksef','agent2341','trzysekundy','cennik','halucynacja','kwadrans','formularz','pytaai','koszyk','muzeum','klucze','umowa','pierwszy']
# scena: (pierwsze zdanie, [(zdanie.ułamek, czas w animacji)…]); G: dodatkowa pauza po zdaniu
PL={'ksef':([(0,[(1.1,.75)]),(2,[(3,.7),(3.75,1.45),(3.97,1.95)]),(4,[(4.3,1.0),(4.62,1.6)]),(5,[(6,1.4),(6.9,2.6)]),(7,[])],{6:.25}),
'agent2341':([(0,[(1,.45)]),(3,[(4,.55),(4.27,1.27),(4.52,1.99),(4.72,2.71),(4.98,3.5)]),(5,[(6,.9),(6.65,2.15)]),(7,[])],{6:.4}),
'trzysekundy':([(0,[(2,.45),(3,1.45),(4,2.45)]),(5,[(5.3,1.0)]),(6,[(6.32,.6),(6.6,1.25),(6.83,1.9),(7,2.6)]),(8,[])],{4:.25,5:1.3}),
'cennik':([(0,[(3,1.9)]),(4,[(4.3,.6),(5,1.7)]),(6,[(6.5,1.0),(7,2.2),(7.6,2.75)]),(8,[])],{5:.2,7:.3}),
'halucynacja':([(0,[(1,.35),(2,1.3)]),(3,[(3.6,1.2)]),(4,[(5,.7),(6,1.15),(7,2.0)]),(9,[])],{2:.3,3:1.0}),
'kwadrans':([(0,[(.9,2.2)]),(1,[(3,.85),(3.4,1.3),(4,1.75),(4.8,2.6)]),(5,[(5.2,.8),(5.7,1.7)]),(6,[(6.2,1.0)]),(7,[])],{4:.2,6:.9}),
'formularz':([(0,[(1,.3),(2,2.4),(3,3.4)]),(3,[(3.4,.6)]),(4,[(4.35,.4),(4.55,.9),(4.75,1.4),(5,1.75)]),(6,[])],{3:1.1,5:.5}),
'pytaai':([(0,[(2,.7),(2.95,2.2)]),(3,[(3.2,.5),(4,1.75)]),(5,[(6,.6),(6.5,1.2),(6.8,1.8)]),(7,[])],{4:.5}),
'koszyk':([(0,[(1.4,1.2),(2.05,1.75),(3,2.4),(3.6,3.0)]),(4,[(4.5,1.2)]),(5,[(5.35,.7),(5.7,1.4),(5.95,2.0)]),(6,[])],{3:.2,4:.7}),
'muzeum':([(0,[(1,.35),(2,.95),(3,1.55)]),(4,[(4.3,1.0),(4.9,2.2)]),(5,[(5.38,.7),(5.58,1.9),(5.8,2.6)]),(6,[])],{3:.2,4:.3,5:.3}),
'klucze':([(0,[]),(1,[(1.6,1.0)]),(2,[(3,.5),(4,1.05),(5,1.6),(6,2.3)]),(7,[])],{1:1.9,6:.3}),
'umowa':([(0,[(1,.5),(1.75,1.4)]),(2,[(2.3,.35),(2.95,.75)]),(3,[(3.3,.35),(3.95,.75)]),(4,[(4.3,.35),(4.95,.75)]),(5,[])],{2:1.1,3:1.1,4:1.1}),
'pierwszy':([(0,[]),(2,[(3,.5),(4,1.65),(5,2.8),(6,4.0)]),(6,[(6.4,.6),(7,1.8),(7.9,2.4)]),(8,[])],{1:.2,5:.35})}
def cyfry(s):
    for a,b in(('Kasefem','KSeF'),('Kasef','KSeF'),('dziesięciu tysięcy złotych','10 000 zł'),('dwa tysiące dwudziestym ósmym roku','2028 roku'),('Dwudziesta trzecia czterdzieści jeden','23:41'),('siódmej trzydzieści','7:30'),('Cennik final.','cennik_final.'),('Cennik final dwa','cennik_final2'),('Odpowiada: trzydzieści','Odpowiada: 30'),('jest czternaście','jest 14'),('Piętnaście minut','15 minut'),('Pięć osób, dwadzieścia jeden dni','5 osób, 21 dni'),('dwadzieścia sześć godzin','26 godzin'),('NIP, stanowisko','NIP, stanowisko')):s=s.replace(a,b)
    return s
OUT={}
for k,i in enumerate(ID):
    u=[s for s in SEG if s[0]==k];sc,G=PL[i];starts={a for a,_ in sc};t=.06;cl=[];U=[];cap=[]
    for n,(_,a,b,tx,_,parts) in enumerate(u):
        if n:t+=.16+(.12 if n in starts else 0)+G.get(n-1,0)
        a0=max(0,a-.05);b0=b+.09;cl.append([a0,b0,round(t-(a-a0),3)]);U.append([t,t+b-a])
        # napisy: słowa rozłożone po odcinkach mowy proporcjonalnie do długości
        w=cyfry(tx).split();ln=[max(2,len(re.sub(r'\W','',x)))*(1+.9*len(re.findall(r'\d',x))/max(1,len(x))) for x in w];tot=sum(ln);dur=sum(q-p for p,q in parts);W=[];ac=0
        def pos(f):
            r=f*dur
            for p,q in parts:
                if r<=q-p+1e-6:return p+r
                r-=q-p
            return parts[-1][1]
        for x,l in zip(w,ln):W.append([x,round(t+pos(ac/tot)-a,3),round(t+pos((ac+l)/tot-1e-4)-a,3)]);ac+=l
        cur=[]
        for x in W:
            if cur and (len(' '.join(y[0] for y in cur+[x]))>24 or cur[-1][0][-1] in ':,' and len(cur)>1):cap.append(cur);cur=[]
            cur.append(x)
        if len(cur)==1 and cap and len(U) and cap[-1][0][1]>=U[-1][0]-.01 and len(' '.join(y[0] for y in cap[-1]+cur))<=30:cap[-1]+=cur
        else:cap.append(cur)
        t+=b-a
    end=t;at=lambda x:U[int(x)][0]+(x-int(x))*(U[int(x)][1]-U[int(x)][0])
    S=[]
    for j,(n,an) in enumerate(sc):
        s0=0 if j==0 else U[n][0]-.2;s1=(U[sc[j+1][0]][0]-.2) if j+1<len(sc) else max(end+.75,s0+2.9)
        S.append({'d':round(s1-s0,3),'w':[[0,0]]+[[round(at(x)-s0,3),y] for x,y in an]})
        for p,q in zip(S[-1]['w'],S[-1]['w'][1:]):assert q[0]>p[0] and q[1]>p[1],(i,j,S[-1]['w'])
    te=U[sc[-1][0]][0]-.2
    C=[]
    for q,c in enumerate(cap):
        if c[0][1]>=te:continue
        nx=cap[q+1][0][1] if q+1<len(cap) else 99;C.append([round(c[0][1]-.04,3),round(min(nx-.04,c[-1][2]+.35,te),3),c])
    OUT[i]={'s':S,'cap':C,'cl':cl,'dur':round(sum(s['d'] for s in S),3)};print(i,OUT[i]['dur'],[s['d'] for s in S])
json.dump(OUT,open('glos.json','w'),ensure_ascii=False);open('glos.js','w').write('window.VO='+json.dumps({i:{'s':o['s'],'cap':o['cap']} for i,o in OUT.items()},ensure_ascii=False))
