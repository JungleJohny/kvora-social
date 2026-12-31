import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {MeshSurfaceSampler} from 'three/examples/jsm/math/MeshSurfaceSampler.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import GL_ from './glify.json';
import SL from './slowa.json';
const W=1080,H=1920,DUR=28.833;
// ---------- pomocnicze
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),u=(t,a,d)=>cl((t-a)/d),lerp=(a,b,k)=>a+(b-a)*k;
const eo=k=>1-(1-k)**3,ei=k=>k**3,io=k=>k<.5?4*k*k*k:1-(-2*k+2)**3/2,bk=k=>1+2.7*(k-1)**3+1.7*(k-1)**2;
const spr=(t,a,f=9,d=5)=>t<a?0:1-Math.exp(-d*(t-a))*Math.cos(f*(t-a));
const wob=(t,a,f=16,d=6)=>t<a?0:Math.exp(-d*(t-a))*Math.sin(f*(t-a));
let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return(sd-1)/2147483646};
const hsh=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const w=(s,k=0)=>{const m=SL.filter(q=>q[2].replace(/[.,:]/g,'')===s);return m[k][0]};
const C={am:'#FFB64E',p:'#5734B5',pl:'#7E5BE0',ink:'#201934',bg:'#15101F',pap:'#F6F5FB',ln:'#D5CFE6',rd:'#E5484D',gr:'#2FB36B',w:'#FFFFFF'};
// ---------- scena
const cv=document.createElement('canvas');const R=new THREE.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});
R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.toneMapping=THREE.NeutralToneMapping;R.toneMappingExposure=1.02;
const S=new THREE.Scene();S.background=new THREE.Color(C.bg);
const pm=new THREE.PMREMGenerator(R);S.environment=pm.fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.42;
const cam=new THREE.PerspectiveCamera(30,W/H,5,90);
const key=new THREE.DirectionalLight('#FFF1DC',2.5);key.position.set(-7,15,14);key.castShadow=true;key.shadow.mapSize.set(2048,2048);Object.assign(key.shadow.camera,{left:-11,right:11,top:13,bottom:-13,near:1,far:60});key.shadow.radius=5;key.shadow.bias=-.0006;key.shadow.normalBias=.03;S.add(key);
const rim=new THREE.DirectionalLight('#8F6BFF',1.7);rim.position.set(9,6,-9);S.add(rim);
const FY=-4.6;
const std=(c,r=.45,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:0,...o});
const mesh=(g,m,p,o={})=>{const x=new THREE.Mesh(g,m);x.castShadow=o.cs??true;x.receiveShadow=o.rs??true;if(p)p.add(x);return x};
const rb=(w,h,d,r=.12,s=4)=>new RoundedBoxGeometry(w,h,d,s,Math.min(r,w/2-.001,h/2-.001,d/2-.001));
const grp=(p=S)=>{const g=new THREE.Group();p.add(g);return g};
const cnv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
const F=(z,f='Manrope')=>`800 ${z}px ${f}`;
// podłoga: plama światła
const flo=mesh(new THREE.PlaneGeometry(80,60),new THREE.MeshStandardMaterial({color:'#1B1429',roughness:.95,envMapIntensity:.25}),S,{cs:false});flo.rotation.x=-Math.PI/2;flo.position.y=FY;
S.fog=new THREE.Fog(C.bg,38,62);
// ---------- litery 3D
const shapes=(str,z,ls=0)=>{let x=0;const o=[];for(const ch of str){const[a,c,upm]=GL_[ch],k=z/upm;const P=new THREE.ShapePath();for(const q of c){const v=q.slice(1).map((n,i)=>i%2?n*k:n*k+x);if(q[0]=='M')P.moveTo(...v);else if(q[0]=='L')P.lineTo(...v);else if(q[0]=='Q')P.quadraticCurveTo(...v);else P.bezierCurveTo(...v)}o.push(...P.toShapes());x+=a*z+ls}return o};
const tgeo=(str,z,d=.5,b=.05,ls=0,cs=8)=>{const g=new THREE.ExtrudeGeometry(shapes(str,z,ls),{depth:d,bevelEnabled:true,bevelThickness:b,bevelSize:b,bevelSegments:3,curveSegments:cs});g.center();return g};
// ---------- futro
const NF=62000,TX={};
const sample=(str,z,o={})=>{const g=tgeo(str,z,o.d??1.1,o.b??.16,o.ls??.0),m=new THREE.Mesh(g),q=new MeshSurfaceSampler(m).setRandomGenerator(rnd).build(),A=new Float32Array(NF*3),B=new Float32Array(NF*3),p=new THREE.Vector3,n=new THREE.Vector3;for(let i=0;i<NF;i++){do{q.sample(p,n)}while(n.z<-.6&&rnd()<.75);p.toArray(A,i*3);n.toArray(B,i*3)}return{p:A,n:B,g}};
const cloud=()=>{const A=new Float32Array(NF*3),B=new Float32Array(NF*3);for(let i=0;i<NF;i++){const a=rnd()*6.283,r=11+rnd()*6;A.set([Math.cos(a)*r,Math.sin(a)*r*1.35+2,(rnd()-.3)*9],i*3);B.set([Math.cos(a),Math.sin(a),0],i*3)}return{p:A,n:B}};
TX.S=sample('S',6.6,{d:1.5,b:.22});TX.y09=sample('2009',3.9,{d:.8,b:.13,ls:.12});TX.n250=sample('250',4.7,{d:.95,b:.16,ls:.15});TX.y15=sample('2015',3.9,{d:.8,b:.13,ls:.12});TX.c=cloud();
const fg=new THREE.InstancedBufferGeometry();{const v=[],ix=[];const lv=[0,.34,.7,1];lv.forEach((s,i)=>{if(i<3){v.push(-1,s,0,1,s,0)}else v.push(0,1,0)});for(let i=0;i<2;i++)ix.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2);ix.push(4,5,6);fg.setAttribute('position',new THREE.Float32BufferAttribute(v,3));fg.setIndex(ix)}
const ia=(n,s)=>{const a=new THREE.InstancedBufferAttribute(new Float32Array(NF*s),s);a.setUsage(THREE.DynamicDrawUsage);fg.setAttribute(n,a);return a};
const aP=ia('pA',3),aN=ia('nA',3),bP=ia('pB',3),bN=ia('nB',3),aR=ia('rr',4);for(let i=0;i<NF*4;i++)aR.array[i]=rnd();fg.instanceCount=NF;
const fm=new THREE.ShaderMaterial({side:THREE.DoubleSide,uniforms:{mA:{value:new THREE.Matrix4},mB:{value:new THREE.Matrix4},e:{value:0},t:{value:0},len:{value:.42},lB:{value:.42},cA:{value:new THREE.Color},cB:{value:new THREE.Color},wind:{value:.05},gust:{value:new THREE.Vector3},L:{value:new THREE.Vector3(-.42,.72,.55)}},
vertexShader:`attribute vec3 pA,nA,pB,nB;attribute vec4 rr;uniform mat4 mA,mB;uniform float e,t,len,lB,wind;uniform vec3 cA,cB,gust,L;varying vec3 vc;
void main(){float k=clamp((e*1.5-rr.x*.5),0.,1.);k=k*k*(3.-2.*k);vec3 a=(mA*vec4(pA,1.)).xyz,b=(mB*vec4(pB,1.)).xyz;vec3 na=normalize(mat3(mA)*nA),nb=normalize(mat3(mB)*nB);float m=sin(3.14159*k);
vec3 q=mix(a,b,k);vec3 sw=vec3(sin(q.y*1.3+rr.y*6.+t*2.),cos(q.x*1.1+rr.z*6.+t*1.7),sin(q.x+q.y+rr.w*6.));q+=sw*m*1.25+vec3(0.,m*.8,m*2.);
vec3 n=normalize(mix(na,nb,k)+sw*m*.7+(rr.yzw-.5)*.85);float s=position.y,l=mix(len,lB,k)*(.55+.75*rr.w)*(1.+m*.7);
vec3 w=vec3(sin(t*2.1+q.y*1.7+q.x*.9),sin(t*1.6+q.x*1.3)*.5,cos(t*1.9+q.y))*wind+gust;
vec3 pp=q+n*l*s+(vec3(0.,-.30,0.)*l+w*(.6+.8*rr.x))*s*s;vec3 tg=normalize(n*l+(vec3(0.,-.30,0.)*l+w)*2.*s);
vec4 mv=viewMatrix*vec4(pp,1.);vec3 vt=normalize((viewMatrix*vec4(tg,0.)).xyz);vec3 sd=normalize(cross(vt,vec3(0.,0.,1.))+1e-4);mv.xyz+=sd*position.x*.024*mix(len<.05?0.:1.,lB<.05?0.:1.,k)*(1.15-s)*(.7+.6*rr.y);
gl_Position=projectionMatrix*mv;float d=.5+.5*dot(normalize(mix(na,nb,k)),normalize(L));d=mix(d,.72,m*.6);vec3 c=mix(cA,cB,k);float r=pow(1.-abs(normalize(mix(na,nb,k)).z),2.);
c*=mix(.30,1.,smoothstep(0.,.75,s))*mix(.34,1.16,d)*(.84+.3*rr.z);c+=vec3(.30,.20,.62)*r*.22*s*(1.-d);vc=c;}`,
fragmentShader:`varying vec3 vc;void main(){gl_FragColor=vec4(vc,1.);
#include <colorspace_fragment>
}`});
const fur=new THREE.Mesh(fg,fm);fur.frustumCulled=false;S.add(fur);
const prox={};for(const k of['S','y09','n250','y15']){const m=new THREE.Mesh(TX[k].g,new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false}));m.castShadow=true;m.visible=false;S.add(m);prox[k]=m}
let last='';const M4=(x,y,z,s=1,rx=0,ry=0,rz=0,sy=1)=>new THREE.Matrix4().compose(new THREE.Vector3(x,y,z),new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,ry,rz)),new THREE.Vector3(s,s*sy,s));
function setFur(a,b,e,mA,mB,ca,cb,o={}){if(last!=a+b){aP.array.set(TX[a].p);aN.array.set(TX[a].n);bP.array.set(TX[b].p);bN.array.set(TX[b].n);aP.needsUpdate=aN.needsUpdate=bP.needsUpdate=bN.needsUpdate=true;last=a+b}const U=fm.uniforms;U.mA.value.copy(mA);U.mB.value.copy(mB);U.e.value=e;U.cA.value.set(ca);U.cB.value.set(cb);U.len.value=a=='c'?.02:(o.len??.42);U.lB.value=b=='c'?.02:(o.lB??o.len??.42);U.wind.value=o.wind??.05;U.gust.value.set(...(o.g||[0,0,0]));for(const k in prox){const p=prox[k];p.visible=false;p.matrixAutoUpdate=false}const c=e<.25?a:e>.75?b:null;if(c&&prox[c]){prox[c].visible=true;prox[c].matrix.copy(e<.5?mA:mB)}}
// ---------- robot Kvory
const bot=(()=>{const g=grp(),b=grp(g);const am=std(C.am,.38),dk=std(C.ink,.5),pu=new THREE.MeshPhysicalMaterial({color:C.p,roughness:.18,clearcoat:1,clearcoatRoughness:.1});
mesh(rb(2.9,1.9,1.7,.42,6),am,b);const pl=mesh(rb(2.44,1.36,.2,.36,5),std('#F09E33',.45),b);pl.position.z=.8;
const ey=[-1,1].map(s=>{const e=grp(b);e.position.set(s*.62,0,.9);const o=mesh(new THREE.SphereGeometry(.47,36,24),pu,e);o.scale.z=.34;const h=mesh(new THREE.SphereGeometry(.15,16,12),new THREE.MeshBasicMaterial({color:'#fff'}),e,{cs:false});h.scale.z=.4;const h2=mesh(new THREE.SphereGeometry(.065,12,8),new THREE.MeshBasicMaterial({color:'#D9CCFF'}),e,{cs:false});h2.scale.z=.4;const br=mesh(new THREE.CapsuleGeometry(.075,.62,4,10),dk,b);br.rotation.z=Math.PI/2;return{e,h,h2,br,s}});
const an=grp(b);an.position.y=.95;const st=mesh(new THREE.CylinderGeometry(.05,.05,.5,10),dk,an);st.position.y=.22;const bl=mesh(new THREE.SphereGeometry(.17,20,14),new THREE.MeshStandardMaterial({color:'#fff',emissive:'#FFD79A',emissiveIntensity:.7,roughness:.3}),an);bl.position.y=.55;
[-1,1].forEach(s=>{const c=mesh(new THREE.CylinderGeometry(.26,.26,.16,20),std('#E3932B',.5),b);c.rotation.z=Math.PI/2;c.position.set(s*1.5,0,0)});
const hd=[-1,1].map(s=>{const h=mesh(new THREE.SphereGeometry(.34,24,18),am,g);h.scale.set(1,.86,.8);return h});
return{g,b,set(t,o){g.position.set(o.x,o.y+Math.sin(t*3.1)*.09,o.z??3);g.scale.setScalar(o.s??1);b.rotation.set(o.rx??0,o.ry??0,(o.rz??0)+Math.sin(t*2.3)*.025);const sq=o.sq??0;b.scale.set(1+sq*.5,1-sq,1+sq*.3);an.rotation.z=-(o.rz??0)*.8+Math.sin(t*5)*.09;an.rotation.x=(o.ax??0);
const lk=o.look||[0,0],bl0=((t*.83+.2)%2.6)<.11?.1:1,op=(o.op??1)*bl0;ey.forEach(q=>{q.e.scale.set(o.es??1,(o.es??1)*op,1);const hx=lk[0]*.2-.12,hy=lk[1]*.2+.14;q.h.position.set(hx,hy,.155);q.h2.position.set(hx+.26,hy-.27,.15);const f=o.brow??0;q.br.position.set(q.s*.62,.66+(o.bh??0)-Math.abs(f)*.02,.95);q.br.rotation.z=Math.PI/2+q.s*f*.42});
const hs=o.h||[[-2.1,-.5,.4],[2.1,-.5,.4]];hd.forEach((h,i)=>{const p=hs[i];h.position.set(p[0]+Math.sin(t*3.4+i*2)*.05,p[1]+Math.cos(t*2.9+i)*.07,p[2]??.4)})}}})();
// ---------- fabryka
const fac=(()=>{const g=grp(),b=grp(g);const wl=std('#EDE7FB',.6),rf=std(C.pl,.5),wn=new THREE.MeshStandardMaterial({color:'#FFD98F',emissive:'#FFB64E',emissiveIntensity:.55,roughness:.4});
const bx=mesh(rb(6.6,2.7,3,.1),wl,b);bx.position.y=1.35;for(let i=0;i<4;i++){const s=new THREE.Shape();s.moveTo(0,0);s.lineTo(1.62,0);s.lineTo(1.62,1.05);s.closePath();const m=mesh(new THREE.ExtrudeGeometry(s,{depth:3,bevelEnabled:true,bevelSize:.03,bevelThickness:.03,bevelSegments:2}),rf,b);m.position.set(-3.26+i*1.63,2.7,-1.5)}
for(let i=0;i<4;i++){const m=mesh(rb(.95,.62,.1,.05),wn,b);m.position.set(-2.4+i*1.6,.72,1.5)}
const sw=grp(g),si=grp(sw);const sg=mesh(rb(5.4,.86,.16,.08),std(C.p,.45),si);const tt=mesh(new THREE.PlaneGeometry(5.2,.78),new THREE.MeshBasicMaterial({map:cnv(1040,156,(c,w,h)=>{c.fillStyle='#fff';c.font=F(104);c.textAlign='center';c.textBaseline='middle';c.fillText('TAYLOR & SONS',w/2,h/2+6)}),transparent:true}),si,{cs:false});tt.position.set(0,0,.09);const set=(sx,sy,rz=0,hang=0)=>{b.scale.set(sx,sy,1+(sx-1)*.5);b.rotation.z=rz;sw.position.set(-2.6*sx,1.92*sy+.05,1.6*(1+(sx-1)*.5));sw.rotation.z=rz-hang;si.position.set(2.6,0,0)};
const ch=[0,1].map(i=>{const c=grp(b);c.position.set(1.9+i*.95,2.7,-1);mesh(new THREE.CylinderGeometry(.27,.33,2.5+i*.5,20),std('#F2A23A',.5),c).position.y=1.2+i*.2;const r=mesh(new THREE.CylinderGeometry(.31,.31,.3,20),std('#fff',.5),c);r.position.y=2.0+i*.5;return c});
const sm=[];for(let i=0;i<12;i++){const s=mesh(new THREE.SphereGeometry(.42,16,12),std('#CFC6E8',.9,{transparent:true}),g,{cs:false,rs:false});sm.push(s)}
return{g,b,wn,set,smoke(t,on){sm.forEach((s,i)=>{const p=((t*.45+i/12)%1),c=i%2;s.visible=on>0&&p>.02;s.position.set(1.9+c*.95+Math.sin(p*5+i)*.25+p*1.2,5.2+c*.5+p*3.2,-1);s.scale.setScalar((.35+p*1.1)*on);s.material.opacity=.75*(1-p)*on})}}})();
// ---------- pył
const pyl=(()=>{const n=46,m=new THREE.InstancedMesh(new THREE.SphereGeometry(.16,10,8),std('#BDB0DC',.9),n);m.frustumCulled=false;S.add(m);const o=new THREE.Object3D;return(t,a,x,y,z,s=1)=>{const k=t-a;m.visible=k>0&&k<.95;if(!m.visible)return;for(let i=0;i<n;i++){const an=i/n*6.283+hsh(i)*.4,v=(3+hsh(i*3)*4.6)*s,e=1-Math.exp(-k*3.2);o.position.set(x+Math.cos(an)*v*e,y+Math.abs(Math.sin(an*2+i))*1.6*e*s+.1,z+Math.sin(an)*v*.45*e);o.scale.setScalar(Math.max(.001,(1.6*hsh(i*7)+.7)*(1-k/.95)));o.updateMatrix();m.setMatrixAt(i,o.matrix)}m.instanceMatrix.needsUpdate=true}})();
// ---------- kartka z polami
const papier=(w,h,draw,o={})=>{const g=grp(),q=mesh(rb(w,h,.14,.07,3),std(C.pap,.7),g),px=100;const m=mesh(new THREE.PlaneGeometry(w-.1,h-.1),new THREE.MeshStandardMaterial({map:cnv((w-.1)*px,(h-.1)*px,draw),roughness:.8,transparent:true}),g,{cs:false});m.position.z=.075;return g};
const pasek=(p,w,h,x,y,z,draw)=>{const m=mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshStandardMaterial({map:cnv(w*140,h*140,draw),roughness:.8,transparent:true,depthWrite:false}),p,{cs:false});m.position.set(x,y,z);m.userData={x,w};m.reveal=k=>{m.visible=k>0;m.scale.x=Math.max(.001,k);m.material.map.repeat.x=k;m.position.x=x-w/2+w*k/2};return m};
const txt=(s,z,c,al='left')=>(q,w,h)=>{q.fillStyle=c;q.font=F(z);q.textAlign=al;q.textBaseline='middle';q.fillText(s,al=='left'?4:w/2,h/2+z*.05)};
const TL=-Math.atan(6/36);
// rejestr
const rej=(()=>{const g=papier(8,8.6,(c,w,h)=>{c.fillStyle=C.p;c.beginPath();c.roundRect(50,50,w-100,120,22);c.fill();c.fillStyle='#fff';c.font=F(66);c.textBaseline='middle';c.fillText('REJESTR FIRM',90,114);c.fillStyle=C.ln;[230,290].forEach((y,i)=>{c.beginPath();c.roundRect(60,y,i?430:600,26,13);c.fill()});[620,680,740].forEach((y,i)=>{c.beginPath();c.roundRect(60,y,[620,520,300][i],26,13);c.fill()});c.fillStyle='#FFE9C8';c.beginPath();c.roundRect(40,350,w-80,220,20);c.fill()});
const nm=pasek(g,6.6,1.1,-.1,-.32,.09,txt('TAYLOR & SONS',118,C.ink));
const st=grp(g);st.position.set(.25,-.95,.12);st.rotation.z=.13;const im=mesh(new THREE.PlaneGeometry(6.9,1.9),new THREE.MeshBasicMaterial({map:cnv(1104,304,(c,w,h)=>{c.strokeStyle=C.rd;c.lineWidth=20;c.beginPath();c.roundRect(16,16,w-32,h-32,36);c.stroke();c.fillStyle=C.rd;c.font=F(148);c.textAlign='center';c.textBaseline='middle';c.fillText('LIKWIDACJA',w/2,h/2+10)}),transparent:true,depthWrite:false}),st,{cs:false,rs:false});return{g,nm,im,st}})();
const stp=(()=>{const g=grp();const a=mesh(rb(4.6,.7,2,.14),std('#C9343A',.5),g);a.position.y=.35;const q=grp(g);q.position.y=.6;q.rotation.x=.95;const b=mesh(new THREE.CylinderGeometry(.4,.75,2.4,28),std('#8A5A33',.45),q);b.position.y=1.1;const c=mesh(new THREE.SphereGeometry(.8,28,20),std('#A06A3C',.4),q);c.position.y=2.9;return g})();
const olo=(()=>{const g=grp();const b=mesh(new THREE.CylinderGeometry(.27,.27,3.4,6),std(C.am,.45),g);b.position.y=2.7;const c=mesh(new THREE.CylinderGeometry(.27,.02,.8,20),std('#F3D9B4',.6),g);c.position.y=.6;const d=mesh(new THREE.CylinderGeometry(.09,.0,.26,12),std(C.ink,.5),g);d.position.y=.33;const e=mesh(new THREE.CylinderGeometry(.29,.29,.35,20),std('#D8D3E6',.3),g);e.position.y=4.55;const f=mesh(new THREE.SphereGeometry(.28,16,12),std('#F08BA0',.6),g);f.position.y=4.78;return g})();
// dwie tabliczki
const kar=(n,sub,col)=>papier(9,2.9,(c,w,h)=>{c.fillStyle=col;c.beginPath();c.roundRect(0,0,26,h,10);c.fill();c.fillStyle=C.ink;c.font=F(92);c.textBaseline='middle';c.fillText(n,62,112);c.fillStyle='#7A7392';c.font=F(50,'Inter');c.fillText(sub,64,212)});
const kA=kar('TAYLOR & SON','ta miała być w likwidacji',C.rd),kB=kar('TAYLOR & SON','ta działała 124 lata',C.gr);
const lup=(()=>{const g=grp();mesh(new THREE.TorusGeometry(1.35,.17,18,56),std(C.p,.3),g);const h=mesh(new THREE.CapsuleGeometry(.2,1.7,6,16),std(C.ink,.4),g);h.position.set(1.7,-1.7,0);h.rotation.z=Math.PI/4;const s=mesh(new THREE.CircleGeometry(1.3,48),new THREE.MeshPhysicalMaterial({color:'#EDE6FF',transparent:true,opacity:.16,roughness:.05,clearcoat:1}),g,{cs:false,rs:false});return g})();
// ludziki i ciężarówki
const KOL=['#7E5BE0','#FFB64E','#4FA3E0','#E9738A','#49B98A','#F0F0F5','#C78BEA','#F08A4B'];
const lud=[...Array(9)].map((_,i)=>{const g=grp(),b=mesh(new THREE.CapsuleGeometry(.36,.62,6,18),std(KOL[i%8],.55),g);b.position.y=.68;const h=mesh(new THREE.SphereGeometry(.34,22,16),std(['#F0C09A','#D79A6C','#F4D3B5'][i%3],.6),g);h.position.y=1.62;[-1,1].forEach(s=>{const e=mesh(new THREE.SphereGeometry(.055,8,6),std(C.ink,.4),g,{cs:false});e.position.set(s*.12,1.66,.31)});return g});
const cie=[0,1].map(i=>{const g=grp();const b=mesh(rb(2.7,1.7,1.5,.1),std(i?'#F6F5FB':C.pl,.5),g);b.position.set(-.5,1.3,0);const c=mesh(rb(1.1,1.25,1.4,.16),std(C.am,.45),g);c.position.set(1.5,1.05,0);const o=mesh(rb(.5,.5,1.44,.06),std('#BFE1F5',.15),g);o.position.set(1.72,1.3,0);const k=[-1.3,-.2,1.4].flatMap(x=>[-.7,.7].map(z=>{const w=mesh(new THREE.CylinderGeometry(.36,.36,.26,22),std(C.ink,.6),g);w.rotation.x=Math.PI/2;w.position.set(x,.38,z);const q=mesh(new THREE.BoxGeometry(.4,.28,.1),std('#CFC9DE',.4),w,{cs:false});return w}));return{g,k}});
// kaski
const kas=(()=>{const n=250;const mk=(q,c)=>{const m=new THREE.InstancedMesh(q,std(c,.45),n);m.castShadow=true;m.receiveShadow=true;m.frustumCulled=false;S.add(m);return m};
const cg=new THREE.CapsuleGeometry(.24,.34,5,12);cg.translate(0,.41,0);const hg=new THREE.SphereGeometry(.2,14,10);hg.translate(0,.98,0);const kg=new THREE.SphereGeometry(.27,18,9,0,6.283,0,Math.PI/2),bg=new THREE.CylinderGeometry(.35,.35,.055,18);
const bo=mk(cg,'#fff'),he=mk(hg,'#F0C09A'),a=mk(kg,'#fff'),b=mk(bg,'#fff'),o=new THREE.Object3D,c=new THREE.Color,y=new THREE.Color(C.am),z=new THREE.Color('#5A5078'),K=['#7E5BE0','#6A48CE','#8F6BEB'].map(x=>new THREE.Color(x));for(let i=0;i<n;i++)bo.setColorAt(i,K[i%3]);
return(t,t0,t1)=>{[bo,he,a,b].forEach(m=>m.visible=t>=t0-.05);if(!a.visible)return;for(let i=0;i<n;i++){const cx=(i%14-6.5)*.80,row=Math.floor(i/14),cz=6.6-row*.92,d=Math.hypot(cx,cz-3)/12,k=bk(u(t,t0+d*.5,.34)),q=t1+d*.9+hsh(i)*.14,f=u(t,q,.4),j=Math.abs(Math.sin(t*7+i*1.7))*.10*(1-u(t,t1-.2,.2));
o.rotation.set(0,0,0);o.position.set(cx,FY+j-f*1.6,cz);o.scale.setScalar(Math.max(.001,k));o.updateMatrix();bo.setMatrixAt(i,o.matrix);he.setMatrixAt(i,o.matrix);
const yy=lerp(1.03,.05,f*f)+Math.sin(Math.PI*u(t,q,.55))*.55*0+Math.sin(Math.PI*u(t,q+.4,.22))*.16;o.position.set(cx,FY+yy*Math.max(.001,k)+j,cz);o.rotation.set(0,0,f*(hsh(i*9)-.5)*.5);o.updateMatrix();a.setMatrixAt(i,o.matrix);b.setMatrixAt(i,o.matrix);c.copy(y).lerp(z,f);a.setColorAt(i,c);b.setColorAt(i,c)}
[bo,he,a,b].forEach(m=>{m.instanceMatrix.needsUpdate=true});a.instanceColor.needsUpdate=b.instanceColor.needsUpdate=true}})();
// młotek sędziego
const mlo=(()=>{const g=grp(),wd=std('#9A6438',.4),am=std(C.am,.3);const hd=mesh(new THREE.CylinderGeometry(.92,.92,2.9,36),wd,g);[-1.1,1.1].forEach(y=>{mesh(new THREE.CylinderGeometry(1,1,.34,36),am,g).position.y=y});const h=mesh(new THREE.CylinderGeometry(.24,.3,5.6,20),wd,g);h.rotation.z=Math.PI/2;h.position.x=3.6;return g})();
const blo=(()=>{const g=grp();mesh(new THREE.CylinderGeometry(1.9,2.1,.5,44),std('#7B4C29',.45),g).position.y=.25;mesh(new THREE.CylinderGeometry(1.6,1.6,.16,44),std(C.am,.35),g).position.y=.56;return g})();
const ptak=(()=>{const s=new THREE.Shape();[[0,.1],[.35,.45],[.95,-.2],[2.15,1.1],[2.5,.75],[.95,-.95]].forEach((p,i)=>i?s.lineTo(...p):s.moveTo(...p));s.closePath();const g=new THREE.ExtrudeGeometry(s,{depth:.28,bevelEnabled:true,bevelSize:.08,bevelThickness:.08,bevelSegments:3});g.center();return g})();
const chk=()=>mesh(ptak,std(C.gr,.35),grp());const okS=chk();
const strony=[2009,2010,2011,2012,2013,2014].map((y,i)=>{const g=papier(1.9,2.2,(c,w,h)=>{c.fillStyle=C.p;c.fillRect(0,0,w,56);c.fillStyle=C.ink;c.font=F(70);c.textAlign='center';c.textBaseline='middle';c.fillText(y,w/2,h/2+30)});return g});
// oferta
const ofe=[...Array(5)].map((_,i)=>papier(7,8.2,(c,w,h)=>{c.fillStyle=C.p;c.beginPath();c.roundRect(46,46,w-92,118,22);c.fill();c.fillStyle='#fff';c.font=F(68);c.textBaseline='middle';c.fillText(i?'ZAŁĄCZNIK '+i:'OFERTA',84,110);['Nazwa','NIP','KRS'].forEach((s,j)=>{const y=265+j*190;c.fillStyle='#EAE6F5';c.beginPath();c.roundRect(46,y-72,w-92,146,24);c.fill();c.fillStyle=C.ink;c.font=F(82);c.fillText(s,86,y+4)})}));
const pt=[0,1,2].map(()=>chk());
// liczby bryłowe
const t124=(()=>{const g=grp();const L=[...'0123456789'].map(d=>tgeo(d,2.5,.45,.05));const D=[0,1,2].map(i=>{const m=mesh(L[0],std('#fff',.4,{emissive:'#fff',emissiveIntensity:.6}),g);m.position.x=-3.9+i*1.62;return m});const l=mesh(tgeo('lata',2.0,.45,.05),std(C.am,.4,{emissive:C.am,emissiveIntensity:.5}),g);l.position.set(2.45,.02,0);return{g,set(n){const s=String(n).padStart(3,' ');D.forEach((m,i)=>{m.visible=s[i]!=' ';if(m.visible)m.geometry=L[+s[i]]})}}})();
const url=(()=>{const g=grp();const a=mesh(tgeo('kvora',2.7,.5,.06),std('#fff',.35),g),b=mesh(tgeo('.pl',2.7,.5,.06),std(C.am,.35),g);a.geometry.computeBoundingBox();b.geometry.computeBoundingBox();const wa=a.geometry.boundingBox.max.x,wb=b.geometry.boundingBox.max.x;const T=wa+wb+.12;a.position.x=-T+wa;b.position.x=T-wb;b.position.y=-.07;return g})();
const znak=(()=>{const g=grp();const p=mesh(new THREE.CylinderGeometry(.13,.13,3.2,14),std('#8A5A33',.6),g);p.position.y=1.5;const b=mesh(rb(3.6,1.25,.2,.12),std(C.gr,.5),g);b.position.y=2.9;const q=mesh(new THREE.PlaneGeometry(3.4,1.1),new THREE.MeshBasicMaterial({map:cnv(544,176,(c,w,h)=>{c.fillStyle='#fff';c.font=F(120);c.textAlign='center';c.textBaseline='middle';c.fillText('WALIA',w/2,h/2+8)}),transparent:true}),g,{cs:false});q.position.set(0,2.9,.12);return g})();
// ---------- klatka
const ALL=[fac.g,rej.g,stp,olo,kA,kB,lup,...lud,...cie.map(c=>c.g),mlo,blo,okS.parent,...strony,...ofe,...pt.map(p=>p.parent),t124.g,url,znak];
const P=(g,x,y,z,s=1,rx=0,ry=0,rz=0)=>{g.visible=s>.001;g.position.set(x,y,z);g.scale.setScalar(Math.max(.001,s));g.rotation.set(rx,ry,rz)};
const WH='#F4F0FF',AM='#FFAE3D';
const T={lit:w('litera'),pog:w('pogrążyła'),l124:w('124'),wal:w('Walia'),r09:w('2009'),urz:w('Urząd'),rejs:w('rejestru'),fir:w('firma'),lik:w('likwidacji'),tyl:w('Tylko'),inn:w('inną'),pra:w('prawie'),naz:w('nazwą'),kli:w('Klienci'),wys:w('wystraszyli'),dos:w('Dostawcy'),prc:w('Pracę'),n250:w('250'),sad:w('Sąd'),rac:w('rację'),dop:w('dopiero'),r15:w('2015'),spr:w('Sprawdź'),nz:w('nazwę'),nip:w('NIP'),krs:w('KRS'),kaz:w('każdym'),dok:w('dokumencie'),kv:w('Kvora.pl'.replace('.',''))};
window.CUES=[];
function frame(t){
 ALL.forEach(g=>g.visible=false);kas(t<18.99?t:-9,T.prc,T.n250+.35);fac.smoke(t,0);fur.visible=true;pyl(0,9,0,0,0);
 let LY=0,cx=Math.sin(t*.5)*.5,cy=6,cz=36,sh=0,r={x:3.3,y:-3,z:3};const LAND=.76;
 const near=t>=DUR-.35;
 if(t<T.wal){ // litera spada na fabrykę
  const k=u(t,.12,LAND-.12),dn=eo(u(t,LAND,.12)),s2=io(u(t,T.pog+.12,.5)),sq=.5*dn-.10*wob(t,LAND,18,6)+.22*s2,fh=1-sq,hg=t<1.62?0:.30*(1-Math.exp(-4*(t-1.62))*Math.cos(9*(t-1.62)));
  fac.g.visible=true;P(fac.g,-.75,FY,-.5,1);fac.set(1+sq*.22,Math.max(.1,fh),.04*dn+wob(t,LAND,15,5)*.05+.012*Math.sin(t*60)*(s2>0&&s2<1?1:0),hg);fac.wn.emissiveIntensity=.55*(1-dn)+(Math.sin(t*50)>0?.25:0)*(1-u(t,LAND,.8));fac.smoke(t,1-u(t,LAND,.3));
  const top=FY+3.3*fh+2.62,y=t<LAND?lerp(2.95,FY+3.3+2.62,ei(k))+.05*Math.sin(t*38)*(1-k):top,sqS=t<LAND?-.05:.16*wob(t,LAND,17,6);
  const out=io(u(t,T.wal-.25,.25));
  setFur('S','y09',0,M4(-1.0,y-sqS*2.2,.2,.88,0,Math.sin(t*.9)*.12,.07*dn+wob(t,LAND+.05,9,3)*.06-.05,1-sqS),M4(0,0,0),AM,WH,{len:.46,wind:.06,g:[0,t<LAND?.32*k:-.16*wob(t,LAND,14,4),0]});
  pyl(t,LAND,-.6,FY,1.2,1);sh=t>LAND?Math.exp(-7*(t-LAND))*.28:0;
  const j=u(t,LAND-.18,.45);r={x:lerp(2.5,2.7,j),y:-3.55+Math.sin(Math.PI*j)*1.5,z:6,s:.86,ry:-.45,rz:-.12*Math.sin(Math.PI*j),look:[-.8,t<LAND?1:.5],brow:-1,bh:.14,es:t<1.6?1.14:1,h:t<T.pog+.6?[[-1.5,1.25,.7],[1.5,1.25,.7]]:[[-1.95,-.4,.5],[1.95,-.4,.5]]};
  if(t>T.l124-.1){const q=bk(u(t,T.l124-.06,.34));P(t124.g,-.05,-5.55+q*0,5.6,q*.80,TL,.0,0);t124.set(Math.round(124*eo(u(t,T.l124,.75))));t124.g.position.y=-4.0;r.x=lerp(2.7,2.75,q);r.y=lerp(-3.55,-1.75,q);r.z=5.4;r.look=[-.7,-.9]}
 }else if(t<T.urz){ // Walia 2009
  const a=T.wal,b=spr(t,a,11,6);fac.g.visible=true;P(fac.g,lerp(-.75,.35,eo(u(t,a,.35))),FY,-.5,lerp(1,.93,eo(u(t,a,.35))));const fh=lerp(.28,1,b);fac.set(1+.22*(1-b)*.6,fh,.04*(1-u(t,a,.2)),.30*(1-bk(u(t,a+.05,.35))));fac.wn.emissiveIntensity=.55;fac.smoke(t,eo(u(t,a+.5,.8)));
  const e=io(u(t,a+.06,T.r09-a+.12)),sw=-io(u(t,T.urz-.22,.22));
  setFur('S','y09',e,M4(-1.0,FY+3.3*.28+2.62,.2,.88,0,.1,.02),M4(0,3.6+Math.sin(t*2)*.08,.4,.8,TL*.5,Math.sin(t*1.2)*.16,0,1+.12*wob(t,T.r09+.1,14,5)),AM,WH,{len:lerp(.46,.3,e),g:[.1*Math.sin(Math.PI*e),0,0]});
  const q=bk(u(t,a+.12,.3)),hit=wob(t,a+.42,20,6);P(znak,-2.5,FY-1.45,5.2,q,0,.25,.06*hit);
  r={x:2.7,y:-3.55+.5*Math.abs(Math.sin((t-a)*7))*(1-u(t,a+.2,1.1)),z:6,s:.86,ry:-.35,look:[-.7,.9],brow:-.3,bh:.17,h:[[-1.7,.9,.6],[2,-.4,.4]]};
 }else if(t<T.tyl){ // rejestr i pieczątka
  const a=T.urz,i=spr(t,a,7,9),o=ei(u(t,T.tyl-.2,.2)),hit=T.lik+.06,k=u(t,hit-.34,.34);
  P(rej.g,-.1,lerp(-14,.5,i)+o*0,.4,1,TL+.10*Math.exp(-8*Math.max(0,t-hit))*(t>hit?1:0),.10*Math.sin(t*1.1)-.05,-.03+.035*wob(t,hit,22,7));
  const wr=cl((t-a-.22)/1.2);rej.nm.reveal(io(wr)*.999);rej.im.visible=t>=hit;rej.im.material.opacity=.95;
  P(olo,0,0,0,0);if(t<T.fir-.02){const px=lerp(-3.35,3.0,io(wr));const v=new THREE.Vector3(px,-.45+Math.sin(t*46)*.2*(wr<1&&wr>0?1:0),.12);rej.g.updateMatrixWorld();v.applyMatrix4(rej.g.matrixWorld);const q=bk(u(t,a+.06,.25))*(1-ei(u(t,T.fir-.24,.22)));P(olo,v.x,v.y,v.z,q,.75,0,-.42+Math.sin(t*23)*.05)}
  if(t>hit-.5&&t<hit+.45){const up=u(t,hit+.09,.36)**2,d=t<hit?lerp(12,0,ei(k)):up*13;const v=new THREE.Vector3(.25,-.95,.1);rej.g.updateMatrixWorld();v.applyMatrix4(rej.g.matrixWorld);P(stp,v.x+up*5,v.y+d*.42,v.z+d*.6+.05,1.28*(t>=hit&&t<hit+.16?1:1),Math.PI/2+TL+.15*up,.0,.13)}
  sh=t>hit?Math.exp(-7*(t-hit))*.34:0;pyl(t,hit,0,.2,1.6,.7);
  const e=u(t,a-.05,.4);setFur('y09','c',e,M4(0,3.6,.4,.8),M4(0,0,0),WH,WH,{len:.3});fur.visible=t<a+.4;
  const j=u(t,hit,.5);r={x:2.65,y:-3.7+Math.sin(Math.PI*j)*1.5,z:6.2,s:.88,ry:-.4,look:[-.8,t<hit-.25?.6:1],brow:t<hit?-.3:-1,bh:t<hit?0:.16,es:t<hit?1:1.14,rz:.1*wob(t,hit,14,4),h:t<hit?[[-1.9,-.5,.5],[1.9,-.5,.5]]:[[-1.5,1.2,.7],[1.5,1.2,.7]]};
 }else if(t<T.kli){ // dwie firmy, jedna litera
  const a=T.tyl,i1=spr(t,a,10,6.5),i2=spr(t,a+.18,10,6.5),n=bk(u(t,T.inn,.3))*(1-u(t,T.pra-.1,.35)),m=u(t,T.pra,.5);
  P(kA,lerp(-14,-.35,i1),3.0,.3+n*1.4,.92+.05*n,TL,.06*Math.sin(t*1.3),-.02);P(kB,lerp(14,-.35,i2),-.3,.3+m*.4,.92,TL,-.05*Math.sin(t*1.3),.015);
  const e=io(u(t,T.pra-.35,.85)),sc=.195*(1+.42*bk(u(t,T.naz-.05,.3)));
  setFur('c','S',e,M4(0,0,0),M4(3.03,.0+.03*u(t,T.naz,.3),1.1,sc,TL,Math.sin(t*2)*.15,.03*Math.sin(t*3)),AM,AM,{len:.13,wind:.025});fur.visible=t>T.pra-.35;
  const li=bk(u(t,a+.35,.3)),go=io(u(t,T.pra-.15,.6)),mx=lerp(lerp(-1.6,2.45,io(u(t,T.tyl+.45,.9))),2.82,go),my=lerp(3.35,.42,go);const aw=ei(u(t,T.naz-.2,.34));P(lup,mx+aw*3.6,my-aw*3.2,3.4,li*.9*(1-aw*.4),TL,0,-.1+.06*Math.sin(t*3));
  r={x:lerp(1.2,2.0,go),y:lerp(-3.0,-3.7,go),z:5.6,s:.95,ry:-.12,look:[.35,1],brow:t>T.naz?-.9:.7,bh:t>T.naz?.16:0,es:t>T.naz?1.15:1,rz:-.05,h:[[-1.9,-.3,.5],[1.5,1.35,.8]]};
 }else if(t<T.prc){ // klienci i dostawcy uciekają
  const a=T.kli,b=spr(t,a,9,7);fac.g.visible=true;P(fac.g,-.1,FY,-2.6,lerp(.6,1,b));fac.set(1,1);fac.smoke(t,1-u(t,T.wys,.6));fac.wn.emissiveIntensity=.55*(1-u(t,T.dos,.4));
  const e=io(u(t,a-.02,.3));setFur('S','c',0,M4(-.4,FY+3.7+1.75,-2.2,.62*lerp(.5,1,b),0,Math.sin(t)*.15,-.05+.05*wob(t,T.wys,14,4)),M4(0,0,0),AM,AM,{len:.3});
  lud.forEach((g,i)=>{const s=i%2?1:-1,t0=T.wys-.12+hsh(i)*.3,run=Math.max(0,t-t0-.22),x0=(i-4)*1.05,z0=2.6+(i%3)*1.15,j=Math.sin(Math.PI*u(t,t0,.24))*1.0,x=x0+(run>0?-1:0)*(run*run*9+run*4.5);P(g,x,FY+j+Math.abs(Math.sin(run*17+i))*.32*(run>0?1:0),z0,bk(u(t,a+i*.03,.25))*1.12,0,run>0?-1.35:lerp(Math.PI*.0,.0,1),run>0?.22:0)});
  cie.forEach((c,i)=>{const run=Math.max(0,t-T.dos-.12-i*.16),x=(i?-2.2:2.0)+(run*run*13+run*3),n=bk(u(t,a+.75+i*.1,.3));P(c.g,x-(t<T.dos?.0:0),FY+Math.abs(Math.sin(t*30))*.03,i?3.2:.9+4.2*0,n*1.12,0,0,run>0?.05*Math.exp(-run*3):0);c.k.forEach(q=>q.rotation.y=-run*9)});
  if(t<a+.75)cie.forEach(c=>c.g.visible=false);
  const lk=t<T.dos?-1:1;r={x:lerp(2.7,-2.7,io(u(t,T.dos-.12,.4))),y:-3.7+Math.abs(Math.sin(t*9))*.3,z:6.8,s:.86,ry:lk*.5,look:[lk,.1],brow:-1,bh:.14,h:[[-1.9,1+.35*Math.sin(t*17),.6],[1.9,1+.35*Math.cos(t*17),.6]]};
 }else if(t<T.sad){ // 250 osób
  cy=lerp(8.5,10.5,u(t,T.prc,2.9));const e=io(u(t,T.prc-.05,.95)),dr=u(t,T.n250+.3,1);
  setFur('S','n250',e,M4(-.4,FY+5.45,-2.2,.62,0,0,-.05),M4(0,3.35+Math.sin(t*2)*.07,-.5,.9,-.16,Math.sin(t*1.1)*.13,0,1-.10*wob(t,T.n250,13,4)),AM,WH,{len:lerp(.3,.34,e),g:[0,-.22*dr,0]});
  r={x:2.6,y:-3.0,z:8,s:.84,ry:-.35,rx:.14*dr,look:[-.6,lerp(.5,-.9,dr)],brow:-1,bh:lerp(.12,.02,dr),op:lerp(1,.7,dr),h:[[-1.9,-.7,.4],[1.9,-.7,.4]]};
 }else if(t<T.spr){ // sąd i lata
  const a=T.sad,hit=T.rac+.1,k=u(t,a+.5,hit-a-.5),lft=eo(u(t,a+.05,.6)),rot=t<hit?lerp(.1,-1.05,lft)*(1-ei(cl(k*1.0)))+.1*0:-.10*Math.abs(wob(t,hit,14,6));
  const o=io(u(t,T.dop-.02,.4)),en=bk(u(t,a,.35));
  P(blo,-1.7-o*1.2,FY,2.6,en*1.1,0,0,0);const px=2.7-o*1.2,py=FY+2.35;P(mlo,0,0,0,en*.98);const an=rot;mlo.position.set(px-Math.cos(an)*4.4,py-Math.sin(an)*4.4-.0,2.6);mlo.rotation.set(0,0,an);
  pyl(t,hit,-1.7,FY+.5,2.6,.75);sh=t>hit?Math.exp(-7*(t-hit))*.3:0;
  const ok=bk(u(t,hit+.03,.3))*(1-u(t,T.dop+.3,.3)*0);P(okS.parent,lerp(-1.7,-2.9,o),FY+4.4+.6*eo(u(t,hit,.35)),2.8,ok*1.05,TL,Math.sin(t*2)*.25,0);
  const e=io(u(t,T.dop+.05,T.r15-T.dop+.25));{const zz=io(u(t,a+.35,.7))*(1-io(u(t,T.dop-.15,.6)));cz=lerp(36,29.5,zz);LY=-1.9*zz}if(t<a+.4){setFur('n250','c',u(t,a-.04,.38),M4(0,3.35,-.5,.9,-.16),M4(0,0,0),WH,WH,{len:.34})}else if(t<T.dop-.05)fur.visible=false;else setFur('c','y15',e,M4(0,0,0),M4(0,3.5+Math.sin(t*2)*.08,.4,.86,TL*.5,Math.sin(t*1.2)*.16,0,1+.10*wob(t,T.r15+.35,14,5)),WH,WH,{len:.32,lB:.32});
  strony.forEach((g,i)=>{const p=u(t,T.dop-.05+i*.13,.95);if(p>0&&p<1)P(g,lerp(.6+i*.2,-6.8,p)+0,lerp(-3.4,3.0,p)+Math.sin(p*5+i)*1.1,6.4+Math.sin(p*3.1)*1.5,.95*Math.min(1,p*7),TL+p*3*(i%2?1:-1),p*4,p*2)});
  const wa=u(t,T.dop,.4);r={x:2.45,y:-3.6+.5*Math.sin(Math.PI*u(t,hit,.4)),z:6.6,s:.84,ry:-.35,look:[-.9,t<hit?.6:t<T.dop?-.2:.6],brow:t<hit?-.5:t<T.dop?.1:-.35,bh:t<hit?.05:.06,op:t>T.dop+.2&&t<T.r15+.25?.45:1,h:t>hit&&t<T.dop+.1?[[-1.6,1.15,.6],[1.6,1.15,.6]]:[[-1.9,-.5,.4],[1.9,-.5,.4]]};
 }else if(t<T.kv){ // sprawdź trzy pola
  const a=T.spr,i=spr(t,a,10,6.5),f=io(u(t,T.kaz,.65)),bad=t;
  ofe.forEach((g,j)=>{const jj=j,ff=io(u(t,T.kaz+j*.09,.5));if(j==0)P(g,lerp(12,lerp(-.95,-.35,f),i),.75-f*.3,.6,lerp(1,.88,f),TL,.08*Math.sin(t*1.2),-.02);else if(t>T.kaz)P(g,-.35+ff*(j-2.5)*.95,.45+ff*(.95-Math.abs(j-2.5)*.35)+0*f,.45-j*.28,.88,TL,.05,ff*(2.5-j)*.10)});
  setFur('y15','c',u(t,a-.05,.4),M4(0,3.5,.4,.86),M4(0,0,0),WH,WH,{len:.32});fur.visible=t<a+.36;
  const Q=[T.nz,T.nip,T.krs];ofe[0].updateMatrixWorld();pt.forEach((p,j)=>{const v=new THREE.Vector3(2.35,4.05-2.65-j*1.9+.02,.3).applyMatrix4(ofe[0].matrixWorld),k=bk(u(t,Q[j]+.12,.28));P(p.parent,v.x,v.y,v.z,k*.62*lerp(1,.88,f),TL,Math.sin(t*2+j)*.2,.12*wob(t,Q[j]+.12,18,6))});
  const jn=Q.reduce((s,q)=>t>q?s+1:s,0),ty=[2.2,1.4,-.5,-2.4][jn],yy=(()=>{let y=.6;Q.forEach((q,j)=>{y=lerp(y,[1.9,.1,-1.8][j],io(u(t,q-.08,.22)))});return y})();
  const lm=io(u(t,T.dok+.1,1.15));if(t>T.dok)P(lup,lerp(-3.3,2.3,lm),1.4+Math.sin(lm*6.283)*1.5,3.6,bk(u(t,T.dok,.25))*(1-ei(u(t,T.kv-.22,.2)))*.95,TL,0,-.1+.1*Math.sin(t*4));const end=u(t,T.kaz,.4);r={x:2.95,y:lerp(yy-1.6,-3.8,io(end)),z:5.4,s:.86,ry:-.42,look:[-.9,.35],brow:-.25,bh:.17,rz:.08*Math.sin(t*6)*(1-end),h:[[-1.75,lerp(.95,1.25,end),.7],[1.9,lerp(-.4,1.25,end),.5]]};
 }else{ // kvora.pl i powrót do początku
  const a=T.kv,q=bk(u(t,a+.02,.36));P(url,0,2.6,1,q*.80,TL,Math.sin(t*1.5)*.1,0);
  const lp=u(t,DUR-.42,.42);setFur('S','c',0,M4(-.35,lerp(14,8.6,eo(lp)),.2,1,0,0,-.05),M4(0,0,0),AM,AM,{len:.46,g:[0,.3,0]});fur.visible=lp>0;
  const b=bk(u(t,a,.35));r={x:0,y:-2.2,z:4.5,s:lerp(1,1.62,b),ry:.12*Math.sin(t*2),look:[0,lp>0?1:.1],brow:lp>0?-1:-.3,bh:lp>0?.14:.2,rz:.05*Math.sin(t*5),h:[[-2.0,-.35,.4],[1.95,.95+.3*Math.sin(t*13),.6]]};
 }
 bot.set(t,r);
 cam.position.set(cx+(sh?Math.sin(t*90)*sh:0),cy+(sh?Math.cos(t*77)*sh:0),cz);cam.lookAt(0,LY,0);fm.uniforms.t.value=t;R.render(S,cam)}
