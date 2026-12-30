import sys,base64,subprocess,os,json,time
from playwright.sync_api import sync_playwright
FONTY="""<style>@font-face{font-family:Manrope;src:url(font/manrope-latin-800-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-206F,U+20AC,U+2122,U+2212}@font-face{font-family:Manrope;src:url(font/manrope-latin-ext-800-normal.woff2) format('woff2');unicode-range:U+0100-02FF,U+1E00-1EFF}@font-face{font-family:Inter;src:url(font/inter-latin-700-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-206F,U+20AC,U+2122,U+2212}@font-face{font-family:Inter;src:url(font/inter-latin-ext-700-normal.woff2) format('woff2');unicode-range:U+0100-02FF,U+1E00-1EFF}</style>"""
h=open('../reels/pc.html').read()+'' ;h=h[:h.index('<script src=reels.js>')]+FONTY
h+=''.join(f'<script src={x}></script>' for x in['kit.js','lib.js','sc.js','sc2.js','sc3.js','styl.js',os.environ.get('OSJ','os')+'.js','eng.js'])
pf=f'p{os.getpid()}.html';open(pf,'w').write(h);M=sys.argv[1];A=sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]));g.goto('file://'+os.path.abspath(pf));I=g.evaluate('go()');ix={x['id']:k for k,x in enumerate(I)}
    if M in('sheet','one'):
        import cv2,numpy as np
        dec=lambda x:cv2.imdecode(np.frombuffer(base64.b64decode(x),np.uint8),1)
        if M=='one':
            for j,x in enumerate(g.evaluate('a=>fr(a[0],a[1])',[ix[A[0]],[float(z) for z in A[1:]]])):open(f'o{j}.jpg','wb').write(base64.b64decode(x))
        else:
            out=A[0];rows=[];n=int(os.environ.get("N","8"));w=236
            for i in A[1:]:
                r=I[ix[i]];ts=[.05]+[a+min(d*.72,d-.12) for _,a,d in r['s']];
                if len(ts)<n:ts=ts+[r['s'][q%len(r['s'])][1]+r['s'][q%len(r['s'])][2]*(.35 if q<len(r['s']) else .55) for q in range(n-len(ts))]
                t0=time.time();im=[cv2.resize(dec(x),(w,round(w*16/9)),interpolation=cv2.INTER_AREA) for x in g.evaluate('a=>fr(a[0],a[1])',[ix[i],ts[:n]])]
                cv2.putText(im[0],i,(6,410),0,.8,(0,255,255),2);rows.append(np.hstack(im))
            cv2.imwrite(out,np.vstack(rows),[1,84])
    elif M=='cues':json.dump([g.evaluate('k=>cues(k)',k) for k in range(len(I))],open(os.environ.get('CUJ','cues')+'.json','w'))
    else:
        VD=os.environ.get('VD','v');os.makedirs(VD,exist_ok=True)
        for i in A:
            if os.path.exists(f'{VD}/{i}.mp4') and M!='force':continue
            k=ix[i];n=round(I[k]['dur']*30);t0=time.time();f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'{VD}/{i}.tmp.mp4'],stdin=subprocess.PIPE)
            for a in range(0,n,15):
                for x in g.evaluate('a=>fr(a[0],a[1])',[k,[j/30 for j in range(a,min(n,a+15))]]):f.stdin.write(base64.b64decode(x))
            f.stdin.close();assert f.wait()==0;os.rename(f'{VD}/{i}.tmp.mp4',f'{VD}/{i}.mp4');print('done',i,round(n/30,1),round(time.time()-t0),'s',flush=True)
    b.close()
os.remove(pf)
