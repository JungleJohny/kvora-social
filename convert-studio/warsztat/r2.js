
// ───────── 7. Formularz
reel('formularz','Funky Energy Loop',2.6,[
{d:3.8,bg:C.lil,f(t){H(t,['Chciał tylko','*zapytać o cenę.'],350,{s:124,ac:C.ink,t:0});
 const F=['Imię i nazwisko *','E-mail *','Telefon *','NIP *','Stanowisko *','Wielkość firmy *','Skąd o nas wiesz? *','Budżet *','Faks'];const sc=io(P(t,1.3,3.4))*720;
 phone(210,640,660,1200,(w,h)=>{sv(()=>{g.translate(0,-sc);T(50,170,54,'Kontakt');F.forEach((x,i)=>{const a=-.3+i*.24,k=eo(P(t,a,a+.3));if(k<=0)return;if(a>0)cue(a,'pop');sv(()=>{g.globalAlpha=k;T(50,250+i*158,32,x,{w:600,f:PS,c:i==8?C.red:C.ink});rr(50,270+i*158,w-100,84,18,'#F5F3EC','#CFCBBE',3)})});rr(50,1720,w-100,110,55,'#C9C6BC')})});
 pop(t,2.7,540,1500,()=>{rr(-330,-80,660,160,80,C.red);T(0,24,68,'Zamknij kartę',{c:'#fff',a:'center'})},'thud')}},
{d:3.7,bg:C.red,dk:1,f(t){H(t,['Każde pole','*kogoś zniechęca.'],350,{s:116,c:'#fff',ac:C.navy,t:.1});
 const X=[180,360,540,720,900];X.forEach((x,i)=>{pop(t,.3+i*.1,x,760,()=>{rr(-72,-46,144,92,22,'#fff');T(0,14,40,'pole '+(i+1),{a:'center'})},'tick')});
 for(let i=0;i<5;i++){const w=780-i*150;rr(540-w/2,870+i*130,w,96,24,'rgba(255,255,255,'+(.95-i*.15)+')');const n=[9,7,5,3,2][i],k=P(t,.6+i*.35,.9+i*.35);for(let j=0;j<n;j++){const q=bk(P(t,.6+i*.35+j*.02,.9+i*.35+j*.02));if(q>0)at(540+(j-(n-1)/2)*Math.min(74,w/(n+1)),918+i*130,q,0,()=>{g.beginPath();g.arc(0,-14,12,0,7);g.fillStyle=C.ink;g.fill();g.beginPath();g.arc(0,22,21,Math.PI,0);g.fill()})}if(k>0)cue(.6+i*.35,'card')}
 small(t,2.3,540,1590,'schemat poglądowy',{a:'center',c:'#FFD9D6',s:32})}},
{d:3.9,bg:C.teal,f(t){H(t,['Zostaw trzy.','*Resztę dopytasz.'],350,{s:118,c:'#fff',ac:C.navy,t:.1});card(110,680,860,820,50);
 [['Imię','Anna'],['Telefon albo e-mail','anna@firma.pl'],['W czym pomóc?','Wycena strony dla hotelu']].forEach(([a,b],i)=>{const s=.4+i*.5;const y=750+i*190;T(170,y+30,40,a,{w:600,f:PS});rr(170,y+50,740,104,22,'#F5F3EC',t>s?C.teal:'#CFCBBE',4);const n=Math.floor(b.length*P(t,s,s+.45));T(200,y+118,44,b.slice(0,n),{w:500,f:PS});if(n)cue(s,'pencil')});
 const ok=t>2.45;rr(170,1340,740,116,58,ok?C.gr:C.navy);T(540,1415,52,ok?'Dziękujemy ✓':'Wyślij',{c:'#fff',a:'center'});if(ok)cue(2.45,'click');cur(L(900,620,io(P(t,1.7,2.35))),L(1700,1400,io(P(t,1.7,2.35))),P(t,2.35,2.8))}},
END('Robimy strony, z których','klienci naprawdę piszą.')]);

