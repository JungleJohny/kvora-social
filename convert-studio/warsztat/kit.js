// Convert Studio – silnik rolek (canvas 1080x1920, klatka po klatce, deterministycznie)
const W=1080,Hh=1920,cv=document.getElementById('c'),g=cv.getContext('2d');
const C={teal:'#41B7AE',navy:'#0A0A14',ink:'#141B2E',pap:'#F3F1EA',wh:'#FFFFFF',cor:'#FF6A4D',yel:'#FFD24A',mut:'#7C8396',lin:'#DDDAD0',d1:'#151828',d2:'#20253A',gr:'#1F9D6B',red:'#E5383B',lil:'#C9C2FF',mint:'#D6F1EE'};
const SG='"Space Grotesk"',PS='"IBM Plex Sans"',PM='"IBM Plex Mono"';
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),P=(t,a,b)=>cl((t-a)/(b-a)),L=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),ei=x=>x*x*x,io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,bk=x=>x<=0?0:x>=1?1:1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2);
const rnd=i=>{const s=Math.sin(i*127.1+311.7)*43758.5453;return s-Math.floor(s)};
let CUES=null,BASE=0,FIRST=false;const cue=(t,n)=>{if(CUES)CUES.push([BASE+(CW?unw(CW,t):t),n])};
let CW=null;const wrp=(w,t)=>{let i=1;while(i<w.length&&t>w[i][0])i++;if(i>=w.length){const q=w[w.length-1];return q[1]+t-q[0]}const a=w[i-1],b=w[i];return a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0])},unw=(w,t)=>wrp(w.map(q=>[q[1],q[0]]),t);
const sv=(f)=>{g.save();f();g.restore()};
const at=(x,y,s,r,f)=>sv(()=>{g.translate(x,y);if(r)g.rotate(r);if(s!==1)g.scale(Math.max(s,.0001),Math.max(s,.0001));f()});
const fill=c=>{g.fillStyle=c;g.fillRect(-300,-300,W+600,Hh+900)};
const rr=(x,y,w,h,r,c,st,lw)=>{g.beginPath();g.roundRect(x,y,Math.max(w,0),Math.max(h,0),Math.min(r,Math.max(w,0)/2,Math.max(h,0)/2));if(c){g.fillStyle=c;g.fill()}if(st){g.strokeStyle=st;g.lineWidth=lw||3;g.stroke()}};
const sh=(f,b=50,y=22,c='rgba(12,14,30,.22)')=>sv(()=>{g.shadowColor=c;g.shadowBlur=b;g.shadowOffsetY=y;f()});
const card=(x,y,w,h,r=28,c=C.wh)=>sh(()=>rr(x,y,w,h,r,c));
const ft=(s,w=700,f=SG)=>{g.font=`${w} ${s}px ${f},"Noto Color Emoji"`};
function T(x,y,s,txt,o={}){ft(s,o.w||700,o.f||SG);g.fillStyle=o.c||C.ink;g.textAlign=o.a||'left';g.textBaseline='alphabetic';g.letterSpacing=(o.ls??(s>60?-s*.028:0))+'px';if(o.m){let q=g.measureText(txt).width;if(q>o.m){s*=o.m/q;ft(s,o.w||700,o.f||SG)}}g.fillText(txt,x,y);const w=g.measureText(txt).width;g.letterSpacing='0px';return w}
const mw=(s,txt,w=700,f=SG)=>{ft(s,w,f);g.letterSpacing=(s>60?-s*.028:0)+'px';const q=g.measureText(txt).width;g.letterSpacing='0px';return q};
// Nagłówek kinetyczny: linie, *akcent* = słowa w kolorze akcentu na podkładzie
function H(t,lines,y,o={}){const s0=o.s||112,x=o.x??72,c=o.c||C.ink,ac=o.ac||C.teal,on=o.on||C.wh,st=(o.t||0)-(FIRST?.55:0),gap=o.g||.07;let k=0,yy=y;
 for(const ln of lines){const hl=ln[0]==='*',tx=hl?ln.slice(1):ln;let s=s0;const m=(o.m||W-2*72)-(hl?48:0);const q=mw(s,tx);if(q>m)s*=m/q;
  const ws=tx.split(' ');
  if(hl){const w=mw(s,tx),k0=st+k*gap,e=eo(P(t,k0,k0+.28));if(e>0){rr(x-(o.a?0:4),yy-s*.86,(w+48)*e,s*1.16,18,ac);if(k0>0)cue(k0,'swish');sv(()=>{g.beginPath();g.rect(x-10,yy-s*.95,(w+64)*e,s*1.4);g.clip();T(x+20,yy+(1-e)*20,s,tx,{c:on})})}k+=3;yy+=s*1.28}
  else{let xx=x;for(const w of ws){const k0=st+k*gap,e=eo(P(t,k0,k0+.32));const ww=mw(s,w+' ');if(e>0)sv(()=>{g.beginPath();g.rect(xx-20,yy-s*1.0,ww+60,s*1.32);g.clip();T(xx,yy+(1-e)*s*1.1,s,w,{c})});xx+=ww;k++}yy+=s0*1.17}}
 return yy}
