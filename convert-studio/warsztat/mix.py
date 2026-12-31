"""mix.py id…  – muzyka CC0 + efekty zgodne z animacją -> wav/id.wav. SND = katalog z biblioteką dźwięków (warsztat/reels)."""
import os,sys,json
D=os.path.dirname(os.path.abspath(__file__));SND=os.environ.get('SND',D+'/../../warsztat/reels');os.chdir(SND);exec(open('snd2.py').read())
CU={c['id']:c for c in json.load(open(D+'/cues.json'))};os.makedirs(D+'/wav',exist_ok=True)
VO=json.load(open(D+'/glos.json')) if os.path.exists(D+'/glos.json') else {};VY=librosa.load(D+'/vo.mp3',sr=SR)[0] if VO else None
if __name__=='__main__' and sys.argv[1:]==['names']:print(list(S));sys.exit()
r2=np.random.default_rng(4)
def buzz():
    m=int(.42*SR);q=np.arange(m)/SR;y=np.sin(2*np.pi*165*q)+.4*np.sign(np.sin(2*np.pi*165*q));y*=(np.sin(2*np.pi*3.6*q)>-.2);y=sosfilt(butter(2,900,fs=SR,output='sos'),y);return y/abs(y).max()
def tick():
    m=int(.05*SR);q=np.arange(m)/SR;y=(np.sin(2*np.pi*2300*q)+.5*np.sin(2*np.pi*3500*q))*np.exp(-q*130);return y/abs(y).max()
def click():
    m=int(.06*SR);q=np.arange(m)/SR;y=r2.normal(size=m)*np.exp(-q*420);a=int(.035*SR);y[a:]+=.6*y[:m-a];return y/abs(y).max()
X={'buzz':buzz(),'tick':tick(),'click':click()}
MP={'pop':('pop',-8),'thud':('thud',-2),'stamp':('stamp',-2),'whoosh':('whoosh',-9),'swish':('slide',-14),'card':('card1',-6),'pencil':('pencil1',-9),'marker':('marker',-6),'chime':('chime',-9),'buzz':('buzz',-17),'tick':('tick',-20),'click':('click',-13)}
for i in sys.argv[1:] or CU:
    c=CU[i];n=round(c['dur']*30)*SR//30;s=np.zeros((n+SR*4,2));last={}
    for j,(t,k) in enumerate(c['c']):
        if t-last.get(k,-9)<.09:continue
        last[k]=t;nm,gg=MP[k];x=X[nm] if nm in X else S[nm];a=max(0,int(t*SR));x=x[:len(s)-a]*db(gg-3)*(1+.1*r2.uniform(-1,1));p=.5+(.1 if j%2 else -.1)*(k not in('thud','stamp','whoosh','chime'));s[a:a+len(x),0]+=x*np.sqrt(2*(1-p));s[a:a+len(x),1]+=x*np.sqrt(2*p)
    m,_=librosa.load(f"snd/cc0/freepd.com/{c['mus']}.mp3",sr=SR,mono=False,duration=40);m=np.stack([m,m]) if m.ndim==1 else m
    y=librosa.resample(m.mean(0),orig_sr=SR,target_sr=22050);on=librosa.onset.onset_detect(y=y,sr=22050,units='time',backtrack=True);m=m[:,int((on[0] if len(on) and on[0]<3.5 else 0)*SR):].T.astype(float)[:n]
    g=np.sqrt(np.maximum(sosfiltfilt(butter(1,.8,fs=SR,output='sos'),(m**2).mean(1)),1e-8));m*=np.clip((np.median(g)/g)**.7,.4,4)[:,None];f=int(.8*SR);v=np.zeros(n)
    if i in VO:
        for p,q,t in VO[i]['cl']:
            x=VY[int(p*SR):int(q*SR)].astype(float).copy();k=int(.015*SR);x[:k]*=np.linspace(0,1,k);x[-3*k:]*=np.linspace(1,0,3*k);o=int(t*SR);x=x[:n-o];v[o:o+len(x)]+=x
        v=sosfilt(butter(2,75,'high',fs=SR,output='sos'),v);e=np.sqrt(np.maximum(sosfiltfilt(butter(1,12,fs=SR,output='sos'),v**2),1e-10));th=np.percentile(e[e>.01],55);v*=np.where(e>th,(th/e)**.4,1);v=norm(v,-16.5)
        m=norm(m,-26);env=np.sqrt(np.maximum(sosfiltfilt(butter(1,2.5,fs=SR,output='sos'),v**2),1e-12));sp=np.clip(env/np.percentile(env[env>.01],40),0,1);m*=(db(5)*(1-sp)+sp)[:,None];m-=.35*sosfiltfilt(butter(1,[1000,3800],'band',fs=SR,output='sos'),m,axis=0);s*=db(-7)
    else:m=norm(m,-16)
    m[-f:]*=np.linspace(1,0,f)[:,None]
    x=v[:,None]+m+s[:n];x=norm(x,-14.5);x=np.tanh(x/.89)*.89 if abs(x).max()>.89 else x
    sf.write(f'{D}/wav/{i}.wav',x,SR,subtype='PCM_16');print(i,round(n/SR,1),c['mus'],'muz',round(lufs(m),1),'ef',round(lufs(s[:n]),1),'całość',round(lufs(x),1),'szczyt',round(abs(x).max(),2),flush=True)