// ───────── 8. Klient pyta AI
reel('pytaai','Beat One',2.6,[
{d:3.5,bg:C.navy,dk:1,f(t){dots('rgba(255,255,255,.05)',t);H(t,['Klient nie szuka.','*Klient pyta AI.'],350,{s:116,c:'#fff',on:C.navy,t:0});
 const q='Poleć dobrą firmę od klimatyzacji w Krakowie';const n=Math.floor(q.length*P(t,.1,2.0));sv(()=>{g.shadowColor=C.teal;g.shadowBlur=60;rr(80,860,920,330,54,C.d2,C.teal,5)});const s=q.slice(0,n),c=s.length>24?24:s.length;const a=q.slice(0,24).lastIndexOf(' ');const l1=s.slice(0,a),l2=s.slice(a+1);T(140,965,60,l1,{c:'#fff',w:500});T(140,1045,60,l2,{c:'#fff',w:500,m:800});const lw=l2?Math.min(800,mw(60,l2,500)):mw(60,l1,500);if(t%.6<.35)rr(148+lw,l2?996:916,7,62,3,C.teal);for(let i=0;i<7;i++)cue(.15+i*.27,'pencil');
 const k=P(t,2.2,2.7);at(920,1115,1-.15*Math.sin(Math.PI*k),0,()=>{g.beginPath();g.arc(0,0,46,0,7);g.fillStyle=C.teal;g.fill();T(0,20,56,'↑',{a:'center',c:C.navy})});cue(2.3,'click')}},
{d:3.9,bg:C.pap,f(t){H(t,['AI podaje trzy firmy.','*Ciebie nie ma.'],350,{s:112,ac:C.red,t:.1});
 ['Firma A','Firma B','Firma C'].forEach((x,i)=>pop(t,.5+i*.3,540,760+i*190,()=>{card(-430,-80,860,160,32);g.beginPath();g.arc(-350,0,46,0,7);g.fillStyle=[C.teal,C.yel,C.cor][i];g.fill();T(-350,18,50,''+(i+1),{a:'center'});T(-270,2,54,x);T(-270,48,32,['opisane usługi, cennik, opinie','miasta i zakres w tekście','odpowiedzi na częste pytania'][i],{w:500,f:PS,c:C.mut})},'card'));
 pop(t,1.8,540,1360,()=>{sv(()=>{g.setLineDash([26,18]);g.lineDashOffset=-t*60;rr(-430,-90,860,180,32,null,C.red,7)});T(0,22,60,'Twoja firma?',{a:'center',c:C.red})},'thud');small(t,2.2,540,1545,'przykład poglądowy',{a:'center',s:32})}},
{d:4.4,bg:C.teal,f(t){H(t,['Co AI umie','*przeczytać?'],350,{s:130,c:'#fff',ac:C.navy,t:.1});
 [['Usługi i miasta w tekście','nie na grafice i nie w PDF-ie'],['Konkretne odpowiedzi','ile kosztuje, ile trwa, dla kogo'],['Dane strukturalne','opis firmy dla maszyn'],].forEach(([a,b],i)=>{const s=.6+i*.6,k=eo(P(t,s,s+.35));if(k<=0)return;cue(s,'card');sv(()=>{g.translate(0,(1-k)*300);g.globalAlpha=k;card(80,680+i*270,920,230,36);chk(170,795+i*270,50,P(t,s+.25,s+.5));T(260,785+i*270,54,a,{m:690});T(260,845+i*270,38,b,{w:500,f:PS,c:C.mut})})})}},
END('Budujemy strony czytelne','dla ludzi i dla AI.')]);

