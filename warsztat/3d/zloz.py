import sys,base64,subprocess,os,glob,math
from playwright.sync_api import sync_playwright
B='/home/claude/work/b3d/';os.chdir('/home/claude/work/re2');FPS=24;N=math.ceil(23.8*FPS-1e-6)
CZ=[0,2.86,5.46,8.98,11.67,15.0,20.41,23.8]
def kl(n):
    t=n/FPS;i=max(j for j in range(7) if n>=math.ceil(CZ[j]*FPS-1e-6));return f'{B}k/s{i+1}/{n:04d}.jpg'
h=open('../reels/pc.html').read();h=h[:h.index('<script src=reels.js>')]+''.join(f'<script src={x}></script>' for x in['kit.js','lib.js','sc.js','os.js','eng.js',B+'nakl.js'])
pf='p3d.html';open(pf,'w').write(h);b64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:400]));g.goto('file://'+os.path.abspath(pf));g.evaluate('go()')
    if sys.argv[1]=='k':
        for j,n in enumerate(map(int,sys.argv[2:])):open(f'{B}p/n{j}.jpg','wb').write(base64.b64decode(g.evaluate('a=>f3d(a)',[[n/FPS,b64(kl(n))]])[0]))
    else:
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','-','-i','wav/m11.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','20','-preset','medium','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',sys.argv[2]+'.tmp.mp4'],stdin=subprocess.PIPE)
        for a in range(0,N,8):
            for x in g.evaluate('a=>f3d(a)',[[n/FPS,b64(kl(n))] for n in range(a,min(N,a+8))]):f.stdin.write(base64.b64decode(x))
        f.stdin.close();assert f.wait()==0;os.rename(sys.argv[2]+'.tmp.mp4',sys.argv[2])
    b.close()