const small=(t,a,x,y,tx,o={})=>{const e=eo(P(t,a,a+.35));if(e>0)sv(()=>{g.globalAlpha=e;T(x,y+(1-e)*24,o.s||38,tx,{w:500,f:PS,c:o.c||C.mut,a:o.a,m:o.m})})};
function pop(t,a,x,y,f,snd='pop',d=.38){const k=P(t,a,a+d);if(k<=0)return;if(snd)cue(a,snd);at(x,y,bk(k),0,()=>{g.globalAlpha=cl(k*3);f()})}
function chk(x,y,r,k,c=C.teal){if(k<=0)return;at(x,y,bk(cl(k)),0,()=>{g.beginPath();g.arc(0,0,r,0,7);g.fillStyle=c;g.fill();g.strokeStyle='#fff';g.lineWidth=r*.24;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(-r*.42,r*.02);g.lineTo(-r*.1,r*.34);g.lineTo(r*.46,-r*.32);g.stroke()})}
function crs(x,y,r,k,c=C.red){if(k<=0)return;at(x,y,bk(cl(k)),0,()=>{g.beginPath();g.arc(0,0,r,0,7);g.fillStyle=c;g.fill();g.strokeStyle='#fff';g.lineWidth=r*.24;g.lineCap='round';g.beginPath();g.moveTo(-r*.34,-r*.34);g.lineTo(r*.34,r*.34);g.moveTo(r*.34,-r*.34);g.lineTo(-r*.34,r*.34);g.stroke()})}
function cur(x,y,cl0=0,s=1.7){at(x,y,s*(1-.16*Math.sin(Math.PI*cl(cl0))),0,()=>{sh(()=>{g.beginPath();g.moveTo(0,0);g.lineTo(0,46);g.lineTo(11,36);g.lineTo(19,54);g.lineTo(28,50);g.lineTo(20,33);g.lineTo(34,32);g.closePath();g.fillStyle='#111';g.fill()},14,6);g.strokeStyle='#fff';g.lineWidth=3.5;g.lineJoin='round';g.stroke()});if(cl0>0&&cl0<1){g.beginPath();g.arc(x,y,20+90*eo(cl0),0,7);g.strokeStyle=`rgba(65,183,174,${1-cl0})`;g.lineWidth=9;g.stroke()}}
function win(x,y,w,h,ti,o={}){const dk=o.dk;card(x,y,w,h,26,dk?C.d1:C.wh);if(dk)rr(x,y,w,h,26,null,'#30364F',2);sv(()=>{g.beginPath();g.roundRect(x,y,w,h,26);g.clip();g.fillStyle=dk?C.d2:'#ECEAE3';g.fillRect(x,y,w,70);['#FF6A5A','#FFC043','#3CC76A'].forEach((c,i)=>{g.beginPath();g.arc(x+36+i*34,y+35,10,0,7);g.fillStyle=c;g.fill()});T(x+w/2+30,y+46,28,ti,{w:500,f:PS,c:dk?'#A9B0C6':C.mut,a:'center'});if(o.f){g.translate(x,y+70);o.f(w,h-70)}})}
function phone(x,y,w,h,f,o={}){sh(()=>rr(x,y,w,h,86,'#0E1018'),80,40,'rgba(8,10,24,.38)');rr(x+4,y+4,w-8,h-8,82,null,'#3A4058',3);sv(()=>{g.beginPath();g.roundRect(x+20,y+20,w-40,h-40,68);g.clip();g.fillStyle=o.bg||C.wh;g.fillRect(x+20,y+20,w-40,h-40);g.translate(x+20,y+20);f(w-40,h-40)});rr(x+w/2-80,y+40,160,38,19,'#0E1018')}
const env=(x,y,w,c=C.wh,k=C.ink)=>{const h=w*.66;sh(()=>rr(x-w/2,y-h/2,w,h,w*.07,c),24,10);g.strokeStyle=k;g.lineWidth=w*.035;g.lineJoin='round';g.beginPath();g.moveTo(x-w*.42,y-h*.36);g.lineTo(x,y+h*.08);g.lineTo(x+w*.42,y-h*.36);g.stroke()};
function doc(x,y,w,h,r,ti,n=6,o={}){at(x,y,o.k||1,r,()=>{card(-w/2,-h/2,w,h,14,o.bg||C.wh);T(-w/2+w*.1,-h/2+w*.17,w*.085,ti,{c:C.ink});for(let i=0;i<n;i++){rr(-w/2+w*.1,-h/2+w*.28+i*w*.105,w*(.5+.28*rnd(i+3)),w*.032,9,'#D9D6CC')}if(o.f)o.f()})}
const LG=new Image();LG.src=window.LOGO;
const logo=(x,y,w,a=1)=>sv(()=>{g.globalAlpha*=a;g.drawImage(LG,x,y,w,w*196/398)});
const LGW=()=>{if(!LG.w){const c=document.createElement('canvas');c.width=398;c.height=196;const q=c.getContext('2d');q.drawImage(LG,0,0);q.globalCompositeOperation='source-in';q.fillStyle='#fff';q.fillRect(0,0,398,196);LG.w=c}return LG.w};
const mark=(dk,w)=>sv(()=>{g.globalAlpha=.95;g.drawImage(w?LGW():LG,72,120,112,55);T(200,160,34,'Convert Studio',{c:dk||w?'#fff':C.ink,w:500,ls:0})});
const tag=(x,y,tx,c=C.ink,on='#fff',s=34,a)=>{const w=mw(s,tx,600,PS)+44;const xx=a==='center'?x-w/2:x;rr(xx,y-s*1.05,w,s*1.6,s*.8,c);T(xx+22,y+s*.13,s,tx,{w:600,f:PS,c:on});return w};
const dots=(c,t)=>{g.fillStyle=c;for(let i=-2;i<15;i++)for(let j=-3;j<28;j++){g.beginPath();g.arc(i*90+((t*10)%90)-20,j*90-20,3.2,0,7);g.fill()}};
// Końcówka: kreska logo rysuje się, nazwa, jedno zdanie, adres
function END(l1,l2,ask){return{d:3.1,bg:C.navy,end:1,f(t){fill(C.navy);const gr=g.createRadialGradient(540,700,20,540,700,900);gr.addColorStop(0,'rgba(65,183,174,.38)');gr.addColorStop(1,'rgba(65,183,174,0)');g.fillStyle=gr;g.fillRect(0,0,W,Hh);
 const e=io(P(t,.05,.75));sv(()=>{g.beginPath();g.rect(0,300,300+520*e,500);g.clip();logo(300,470,480)});cue(.1,'swish');cue(.75,'chime');
 const q=eo(P(t,.45,.85));sv(()=>{g.globalAlpha=q;T(540,820+(1-q)*30,74,'Convert Studio',{c:'#fff',a:'center'})});
 const a=eo(P(t,.7,1.1));sv(()=>{g.globalAlpha=a;T(540,985+(1-a)*30,62,l1,{c:'#fff',a:'center',w:500,m:930});if(l2)T(540,1062+(1-a)*30,62,l2,{c:C.teal,a:'center',w:700,m:930})});
 pop(t,1.05,540,1235,()=>{rr(-330,-62,660,124,62,C.teal);T(0,19,54,'convert-studio.pl',{c:C.navy,a:'center',w:700})});
 small(t,1.35,540,1378,ask||'Bezpłatna wycena w 24 h',{c:'#A9B0C6',a:'center',s:42})}}}