// ───────── 9. Koszyk
reel('koszyk','Downtown Boogie',3.0,[
{d:4.1,bg:C.yel,f(t){H(t,['Miał już kartę','*w ręku.'],350,{s:132,ac:C.ink,t:0});
 const a=P(t,1.2,1.5),b=P(t,1.75,2.05);const tot=89+(t>1.2?19.99:0)+(t>1.75?7.5:0);const shx=(t>1.2&&t<1.4)||(t>1.75&&t<1.95)?Math.sin(t*110)*9:0;
 sv(()=>{g.translate(shx,0);card(110,640,860,860,44);T(170,740,58,'Koszyk');rr(170,785,150,150,24,C.mint);T(245,890,88,'🎧',{a:'center'});T(350,850,46,'Słuchawki');T(350,900,34,'1 szt.',{w:500,f:PS,c:C.mut});T(910,870,46,'89,00 zł',{a:'right'});
 if(a>0)sv(()=>{g.globalAlpha=a;T(170,1030,42,'+ dostawa',{w:600,f:PS,c:C.red});T(910,1030,46,'19,99 zł',{a:'right',c:C.red})});if(b>0)sv(()=>{g.globalAlpha=b;T(170,1105,42,'+ opłata za płatność',{w:600,f:PS,c:C.red});T(910,1105,46,'7,50 zł',{a:'right',c:C.red})});
 rr(170,1150,740,4,2,'#E5E2D8');T(170,1240,50,'Razem');T(910,1245,74,tot.toFixed(2).replace('.',',')+' zł',{a:'right',c:t>1.2?C.red:C.ink});rr(170,1315,740,124,62,C.teal);T(540,1395,54,'Zapłać',{c:'#fff',a:'center'})});cue(1.2,'thud');cue(1.75,'thud');
 const k=io(P(t,.2,1.1)),o=ei(P(t,2.4,3.0));cur(L(980,600,k)+o*620,L(1720,1390,k)-o*500);if(t>2.4)cue(2.4,'swish');pop(t,3.0,540,1590,()=>{T(0,0,58,'…i zamknął kartę.',{a:'center'})},null)}},
{d:3.7,bg:C.navy,dk:1,f(t){H(t,['Powód numer jeden:','*koszty na końcu'],350,{s:106,c:'#fff',on:C.navy,t:.1});
 const k=eo(P(t,.5,1.7));cue(.5,'swish');cue(1.6,'thud');T(540,960,360,Math.round(40*k)+'%',{c:C.teal,a:'center'});for(let i=0;i<10;i++){const q=bk(P(t,.6+i*.07,.9+i*.07));if(q>0)at(135+i*90,1130,q,0,()=>{const c=i<4?C.teal:'#343B58';g.strokeStyle=c;g.lineWidth=9;g.lineJoin='round';g.beginPath();g.moveTo(-34,-32);g.lineTo(-20,-32);g.lineTo(-8,14);g.lineTo(26,14);g.lineTo(34,-18);g.lineTo(-16,-18);g.stroke();g.beginPath();g.arc(-4,32,7,0,7);g.arc(22,32,7,0,7);g.fillStyle=c;g.fill()})}
 small(t,1.2,540,1260,'porzuca zakup przez dostawę, podatki i opłaty',{a:'center',c:'#fff',s:42});small(t,1.5,540,1325,'Baymard Institute, kupujący w USA,',{a:'center',s:30,c:'#A9B0C6'});small(t,1.5,540,1366,'bez osób, które tylko oglądały',{a:'center',s:30,c:'#A9B0C6'})}},
{d:3.9,bg:C.mint,f(t){H(t,['Pokaż koszt','*od razu.'],350,{s:134,t:.1});card(170,660,740,860,44);rr(210,700,660,380,30,C.mint);T(540,970,220,'🎧',{a:'center'});T(220,1165,54,'Słuchawki');T(860,1165,58,'89,00 zł',{a:'right'});
 pop(t,.7,540,1245,()=>{rr(-320,-48,640,96,48,C.yel);T(0,16,42,'🚚 dostawa 19,99 zł · jutro',{a:'center',w:600,f:PS,m:600})},'chime');pop(t,1.4,540,1410,()=>{rr(-320,-62,640,124,62,C.teal);T(0,19,52,'Razem 108,99 zł',{c:'#fff',a:'center'})},'pop');chk(880,690,64,P(t,2,2.3));cue(2,'tick')}},
END('Projektujemy sklepy, w których','klient dochodzi do końca.')]);

