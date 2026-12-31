const W=1080,H=1920,DUR=25.8,I='#1E1638',AM='#FFB64E',AMd='#F09A2E',PU='#5734B5',PL='#8B6BEA',WH='#FFFFFF',RD='#E5484D',GR='#2FB36B',CR='#FFF8EC';
const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),u=(t,a,d)=>cl((t-a)/d),L=(a,b,k)=>a+(b-a)*k,eo=k=>1-(1-k)**3,ei=k=>k**3,io=k=>k<.5?4*k*k*k:1-(-2*k+2)**3/2,bk=k=>1+2.7*(k-1)**3+1.7*(k-1)**2;
const wob=(t,a,f=16,d=6)=>t<a?0:Math.exp(-d*(t-a))*Math.sin(f*(t-a)),h=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const F=(z,f='Manrope')=>`800 ${z}px ${f}`;
// ---- słowa
const CAP=[[.05,2.49,[['Możesz','przegrać,'],['bo','jesteś','za','tani.']]],
[5.55,10.57,[['Granica','to'],['30%','poniżej']]],[0,0,[['wartości'],['zamówienia','z','VAT']]],[0,0,[['albo'],['średniej','ofert.']]],
[10.68,13.38,[['Wtedy','urząd'],['zwykle','pyta,']]],[0,0,[['skąd','taka','cena.']]],
[13.49,14.29,[['Nie','odpowiesz?']]],[14.79,16.39,[['Oferta','zostaje'],['odrzucona.']]],
[16.5,20.35,[['Miej','pod','ręką'],['kalkulację,']]],[0,0,[['oferty'],['dostawców']]],[0,0,[['i','koszty','pracy.']]],
[20.46,22.74,[['Zapisz','to,']]],[0,0,[['zanim','zejdziesz'],['z','ceną.']]]];
const wg=s=>({'30%':17,'VAT':5}[s]||Math.max(2,s.replace(/[.,?]/g,'').length))+(/[.,]$/.test(s)?1.6:0);
{let i=0;while(i<CAP.length){let j=i+1;while(j<CAP.length&&CAP[j][1]==0)j++;const[a,b]=CAP[i],all=CAP.slice(i,j).flatMap(q=>q[2].flat()),S=all.reduce((s,x)=>s+wg(x),0);let t=a;for(const q of CAP.slice(i,j))q[3]=q[2].map(l=>l.map(x=>{const r=[x,t];t+=(b-a)*wg(x)/S;return r}));i=j}
CAP.forEach((q,i)=>{q.a=q[3][0][0][1];q.b=CAP[i+1]?CAP[i+1][3][0][0][1]:DUR})}
const wt=(s,k=0)=>CAP.slice(1).flatMap(q=>q[3].flat()).filter(x=>x[0].replace(/[.,?]/g,'')==s)[k][1];
const T={q:2.52,st:5.15,gr:wt('Granica'),p30:wt('30%'),war:wt('wartości'),vat:wt('VAT'),alb:wt('albo'),sre:wt('średniej'),wte:wt('Wtedy'),urz:wt('urząd'),pyt:wt('pyta'),ska:wt('skąd'),nie:wt('Nie'),ofe:wt('Oferta'),odr:wt('odrzucona'),mie:wt('Miej'),kal:wt('kalkulację'),dos:wt('oferty'),kos:wt('koszty'),zap:wt('Zapisz'),zan:wt('zanim'),zej:wt('zejdziesz'),end:22.95};
// ---- rysowanie
const st=(f,lw=8,s=I)=>{if(f){g.fillStyle=f;g.fill()}if(lw){g.strokeStyle=s;g.lineWidth=lw;g.lineJoin='round';g.lineCap='round';g.stroke()}};
const rr=(x,y,w,q,r)=>{g.beginPath();g.roundRect(x,y,w,q,r)},el=(x,y,a,b=a,r=0)=>{g.beginPath();g.ellipse(x,y,a,b,r,0,7)},pl=(...p)=>{g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.closePath()};
const G=(x,y,s,r,f)=>{g.save();g.translate(x,y);g.rotate(r||0);if(Array.isArray(s))g.scale(s[0],s[1]);else g.scale(s,s);f();g.restore()};
const tx=(s,x,y,z,o={})=>{g.font=F(z,o.f);g.textAlign=o.al||'center';g.textBaseline='middle';if(o.st){g.strokeStyle=o.st;g.lineWidth=o.lw||z*.24;g.lineJoin='round';g.strokeText(s,x,y+z*.05)}g.fillStyle=o.c||I;g.fillText(s,x,y+z*.05)};
const zl=n=>String(Math.round(n/1000)*1000).replace(/\B(?=(\d{3})+$)/g,' ')+' zł';
// wiersz z podświetleniem słowa
function line(ws,y,z,t,o={}){g.font=F(z);const gp=z*.36,W_=ws.map(q=>g.measureText(q[0]).width),tw=W_.reduce((a,b)=>a+b,0)+gp*(ws.length-1);let x=540-tw/2;ws.forEach((q,i)=>{const nx=q[2]??1e9,k=o.all?1:u(t,q[1]-.04,.1),on=t>=q[1]-.04&&t<nx-.04;if(k>0)G(x+W_[i]/2,y+(1-eo(k))*16,1,0,()=>{g.globalAlpha=k;if(on){const p=eo(u(t,q[1]-.04,.12));rr(-W_[i]/2*p-15,-z*.62,W_[i]*p+30,z*1.24,16);st(AM,6)}g.font=F(z);tx(q[0],0,0,z,on?{}:{st:WH,lw:z*.26})});x+=W_[i]+gp})}
CAP.forEach((q,i)=>{const f=q[3].flat();f.forEach((x,j)=>x[2]=f[j+1]?f[j+1][1]:(i==0?2.5:q.b))});
function caps(t){const i=CAP.findIndex((q,j)=>j&&t>=q.a-.04&&t<q.b-.04&&t<(CAP[j+1]?.a??T.end)+.0);if(i<1||t>=T.end-.05||(t>T.q&&t<T.gr-.04))return;const q=CAP[i],n=q[3].length,z=n==1&&q[3][0].map(x=>x[0]).join(' ').length<13?92:78;q[3].forEach((l,j)=>line(l,(n==1?300:252)+j*106,z,t))}
// ---- świat: powierzchnia y=0, 10% = 170 px
const P=17,SF=710;let CY=250,Z=1,CX=540;const wv=(x,t)=>Math.sin(x*.012+t*2)*9+Math.sin(x*.021-t*1.4)*5;
function tlo(t){let q=g.createLinearGradient(0,-900,0,0);q.addColorStop(0,'#D9CCFF');q.addColorStop(1,'#F6F0FF');g.fillStyle=q;g.fillRect(-300,-1100,1700,1120);
 [[150,-430,1],[820,-250,.8],[560,-610,.7]].forEach(([x,y,s],i)=>G(((x+t*(9+i*4)+200)%1500)-200,y,s,0,()=>{g.fillStyle='#FFFFFF';g.globalAlpha=.8;[[0,0,62],[62,-22,72],[136,2,56],[66,18,60]].forEach(a=>{el(...a);g.fill()})}));
 q=g.createLinearGradient(0,0,0,1200);q.addColorStop(0,'#7FD0F2');q.addColorStop(.36,'#4C93DE');q.addColorStop(.46,'#4B63C4');q.addColorStop(1,'#241A66');
 g.beginPath();g.moveTo(-300,1500);for(let x=-300;x<=1400;x+=20)g.lineTo(x,wv(x,t));g.lineTo(1400,1500);g.closePath();g.fillStyle=q;g.fill();
 g.save();g.globalAlpha=.2;{const q=g.createLinearGradient(0,0,0,760);q.addColorStop(0,'#fff');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q}for(let i=0;i<5;i++){const x=120+i*230+Math.sin(t*.5+i)*30;pl([x,8],[x+90,8],[x-60,760],[x-230,760]);g.fill()}g.restore();
 g.beginPath();for(let x=-300;x<=1400;x+=20)x>-300?g.lineTo(x,wv(x,t)):g.moveTo(x,wv(x,t));g.strokeStyle='#fff';g.lineWidth=10;g.stroke();
 // bąble i rybki
 for(let i=0;i<16;i++){const p=(t*(.10+h(i)*.10)+h(i*3))%1,x=h(i*7)*1080+Math.sin(t*2+i)*14,r=5+h(i*5)*11;el(x,1000-p*980,r);g.globalAlpha=.55;st('rgba(255,255,255,.25)',4,'#fff');g.globalAlpha=1}
 [[1,930,.8,'#FF8A6B'],[-1,800,.6,'#FFD166'],[1,985,.55,'#8FE3C0']].forEach(([d,y,s,k],i)=>{const x=((t*(70+i*22)+i*420)%1500)-200;G(d>0?x:1080-x,y+Math.sin(t*2+i)*12,[s*d,s],0,()=>{pl([-46,0],[-82,-30],[-74,0],[-82,30]);st(k,8);el(0,0,54,34);st(k,8);el(26,-8,6);st(I,0)})});
 // dno
 g.beginPath();g.moveTo(-300,1500);for(let x=-300;x<=1400;x+=40)g.lineTo(x,1085+Math.sin(x*.009)*22);g.lineTo(1400,1500);g.closePath();st('#E9C98C',9);[[90,1090],[960,1100],[1010,1095]].forEach(([x,y],i)=>{g.beginPath();g.moveTo(x,y);const s=Math.sin(t*1.6+i)*26;g.bezierCurveTo(x-30+s*.3,y-60,x+36+s*.6,y-120,x+s,y-190+i*26);g.strokeStyle=I;g.lineWidth=34;g.lineCap='round';g.stroke();g.strokeStyle='#3DBE8B';g.lineWidth=19;g.stroke()})}
