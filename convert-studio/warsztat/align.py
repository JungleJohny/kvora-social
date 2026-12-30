import sherpa_onnx,json,re,librosa,numpy as np
from difflib import SequenceMatcher as SM
M='asr/sherpa-onnx-whisper-small/small-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'encoder.int8.onnx',decoder=M+'decoder.int8.onnx',tokens=M+'tokens.txt',language='pl',task='transcribe',num_threads=2)
y,_=librosa.load('vo.mp3',sr=16000);h=160
e=np.sqrt(np.convolve(y**2,np.ones(400)/400,'same')[::h]+1e-12);th=max(np.percentile(e,95)*.035,.0015);v=e>th
S=[];i=0
while i<len(v):
    if v[i]:
        j=i
        while j<len(v) and v[j:j+16].any():j+=1
        if j-i>8:S.append([i/100,j/100])
        i=j
    else:i+=1
print(len(S),'segmentów, próg',th)
nm=lambda s:re.sub(r'[^a-z0-9ąćęłńóśźż]','',s.lower())
def asr(a,b):
    s=r.create_stream();s.accept_waveform(16000,np.concatenate([np.zeros(3200),y[int(max(0,a-.08)*16000):int((b+.1)*16000)],np.zeros(4800)]).astype(np.float32));r.decode_stream(s);return s.result.text.strip()
for s in S:s.append(asr(*s[:2]))
B=open('lektor-convert-studio-styczen.txt').read().strip().split('\n\n')
U=[]
for k,b in enumerate(B):
    for x in re.findall(r'[^.?!]+[.?!]+',b.replace('\n',' ')):
        x=x.strip()
        if x in('Co miesiąc.','Do banku, poczty i bazy klientów?'):U[-1][1]+=' '+x
        else:U.append([k,x])
n,m=len(U),len(S);tot=sum(s[1]-s[0] for s in S);ch=sum(len(nm(u[1])) for u in U)
INF=1e9;D=np.full((n+1,m+1),INF);D[0,0]=0;P={}
for i in range(1,n+1):
    t=nm(U[i-1][1]);ex=len(t)*tot/ch
    for j in range(i and 1,m+1):
        for q in range(max(0,j-9),j):
            if D[i-1,q]>=INF:continue
            g=nm(''.join(s[2] for s in S[q:j]));d=sum(s[1]-s[0] for s in S[q:j])
            c=D[i-1,q]+len(t)*(1-SM(None,t,g,False).ratio())+3*abs(d-ex)
            if c<D[i,j]:D[i,j]=c;P[i,j]=q
j=m;out=[]
print('koszt',D[n,m])
for i in range(n,0,-1):
    q=P[i,j];out.append([U[i-1][0],S[q][0],S[j-1][1],U[i-1][1],' '.join(s[2] for s in S[q:j]),[[a,b] for a,b,_ in S[q:j]]]);j=q
out.reverse();json.dump(out,open('seg.json','w'),ensure_ascii=False,indent=0)
for o in out:print(o[0],o[1],o[2],o[3],'|',o[4])
