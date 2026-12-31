import sys,base64,subprocess,os,time,json
from playwright.sync_api import sync_playwright
FO='/home/claude/kvora-social/warsztat/re2/font/'
css=''.join(f"@font-face{{font-family:{n};font-weight:800;src:url(file://{FO}{f}-latin-{e}800-normal.woff2) format('woff2');unicode-range:{r}}}" for n,f in(('Manrope','manrope'),('Inter','inter')) for e,r in(('','U+0000-00FF,U+2000-206F,U+20AC'),('ext-','U+0100-02FF,U+1E00-1EFF')))
open('p.html','w').write(f'<meta charset=utf8><style>{css}</style><span style="font:800 9px Manrope">aą</span><span style="font:800 9px Inter">aą</span><script>document.fonts.ready.then(()=>{{const s=document.createElement("script");s.src="b.js";document.body.append(s)}})</script>')
M=sys.argv[1];A=sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page();g.set_default_timeout(600000);g.on('pageerror',lambda e:print('ERR',str(e)[:900],flush=True));g.on('console',lambda m:print('LOG',m.text[:600],flush=True) if m.type in('error','warning') and 'ReadPixels' not in m.text else None)
    t0=time.time();g.goto('file://'+os.path.abspath('p.html'));g.wait_for_function('()=>!!window.fr',timeout=120000);I=g.evaluate('go()');print('start',round(time.time()-t0,1),flush=True)
    if M=='s':
        import cv2,numpy as np
        out=A[0];ts=[float(x) for x in A[1:]];im=[]
        for t in ts:
            t0=time.time();x=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate('t=>fr([t])',t)[0]),np.uint8),1);w=int(os.environ.get('SW','360'));x=cv2.resize(x,(w,w*16//9),interpolation=cv2.INTER_AREA);cv2.putText(x,f'{t:.2f}',(6,w*16//9-8),0,.7,(0,255,255),2);im.append(x);print(t,round(time.time()-t0,2),flush=True)
        n=int(os.environ.get('N','6'));im+= [np.zeros_like(im[0])]*((-len(im))%n)
        cv2.imwrite(out,np.vstack([np.hstack(im[i:i+n]) for i in range(0,len(im),n)]),[1,88])
    else:
        a,z=int(A[0]),int(A[1]);out=A[2];MW=[(0,1.1),(1.55,2.1),(4.5,5.6),(7,7.45),(8.8,9.75),(10.1,10.8),(11.7,12.4),(12.75,13.35),(14.1,16.95),(18,18.95),(19,19.5),(20.1,20.55),(20.65,22),(22.5,23.0),(24.7,25.3),(26.9,27.35),(28.4,29)];mb=lambda i:4 if any(x<=i/30<y for x,y in MW) else 1
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out+'.tmp.mp4'],stdin=subprocess.PIPE)
        t0=time.time()
        for i in range(a,z):
            f.stdin.write(base64.b64decode(g.evaluate('a=>fr([a[0]],{mb:a[1],q:.95})',[i/30,mb(i)])[0]))
            if i%30==0:print(i,round(time.time()-t0),flush=True)
        f.stdin.close();assert f.wait()==0;os.rename(out+'.tmp.mp4',out);print('done',flush=True)
    b.close()