// miarka
function miarka(t,al){rr(52,-14,128,40*P+50,22);st(CR,8);for(let i=0;i<=40;i+=5){const y=i*P,m=i%10==0;g.beginPath();g.moveTo(180,y);g.lineTo(m?146:160,y);g.strokeStyle=i==30?RD:I;g.lineWidth=m?8:5;g.stroke();if(m)tx(i?`−${i}%`:'0%',102,y+(i?0:14),i==30?42:32,{c:i==30?RD:I})}
 if(al>0){g.save();g.globalAlpha=al;const y=30*P;for(let x=196;x<196+(1100-196)*al;x+=58){el(x+20,y+Math.sin(x*.02+t*3)*7,15);st((x/58|0)%2?WH:RD,6)}g.restore()}}
// robot nurek
function bot(x,y,s,t,o={}){G(x,y+Math.sin(t*3)*7,s,(o.r||0)+Math.sin(t*2.1)*.03,()=>{const fl=Math.sin(t*(o.sw||7))*.28;
 [-1,1].forEach(d=>G(d*48,84,1,d*.18+fl*d,()=>{pl([-16,-8],[16,-8],[40,86],[-40,86]);st(PU,8);g.beginPath();g.moveTo(-10,20);g.lineTo(-16,74);g.moveTo(10,20);g.lineTo(16,74);g.strokeStyle=PL;g.lineWidth=6;g.stroke()}));
 g.beginPath();g.moveTo(128,18);g.bezierCurveTo(176,18,164,-60,164,-150);g.strokeStyle=I;g.lineWidth=36;g.lineCap='round';g.stroke();g.strokeStyle='#FF7A59';g.lineWidth=20;g.stroke();
 g.beginPath();g.moveTo(0,-92);g.lineTo(Math.sin(t*5)*7,-132);st(0,9);el(Math.sin(t*5)*7,-140,16);st(WH,7);
 rr(-146,-34,34,68,14);st(AMd,8);rr(112,-34,34,68,14);st(AMd,8);rr(-124,-94,248,188,56);st(AM,9);rr(-124,46,248,48,[0,0,56,56]);g.fillStyle='rgba(224,130,30,.35)';g.fill();
 rr(-104,-62,208,112,44);st('#D8F1FF',9);const bl=((t*.8+.3)%2.4)<.1?.12:1,op=(o.op??1)*bl,lk=o.look||[0,0],es=o.es||1;[-1,1].forEach(d=>{G(d*48,-6,[es,es*op],0,()=>{el(0,0,34,38);st(PU,0);el(lk[0]*10-9,lk[1]*12-12,11);st(WH,0);el(lk[0]*10+11,lk[1]*12+11,5);st('#CDBDFF',0)});const f=o.brow||0;G(d*48,-74-(o.bh||0),1,d*f*.4,()=>{g.beginPath();g.moveTo(-24,0);g.lineTo(24,0);st(0,10)})});
 g.beginPath();g.moveTo(-88,-40);g.lineTo(-66,-52);g.strokeStyle='#fff';g.lineWidth=8;g.stroke();
 if(o.mouth=='o'){el(0,72,11,13);st(I,0)}else if(o.mouth=='u'){g.beginPath();g.arc(0,60,18,.3,2.84);st(0,7)}else if(o.mouth=='n'){g.beginPath();g.arc(0,84,16,3.5,5.9);st(0,7)}
 (o.h||[[-160,40],[160,40]]).forEach(q=>{el(q[0],q[1]+Math.sin(t*4+q[0])*4,27,25);st(AM,8)})})}
