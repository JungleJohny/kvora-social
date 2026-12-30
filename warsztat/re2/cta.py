# dokleja wezwanie do gotowych filmów: rysuje tylko nową scenę, resztę bierze z gotowego pliku. cta.py id…
import hashlib,sys,base64,subprocess,os,json,time,math,glob
from playwright.sync_api import sync_playwright
OSJ='os_cta';O={o['id']:o for o in json.load(open(OSJ+'.json'))};OUT='v_cta';os.makedirs(OUT,exist_ok=True)
NEW='/home/claude/kvora-social/rolki/nowe/'
FONTY="""<style>@font-face{font-family:Manrope;src:url(font/manrope-latin-800-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-206F,U+20AC,U+2122,U+2212}@font-face{font-family:Manrope;src:url(font/manrope-latin-ext-800-normal.woff2) format('woff2');unicode-range:U+0100-02FF,U+1E00-1EFF}@font-face{font-family:Inter;src:url(font/inter-latin-700-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-206F,U+20AC,U+2122,U+2212}@font-face{font-family:Inter;src:url(font/inter-latin-ext-700-normal.woff2) format('woff2');unicode-range:U+0100-02FF,U+1E00-1EFF}</style>"""
h=open('../reels/pc.html').read()+'' ;h=h[:h.index('<script src=reels.js>')]+FONTY+''.join(f'<script src={x}></script>' for x in['kit.js','lib.js','sc.js','sc2.js','sc3.js','styl.js',OSJ+'.js','eng.js'])
pf=f'pc{os.getpid()}.html';open(pf,'w').write(h)
VF=['-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-r','30']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]));g.goto('file://'+os.path.abspath(pf));I=g.evaluate('go()');ix={x['id']:k for k,x in enumerate(I)}
    def draw(k,a,e,dst):
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p']+VF+[dst],stdin=subprocess.PIPE)
        for q in range(a,e,15):
            for x in g.evaluate('a=>fr(a[0],a[1])',[k,[j/30+1e-4 for j in range(q,min(e,q+15))]]):f.stdin.write(base64.b64decode(x))
        f.stdin.close();assert f.wait()==0
    for i in sys.argv[1:]:
        if os.path.exists(f'{OUT}/{i}.mp4'):continue
        while not os.path.exists(f'v2/{i}.mp4'):time.sleep(4)
        t0=time.time();o=O[i];a,D=o['cta'];m=round(D*30);n0=math.ceil(a*30-1e-6);n=round(o['dur']*30);k=ix[i]
        src=f'v2/{i}.mp4'
        assert os.path.exists(src),src
        sc=[s for s in o['s'] if s['k']=='cta'][0];key='w_'+hashlib.md5((json.dumps(sc['q'])+str(sc['p'].get('s'))+str(m)).encode()).hexdigest()[:10];cl_=f'{OUT}/{key}.mp4'
        if not os.path.exists(cl_):draw(k,n0,n0+m,f'{OUT}/{key}.t.mp4');os.rename(f'{OUT}/{key}.t.mp4',cl_)
        nb=n;tail=[]
        if 're' in o:nb=math.ceil(o['re']*30-1e-6);draw(k,nb,n,f'{OUT}/{i}.t.mp4');tail=['-i',f'{OUT}/{i}.t.mp4']
        fc=f"[0:v]split[x][y];[x]trim=end_frame={n0},setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[y]trim=start_frame={n0}:end_frame={nb-m},setpts=PTS-STARTPTS[c];"+("[2:v]setpts=PTS-STARTPTS[d];" if tail else '')
        L=['[a]','[b]']+(['[c]'] if nb-m>n0 else [])+(['[d]'] if tail else []);
        if nb-m<=n0:fc=fc.replace(f"[y]trim=start_frame={n0}:end_frame={nb-m},setpts=PTS-STARTPTS[c];","[y]nullsink;")
        fc+=''.join(L)+f"concat=n={len(L)}:v=1:a=0[v]"
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-i',cl_]+tail+['-filter_complex',fc,'-map','[v]']+[('23' if z=='19' else z) for z in VF]+[f'{OUT}/{i}.tmp.mp4'],check=True);os.rename(f'{OUT}/{i}.tmp.mp4',f'{OUT}/{i}.mp4')
        c=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'{OUT}/{i}.mp4']).decode().strip().strip(','));print(i,'klatek',c,'ma być',n,'OK' if c==n else 'ŹLE',round(time.time()-t0),'s',flush=True)
    b.close()
os.remove(pf)
