const ZN=['s1','s2','s3','s4','s5','s6','s7'],SC3=[0,2.86,5.46,8.98,11.67,15.0,20.41,23.8];let IMG=null;
const flakes=(t,n,s)=>{for(let i=0;i<n;i++){const z=.35+rn(i*3.3+s)*1,v=130+210*z,y=((rn(i+s)*2100+t*v)%2100)-90,x=((rn(i*7.7+s)*1300+Math.sin(t*1.2+i)*34*z-t*46*z)%1300+1300)%1300-110;O(x,y,2+7*z*z,A(C.w,.28+.5*rn(i*5+s)))}};
const UI3=[
 (t,d)=>big(['3 kontrakty.','*Po 1 ofercie'],t+.5,{y:240,z:132,s:0,g:.1}),
 (t,d)=>{tag('Zima koło Mrągowa',540,250,t,{s:0,bg:C.am,z:62});onTop(()=>T('Biuletyn Zamówień Publicznych, nr 00550030',540,1322,36,{f:'b',al:'center',c:C.w}))},
 (t,d)=>tag('za jedną zimę',540,455,t,{s:1.0,z:70}),
 (t,d)=>tag('Firmy od usług rolnych',540,400,t,{s:.25,bg:C.am,z:66}),
 (t,d)=>{if(t<1.64)tag('Masz ciągnik?',430,330,t,{s:.06,z:72,r:-.02});else tag('Stoi w stodole!',620,330,t,{s:1.71,z:72,bg:C.am,r:.02})},
 (t,d)=>{tag('Twoje województwo',360,320,t,{s:2.75,z:62});tag('Nowe przetargi',740,452,t,{s:3.97,z:62,bg:C.am,r:.03})},
 (t,d)=>tag('Wyślij to komuś, kto ma pług',540,855,t,{s:.2,z:58,c:C.p,r:0})];
const PZ=[0,.045,.05,0,.06,.05,.045];
function f3(t,im){const r=OS_.find(x=>x.id=='m11');CAPS=CAPS3||(CAPS3=words2(r));G=X;TQ=[];X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.imageSmoothingQuality='high';let i=0;while(i<6&&t>=SC3[i+1]-1e-6)i++;const d=SC3[i+1]-SC3[i],k=t-SC3[i],inn=u(k,0,.14),z=(i&&inn<1?1.13-.13*eo(inn):1)*(1+PZ[i]*eio(k/d*.5+.25)*1);
 G.save();G.translate(540,980);G.scale(z,z);G.translate(-540,-980);G.drawImage(im,0,0,W,H);G.restore();flakes(t,i==1?34:80,3);if(i&&inn<1)R(0,0,W,H,A('#FFE9C9',.35*(1-inn)**2));post(t);UI3[i](k,d);TQ.forEach(f=>f());caps({cap:CAPS},t);logo(96,104,58);T('kvora',136,115,34,{c:C.w,st:6,stc:A(C.nt,.5)})}
let CAPS3=null;
window.f3d=async a=>{const o=[];for(const [t,src] of a){const im=new Image();im.src='data:image/jpeg;base64,'+src;await im.decode();f3(t,im);o.push(cv.toDataURL('image/jpeg',.93).slice(23))}return o};