// metka z ceną
function metka(x,y,s,r,txt,o={}){G(x,y,s,r,()=>{pl([-150,0],[-104,-62],[150,-62],[150,62],[-104,62]);st(o.f||CR,8);el(-104,0,12);st('#4B63C4',7);tx(txt,28,0,46,{c:o.c||I});if(o.st>0){G(24,2,L(2.6,1,ei(cl(o.st*1)))*1,-.16,()=>{g.globalAlpha=cl(o.st*2);rr(-170,-46,340,92,14);st('rgba(255,248,236,.94)',10,RD);tx('ODRZUCONA',0,0,50,{c:RD})})}})}
// okręt urzędu
function sub(x,y,s,t,o={}){G(x,y+Math.sin(t*1.8)*9,s,(o.r||0),()=>{
 if(o.beam>0){g.save();g.globalAlpha=.5*o.beam;const a=o.aim||[-420,330];const q=g.createLinearGradient(-190,40,...a);q.addColorStop(0,o.ok?'#B9FFD6':'#FFF3B0');q.addColorStop(1,'rgba(255,243,176,.05)');g.fillStyle=q;pl([-196,30],[-188,70],[a[0]+130,a[1]+110],[a[0]-130,a[1]-60]);g.fill();g.restore()}
 G(222,14,1,0,()=>{const p=Math.abs(Math.cos(t*22));rr(-8,-14,42,28,8);st(I,0);el(36,-34*p-2,12,36*p+4);st('#C9BDF0',7);el(36,34*p+2,12,36*p+4);st('#C9BDF0',7)});
 rr(-20,-172,128,96,26);st(PL,9);g.beginPath();g.moveTo(62,-170);g.lineTo(62,-226);g.lineTo(20,-226);g.strokeStyle=I;g.lineWidth=32;g.stroke();g.strokeStyle='#C9BDF0';g.lineWidth=15;g.stroke();
 el(0,8,220,112);st(PL,9);g.save();el(0,8,216,108);g.clip();g.fillStyle='rgba(60,30,140,.28)';g.fillRect(-230,54,460,80);g.restore();
 rr(-108,-30,236,82,16);st(CR,7);tx('URZĄD',10,11,60,{c:PU});el(-172,30,30,34);st(o.ok?'#8CF0B4':'#FFE58A',8)})}
