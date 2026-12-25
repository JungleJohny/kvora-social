import json,numpy as np,librosa,soundfile as sf,subprocess,sys
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000;K='snd/kn/kenney_';rp,ca,im,ui=[K+x+'/Audio/' for x in('rpgaudio','casinoaudio','impactsounds','uiaudio')];U='snd/uisfx/packages/uisfx/sounds/organic/'
rng=np.random.default_rng(4)
def bp(x,a,b,o=2):return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def ld(p,mx=None,off=0,trim=True,rate=1.):
    y,_=librosa.load(p,sr=SR,offset=off,duration=mx)
    if rate!=1:y=librosa.resample(y,orig_sr=int(SR*rate),target_sr=SR)
    if trim:
        i=np.argmax(np.abs(y)>.06*np.abs(y).max());y=y[max(0,i-48):]
    n=min(len(y)//4,1400);y[-n:]*=np.linspace(1,0,n);return y/np.abs(y).max()
def whoosh():
    n=int(.5*SR);t=np.linspace(0,1,n);x=rng.standard_normal(n);e=np.sin(np.pi*t**.8)**2;return (lambda y:y/abs(y).max())((bp(x,250,900,1)*(1-t)+bp(x,700,2600,1)*t)*e)
def rail():
    a=ld(im+'impactWood_light_001.ogg',rate=.72)[:9000];y=np.zeros(SR//3);y[:len(a)]+=a;o=int(.085*SR);y[o:o+len(a)]+=.7*a;return sosfilt(butter(2,1600,fs=SR,output='sos'),y)*1.6
def pen():
    n=int(.95*SR);t=np.arange(n)/SR;s=np.abs(np.sin(2*np.pi*3.4*t))**.6;y=bp(rng.standard_normal(n),1800,6500)*s*(.75+.25*np.sin(2*np.pi*17*t));y*=np.minimum(1,np.minimum(t/.03,(.95-t)/.05));return y/abs(y).max()*.6
S={**{f'flip{i}':ld(rp+f'bookFlip{i}.ogg',.45) for i in(1,2,3)},**{f'card{i}':ld(ca+f'cardSlide{i}.ogg') for i in range(1,7)},
'place':ld(rp+'bookPlace1.ogg'),'stamp':ld(rp+'bookPlace2.ogg',rate=.85),'stamp2':ld(rp+'bookPlace3.ogg',rate=.85),'stamp3':ld(im+'impactWood_medium_000.ogg',rate=.8),
'clock':ld('snd/cc0/freesound.org/184465__neizvestnost__clock.wav',2.0,.23),'mouse':ld(ui+'mouseclick1.ogg'),'tog':ld(ui+'switch3.ogg'),
'pencil1':ld(ca+'cardPlace1.ogg'),'pencil2':ld(ca+'cardPlace2.ogg'),'pencil3':ld(ca+'cardPlace3.ogg'),'marker':ld(rp+'cloth1.ogg',.4,rate=1.15),'slide':ld(ca+'cardShove1.ogg'),'slide2':ld(ca+'cardShove3.ogg'),
'thud':ld(im+'impactSoft_medium_001.ogg'),'bell':ld(im+'impactGlass_light_001.ogg'),'ring':ld(im+'impactBell_heavy_000.ogg',1.4,rate=1.5),'coins':ld(rp+'handleCoins2.ogg'),'coin1':ld(ca+'chipLay1.ogg'),
'chime':ld(U+'success.mp3'),'creak':ld(rp+'creak1.ogg'),'creak2':ld(rp+'creak2.ogg'),'latch':ld(rp+'metalLatch.ogg'),'doorshop':ld(rp+'doorOpen_1.ogg'),'pop':ld(ca+'dieGrab1.ogg'),
'type':ld('snd/cc0/freesound.org/160869__pacmangamer__typewriter-keyboard-tapping.wav',.85,4.58),'whoosh':whoosh(),'rail':rail(),'pen':pen()}
M={1:('Take the Sting Out - Jazz Fi',0),2:('Advertime',0),3:('Funkeriffic',0),4:('Groovin',0),5:('Advertime',60),6:('Take the Sting Out - Jazz Fi',60)}
db=lambda x:10**(x/20)
def lufs(x,f='/tmp/l.wav'):
    sf.write(f,x,SR,subtype='FLOAT');o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr;return float(o.split('I:')[1].split('LUFS')[0])
def norm(x,t):return x*db(t-lufs(x))
V,_=librosa.load('v.mp3',sr=SR);off=json.load(open('off.json'));C=json.load(open('cues.json'));o3=[]
for k in range(1,7):
    n=int(round(C[k-1]['dur']*30))*SR//30;a=int(off[str(k)]*SR);b=int((off[f'{k}e']+.12)*SR);v=np.zeros(n);x=V[a:b].astype(float).copy();x[:480]*=np.linspace(0,1,480);x[-2400:]*=np.linspace(1,0,2400);v[:len(x)]=x
    v=sosfilt(butter(2,75,'high',fs=SR,output='sos'),v)
    e=np.sqrt(np.maximum(sosfiltfilt(butter(1,12,fs=SR,output='sos'),v**2),1e-10));th=np.percentile(e[e>.01],55);v*=np.where(e>th,(th/e)**.45,1);v=norm(v,-16.5)
    name,o=M[k];m,_=librosa.load(f'snd/cc0/freepd.com/{name}.mp3',sr=SR,mono=False,offset=o,duration=n/SR+3)
    # zacznij muzykę na uderzeniu
    mono=m.mean(0);y22=librosa.resample(mono,orig_sr=SR,target_sr=22050);on=librosa.onset.onset_detect(y=y22,sr=22050,units='time',backtrack=True);st=int((on[0] if len(on) and on[0]<2.5 else 0)*SR)
    m=m[:,st:st+n].T.astype(float);m=norm(m,-30.5)
    env=np.sqrt(np.maximum(sosfiltfilt(butter(1,2.5,fs=SR,output='sos'),v**2),1e-12));sp=np.clip(env/np.percentile(env[env>.01],40),0,1);m*=(db(5)*(1-sp)+db(0)*sp)[:,None]
    # miejsce na głos w paśmie 1-4 kHz
    m-=.4*sosfiltfilt(butter(1,[900,4000],'band',fs=SR,output='sos'),m,axis=0);f=int(1.3*SR);m[-f:]*=np.linspace(1,0,f)[:,None]**1.3
    s=np.zeros((n+SR*3,2))
    for j,(t,nm,g) in enumerate(C[k-1]['c']):
        q=S[nm];i=int(t*SR);p=.5+(.12 if j%2 else -.12)*(nm not in('thud','stamp','chime','bell'));w=q*db(g-6-(6 if nm=='clock' else 0))*(1+.12*rng.uniform(-1,1));s[i:i+len(q),0]+=w[:n+SR*3-i]*np.sqrt(2*(1-p));s[i:i+len(q),1]+=w[:n+SR*3-i]*np.sqrt(2*p)
    s=s[:n]
    print(k,round(n/SR,1),'głos',round(lufs(v),1),'muzyka',round(lufs(m),1),'sfx',round(lufs(s),1),name)
    x=v[:,None]+m+s;x=norm(x,-14.5);x=np.tanh(x*1.0/.89)*.89 if abs(x).max()>.89 else x
    sf.write(f'mix{k}.wav',x,SR,subtype='PCM_24');sf.write(f'nov{k}.wav',(m+s),SR);sf.write(f'v{k}.wav',v,SR)
