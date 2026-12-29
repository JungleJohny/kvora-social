// wezwanie „napisz kvora”: q0 pytanie, q1 „Napisz w komentarzu: Kvora.”, q2 obietnica
K.cta=(t,d,p,q)=>{const q1=q[1]||{a:d*.45,b:d*.7},q2=q[2]||{a:d*.72,b:d},v=p.v||0,tx='kvora',s=q1.a+(q1.b-q1.a)*.35,w=Math.max(.45,(q1.b-q1.a)*.5),n=Math.floor(cl((t-s)/w)*tx.length+.001),sent=u(t,s+w+.12,.2),r=u(t,q2.a,.34);
if(v==1)room(t);else if(v==2)rays(t);else town(t);
lay(1,()=>{if(v!=2)ground();glow(540,1000,620,C.am,.4);hero(235,1425,1.86,t,{m:t>q1.a?'h':'o',look:[1,-.7],r:[84,-196+Math.sin(t*9)*12]});robot(810,1255+Math.sin(t*3)*10,1.25,t,{look:[-.5,t>q2.a?-.5:-.9],r:Math.sin(t*2.4)*.04})});
// nagłówek
rec('big',.02);onTop(()=>{const k=bk(u(t+.12,0,.3));at(540,312,.9+.1*k,-.012,()=>{const z=74,ls=wrapw(p.t||'Bezpłatny dostęp do wyszukiwarki przetargów',z,700),h=ls.length*z*1.12+52;R(-460+9,-h/2+12,920,h,A(C.nt,.45),40);R(-460,-h/2,920,h,C.am,40);ls.forEach((l,i)=>T(l,0,-h/2+z*.98+14+i*z*1.12,z,{al:'center',c:C.ink,max:860}))},1)});
// pole komentarza
rec('slide',.12);onTop(()=>{const k=eo(u(t,.12,.34)),bz=sent>0&&sent<1?1+.05*Math.sin(sent*3.14):1;at(540,618+(1-k)*300,bz,Math.sin(t*1.5)*.005,()=>{R(-460+10,-134+13,920,268,A(C.nt,.42),40);R(-460,-134,920,268,C.w,40);T('Twój komentarz',-404,-70,44,{c:C.mu});O(-368,36,46,'#F5A623');E('👷',-368,38,56);R(-300,-34,560,136,'#F0E8FA',30);
const a=tx.slice(0,n);T(a,-262,64,92,{c:C.p});if(!sent&&Math.floor(t*3)%2)R(-256+(n?MW(a,92):0),-6,8,82,C.p);if(!n&&t<s)T('napisz…',-240,56,60,{c:A(C.mu,.55)});
const g=bk(u(t,q1.a-.1,.3));at(354,34,(.9+.1*g)*(sent>0&&sent<1?.86:1),0,()=>{O(0,0,64,sent?C.tl:C.p);P([[-24,-30],[34,0],[-24,30],[-12,0]],C.w)})},cl(k*3))});
for(let i=0;i<tx.length;i++)rec('row',s+i*w/tx.length);rec('fly',s+w+.12);
// odpowiedź od Kvory
rec('chime',q2.a);onTop(()=>{if(r<=0)return;at(540,846,.8+.2*bk(r),.008,()=>{const m=p.o||'Cześć! Oto Twój link 👋';R(-460+10,-78+12,920,156,A(C.nt,.4),40);R(-460,-78,920,156,'#FFF0CF',40);O(-366,0,54,C.p);logo(-366,0,70,C.am,C.p);T('Kvora',-286,-20,42,{c:C.p});T(m,-286,42,56,{c:C.ink,max:700});O(412,-36,15,C.rd)},cl(r*5))})};
