import os,sys;S0=os.getcwd();os.chdir('../reels');exec(open('snd2.py').read());import json,glob
from scipy.signal import butter,sosfiltfilt,sosfilt
VOX=os.path.exists(f'{S0}/au.json') and 'est' not in sys.argv
r2=np.random.default_rng(7)
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
lfo=lambda n,f,lo,p=0:lo+(1-lo)*(.5+.5*np.sin(2*np.pi*f*np.arange(n)/SR+p)*np.sin(2*np.pi*f*.37*np.arange(n)/SR+1+p))
def amb(k,n):
    w=r2.normal(size=n);t=np.arange(n)/SR
    if k=='wind':x=bp(w,180,520)*lfo(n,.31,.25)+.35*bp(w,600,1100)*lfo(n,.5,.05,2)
    elif k=='rain':x=.5*bp(w,1500,7000)+.5*bp(w,300,900)*lfo(n,.4,.5)
    elif k=='water':x=bp(w,250,900)*lfo(n,.45,.35)+.4*bp(w,900,2600)*lfo(n,.8,.1,1)
    elif k=='whirl':x=bp(w,90,420)*lfo(n,.6,.5)*1.4+.5*bp(w,500,2200)*lfo(n,.9,.3,1)
    elif k=='deep':x=bp(w,50,170)*lfo(n,.2,.5)*1.6
    elif k=='jet':x=bp(w,90,500)*1.1+.35*bp(w,1200,3200)+.03*np.sin(2*np.pi*410*t)
    elif k=='drill':x=bp(w,120,700)*(.5+.5*np.sign(np.sin(2*np.pi*23*t)))
    elif k=='hum':x=.05*sum(np.sin(2*np.pi*f*t)/i for i,f in enumerate((100,200,301,402),1))+.35*bp(w,300,1500)*.4
    elif k=='sizzle':x=bp(w,3500,9000)*(r2.random(n//600+1).repeat(600)[:n]**3)
    elif k=='spark':x=bp(w,2500,9000)*(np.repeat(r2.random(n//2400+1)>.6,2400)[:n])*(r2.random(n//200+1).repeat(200)[:n]**2)
    elif k=='city':x=bp(w,70,260)*lfo(n,.13,.6)+.12*bp(w,400,900)*lfo(n,.21,.1)
    elif k=='space':x=.12*(np.sin(2*np.pi*55*t)+.7*np.sin(2*np.pi*82.6*t)*lfo(n,.1,.3))+.4*bp(w,60,140)
    else:return np.zeros(n)
    x=x/np.sqrt((x**2).mean()+1e-12);f=min(n//3,int(.18*SR));x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);return x
def thunder():
    n=int(2.4*SR);t=np.arange(n)/SR;w=r2.normal(size=n);x=sosfilt(butter(2,240,fs=SR,output='sos'),w)*np.exp(-t*1.7)*3+bp(w,400,2500)*np.exp(-t*9);return x/abs(x).max()
def ring():
    n=int(1.1*SR);t=np.arange(n)/SR;x=(np.sin(2*np.pi*1120*t)+.8*np.sin(2*np.pi*1410*t)+.3*np.sin(2*np.pi*2830*t))*(.55+.45*np.sin(2*np.pi*21*t));x*=np.minimum(1,(n-np.arange(n))/2400)*np.minimum(1,np.arange(n)/300);return x/abs(x).max()
def smp(p):
    f=sorted(glob.glob(f'snd/kn/kenney_impactsounds/**/{p}*.ogg',recursive=True));x,_=librosa.load(f[0],sr=SR);return x/abs(x).max()
XT={'thunder':thunder(),'ring':ring(),'glass':smp('impactGlass_heavy'),'metal':smp('impactMetal_heavy'),'wood':smp('impactWood_heavy'),'mine':smp('impactMining')}
AMB={'h01':['wind','water','rain','water'],'h02':['whirl','water','drill','whirl'],'h03':['deep','','wind','water'],'h04':['wind','','wind','spark'],'h05':['wind','wind','wind','city'],'h06':['sizzle','city','sizzle','sizzle'],'h07':['wind','jet','deep','wind'],'h08':['wind','hum','','wind'],'h09':['city','hum','hum','hum'],'h10':['space','space','','space'],'h11':['city','city','','wind'],'h12':['jet','hum','','']}
# dodatkowe zdarzenia: (scena, ułamek lub sekunda, dźwięk, dB)
exec(open(f'{S0}/ex.py').read());VO=json.load(open(f'{S0}/vo.json'))
MU=dict(zip([f'h{i:02}' for i in range(1,13)],['Patron Saint of Heists','Limit 70','A Good Bass for Gambling','Driving Concern','Backbeat','Take the Sting Out - Jazz Fi','Beat One','Downtown Boogie','Busybody','Motions','Lucky Break','Funky Energy Loop']))
MP={'big':('place',-5),'tag':('pop',-6),'stamp':('stamp',-3),'hit':('thud',-3),'cut':('whoosh',-10),'paper':('card1',-4),'row':('pencil1',-6),'bad':('marker',-5),'fly':('slide',-15),'pop':('pop',-6),'chime':('chime',-8)}
C=json.load(open(f'{S0}/cues.json'));AU=json.load(open(f'{S0}/au.json')) if VOX else {};only=[a for a in sys.argv[1:] if a[0]=='h']
if VOX:VX={f:librosa.load(f'{S0}/{f}.mp3',sr=SR)[0] for f in{x[0] for i in AU for x in AU[i]}}
nv=lambda x:x/np.sqrt((x[abs(x)>.02]**2).mean())*.09
os.makedirs(S0+'/wav',exist_ok=True)
for c in C:
    i=c['id']
    if only and i not in only:continue
    n=round(c['dur']*30)*SR//30;B=c['s']+[c['dur']];s=np.zeros((n+SR*4,2))
    def put(x,t,g,p=.5):
        o=max(0,int(t*SR));x=x[:len(s)-o]*db(g);s[o:o+len(x),0]+=x*np.sqrt(2*(1-p));s[o:o+len(x),1]+=x*np.sqrt(2*p)
    last={}
    for j,(t,k) in enumerate(c['c']):
        nm,g=MP[k]
        if t-last.get(k,-9)<.07:continue
        last[k]=t;put(S[nm]*(1+.1*r2.uniform(-1,1)),t,g-9,.5+(.1 if j%2 else -.1)*(k in('tag','fly','row')))
    pt=lambda q,p,o:(VO[i]['c'][q][p][0] if p is not None else B[q])+o
    for q,p,o,nm,g in EX.get(i,[]):put(XT[nm],pt(q,p,o),g-9)
    for q,p,o,dd in TICK.get(i,[]):
        t0=t=pt(q,p,o)
        while t<t0+dd:put(S['coin1'],t,-29,.5+.2*r2.uniform(-1,1));t+=.09+.05*(t-t0)/dd
    A=np.zeros(n)
    for q,k in enumerate(AMB[i]):
        if k:
            a,b=int(B[q]*SR),min(n,int((B[q+1]+.1)*SR));A[a:b]+=amb(k,b-a)*db({'wind':-31,'city':-33,'hum':-36,'deep':-28,'space':-31,'sizzle':-36,'spark':-32,'jet':-31,'rain':-30,'whirl':-29}.get(k,-32))
    m,_=librosa.load(f'snd/cc0/freepd.com/{MU[i]}.mp3',sr=SR,mono=False,duration=n/SR+6);m=np.stack([m,m]) if m.ndim==1 else m
    y22=librosa.resample(m.mean(0),orig_sr=SR,target_sr=22050);on=librosa.onset.onset_detect(y=y22,sr=22050,units='time',backtrack=True);st=int((on[0] if len(on) and on[0]<3.5 else 0)*SR);m=m[:,st:st+n].T.astype(float)
    if len(m)<n:m=np.concatenate([m]*(n//max(1,len(m))+1))[:n]
    v=np.zeros(n)
    if VOX:
        for f,a,b,t in AU[i]:
            x=nv(voice(VX[f][int(max(0,a)*SR):int(b*SR)]));o=int(t*SR);x=x[:n-o];v[o:o+len(x)]+=x
        v=sosfilt(butter(2,75,'high',fs=SR,output='sos'),v);e=np.sqrt(np.maximum(sosfiltfilt(butter(1,12,fs=SR,output='sos'),v**2),1e-10));th=np.percentile(e[e>.01],55);v*=np.where(e>th,(th/e)**.45,1);v=norm(v,-16.5);m=norm(m,-30.5);env=np.sqrt(np.maximum(sosfiltfilt(butter(1,2.5,fs=SR,output='sos'),v**2),1e-12));sp=np.clip(env/np.percentile(env[env>.01],40),0,1);m*=(db(5)*(1-sp)+sp)[:,None];m-=.4*sosfiltfilt(butter(1,[900,4000],'band',fs=SR,output='sos'),m,axis=0)
    else:m=norm(m,-23)
    f=int(1.3*SR);m[-f:]*=np.linspace(1,0,f)[:,None]**1.3
    x=v[:,None]+m+s[:n]+A[:,None]*(db(-4) if VOX else 1);x=norm(x,-14.5 if VOX else -17);x=np.tanh(x/.89)*.89 if abs(x).max()>.89 else x
    sf.write(f'{S0}/wav/{i}.wav',x,SR,subtype='PCM_24');print(i,round(n/SR,1),'muz',round(lufs(m),1),'ef',round(lufs(s[:n]),1),'tlo',round(lufs(np.stack([A,A]).T),1),'szczyt',round(abs(x).max(),2),flush=True)