// ───────── 10. Muzeum
function palace(y,n,lit){const c=n?'#2A3160':'#F6EBD0',d=n?'#1E2450':'#E3D2A8',ro=n?'#3B2A4A':'#B4553F',win=(x,yy,w,h,i)=>{g.fillStyle=lit>rnd(i)?'#FFD877':(n?'#141A3E':'#7FA6B8');g.beginPath();g.roundRect(x,yy,w,h,[w/2,w/2,4,4]);g.fill()};
 g.fillStyle=n?'#16204A':'#8CC48F';g.fillRect(-300,y,W+600,1500);g.fillStyle=ro;g.beginPath();g.moveTo(90,y-330);g.lineTo(150,y-420);g.lineTo(930,y-420);g.lineTo(990,y-330);g.fill();g.fillStyle=c;g.fillRect(110,y-330,860,330);g.fillStyle=d;g.fillRect(100,y-340,880,18);g.fillRect(100,y-175,880,10);
 for(let i=0;i<9;i++){if(i==4)continue;win(142+i*92,y-300,48,96,i);win(142+i*92,y-140,48,100,i+20)}
 [[60,1],[900,1]].forEach(([x])=>{g.fillStyle=c;g.fillRect(x,y-460,120,460);g.fillStyle=ro;g.beginPath();g.moveTo(x-14,y-460);g.quadraticCurveTo(x+60,y-500,x+60,y-590);g.quadraticCurveTo(x+60,y-500,x+134,y-460);g.fill();win(x+36,y-410,48,90,x);win(x+36,y-270,48,90,x+1);win(x+36,y-130,48,90,x+2)});
 g.fillStyle=c;g.fillRect(430,y-400,220,400);g.fillStyle=d;g.beginPath();g.moveTo(410,y-400);g.lineTo(540,y-500);g.lineTo(670,y-400);g.fill();for(let i=0;i<4;i++){g.fillStyle=d;g.fillRect(442+i*58,y-390,22,390)}g.fillStyle=n?'#0F1430':'#6B4A35';g.beginPath();g.roundRect(508,y-140,64,140,[32,32,0,0]);g.fill()}
reel('muzeum','Take the Sting Out - Jazz Fi',2.7,[
{d:3.9,bg:'#CBE8F5',f(t){H(t,['Pałac, który','*sam odpowiada'],350,{s:130,ac:C.ink,t:0});for(let i=0;i<4;i++){const x=(i*340+t*40)%1400-150;g.fillStyle='rgba(255,255,255,.85)';g.beginPath();g.arc(x,640+i%2*70,44,0,7);g.arc(x+50,620+i%2*70,58,0,7);g.arc(x+108,642+i%2*70,42,0,7);g.fill()}palace(1480,0,0);
 [['Ile kosztuje bilet?',300,790,.35],['Do której otwarte?',770,900,.95],['Jak dojechać?',330,1010,1.55]].forEach(([x,X,Y,a],i)=>pop(t,a,X,Y+Math.sin(t*3+i)*6,()=>{const w=mw(48,x,600,PS)+80;sh(()=>rr(-w/2,-56,w,112,56,C.wh));T(0,17,48,x,{a:'center',w:600,f:PS})}))}},
{d:4.0,bg:'#101746',dk:1,f(t){for(let i=0;i<50;i++){g.beginPath();g.arc(rnd(i)*W,rnd(i+50)*1000,2+rnd(i)*2,0,7);g.fillStyle='rgba(255,255,255,.6)';g.fill()}H(t,['Czat AI na stronie','*także w nocy'],350,{s:112,c:'#fff',on:C.navy,t:.1});palace(1700,1,P(t,.3,2)*1.1);
 pop(t,.6,540,860,()=>{card(-420,-260,840,520,44);g.beginPath();g.arc(-340,-180,42,0,7);g.fillStyle=C.teal;g.fill();T(-340,-164,44,'✦',{a:'center',c:'#fff'});T(-275,-165,46,'Asystent muzeum');[['🎟️','Bilety'],['🕙','Godziny'],['🚗','Dojazd']].forEach(([e,x],i)=>{const k=eo(P(t,1+i*.4,1.3+i*.4));if(k<=0)return;cue(1+i*.4,'pop');rr(-370,-100+i*112,740*k,92,24,C.mint);if(k>.6){T(-335,-36+i*112,48,e);T(-255,-38+i*112,46,x,{w:600,f:PS});chk(325,-54+i*112,28,P(t,1.4+i*.4,1.6+i*.4))}})})}},
{d:3.9,bg:C.pap,f(t){H(t,['I dla każdego','*WCAG 2.2 AA'],350,{s:128,ac:C.ink,t:.1});const hi=t>1.9,z=L(1,1.42,io(P(t,.7,1.3)));if(hi)cue(1.9,'click');cue(.7,'swish');sh(()=>rr(80,680,920,640,44,hi?'#000':'#fff'));sv(()=>{g.beginPath();g.rect(80,680,920,640);g.clip();T(140,800,62*z,'Zwiedzanie',{c:hi?'#FFEB3B':C.ink});T(140,800+92*z,40*z,'Kup bilet i zaplanuj',{w:500,f:PS,c:hi?'#fff':C.mut});T(140,800+148*z,40*z,'wizytę w pałacu.',{w:500,f:PS,c:hi?'#fff':C.mut})});rr(140,1140,440,116,20,hi?'#FFEB3B':C.teal);T(360,1216,48,'Kup bilet',{a:'center',c:hi?'#000':'#fff'});const f=P(t,2.6,2.8);if(f>0){cue(2.6,'tick');rr(124,1124,472,148,30,null,hi?'#fff':C.ink,9*f)}
 [['A+',.7,'tekst'],['Aa',1.9,'kontrast'],['Tab',2.6,'klawiatura']].forEach(([a,s,b],i)=>{const on=t>s;rr(110+i*300,1380,260,150,34,on?C.teal:'#E4E1D7');T(240+i*300,1450,58,a,{a:'center',c:on?'#fff':C.ink});T(240+i*300,1500,32,b,{a:'center',w:500,f:PS,c:on?'#fff':C.mut})})}},
END('Muzeum Zamoyskich w Kozłówce.','Serwis i czat AI: Convert Studio','Zobacz inne realizacje na stronie')]);

