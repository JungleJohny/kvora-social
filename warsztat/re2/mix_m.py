import os,sys;S0=os.getcwd();os.chdir('../reels');exec(open('snd2.py').read());import json,glob
src=open('../hist/mix.py').read();exec("from scipy.signal import butter,sosfiltfilt,sosfilt\n"+src[src.index('r2=np.random'):src.index("AMB={")])
EX=json.load(open(S0+'/'+os.environ.get('OSJ','os')+'.json'));CU={c['id']:c for c in json.load(open(S0+'/'+os.environ.get('CUJ','cues')+'.json'))}
SRC={'n1':'../sty/n1.mp3','n2':'../sty/n2.mp3','n3':'../sty/n3.mp3','n5':'../sty/n5.mp3','n6':'../sty/n6.mp3','n4':'../hist/n4.mp3','n7':'../sty/n7.mp3','n8':'../sty/n8.mp3','n9':'../sty/n9.mp3','vo':'vo/v.mp3','vo1':'vo1/v.mp3','vo2':'vo2/v.mp3','v':'v.mp3'}
IX={o['id']:k for k,o in enumerate(json.load(open(S0+'/os.json')))};WD=S0+'/'+os.environ.get('WD','wav');os.makedirs(WD,exist_ok=True)
only=sys.argv[1:];VX={}
def vx(f):
    if f not in VX:VX[f]=librosa.load(SRC[f],sr=SR)[0]
    return VX[f]
nv=lambda x:x/max(1e-6,np.sqrt((x[abs(x)>.02]**2).mean()) if (abs(x)>.02).any() else 1)*.09
def tk(f=2600):
    m=int(.05*SR);q=np.arange(m)/SR;y=(np.sin(2*np.pi*f*q)+.6*np.sin(2*np.pi*f*1.51*q))*np.exp(-q*140)+r2.normal(size=m)*np.exp(-q*400)*.6;return y/abs(y).max()
def step():
    m=int(.09*SR);q=np.arange(m)/SR;y=bp(r2.normal(size=m),90,900)*np.exp(-q*55);return y/abs(y).max()
def boomx():
    m=int(1.5*SR);q=np.arange(m)/SR;y=sosfilt(butter(2,420,fs=SR,output='sos'),r2.normal(size=m))*np.exp(-q*3.2)*3+np.sin(2*np.pi*46*q)*np.exp(-q*4);return y/abs(y).max()
def buzz():
    m=int(.3*SR);q=np.arange(m)/SR;y=np.sign(np.sin(2*np.pi*165*q))*.4+np.sin(2*np.pi*165*q);y=sosfilt(butter(2,900,fs=SR,output='sos'),y)*np.minimum(1,np.minimum(q/.01,(m/SR-q)/.03));return y/abs(y).max()