// karta z pytaniem
function karta(t,a,hd,ln,A,B,o={}){const k=bk(u(t,a,.32))*(1-(o.out?ei(u(t,o.out,.2)):0));if(k<=.01)return;G(540,o.y||470,k,.02*wob(t,a+.1,14,5),()=>{rr(-440,-226,880,452,34);st(CR,10);rr(-440,-226,880,92,[34,34,0,0]);st(I,0);tx(hd,0,-180,44,{c:WH});ln.forEach((s,i)=>{g.font=F(o.z||66);tx(s,0,(ln.length==1?-52:-82)+i*78,o.z||66)});
 [[A,-215],[B,215]].forEach(([s,x],i)=>{const on=o.sel==i;rr(x-190,96,380,98,22);st(on?AM:WH,8);tx(s,x,145,54)});
 if(o.stamp){const p=u(t,o.stamp,.16);if(p>0)G(215,140,L(2.4,1.12,ei(p))+.05*wob(t,o.stamp+.16,20,8),-.07,()=>{g.globalAlpha=cl(p*2);rr(-200,-62,400,124,24);st(GR,10);g.beginPath();g.moveTo(-150,2);g.lineTo(-122,30);g.lineTo(-74,-28);g.strokeStyle='#fff';g.lineWidth=17;g.stroke();tx('FAKT',48,0,78,{c:WH})})}})}
