import sherpa_onnx,json,re,librosa,sys,glob
from difflib import SequenceMatcher as SM
M='../reels/sherpa-onnx-whisper-small/'
g=lambda p:sorted(glob.glob(M+p))[0]
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=g('*encoder.int8.onnx') if glob.glob(M+'*encoder.int8.onnx') else g('*encoder.onnx'),decoder=g('*decoder.int8.onnx') if glob.glob(M+'*decoder.int8.onnx') else g('*decoder.onnx'),tokens=g('*tokens.txt'),language='pl',task='transcribe',num_threads=1)
O=json.load(open('os.json'));nm=lambda s:re.sub(r'[^a-z0-9ąćęłńóśźż]','',s.lower())
part=int(sys.argv[1]);out=[]
for k,o in enumerate(O):
    if k%2!=part:continue
    y,_=librosa.load(f"wav/{o['id']}.wav",sr=16000);tx=''
    cl=o['cap'];i=0
    while i<len(cl):   # kawałki do ~25 s na granicach zdań
        j=i
        while j+1<len(cl) and cl[j+1][1]-cl[i][0]<26:j+=1
        a=max(0,cl[i][0]-.1);b=cl[j][1]+.12;s=r.create_stream();s.accept_waveform(16000,y[int(a*16000):int(b*16000)]);r.decode_stream(s);tx+=' '+s.result.text;i=j+1
    ex=' '.join(c[2] for c in cl);q=SM(None,nm(ex),nm(tx),False);out.append([o['id'],round(q.ratio(),2),tx.strip()]);print(o['id'],round(q.ratio(),2),tx.strip()[:400] if q.ratio()<.86 else '',flush=True)
