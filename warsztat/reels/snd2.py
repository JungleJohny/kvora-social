exec(open('mix.py').read().split("V,_=librosa.load")[0])
def voice(x):
    x=x.astype(float).copy();x[:480]*=np.linspace(0,1,480);x[-2400:]*=np.linspace(1,0,2400);return x
def master(v,n,cues,track,out,g0=-9,off=0):
    v=v[:n] if len(v)>=n else np.concatenate([v,np.zeros(n-len(v))])
    v=sosfilt(butter(2,75,'high',fs=SR,output='sos'),v);e=np.sqrt(np.maximum(sosfiltfilt(butter(1,12,fs=SR,output='sos'),v**2),1e-10));th=np.percentile(e[e>.01],55);v*=np.where(e>th,(th/e)**.45,1);v=norm(v,-16.5)
    m,_=librosa.load(f'snd/cc0/freepd.com/{track}.mp3',sr=SR,mono=False,offset=off,duration=n/SR+4)
    if m.ndim==1:m=np.stack([m,m])
    y22=librosa.resample(m.mean(0),orig_sr=SR,target_sr=22050);on=librosa.onset.onset_detect(y=y22,sr=22050,units='time',backtrack=True);st=int((on[0] if len(on) and on[0]<3.5 else 0)*SR)
    m=m[:,st:st+n].T.astype(float)
    if len(m)<n: m=np.concatenate([m,m[:n-len(m)]])
    m=norm(m,-30.5);env=np.sqrt(np.maximum(sosfiltfilt(butter(1,2.5,fs=SR,output='sos'),v**2),1e-12));sp=np.clip(env/np.percentile(env[env>.01],40),0,1);m*=(db(5)*(1-sp)+sp)[:,None];m-=.4*sosfiltfilt(butter(1,[900,4000],'band',fs=SR,output='sos'),m,axis=0);f=int(1.3*SR);m[-f:]*=np.linspace(1,0,f)[:,None]**1.3
    s=np.zeros((n+SR*3,2))
    for j,(t,nm,g) in enumerate(cues):
        q=S[nm];o=int(t*SR);p=.5+(.12 if j%2 else -.12)*(nm not in('thud','stamp','chime','bell'));w=(q*db(g+g0)*(1+.12*rng.uniform(-1,1)))[:n+SR*3-o];s[o:o+len(w),0]+=w*np.sqrt(2*(1-p));s[o:o+len(w),1]+=w*np.sqrt(2*p)
    x=v[:,None]+m+s[:n];x=norm(x,-14.5);x=np.tanh(x/.89)*.89 if abs(x).max()>.89 else x
    sf.write(out,x,SR,subtype='PCM_24');print(out,round(n/SR,2),round(lufs(m),1),round(lufs(s[:n]),1),round(lufs(x),1),flush=True)