// ───────── 11. Klucze agenta
const key=(x,y,s,r,c)=>at(x,y,s,r,()=>{g.strokeStyle=c;g.lineWidth=20;g.lineCap='round';g.beginPath();g.arc(0,0,40,0,7);g.moveTo(0,40);g.lineTo(0,190);g.moveTo(0,150);g.lineTo(36,150);g.moveTo(0,186);g.lineTo(46,186);g.stroke()});
reel('klucze','Motions',2.4,[
{d:3.4,bg:C.yel,f(t){H(t,['Dałbyś stażyście','klucze','*do wszystkiego?'],340,{s:122,ac:C.ink,t:0});const sw=Math.sin(t*3.4)*.16;g.strokeStyle=C.ink;g.lineWidth=24;g.beginPath();g.arc(540,960,130,0,7);g.stroke();
 [['Bank',C.red],['Poczta',C.teal],['Klienci',C.cor],['Faktury',C.ink],['Sklep','#6D5AE6']].forEach(([n,c],i)=>{const k=eo(P(t,-.1+i*.12,.35+i*.12));const r=(i-2)*-.37+sw*(.5+.12*i);if(k<=0)return;cue(Math.max(0,i*.12),'tick');sv(()=>{g.translate(540,960);g.rotate(r);g.globalAlpha=k;key(0,175,1.3,0,c);sv(()=>{g.translate(0,490);g.rotate(-r);rr(-92,-36,184,72,36,c);T(0,13,38,n,{a:'center',c:c==C.yel?C.ink:'#fff',w:600,f:PS})})})})}},
{d:4.0,bg:C.navy,dk:1,f(t){dots('rgba(255,255,255,.05)',t);H(t,['Agent AI też','*nie powinien ich mieć'],350,{s:104,c:'#fff',on:C.navy,t:.1});const k=eo(P(t,.6,1.6));cue(1.5,'thud');
 g.lineWidth=70;g.strokeStyle='#262D4A';g.beginPath();g.arc(540,980,270,0,7);g.stroke();g.strokeStyle=C.cor;g.lineCap='butt';g.beginPath();g.arc(540,980,270,-1.571,-1.571+6.283*.25*k);g.stroke();T(540,1035,190,Math.round(25*k)+'%',{a:'center',c:'#fff'});small(t,1.1,540,1395,'naruszeń bezpieczeństwa w firmach do 2028 r.',{a:'center',c:'#fff',s:42});small(t,1.25,540,1455,'będzie skutkiem nadużycia agentów AI',{a:'center',c:'#fff',s:42});small(t,1.5,540,1520,'prognoza Gartnera, październik 2026',{a:'center',s:32,c:'#A9B0C6'})}},
{d:4.4,bg:C.teal,f(t){H(t,['Trzy proste','*uprawnienia'],350,{s:130,c:'#fff',ac:C.navy,t:.1});
 [['Czyta','potrzebne dokumenty','TAK',C.gr,1],['Wysyła','po akceptacji człowieka','PYTA','#D98A00',.99],['Kasuje','nic i nigdy','NIE',C.red,0]].forEach(([a,b,c,co,v],i)=>{const s=.5+i*.55,k=bk(P(t,s,s+.35)),y=790+i*270;if(k<=0)return;cue(s,'card');at(540,y,k,0,()=>{card(-460,-115,920,230,36);T(-400,0,68,a);T(-400,58,38,b,{w:500,f:PS,c:C.mut});const q=io(P(t,s+.35,s+.65));rr(150,-55,250,110,55,q>.5?co:'#D9D6CC');g.beginPath();g.arc(L(205,L(205,345,v),q),0,42,0,7);g.fillStyle='#fff';g.fill();T(v>.6?228:310,14,38,c,{a:'center',c:'#fff',w:700,m:120})});cue(s+.4,'click')})}},
END('Wdrażamy agentów AI','z jasnymi granicami.')]);

