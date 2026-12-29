# szuka napisów wychodzących poza kadr
import sys,os,json
from playwright.sync_api import sync_playwright
src=open('film.py').read();FONTY=src[src.index('FONTY="""')+9:];FONTY=FONTY[:FONTY.index('"""')]
def run(files,font):
    h=open('../reels/pc.html').read();h=h[:h.index('<script src=reels.js>')]+font+''.join(f'<script src={x}></script>' for x in files)
    open('kr.html','w').write(h)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('file://'+os.path.abspath('kr.html'));g.evaluate('go()')
        r=g.evaluate('''()=>{const T0=T,out={};let id,sc;window.T=T=function(s,x,y,z,o={}){const w=T0(s,x,y,z,o);if(G===X&&w){const m=G.getTransform(),al=o.al||'left',x0=al=='center'?x-w/2:al=='right'?x-w:x;const a=m.a*x0+m.c*y+m.e,b=m.a*(x0+w)+m.c*y+m.e;const L=Math.min(a,b),R_=Math.max(a,b);if((L<14||R_>1066)&&G.globalAlpha>.5){const k=id+'|'+sc+'|'+s;const v=Math.max(14-L,R_-1066);if(!(out[k]>v))out[k]=Math.round(v)}}return w};
        OS_.forEach((r,k)=>{id=r.id;r.s.forEach(q=>{sc=q.k;[.8,.97].forEach(f=>fr1(k,q.a+Math.max(q.d-.35,q.d*f*.9)))})});return out}''');b.close()
    os.remove('kr.html');return r
new=run(['kit.js','lib.js','sc.js','sc2.js','styl.js','os.js','eng.js'],FONTY)
old=run(['stare/'+x for x in('kit.js','lib.js','sc.js','sc2.js')]+['os.js','stare/eng.js' if os.path.exists('stare/eng.js') else 'eng.js'],'')
d=[(v,k) for k,v in new.items() if v>12 and v>old.get(k,0)+8]
print('nowe',len(new),'stare',len(old),'pogorszone',len(d))
for v,k in sorted(d,reverse=True)[:70]:print(v,old.get(k,0),k)