const dymek=(x,y,s,ln,z,tail,f=CR)=>G(x,y,s,0,()=>{g.font=F(z);const w=Math.max(...ln.map(q=>g.measureText(q).width))+64,H_=ln.length*z*1.18+44;pl([tail[0]-24,tail[1]>0?H_/2-8:-H_/2+8],[tail[0]+28,tail[1]>0?H_/2-8:-H_/2+8],[tail[0]+tail[2],tail[1]]);st(f,9);rr(-w/2,-H_/2,w,H_,30);st(f,9);pl([tail[0]-18,tail[1]>0?H_/2-14:-H_/2+14],[tail[0]+22,tail[1]>0?H_/2-14:-H_/2+14],[tail[0]+tail[2]*.5,L(tail[1]>0?H_/2:-H_/2,tail[1],.5)]);g.fillStyle=f;g.fill();ln.forEach((q,i)=>tx(q,0,(i-(ln.length-1)/2)*z*1.18,z))});
const plak=(s,x,y,k,c1=I,c2=AM,z=42)=>{if(k>0)G(x,y,k,-.03,()=>{g.font=F(z);const w=g.measureText(s).width+56;rr(-w/2,-z*.86,w,z*1.72,16);st(c1,0);tx(s,0,0,z,{c:c2})})};
const doc=(x,y,s,r,ti,k,ico)=>G(x,y,s,r,()=>{rr(-100,-128,200,256,18);st(WH,8);rr(-100,-128,200,58,[18,18,0,0]);st(PU,8);[0,1,2].forEach(i=>{rr(-72,-44+i*34,[144,120,90][i],14,7);st('#D5CFE6',0)});ti.forEach((q,i)=>tx(q,0,(ti.length==1?88:72)+i*32,ti.length==1?31:29));if(k>0)G(86,-112,k,0,()=>{el(0,0,38);st(GR,7);g.beginPath();g.moveTo(-17,1);g.lineTo(-4,14);g.lineTo(19,-13);g.strokeStyle='#fff';g.lineWidth=11;g.stroke()})});
// głębokość ceny w czasie (procent poniżej wartości)
const gl=t=>{if(t<T.q)return L(12,36,io(u(t,.0,2.25)));if(t<T.st+.3)return L(36,15,io(u(t,T.q,.55)));if(t<T.p30-.1)return L(15,2,io(u(t,T.st+.3,.5)));if(t<T.wte-.1)return L(2,29,io(u(t,T.p30-.1,1.5)));if(t<T.odr)return L(29,36,eo(u(t,T.wte-.1,.5)));if(t<T.mie)return 36;if(t<T.zap-.12)return 34;if(t<T.zej)return L(34,-9.5,io(u(t,T.zap-.12,.5)));return L(-9.5,16,u(t,T.zej,1.05)**1.6)};
function fr0(t){g.setTransform(1,0,0,1,0,0);
 // kamera
 const zin=(a,b,z,y)=>{const k=io(u(t,a,.4))*(1-io(u(t,b,.4)));Z=L(Z,z,k);CY=L(CY,y,k)};Z=1;CY=250;CX=540;zin(T.ska-.15,T.mie-.25,1.05,300);
 let sh=0;[[1.95,.8],[T.st+.14,1],[T.odr+.13,1.4]].forEach(([a,m])=>{if(t>a)sh+=m*Math.exp(-9*(t-a))*16});
 g.save();g.translate(540+Math.sin(t*95)*sh,960+Math.cos(t*83)*sh);g.scale(Z,Z);g.translate(-CX,-CY);tlo(t);
 const d=gl(t),deep=d>=30,al=t<T.q?u(t,.3,.5):t<T.p30?0.0:eo(u(t,T.p30,.5));
 // znak na powierzchni
 const zn=t>T.st+.3||t<T.q;if(zn){const k=(t<T.q?1:bk(u(t,T.war-.05,.3)))*(1-ei(u(t,T.wte+.1,.25)));const fl=u(t,T.sre-.12,.3),sx=t<T.q?1:Math.abs(Math.cos(fl*Math.PI));if(k>0)G(805,-14+wv(800,t)*.6,[k*Math.max(.03,sx),k],Math.sin(t*2)*.03,()=>{rr(-250,-88,500,104,22);st(CR,8);tx(fl>.5?'średnia ofert':'wartość zamówienia z VAT',0,-56,fl>.5?36:33,{c:'#6B6287'});tx('np. 100 000 zł',0,-12,44)})}
 miarka(t,al);
 // czerwony alarm poniżej granicy
 if(deep&&t<T.mie){g.save();g.globalAlpha=.16+.12*Math.sin(t*16);g.fillStyle=RD;g.fillRect(-300,30*P,1700,900);g.restore()}
 const y=d*P,lod=t>=T.zap-.2;
 // łódka na końcu
 if(lod){const k=io(u(t,T.zap-.2,.45));G(L(1400,640,k)+900*ei(u(t,T.zan+1.0,.7)),-6+wv(640,t),1,Math.sin(t*2)*.03,()=>{g.beginPath();g.moveTo(-210,-50);g.lineTo(210,-50);g.quadraticCurveTo(180,40,110,44);g.lineTo(-120,44);g.quadraticCurveTo(-185,36,-210,-50);g.closePath();st(PU,9);rr(-226,-66,452,30,12);st(AM,8);tx('kvora',0,4,46,{c:WH})})}
 let r={h:[[-160,30],[160,40]]},bx=615,by=y,bs=1,mx=338,mr=-.05,mt=zl(100000*(1-Math.max(0,d)/100)),mo={},ms=1;
 if(t<T.q)r=deep?{brow:-1,bh:12,es:1.12,mouth:'o',h:[[-160,10],[158,-70]],look:[-1,0]}:{brow:.2,look:[-.4,1],mouth:'u',h:[[-160,30],[160,40]],sw:13};
 else if(t<T.st+.3)r=t<T.st?{look:[(t%.8<.4?-1:1),-1],brow:-.4,bh:8,h:[[-160,-40],[160,-40]]}:{look:[0,-1],brow:-.8,bh:14,es:1.12,mouth:'o',h:[[-150,-100],[150,-100]]};
 else if(t<T.wte-.1)r={look:[t>T.sre-.2&&t<T.sre+1?.8:-.9,t>T.war&&t<T.wte?-.9:.6],brow:-.1,bh:8,mouth:'u'};
 else if(t<T.ofe)r={look:[.9,-.8],brow:-1,bh:12,es:t<T.nie?1.1:1,mouth:t<T.nie?'o':'n',h:t<T.nie?[[-160,30],[158,-30]]:[[-160,30],[160,60]]};
 else if(t<T.mie-.0){const f=u(t,T.odr+.12,.8);r={look:[-1,.4],brow:-1,bh:12,mouth:'n',r:.5*f+.12*wob(t,T.odr+.12,16,3),op:.75,h:[[-150,60],[150,60]]};by=y+ei(f)*230;mo={st:u(t,T.odr-.02,.15)};mx=338-20*f;mr=-.06-.5*f+.2*wob(t,T.odr+.12,20,5)}
 else if(t<T.zap-.12)r={look:[.7,-.5],brow:.35,bh:8,mouth:'u',h:[[-160,20],[164,-20-30*Math.sin(Math.PI*u(t,T.kal,.3))-30*Math.sin(Math.PI*u(t,T.dos,.3))-30*Math.sin(Math.PI*u(t,T.kos,.3))]]};
 else r={look:[t<T.zej?.2:-.3,t<T.zej?-.2:1],brow:-.2,bh:10,mouth:'u',h:t<T.zej?[[-160,20],[150,-70+12*Math.sin(t*14)]]:[[-150,-60],[150,-60]],sw:13};
 if(t>=T.mie&&t<T.mie+.35){bs=bk(u(t,T.mie,.3))}
 if(t>=T.zej){const p=u(t,T.zej,.5);by=y-Math.sin(Math.PI*p)*150;r.r=.5*Math.sin(Math.PI*u(t,T.zej,1.3))}
 if(t>=T.zap-.12&&t<T.zej)bx=L(615,640,io(u(t,T.zap-.12,.45)));else if(t>=T.zej)bx=L(640,600,u(t,T.zej,.9));
 // okręt
 if(t>T.wte&&t<T.zap+.3){const i=io(u(t,T.urz-.25,.8)),o=io(u(t,T.zap-.25,.5));let sx=L(1400,850,i)+o*620;const bad=t<T.mie,aim=[(bx+(bad?-60:0)-850)/.9,(36*P-270)/.9];sub(sx,250,.9,t,{beam:i>.9&&o==0?eo(u(t,T.pyt-.1,.25)):0,aim,ok:t>T.kos+.35,r:.03*Math.sin(t*1.4)});
  // ramię ze stemplem
  const arm=t>T.ofe-.05&&t<T.mie-.1?Math.sin(Math.PI*cl((t-T.ofe+.05)/(T.odr-T.ofe+.38)))**.8:0;}
 if(t<T.st+.3&&t>=T.q||t>=T.zap-.12&&t>=T.end-.4){}
 if(t<T.end+.4||t>=T.end)bot(bx,by,.98*bs,t,r);
 const showM=t<T.zap-.1||t>=T.zej+.4;if(showM&&!(t>=T.q&&t<T.st+.3)){g.beginPath();const hx=bx-160,hy=by+30;if(0){g.moveTo(hx,hy);g.quadraticCurveTo(hx-20,hy-26,mx-104+Math.cos(mr)*0+18,by+6);g.strokeStyle=I;g.lineWidth=6}metka(mx+(bx-615)*.8,by+34,bs*ms,mr+Math.sin(t*2.4)*.05,mt,{...mo,c:deep&&t<T.mie?RD:I})}
 // plusk
 [[T.zej+.42,610]].forEach(([a,x])=>{const k=u(t,a,.7);if(k>0&&k<.72)for(let i=0;i<14;i++){const an=-Math.PI*(.12+.76*i/13),v=230+h(i)*170;el(x+Math.cos(an)*v*k,Math.sin(an)*v*k*1.5+620*k*k,16*(1-k)+5);st('#BFE8FB',6)}});
 // bąble spod robota
 for(let i=0;i<7;i++){const p=(t*1.1+i/7)%1;if(by>60){el(bx+150+Math.sin(i*9+t*3)*16,by-160-p*180,(4+h(i)*11)*(1-p*.4));g.globalAlpha=.8*(1-p);st('rgba(255,255,255,.35)',5,'#fff');g.globalAlpha=1}}
 // dymki
 if(t>T.ska-.12&&t<T.mie-.15){const k=bk(u(t,T.ska-.1,.28))*(1-u(t,T.mie-.35,.15));if(k>0)dymek(750,20,k,['Skąd taka','cena?'],62,[20,150,60])}
 if(t>T.nie-.05&&t<T.ofe){const k=bk(u(t,T.nie,.25));G(500,by-210,k,0,()=>{rr(-94,-52,188,104,46);st(WH,9);[0,1,2].forEach(i=>{el(-46+i*46,4-Math.max(0,Math.sin(t*9-i*.9))*16,12);st(I,0)})})}
 if(t>T.kos+.3&&t<T.zap-.15){const k=bk(u(t,T.kos+.34,.28))*(1-u(t,T.zap-.32,.15));if(k>0)dymek(740,14,k,['Dziękujemy,','sprawdzamy'],48,[20,160,60])}
 g.restore();
 // dokumenty (na ekranie)
 if(t>T.kal-.05&&t<T.zap+.1){const o=ei(u(t,T.zap-.25,.25));[[T.kal,['Kalkulacja']],[T.dos,['Oferty','dostawców']],[T.kos,['Koszty','pracy']]].forEach(([a,ti],i)=>{const p=u(t,a-.02,.42);if(p>0){const e=bk(p),x=L(700,300+i*250,eo(p)),yy=L(1300,1540,eo(p))-Math.sin(Math.PI*p)*120+o*500;doc(x,yy+Math.sin(t*2+i)*7,1.0*Math.max(.01,e),(i-1)*.07+.08*wob(t,a+.3,14,5),ti,bk(u(t,a+.34,.25)))}})}
 // źródło
 if(t>T.gr+.1&&t<T.urz+.1){const k=eo(u(t,T.gr+.1,.35))*(1-ei(u(t,T.urz-.2,.25)));G(540,1555+(1-k)*520,1,-.012,()=>{rr(-462,-112,924,224,26);st(WH,9);plak('Prawo zamówień publicznych, art. 224 ust. 2',-20,-112,1,I,WH,33);tx('„…niższa o co najmniej 30% od wartości zamówienia',0,-26,32,{f:'Inter'});tx('powiększonej o należny podatek (…) lub średniej',0,22,32,{f:'Inter'});tx('arytmetycznej cen wszystkich złożonych ofert…”',0,70,32,{f:'Inter'});g.globalCompositeOperation='multiply';g.globalAlpha=.9;g.font=F(32,'Inter');const w0=g.measureText('„…niższa o co najmniej 30% od wartości zamówienia').width,a0=g.measureText('„…niższa o ').width,b0=g.measureText('co najmniej 30%').width;g.fillStyle='#FFE08A';g.fillRect(-w0/2+a0-4,-48,(b0+8)*eo(u(t,T.p30,.5)),44);g.globalCompositeOperation='source-over'})}
 // tytuł
 if(t<T.q+.12){const k=1-ei(u(t,T.q-.06,.18));g.save();g.globalAlpha=k;g.translate(0,-60*(1-k));const q=CAP[0][3];line(q[0].map(x=>[x[0].toUpperCase(),x[1],x[2]]),246,82,t,{all:1});line(q[1].map(x=>[x[0].toUpperCase(),x[1],x[2]]),366,92,t,{all:1});plak('MIT CZY FAKT?',760,478,1+.05*wob(t,.1,12,3),I,'#FFE58A',46);g.restore()}
 const sel=t<T.st?(Math.floor((t-T.q)/.4)%2):1;if(t>T.q-.02&&t<T.gr+.1)karta(t,T.q,'MIT CZY FAKT?',['Możesz przegrać,','bo jesteś za tani.'],'MIT','FAKT',{sel,stamp:T.st,out:T.gr-.16,y:400});
 if(t>T.q+.2&&t<T.st){const n=3-Math.floor((t-T.q-.2)/.81),p=((t-T.q-.2)/.81)%1;G(905,900,1+.16*Math.exp(-p*9),0,()=>{el(0,0,96);st(I,0);g.beginPath();g.arc(0,0,78,-Math.PI/2,-Math.PI/2+6.283*(1-p));g.strokeStyle=AM;g.lineWidth=15;g.stroke();tx(String(Math.max(1,n)),0,0,100,{c:WH})})}
 caps(t);if(t>T.mie&&t<T.zap-.1)plak('SPRAWDŹ U SIEBIE',540,142,bk(u(t,T.mie,.3)),I,'#FFE58A',40);
 if(t>T.zap&&t<T.end+.1){const k=bk(u(t,T.zap+.05,.3))*(1-u(t,T.zan+.12,.2));if(k>0)G(215,520,k,-.08+.1*wob(t,T.zap+.3,12,4),()=>{pl([-62,-92],[62,-92],[62,92],[0,38],[-62,92]);st(AM,11)})}
 // koniec
 if(t>T.end-.02){karta(t,T.end,'A U CIEBIE?',['Urząd pytał Cię kiedyś','o niską cenę?'],'TAK','NIE',{sel:Math.floor((t-T.end)/.55)%2,y:400,z:62});const k=bk(u(t,T.end+.35,.3));if(k>0)G(540,1520,k,0,()=>{rr(-430,-92,860,184,40);st(I,0);tx('kvora.pl',0,-28,84,{c:WH});tx('Twój prywatny asystent AI do przetargów',0,46,37,{c:'#CFC3F5',f:'Inter'})})}
 // znak
 G(54,96,1,0,()=>{rr(0,0,58,37,8);st(AM,5);[19,39].forEach(x=>{el(x,18.5,8);st(PU,0)});tx('kvora',72,18,32,{al:'left',st:WH,lw:8})})}
window.CV=c;window.T=T;const o2=document.createElement('canvas');o2.width=W;o2.height=H;const O=o2.getContext('2d');
window.go=async()=>{await Promise.all([F(40),F(40,'Inter')].flatMap(f=>[document.fonts.load(f),document.fonts.load(f,'ąęłż')]));return T};
window.fr=(ts,o={})=>ts.map(t=>{const n=o.mb||1;for(let i=0;i<n;i++){fr0(Math.min(DUR-.001,t+(i/n)*(.5/30)));O.globalAlpha=1/(i+1);O.drawImage(c,0,0)}O.globalAlpha=1;return o2.toDataURL('image/jpeg',o.q||.93).split(',')[1]});
