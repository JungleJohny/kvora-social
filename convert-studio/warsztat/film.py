"""film.py sheet plik.jpg id… | cues | film id… | cover id…  (uruchamiaj w katalogu warsztatu)"""
import sys,base64,subprocess,os,json
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D)
b64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
U={'latin':'U+0000-00FF,U+2000-206F,U+20AC,U+2122,U+2190-21FF,U+2212','latin-ext':'U+0100-02FF,U+1E00-1EFF'}
css=''
for fam,k,ws in(('Space Grotesk','space-grotesk',(500,700)),('IBM Plex Sans','ibm-plex-sans',(400,500,600)),('IBM Plex Mono','ibm-plex-mono',(500,))):
    for w in ws:
        for s,u in U.items():css+=f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{b64(f'font/{k}-{s}-{w}-normal.woff2')}) format('woff2');unicode-range:{u}}}"
h=f"<!doctype html><meta charset=utf-8><style>{css}</style><canvas id=c width=1080 height=1920></canvas><script>window.LOGO='data:image/png;base64,{b64('logo-transparent.png')}'</script>"
h+=''.join(f'<script>{open(f).read()}</script>' for f in sorted(['kit.js']+(['glos.js'] if os.path.exists('glos.js') and not os.environ.get('BEZ') else [])+[x for x in os.listdir('.') if x[0]=='r' and x[1:2].isdigit() and x.endswith('.js')]))
pf=f'/tmp/cs{os.getpid()}.html';open(pf,'w').write(h);M=sys.argv[1];A=sys.argv[2:]
READY="""async()=>{await Promise.all(['500 20px "Space Grotesk"','700 20px "Space Grotesk"','400 20px "IBM Plex Sans"','500 20px "IBM Plex Sans"','600 20px "IBM Plex Sans"','500 20px "IBM Plex Mono"'].map(f=>document.fonts.load(f,'AZaząćęłńóśźż0123')));await LG.decode();return build()}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:400]));g.goto('file://'+pf);I=g.evaluate(READY);ix={x['id']:k for k,x in enumerate(I)}
    dec=base64.b64decode
    if M=='sheet':
        import cv2,numpy as np;rows=[]
        for i in A[1:]:
            k=ix[i];dur=I[k]['dur'];n=int(os.environ.get('N','8'));im=[]
            ts=[float(x) for x in os.environ['TS'].split(',')] if 'TS' in os.environ else [0.1]+[dur*(j+.75)/n for j in range(1,n)]
            for x in g.evaluate('a=>fr(a[0],a[1])',[k,ts]):im.append(cv2.resize(cv2.imdecode(np.frombuffer(dec(x),np.uint8),1),(int(os.environ.get('WX','270')),int(os.environ.get('WX','270'))*16//9),interpolation=cv2.INTER_AREA))
            rows.append(np.hstack(im))
        cv2.imwrite(A[0],np.vstack(rows),[1,86])
    elif M=='cues':json.dump([dict(x,c=g.evaluate('k=>cues(k)',k)) for k,x in enumerate(I)],open('cues.json','w'));print([(x['id'],round(x['dur'],1)) for x in I])
    elif M=='cover':
        os.makedirs('okl',exist_ok=True)
        for i in A or ix:open(f'okl/{i}.jpg','wb').write(dec(g.evaluate('a=>fr(a[0],a[1])',[ix[i],[I[ix[i]]['cov']]])[0]))
    else:
        os.makedirs('v',exist_ok=True)
        for i in A:
            k=ix[i];n=round(I[k]['dur']*30);f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'v/{i}.tmp.mp4'],stdin=subprocess.PIPE)
            for a in range(0,n,10):
                for x in g.evaluate('a=>fr(a[0],a[1])',[k,[j/30 for j in range(a,min(n,a+10))]]):f.stdin.write(dec(x))
            f.stdin.close();assert f.wait()==0;os.rename(f'v/{i}.tmp.mp4',f'v/{i}.mp4');print('done',i,n,flush=True)
    b.close()
os.remove(pf)