MP={'big':('place',-6),'tag':('pop',-7),'stamp':('stamp',-3),'hit':('thud',-3),'cut':('whoosh',-11),'paper':('card1',-6),'row':('pencil1',-8),'bad':('marker',-7),'fly':('slide',-15),'pop':('pop',-8),'chime':('chime',-10),'slide':('slide',-12)}
TR=['Patron Saint of Heists','Limit 70','A Good Bass for Gambling','Driving Concern','Backbeat','Take the Sting Out - Jazz Fi','Beat One','Downtown Boogie','Busybody','Motions','Lucky Break','Funky Energy Loop','Groovin','Advertime','Funshine','Be Chillin']
MU={'d01':'Groovin','d02':'Patron Saint of Heists','d03':'Driving Concern','d04':'Busybody','d05':'Limit 70','d06':'Backbeat','d07':'A Good Bass for Gambling','d08':'Motions','d09':'Beat One','d10':'Take the Sting Out - Jazz Fi','d11':'Advertime','d12':'Funshine','promo1':'Funshine','w1':'Funky Energy Loop','w2':'Funshine','w3':'Downtown Boogie','o1':'Backbeat','o2':'Patron Saint of Heists','o3':'Groovin','n01':'Driving Concern','n02':'Be Chillin','n03':'Limit 70','n04':'Funshine','n05':'Patron Saint of Heists','n06':'Motions','n07':'Beat One','n08':'A Good Bass for Gambling','n09':'Funky Energy Loop','n10':'Busybody','n11':'Backbeat','n12':'Advertime','b01':'Limit 70','b02':'Motions','b03':'Funshine','b04':'Patron Saint of Heists','b05':'A Good Bass for Gambling','z3':'Driving Concern','z4':'Funky Energy Loop','z5':'Patron Saint of Heists','z6':'Busybody','z7':'Lucky Break'}
AMB={'ship':('water',-31),'rocket':('jet',-33),'site':('city',-34),'race':('wind',-34),'stock':('hum',-36),'airport':('jet',-36),'train':('wind',-32)}
MZ=float(os.environ.get('MZ','-24'));os.makedirs(S0+'/wav',exist_ok=True);MC={}
for ix,o in enumerate(EX):
    i=o['id']
    if only and i not in only:continue
    n=round(o['dur']*30)*SR//30;s=np.zeros((n+SR*4,2))
    def put(x,t,g,p=.5):
        a=max(0,int(t*SR))
        if a>=n:return
        x=x[:len(s)-a]*db(g);s[a:a+len(x),0]+=x*np.sqrt(2*(1-p));s[a:a+len(x),1]+=x*np.sqrt(2*p)
    last={}
    for j,(t,k) in enumerate(CU[i]['c']):
        nm,g=MP[k]
        if t-last.get(k,-9)<.08:continue
        last[k]=t;put(S[nm]*(1+.1*r2.uniform(-1,1)),t,g-6,.5+(.12 if j%2 else -.12)*(k in('tag','fly','row')))
    A=np.zeros(n);quiet=[]
    for sc in o['s']:
        k,a,d=sc['k'],sc['a'],sc['d']
        if k in('run','race'):
            w=17 if k=='run' else 18;q=0
            while q<d:put(step(),a+q,-23,.4+.2*r2.random());q+=np.pi/w
        if k=='run':
            q=0
            while q<d:put(tk(),a+q,-27,.35);q+=.25
        if k=='slam':put(XT['metal'],a+.1,-13);quiet.append((a+.1,a+1.1))
        if k=='rocket' and sc['p'].get('boom'):put(boomx(),a+min(sc['p']['boom'],d*.7),-9)
        if k=='train':put(XT['metal'],a+.5,-13)
        if k=='phone':
            for q in(0,.62,1.24):
                if q<d:put(buzz(),a+q,-28)
        if k=='trial' or k=='ask':
            q=0
            while q<d:put(tk(3000 if q%1<.5 else 2400),a+q,-25,.5);q+=.5
        if k=='bin':put(XT['wood'],a+max(.9,d-.95)+.4,-14)
        if k in('num','coins') and sc['p'].get('k') in('zl','coin','💶','💵','💴'):
            for q in np.arange(.05,min(d,1.4),.13):put(S['coin1'],a+q,-28,.5+.3*r2.uniform(-1,1))
        if k in AMB:
            nm,g=AMB[k];a0,b0=int(a*SR),min(n,int((a+d)*SR));A[a0:b0]+=amb(nm,b0-a0)*db(g)
    v=np.zeros(n)
    for f,a,b,t in o['cl']:
        y=vx(f);x=y[int(max(0,a)*SR):int(b*SR)].copy();q=int(.012*SR);x[:q]*=np.linspace(0,1,q);x[-q*2:]*=np.linspace(1,0,q*2);x=nv(voice(x));a0=int(t*SR);x=x[:n-a0];v[a0:a0+len(x)]+=x
    if o['cl']:v=sosfilt(butter(2,75,'high',fs=SR,output='sos'),v);e=np.sqrt(np.maximum(sosfiltfilt(butter(1,12,fs=SR,output='sos'),v**2),1e-10));th=np.percentile(e[e>.01],55);v*=np.where(e>th,(th/e)**.45,1);v=norm(v,-16.5)
    nm=MU.get(i) or (TR[int(i[1:])*5%len(TR)] if i[0]=='m' else TR[IX[i]*7%len(TR)])
    if nm not in MC:
        m,_=librosa.load(f'snd/cc0/freepd.com/{nm}.mp3',sr=SR,mono=False,duration=42);m=np.stack([m,m]) if m.ndim==1 else m;y22=librosa.resample(m.mean(0),orig_sr=SR,target_sr=22050);on=librosa.onset.onset_detect(y=y22,sr=22050,units='time',backtrack=True);MC[nm]=m[:,int((on[0] if len(on) and on[0]<3.5 else 0)*SR):].T.astype(float)
    m=MC[nm][:n].copy()
    if len(m)<n:m=np.concatenate([MC[nm]]*(n//len(MC[nm])+2))[:n].copy()
    # muzyka: wyrównana głośność, wyraźna pod lektorem, mocniejsza w pauzach
    g=np.sqrt(np.maximum(sosfiltfilt(butter(1,.8,fs=SR,output='sos'),(m**2).mean(1)),1e-8));m*=np.clip((np.median(g)/g)**.7,.4,4)[:,None]
    if o['cl']:
        m=norm(m,MZ);env=np.sqrt(np.maximum(sosfiltfilt(butter(1,2.5,fs=SR,output='sos'),v**2),1e-12));sp=np.clip(env/np.percentile(env[env>.01],40),0,1);m*=(db(4.5)*(1-sp)+sp)[:,None];m-=.3*sosfiltfilt(butter(1,[1100,3500],'band',fs=SR,output='sos'),m,axis=0)
    else:m=norm(m,-15)
    for a,b in quiet:m[int(a*SR):int(b*SR)]*=.25
    f=int(.45*SR);m[-f:]*=np.linspace(1,.15,f)[:,None]
    x=v[:,None]+m+s[:n]+A[:,None]*db(-3);x=norm(x,-14.5);x=np.tanh(x/.89)*.89 if abs(x).max()>.89 else x
    sf.write(f'{WD}/{i}.wav',x,SR,subtype='PCM_16');print(i,round(n/SR,1),nm,'gł',round(lufs(v[:,None].repeat(2,1)),1),'muz',round(lufs(m),1),'ef',round(lufs(s[:n]),1),'szczyt',round(abs(x).max(),2),flush=True)
