# wstawia scenę „napisz kvora” przed zdanie o Kvorze: wstaw.py plan.json  -> os_cta.json/js (sam układ, bez obrazu)
import json,sys
O={o['id']:o for o in json.load(open('os.json'))};P=json.load(open(sys.argv[1]));V=json.load(open(sys.argv[2]))   # plan: id->{v,i}; V: wariant->[[plik,a,b,tekst],...] (plik null = cisza)
OUT=[]
for id_,x in P.items():
    o=json.loads(json.dumps(O[id_]));i=x['i'];a=o['s'][i]['a'];t=.1;q=[];cl=[];cap=[]
    for f,b0,b1,tx in V[x['v']]:
        L=b1-b0;q.append(dict(a=round(t,3),b=round(t+L,3),s=tx));cap.append([round(a+t,3),round(a+t+L,3),tx])
        if f:cl.append([f,b0,b1,round(a+t,3)])
        t+=L+x.get('g',.14)
    D=round((t+.12)*30)/30;sh=lambda z:round(z+D,3)
    o['s'][i:]=[dict(k='cta',p=dict(v=x.get('bg',0),t=x.get('t'),o=x.get('o')),a=a,d=D,q=q)]+[dict(s,a=sh(s['a'])) for s in o['s'][i:]]
    o['cap']=[c for c in o['cap'] if c[0]<a]+cap+[[sh(c[0]),sh(c[1]),c[2]] for c in o['cap'] if c[0]>=a]
    o['cl']=[c for c in o['cl'] if c[3]<a]+cl+[[c[0],c[1],c[2],sh(c[3])] for c in o['cl'] if c[3]>=a]
    if x.get('w') and o['s'][-1]['k']=='end':o['s'][-1]['p']['w']=x['w'];o['re']=o['s'][-1]['a']
    o['dur']=round((o['dur']+D)*30)/30;o['cta']=[a,D];OUT.append(o)
json.dump(OUT,open('os_cta.json','w'),ensure_ascii=False);open('os_cta.js','w').write('window.OS_='+json.dumps(OUT,ensure_ascii=False))
for o in OUT:print(o['id'],'cta od',o['cta'][0],'dł.',round(o['cta'][1],2),'razem',round(o['dur'],1))