// ---------- nakładka: napisy
const o2=document.createElement('canvas');o2.width=W;o2.height=H;const G=o2.getContext('2d',{willReadFrequently:false});
const KEY=new Set(['litera','124','2009.','likwidacji.','inną,','nazwą.','wystraszyli.','Dostawcy','250','2015.','nazwę,','NIP','KRS','dokumencie']);
const CH=[];{const N=[2,2,2,2,1,2,2,2,3,3,2,3,2,2,1,2,2,3,2,2,3,2,3,2,2,1];let i=0;for(const n of N){CH.push(SL.slice(i,i+n));i+=n}if(i!=SL.length)throw Error('napisy '+i+' '+SL.length)}
function caps(t){const i=CH.findIndex((c,j)=>t>=(j?c[0][0]-.03:-1)&&t<(CH[j+1]?CH[j+1][0][0]-.03:DUR));if(i<0||i==CH.length-1)return;const c=CH[i],z=72,y=322;G.font=F(z);const K=q=>KEY.has(q[2]),ws=c.map(q=>G.measureText(q[2]).width+(K(q)?30:0)),gp=20;const cur=c.reduce((s,q,j)=>t>=q[0]-.03?j:s,0);
let vis=ws[0];for(let j=1;j<c.length;j++)vis+=(ws[j]+gp)*eo(u(t,c[j][0]-.07,.16));let x=540-vis/2;
c.forEach((q,j)=>{if(t>=q[0]-.03||(i==0&&j==0)){const k=i==0&&j==0?1:u(t,q[0]-.03,.1),on=j==cur;G.save();G.globalAlpha=k;G.translate(x+ws[j]/2,y+(1-eo(k))*12);if(K(q)){const p=eo(u(t,q[0]+.02,.18)),bw=ws[j]*p,bh=100;G.fillStyle='rgba(255,182,78,.17)';G.strokeStyle=C.am;G.lineWidth=4;G.beginPath();G.roundRect(-bw/2,-bh/2-2,bw,bh,10);G.fill();G.stroke();G.fillStyle='#fff';[[-1,-1],[1,1]].forEach(([a,b])=>{G.beginPath();G.arc(a*bw/2,b*bh/2-2,9*p,0,7);G.fill();G.stroke()})}
G.textAlign='center';G.textBaseline='middle';G.fillStyle=on||K(q)?'#FFFFFF':'#A79FC0';G.shadowColor='rgba(10,5,20,.85)';G.shadowBlur=16;G.fillText(q[2],0,4);G.restore()}x+=ws[j]+gp})}
const vig=(()=>{const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');let r=g.createRadialGradient(540,900,380,540,960,1200);r.addColorStop(0,'rgba(16,10,26,0)');r.addColorStop(1,'rgba(12,7,20,.5)');g.fillStyle=r;g.fillRect(0,0,W,H);r=g.createLinearGradient(0,0,0,430);r.addColorStop(0,'rgba(16,10,26,.75)');r.addColorStop(1,'rgba(16,10,26,0)');g.fillStyle=r;g.fillRect(0,0,W,430);return c})();
const lg=()=>{G.fillStyle=C.am;G.beginPath();G.roundRect(54,112,58,37,7);G.fill();G.fillStyle=C.p;[72,94].forEach(x=>{G.beginPath();G.arc(x,130.5,8,0,7);G.fill()});G.fillStyle='#fff';G.font=F(32);G.textAlign='left';G.textBaseline='middle';G.fillText('kvora',124,130)};
function dod(t){if(t>=T.kv+.15){const k=eo(u(t,T.kv+.15,.3));G.save();G.globalAlpha=k*(1-u(t,DUR-.3,.25));G.fillStyle='#CFC6E8';G.font=F(44,'Inter');G.textAlign='center';G.fillText('Twój prywatny asystent AI do przetargów',540,900);G.restore()}}
window.go=async()=>{await Promise.all([document.fonts.load(F(40)),document.fonts.load(F(40),'ąęłż'),document.fonts.load(F(40,'Inter')),document.fonts.load(F(40,'Inter'),'ąęłż')]);return{DUR,T}};
window.fr=(ts,o={})=>ts.map(t=>{const n=o.mb||1;for(let i=0;i<n;i++){frame(t+(i/n)*(.5/30));G.globalAlpha=1/(i+1);G.drawImage(cv,0,0)}G.globalAlpha=1;G.drawImage(vig,0,0);lg();dod(t);caps(t);return o2.toDataURL('image/jpeg',o.q||.93).split(',')[1]});