const R=[];const reel=(id,mus,cov,s)=>{s[0].first=1;R.push({id,mus,cov,s})};
function build(){for(const r of R){const v=(window.VO||{})[r.id];if(!v)continue;r.cap=v.cap;r.s.forEach((s,i)=>{s.d=v.s[i].d;s.w=v.s[i].w})}return R.map(r=>({id:r.id,mus:r.mus,cov:r.cov,dur:r.s.reduce((a,x)=>a+x.d,0)}))}
function scene(s,t){FIRST=!!s.first;const vo=!!s.w;CW=s.w||null;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;sv(()=>{const z=1+.018*cl(t/s.d);g.translate(540,960);g.scale(z,z);g.translate(-540,-960);if(!s.end)fill(s.bg);if(vo&&!s.end){g.translate(540,150);g.scale(.88,.88);g.translate(-540,-150)}s.f(vo?wrp(s.w,t):t,s.d);if(!s.end&&!s.nomark){g.setTransform(1,0,0,1,0,0);if(vo)g.translate(48,0);mark(s.dk,[C.teal,C.cor,C.red].includes(s.bg))}})}
function CAP(cs,t){const c=cs.find(c=>t>=c[0]&&t<c[1]);if(!c)return;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;const S=56,sp=16,ws=c[2].map(w=>mw(S,w[0],600,PS)),tot=ws.reduce((a,b)=>a+b,0)+sp*(ws.length-1),k=Math.min(1,880/tot),e=eo(P(t,c[0],c[0]+.12));at(540,1530,k*(.94+.06*e),0,()=>{g.globalAlpha=e;sh(()=>rr(-tot/2-38,-62,tot+76,112,30,C.navy,'rgba(255,255,255,.16)',2),30,10);let x=-tot/2;c[2].forEach((w,i)=>{T(x,14,S,w[0],{w:600,f:PS,c:t>=w[1]&&(i==c[2].length-1||t<c[2][i+1][1])?'#5FD6CC':'#fff'});x+=ws[i]+sp})})}
function draw(k,t){const r=R[k];let a=0,i=0;while(i<r.s.length-1&&t>=a+r.s[i].d)a+=r.s[i++].d;const u=t-a,s=r.s[i],D=.36;
 if(i&&u<D){const p=r.s[i-1];sv(()=>{const e=io(u/D);if(i%2){g.translate(0,-e*300)}scene(p,p.d+u)});const e=io(u/D);sv(()=>{g.setTransform(1,0,0,1,0,0);g.beginPath();if(i%2){g.rect(0,Hh*(1-e),W,Hh)}else{g.arc(540,1150,1500*e,0,7)}g.clip();const o=g.setTransform;scene(s,u)})}else scene(s,u);if(r.cap)CAP(r.cap,t)}
function fr(k,ts){return ts.map(t=>{draw(k,t);return cv.toDataURL('image/jpeg',.93).slice(23)})}
function cues(k){const r=R[k];CUES=[];BASE=0;for(const s of r.s){scene(s,s.d);BASE+=s.d}const o={};for(const c of CUES)o[c[0].toFixed(2)+c[1]]=c;CUES=null;const n=[];let a=0;r.s.forEach((s,i)=>{if(i)n.push([a,'whoosh']);a+=s.d});return Object.values(o).concat(n).sort((a,b)=>a[0]-b[0])}
