import sys,base64,os,cv2,numpy as np
from playwright.sync_api import sync_playwright
src=open('film.py').read();ns={};exec(src[src.index('FONTY='):src.index('\n',src.index('FONTY='))],ns)
h=open('../reels/pc.html').read();h=h[:h.index('<script src=reels.js>')]+ns['FONTY']
h+=''.join(f'<script src={x}></script>' for x in['kit.js','lib.js','sc.js','sc2.js','sc3.js','styl.js','eng.js','okl.js']+[f for f in('okl_a.js','okl_b.js','okl_c.js','okl_d.js') if os.path.exists(f)])
pf=f'o{os.getpid()}.html';open(pf,'w').write(h);M=sys.argv[1];A=sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]));g.goto('file://'+os.path.abspath(pf));I=g.evaluate('goO()')
    ids=[i for i in(A or I) if i in I];im=[]
    for i in ids:
        d=base64.b64decode(g.evaluate('i=>okladka(i)',i));open(f'okl/{i}.jpg','wb').write(d)
        if M!='all':x=cv2.imdecode(np.frombuffer(d,np.uint8),1);im.append(cv2.resize(x[240:1680],(270,360),interpolation=cv2.INTER_AREA) if M=='siatka' else cv2.resize(x,(324,576),interpolation=cv2.INTER_AREA))
    if im:
        n=int(os.environ.get('N','8'));
        while len(im)%n:im.append(im[0]*0+255)
        cv2.imwrite('okl_ark.jpg',np.vstack([np.hstack(im[k:k+n]) for k in range(0,len(im),n)]),[1,88])
    print(len(ids));b.close()
os.remove(pf)