// ───────── 12. Zanim podpiszesz
reel('umowa','Groovin',2.0,[
{d:3.3,bg:C.cor,f(t){at(540,1180,1,-.04,()=>{card(-380,-470,760,960,14);T(-310,-360,54,'Umowa');T(-310,-305,34,'wykonanie systemu',{w:500,f:PS,c:C.mut});for(let i=0;i<9;i++)rr(-310,-240+i*50,[620,580,600,480,620,560,610,590,380][i],16,8,'#E3E0D6');rr(-310,350,560,4,2,C.ink);T(-310,400,30,'podpis',{w:500,f:PS,c:C.mut});const k=P(t,-.1,1.35);g.strokeStyle='#2440C8';g.lineWidth=9;g.lineCap='round';g.lineJoin='round';g.beginPath();let px=0,py=0;for(let i=0;i<=60*k;i++){const u=i/60;px=-290+u*330;py=320-Math.sin(u*22)*38*(1-u*.4)-u*20;i?g.lineTo(px,py):g.moveTo(px,py)}g.stroke();const b=eo(P(t,1.4,1.7));at(px+b*150,py-b*160,1,.6,()=>{rr(-15,-330,30,290,10,C.navy);g.beginPath();g.moveTo(-15,-42);g.lineTo(0,0);g.lineTo(15,-42);g.fillStyle=C.yel;g.fill()})});cue(.1,'pencil');cue(.6,'pencil');cue(1.0,'pencil');
 H(t,['Stop.','*Zanim podpiszesz'],350,{s:124,c:'#fff',ac:C.navy,t:0});pop(t,1.4,540,1160,()=>{rr(-330,-95,660,190,95,C.navy);T(0,28,80,'3 pytania',{c:'#fff',a:'center'})},'thud')}},
...[['1','Czyj będzie kod','po zapłacie?','Prawa do kodu mają być Twoje,|zapisane w umowie.',C.yel],['2','Kto naprawdę','będzie go pisał?','Poznaj osoby, które robią projekt,|nie tylko handlowca.',C.lil],['3','A jak coś padnie','po odbiorze?','Gwarancja na piśmie:|jak długo i co obejmuje.',C.mint]].map(([n,a,b,c,bg],j)=>({d:2.9,bg,f(t){T(1010,1560,900,n,{a:'right',c:'rgba(20,27,46,.08)'});H(t,[a,'*'+b],420,{s:122,ac:C.ink,t:.08});
 pop(t,.7,540,1010,()=>{card(-450,-190,900,380,44);chk(-450+110,0,60,P(t,.95,1.2));c.split('|').forEach((x,i)=>T(-240,-8+i*66,46,x,{w:500,f:PS,m:650}))},'card');cue(1,'tick');for(let i=0;i<3;i++)rr(72+i*110,1330,90,14,7,i<=j?C.ink:'rgba(20,27,46,.18)')}})),
END('Nas też o to zapytaj.','Odpowiemy na wszystkie trzy.')]);

// ───────── 13. Pierwszy proces
reel('pierwszy','Advertime',2.2,[
{d:3.4,bg:C.teal,f(t){const B=['Faktury','Maile','Oferty','Raporty','Umowy','Rekrutacja','Magazyn','Telefony','Reklamacje','Grafik','Zamówienia','Windykacja'];
 B.forEach((x,i)=>{const a=-.35+i*.17,k=P(t,a,a+.42);if(k<=0)return;const row=Math.floor(i/3),c=i%3,Y=1520-row*165,y=L(-200,Y,k<1?k*k:1);if(a>0)cue(a+.4,'card');at(210+c*330,y,1,k<1?(1-k)*(rnd(i)-.5):0,()=>{sh(()=>rr(-155,-72,310,144,28,[C.yel,C.wh,C.cor,C.lil][(i+row)%4]));T(0,15,44,x,{a:'center',m:270})})});
 H(t,['AI we wszystkim','naraz?','*Nie.'],350,{s:112,c:'#fff',ac:C.navy,t:0});}},
{d:5.0,bg:C.pap,f(t){H(t,['Przesiej procesy','*trzema pytaniami'],350,{s:112,t:.1});
 [['Powtarza się co tydzień?',6],['Ma jasne zasady?',3],['Łatwo sprawdzić wynik?',1]].forEach(([q,n],i)=>{const s=.5+i*1.15,y=720+i*275,k=eo(P(t,s,s+.35));if(k<=0)return;cue(s,'swish');rr(80,y,920*k,120,34,C.ink);if(k>.7)T(130,y+77,50,q,{c:'#fff',m:800});const m=[9,6,3][i];for(let j=0;j<m;j++){const a=s+.35,e=bk(P(t,a+j*.03,a+.25+j*.03)),dr=j>=n?ei(P(t,a+.5,a+1.0)):0;if(e<=0)continue;at(540+(j-(m-1)/2)*98+dr*(rnd(j)-.5)*300,y+190+dr*1500,e*(1-dr*.5),dr*3,()=>{rr(-38,-38,76,76,18,j<n?C.teal:C.cor)})}cue(s+.4,'pop')})}},
{d:3.6,bg:C.navy,dk:1,f(t){dots('rgba(255,255,255,.05)',t);H(t,['Zostaje jeden.','*Od niego zacznij.'],350,{s:122,c:'#fff',on:C.navy,t:.1});pop(t,.6,540,960,()=>{const p=1+.02*Math.sin(t*5);at(0,0,p,0,()=>{sv(()=>{g.shadowColor=C.teal;g.shadowBlur=90;rr(-380,-170,760,340,50,C.teal)});T(-310,30,130,'🧾');T(-130,0,62,'Faktury',{c:C.navy});T(-130,72,62,'przychodzące',{c:C.navy,m:470})})},'chime');['co tydzień','jasne zasady','łatwo sprawdzić'].forEach((x,i)=>pop(t,1.2+i*.3,220+i*320,1270,()=>{rr(-148,-46,296,92,46,null,C.teal,4);T(0,14,36,x,{a:'center',c:'#fff',w:600,f:PS})},'tick'));small(t,2.3,540,1430,'przykład, u Ciebie może wyjść inny',{a:'center',s:34,c:'#A9B0C6'})}},
END('Znajdziemy Twój pierwszy','proces do automatyzacji.')]);
