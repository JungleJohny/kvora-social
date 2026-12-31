
// ───────── 1. KSeF od 1 stycznia
reel('ksef','Backbeat',1.7,[
{d:2.9,bg:C.yel,f(t){const k=eo(P(t,0,.45));const r=-.1+.05*Math.sin(t*1.7);
 at(540,L(1500,1090,k),1,r,()=>{card(-330,-430,660,860,16);T(-270,-325,58,'FAKTURA');T(-270,-270,32,'nr 01/01/2027',{w:500,f:PM,c:C.mut});rr(140,-385,130,130,10,'#E9E6DC');['Usługa montażu','Dojazd','Materiały'].forEach((x,i)=>{T(-270,-150+i*86,34,x,{w:500,f:PS});T(270,-150+i*86,34,['2 400,00','180,00','960,00'][i],{w:500,f:PM,a:'right'});rr(-270,-126+i*86,540,3,1,'#E5E2D8')});T(-270,170,38,'Do zapłaty');T(270,170,46,'4 354,20 zł',{a:'right'});T(-270,390,28,'faktura.docx',{w:500,f:PM,c:C.mut});
  const s=P(t,.75,.95);if(s>0){cue(.85,'stamp');at(20,40,L(2.4,1,eo(s)),-.2,()=>{g.globalAlpha=s;rr(-300,-88,600,176,20,null,C.red,14);T(0,36,104,'ODPADA',{c:C.red,a:'center'})})}});
 H(t,['Faktura z Worda?','*Od stycznia już nie.'],350,{s:106,ac:C.ink,t:.02,gap:.05})}},
{d:3.3,bg:C.teal,f(t){H(t,['KSeF obejmuje też','*najmniejsze firmy'],350,{s:106,c:'#fff',ac:C.navy,t:.15});
 const x=540,y=1010;pop(t,.7,x,y,()=>{card(-400,-250,800,500,44);T(0,-150,40,'dotychczasowy limit',{a:'center',w:500,f:PS,c:C.mut});T(0,10,150,'10 000 zł',{a:'center'});T(0,90,42,'faktur brutto miesięcznie',{a:'center',w:500,f:PS})});
 const s=eo(P(t,1.45,1.75));if(s>0){cue(1.45,'marker');g.strokeStyle=C.red;g.lineWidth=22;g.lineCap='round';g.beginPath();g.moveTo(200,1040);g.lineTo(200+680*s,1040-90*s);g.stroke()}
 pop(t,1.95,540,1370,()=>{const w=mw(56,'zniknął 1 stycznia 2027')+80;rr(-w/2,-62,w,124,62,C.navy);T(0,20,56,'zniknął 1 stycznia 2027',{c:'#fff',a:'center'})},'thud')}},
{d:3.5,bg:C.pap,f(t){H(t,['Kary dopiero','od 2028.','*Obowiązek już teraz.'],340,{s:112,t:.12});
 const y=1080,k=eo(P(t,.7,1.5));rr(110,y-9,860,18,9,'#DDDACF');rr(110,y-9,860*k,18,9,C.teal);
 [['2026','okres przejściowy',150],['2027','KSeF dla wszystkich*',540],['2028','kary',930]].forEach(([a,b,x],i)=>pop(t,.75+i*.3,x,y,()=>{g.beginPath();g.arc(0,0,i==1?46:32,0,7);g.fillStyle=[C.mut,C.teal,C.red][i];g.fill();T(0,-80,i==1?92:64,a,{a:'center'});T(0,110,34,b,{a:'center',w:600,f:PS,c:C.ink,m:i==1?400:250})}));
 const q=.5+.5*Math.sin(t*6);g.beginPath();g.arc(540,y,62+22*q,0,7);g.strokeStyle=`rgba(65,183,174,${.6*(1-q)*P(t,1.3,1.6)})`;g.lineWidth=10;g.stroke();
 small(t,1.6,540,1370,'* wyjątki określa ustawa o VAT',{a:'center',s:34})}},
{d:4.1,bg:C.navy,dk:1,f(t){dots('rgba(255,255,255,.05)',t);H(t,['Nie przepisuj','dwa razy.','*Połącz systemy.'],340,{s:112,c:'#fff',on:C.navy,t:.12});
 const N=[['🛠️','Twój system','zlecenie, sklep, CRM',760],['🏛️','KSeF','wysyłka i numer',1070],['📒','Księgowość','gotowy zapis',1380]];
 for(let i=0;i<2;i++){const a=N[i][3]+88,b=N[i+1][3]-88;rr(533,a,14,b-a,7,'#2A3150');const k=((t-1.4)*1.3+i*.5)%1;if(t>1.5){const yy=L(a,b,io(cl(k)));at(540,yy,1,0,()=>{sv(()=>{g.shadowColor=C.teal;g.shadowBlur=40;rr(-34,-24,68,48,10,C.teal)});T(0,11,28,'e-F',{a:'center',c:C.navy})})}}
 N.forEach(([e,a,b,y],i)=>pop(t,.7+i*.28,540,y,()=>{rr(-370,-92,740,184,34,C.d2,'#3A4268',3);T(-320,26,78,e);T(-190,-8,54,a,{c:'#fff'});T(-190,48,36,b,{w:500,f:PS,c:'#A9B0C6'});chk(305,0,36,P(t,1.7+i*.35,2+i*.35))},'pop'));[1.7,2.05,2.4].forEach(x=>cue(x,'tick'))}},
END('Łączymy firmowe systemy','z KSeF i księgowością.')]);

// ───────── 2. 23:41
reel('agent2341','Patron Saint of Heists',1.9,[
{d:3.0,bg:'#0C1030',dk:1,f(t){for(let i=0;i<60;i++){g.beginPath();g.arc(rnd(i)*W,rnd(i+99)*1300,1.5+rnd(i+7)*2.5,0,7);g.fillStyle=`rgba(255,255,255,${.25+.5*Math.abs(Math.sin(t*2+i))})`;g.fill()}
 g.beginPath();g.arc(880,300,85,0,7);g.fillStyle='#FFE9B0';g.fill();g.beginPath();g.arc(915,278,76,0,7);g.fillStyle='#0C1030';g.fill();
 H(t,['23:41.','Klient pisze.','*Ty śpisz.'],360,{s:128,c:'#fff',on:C.navy,t:0,gap:.09});
 const b=t%1.1<.45?Math.sin(t*90)*.018:0;at(540,1330,1,b,()=>{phone(-290,-420,580,1600,(w,h)=>{g.fillStyle='#131A44';g.fillRect(0,0,w,h);T(w/2,270,150,t%1<.5?'23:41':'23 41',{c:'#fff',a:'center'});T(w/2,325,34,'poniedziałek, 4 stycznia',{c:'#A9B0E0',a:'center',w:500,f:PS})})});
 pop(t,.45,540,1330,()=>{card(-400,-100,800,210,36);env(-310,0,110,C.mint);T(-225,-30,42,'Nowe zapytanie');T(-225,22,36,'„Potrzebuję 120 sztuk',{w:500,f:PS});T(-225,68,36,'na piątek. Ile to wyjdzie?”',{w:500,f:PS})},'buzz')}},
{d:4.3,bg:C.navy,dk:1,f(t){dots('rgba(255,255,255,.05)',t);H(t,['Agent AI','*nie śpi.'],350,{s:138,c:'#fff',on:C.navy,t:.1});
 win(90,660,900,840,'Agent ofertowy · 23:42',{dk:1,f:()=>{[['Czyta maila','120 szt., termin: piątek'],['Sprawdza magazyn','na stanie: 340 szt.'],['Liczy cenę','cennik klienta, rabat 5%'],['Przygotowuje ofertę','PDF gotowy']].forEach(([a,b],i)=>{const s=.55+i*.72,k=eo(P(t,s,s+.3)),y=60+i*172;if(k<=0)return;cue(s,'tick');sv(()=>{g.globalAlpha=k;g.translate((1-k)*60,0);rr(40,y-10,820,148,24,C.d2);T(150,y+56,48,a,{c:'#fff'});T(150,y+104,34,b,{w:500,f:PS,c:'#A9B0C6'})});const q=P(t,s+.25,s+.6);g.beginPath();g.arc(92,y+62,30,-1.57,-1.57+6.28*q);g.strokeStyle=C.teal;g.lineWidth=9;g.stroke();chk(92,y+62,32,P(t,s+.55,s+.75))})}});
 small(t,.6,540,1570,'dane przykładowe',{a:'center',s:32})}},
{d:3.9,bg:'#FFE1B8',f(t){const k=eo(P(t,0,1.2));const gr=g.createLinearGradient(0,0,0,Hh);gr.addColorStop(0,'#BFE6E2');gr.addColorStop(1,'#FFD9A0');fill(gr);g.beginPath();g.arc(540,L(2300,1750,k),560,0,7);g.fillStyle='#FFC24A';g.fill();
 H(t,['7:30.','Oferta czeka.','*Ty tylko klikasz.'],360,{s:118,ac:C.ink,t:.1});
 card(130,820,820,560,44);T(190,920,52,'Oferta dla klienta');T(190,975,34,'120 szt. · dostawa w czwartek',{w:500,f:PS,c:C.mut});for(let i=0;i<3;i++)rr(190,1025+i*46,[640,560,420][i],18,9,'#E7E4DA');
 const c=P(t,2.0,2.5),ok=t>2.15;if(ok)cue(2.15,'click');rr(190,1200,L(420,700,eo(P(t,2.15,2.5))),120,60,ok?C.gr:C.teal);T(ok?240:260,1278,50,ok?'Wysłano do klienta ✓':'Akceptuj',{c:'#fff'});if(!ok){T(690,1278,46,'Popraw',{c:C.mut,w:500})}
 cur(L(940,470,io(P(t,.9,1.95))),L(1640,1270,io(P(t,.9,1.95))),c)}},
END('Agent przygotowuje.','Decyzja zostaje po Twojej stronie.')]);

// ───────── 3. Policz do trzech
reel('trzysekundy','Limit 70',1.4,[
{d:3.7,bg:C.wh,f(t){H(t,['Otwierasz stronę.','*Policz do trzech.'],350,{s:106,ac:C.navy,t:0,gap:.05});
 phone(250,640,580,1160,(w,h)=>{rr(40,90,w-80,64,32,'#EFEDE6');T(w/2,133,30,'twoja-firma.pl',{a:'center',w:500,f:PS,c:C.mut});rr(0,176,w*cl(.12+.5*(1-Math.exp(-t*.5))),8,4,C.teal);
  const s=.5+.5*Math.sin(t*5);g.globalAlpha=.55+.4*s;rr(40,230,w-80,300,24,'#E9E6DD');rr(40,570,w-160,38,12,'#E9E6DD');rr(40,630,w-240,38,12,'#E9E6DD');rr(40,710,w-80,210,24,'#E9E6DD');g.globalAlpha=1;
  at(w/2,380,1,t*5,()=>{g.beginPath();g.arc(0,0,52,0,4.4);g.strokeStyle=C.ink;g.lineWidth=13;g.lineCap='round';g.stroke()})});
 [0,1,2].forEach(i=>{const a=.45+i*1,k=P(t,a,a+.9);if(k>0&&k<1){cue(a,'thud');at(540,1330,L(1.9,1,eo(cl(k*3))),0,()=>{g.globalAlpha=cl(k*8)*(1-ei(k));g.lineWidth=26;g.strokeStyle='#fff';ft(520);g.textAlign='center';g.strokeText(i+1,0,180);T(0,180,520,''+(i+1),{a:'center',c:[C.teal,'#F2A21B',C.red][i]})})}})}},
{d:4.0,bg:C.red,dk:1,f(t){H(t,['I właśnie','*połowa wyszła.'],350,{s:124,c:'#fff',ac:C.navy,t:.1});
 const x0=165,y0=650;let n=0;for(let i=0;i<100;i++){const x=x0+(i%10)*83.5,y=y0+Math.floor(i/10)*64,o=[...Array(100).keys()];const r=(i*37)%100,go=r<53,a=1+r*.022,k=go?ei(P(t,a,a+.6)):0;if(go&&t>a)n++;at(x+k*(rnd(i)-.5)*900,y+k*1500,1,k*6,()=>{g.beginPath();g.arc(0,-13,12,0,7);g.fillStyle=go&&t>a?'#FFC9C4':'#fff';g.fill();g.beginPath();g.arc(0,20,20,Math.PI,0);g.fill()})}
 for(let i=0;i<6;i++)cue(1+i*.2,'pencil');T(540,1430,180,n+'%',{c:'#fff',a:'center'});
 small(t,1.1,540,1492,'wizyt mobilnych przepada, gdy strona ładuje się ponad 3 s',{a:'center',c:'#fff',s:34});small(t,1.2,540,1536,'Google, 2016',{a:'center',c:'#FFD9D6',s:28})}},
{d:4.3,bg:C.pap,f(t){H(t,['Winne są zwykle','*trzy rzeczy'],350,{s:112,t:.1});
 [['🖼️','Za ciężkie zdjęcia','8 MB zamiast 200 KB'],['🧩','Za dużo wtyczek','każda coś dociąga'],['🐌','Wolny serwer','odpowiada z opóźnieniem']].forEach(([e,a,b],i)=>{const s=.6+i*.65,k=eo(P(t,s,s+.35));if(k<=0)return;cue(s,'card');sv(()=>{g.translate((1-k)*W,0);card(72,650+i*290,936,250,36);T(120,810+i*290,110,e);T(290,765+i*290,60,a);T(290,830+i*290,40,b,{w:500,f:PS,c:C.mut});});chk(925,775+i*290,38,P(t,s+.9,s+1.1))});small(t,2.6,540,1590,'Wszystkie trzy da się naprawić.',{a:'center',s:44,c:C.ink})}},
END('Sprawdź swoją stronę','na telefonie, bez wi-fi.')]);

// ───────── 4. cennik_final_v7
const PL=['cennik.xlsx','cennik_nowy.xlsx','cennik_final.xlsx','cennik_final2.xlsx','cennik_poprawiony.xlsx','cennik_final_OK.xlsx','cennik_OSTATECZNY.xlsx','cennik_final_v7.xlsx','cennik_ten_dobry.xlsx','cennik_NIE_RUSZAĆ.xlsx','kopia_cennik.xlsx','cennik_final_final.xlsx'];
const xl=(x,y,n,s=1,r=0)=>at(x,y,s,r,()=>{card(-215,-66,430,132,22);rr(-190,-42,76,84,12,C.gr);T(-152,18,46,'X',{c:'#fff',a:'center'});T(-94,12,32,n,{w:600,f:PS,m:290})});
reel('cennik','Busybody',2.2,[
{d:3.7,bg:'#CFE3F5',f(t){PL.forEach((n,i)=>{const a=.0+i*.15,k=P(t,a-.05,a+.25);if(k<=0)return;cue(Math.max(0,a),'pop');xl([290,790][i%2]+(rnd(i)-.5)*70,770+Math.floor(i/2)*150+(rnd(i+5)-.5)*24,n,bk(k)*1.06,(rnd(i+2)-.5)*.12)});
 H(t,['Który cennik','*jest ten dobry?'],350,{s:124,ac:C.ink,t:0});
 cur(L(200,820,io(P(t,1.9,2.6)))-L(0,480,io(P(t,2.7,3.4))),L(900,1520,io(P(t,1.9,2.6)))-L(0,420,io(P(t,2.7,3.4))))}},
{d:3.2,bg:C.cor,f(t){H(t,['A potem','przychodzi to:'],350,{s:128,c:'#fff',t:.08});
 pop(t,.6,540,950,()=>{card(-430,-240,860,520,44);env(-330,-140,120,C.yel);T(-240,-150,46,'Klient');T(-240,-100,34,'Re: oferta',{w:500,f:PS,c:C.mut});T(-370,20,56,'„Kolega z firmy obok');T(-370,95,56,'dostał od Was');T(-370,170,56,'niższą cenę.”')},'buzz');
 pop(t,1.7,540,1400,()=>{rr(-360,-75,720,150,75,C.navy);T(0,22,64,'Bo miał inny plik.',{c:'#fff',a:'center'})},'thud')}},
{d:4.6,bg:C.navy,dk:1,f(t){dots('rgba(255,255,255,.05)',t);H(t,['Jedno miejsce.','*Jedna cena.'],350,{s:128,c:'#fff',on:C.navy,t:.1});
 const v=t>2.3?'129,00 zł':'119,00 zł';PL.slice(0,8).forEach((n,i)=>{const k=ei(P(t,.25+i*.06,.9+i*.06));if(k<1)xl(L([260,820][i%2],540,k),L(760+Math.floor(i/2)*190,840,k),n,1-k*.95,k*2)});
 pop(t,1.0,540,840,()=>{sv(()=>{g.shadowColor=C.teal;g.shadowBlur=70;rr(-380,-130,760,260,40,C.teal)});T(-320,-38,44,'Cennik',{c:C.navy});T(-320,70,96,v,{c:C.navy});T(320,-38,34,'aktualny',{c:C.navy,a:'right',w:600,f:PS});cue(2.3,'click')},'chime');
 [['Handlowiec',220],['Sklep',540],['Oferta PDF',860]].forEach(([a,x],i)=>{const s=1.4+i*.15;const e=eo(P(t,s,s+.3));g.strokeStyle='#3A4268';g.lineWidth=8;g.beginPath();g.moveTo(540,980);g.lineTo(L(540,x,e),L(980,1190,e));g.stroke();const pk=P(t,2.35,2.75);if(pk>0&&pk<1){g.beginPath();g.arc(L(540,x,pk),L(980,1190,pk),16,0,7);g.fillStyle=C.yel;g.fill()}
  pop(t,s+.15,x,1290,()=>{rr(-145,-100,290,220,30,C.d2,t>2.75?C.teal:'#3A4268',5);T(0,-30,38,a,{c:'#fff',a:'center'});T(0,60,52,t>2.75?'129 zł':'119 zł',{c:t>2.75?C.teal:'#A9B0C6',a:'center'})})});cue(2.75,'tick');small(t,2.9,540,1510,'Zmieniasz raz. Widać wszędzie.',{a:'center',c:'#fff',s:46})}},
END('Budujemy systemy,','które kończą erę „final_v7”.')]);

// ───────── 5. AI skłamie
const bub=(x,y,w,h,me,ls,c)=>{rr(x,y,w,h,40,c||(me?C.teal:'#fff'));ls.forEach((l,i)=>T(x+44,y+72+i*62,48,l,{w:500,f:PS,c:me?'#fff':C.ink}))};
reel('halucynacja','A Good Bass for Gambling',2.6,[
{d:3.7,bg:C.lil,f(t){H(t,['AI skłamie Ci','*z uśmiechem.'],350,{s:128,ac:C.ink,t:0});
 card(80,660,920,860,50,'#ECE9FF');pop(t,.35,540,800,()=>sv(()=>{g.translate(-540,-800);bub(300,735,640,130,1,['Ile mam dni na zwrot?'])}));
 if(t>.8&&t<1.5){rr(140,920,190,110,50,'#fff');for(let i=0;i<3;i++){g.beginPath();g.arc(190+i*45,975+Math.sin(t*12+i)*10,11,0,7);g.fillStyle=C.mut;g.fill()}}
 pop(t,1.5,480,1060,()=>sv(()=>{g.translate(-480,-1060);bub(140,920,720,260,0,['Oczywiście! 😊','Ma Pan 30 dni','na zwrot towaru.'])}));
 pop(t,2.3,540,1340,()=>{T(0,0,44,'Brzmi pewnie. Skąd to wzięło?',{a:'center',c:C.ink,w:500})},null)}},
{d:3.6,bg:C.pap,f(t){H(t,['A w regulaminie','*jest 14.'],350,{s:120,ac:C.red,t:.1});const k=io(P(t,.5,1.2));
 at(540,1090,L(.86,1.06,k),L(-.05,0,k),()=>{card(-400,-440,800,880,16);T(-330,-330,56,'Regulamin sklepu');for(let i=0;i<3;i++)rr(-330,-270+i*48,[620,560,600][i],20,8,'#DEDBD1');T(-330,-50,44,'§ 4. Zwroty');const m=eo(P(t,1.2,1.7));if(m>0){cue(1.2,'marker');rr(-340,-15,680*m,74,8,'#FFE27A')}T(-330,38,42,'Klient ma 14 dni na zwrot',{w:500,f:PS});for(let i=0;i<4;i++)rr(-330,100+i*48,[600,640,480,560][i],20,8,'#DEDBD1');T(-330,390,30,'przykład',{w:500,f:PS,c:C.mut})});
 pop(t,1.9,800,1400,()=>{at(0,0,1,-.08,()=>{card(-220,-75,440,150,30);T(-170,20,56,'30 dni');});crs(150,0,56,1)},'thud')}},
{d:4.7,bg:C.navy,dk:1,f(t){dots('rgba(255,255,255,.05)',t);H(t,['Dobre wdrożenie:','*źródło albo człowiek'],350,{s:104,c:'#fff',on:C.navy,t:.1});
 pop(t,.7,540,850,()=>{sv(()=>{g.translate(-540,-850);rr(90,680,900,340,44,C.d2,C.teal,5);T(150,765,40,'Pytanie, na które jest odpowiedź',{w:500,f:PS,c:'#A9B0C6'});T(150,860,72,'„14 dni.”',{c:'#fff'});rr(150,905,560,72,36,C.teal);T(185,954,36,'źródło: Regulamin, § 4',{w:600,f:PS,c:C.navy})})});chk(905,770,44,P(t,1.2,1.5));cue(1.2,'tick');
 pop(t,2.0,540,1250,()=>{sv(()=>{g.translate(-540,-1250);rr(90,1080,900,340,44,C.d2,C.yel,5);T(150,1165,40,'Pytanie, na które jej nie ma',{w:500,f:PS,c:'#A9B0C6'});T(150,1260,72,'„Nie wiem.”',{c:'#fff'});rr(150,1305,620,72,36,C.yel);T(185,1354,36,'przekazuję pracownikowi →',{w:600,f:PS,c:C.navy})})})}},
END('Wdrażamy AI, które','odpowiada z Waszych dokumentów.')]);

// ───────── 6. 15 minut
reel('kwadrans','Driving Concern',1.6,[
{d:3.3,bg:C.cor,f(t){H(t,['15 minut dziennie','*na przepisywanie'],350,{s:110,c:'#fff',ac:C.navy,t:0,gap:.05});
 const k=eo(P(t,.1,2.2));at(540,1130,1,0,()=>{sh(()=>{g.beginPath();g.arc(0,0,400,0,7);g.fillStyle='#fff';g.fill()},70,30);g.beginPath();g.moveTo(0,0);g.arc(0,0,355,-1.571,-1.571+1.571*k);g.closePath();g.fillStyle=C.yel;g.fill();for(let i=0;i<60;i++){sv(()=>{g.rotate(i*Math.PI/30);rr(-(i%5?3:7),-375,i%5?6:14,i%5?24:50,4,C.ink)})}sv(()=>{g.rotate(-.9);rr(-14,-190,28,210,14,C.ink)});sv(()=>{g.rotate(1.571*k);rr(-9,-320,18,350,9,C.red)});g.beginPath();g.arc(0,0,28,0,7);g.fillStyle=C.ink;g.fill();T(150,-110,80,Math.round(15*k)+' min',{c:C.ink,a:'center'})});for(let i=0;i<8;i++)cue(.1+i*.22,'tick');
 small(t,1.2,540,1620,'z maila do Excela, z Excela do systemu…',{a:'center',c:'#fff',s:44})}},
{d:3.9,bg:C.pap,f(t){H(t,['Niewiele?','*Policzmy.'],350,{s:138,t:.08});
 [['15 min','dziennie'],['× 5','osób'],['× 21','dni roboczych']].forEach(([a,b],i)=>pop(t,.5+i*.4,540,730+i*190,()=>{card(-380,-80,760,160,34);T(-320,34,100,a);T(320,24,48,b,{a:'right',w:500,f:PS,c:C.mut})},'card'));
 pop(t,1.8,540,1390,()=>{rr(-430,-140,860,280,48,C.navy);T(-370,55,170,'= '+Math.round(26*eo(P(t,1.85,2.6)))+' h',{c:C.teal});T(370,-10,46,'co',{a:'right',c:'#fff',w:500});T(370,50,46,'miesiąc',{a:'right',c:'#fff',w:500})},'thud')}},
{d:3.2,bg:C.yel,f(t){H(t,['To ponad','trzy dni pracy.','*Co miesiąc.'],340,{s:118,ac:C.ink,t:.08});card(110,760,860,760,40);T(170,850,46,'Kalendarz');['Pn','Wt','Śr','Cz','Pt'].forEach((d,i)=>T(235+i*152,930,36,d,{a:'center',w:600,f:PS,c:C.mut}));
 for(let i=0;i<20;i++){const x=170+(i%5)*152,y=960+Math.floor(i/5)*134;rr(x,y,130,112,18,'#EFEDE6');const a=.8+i*.28,k=i<3?1:i==3?.28:0;if(k&&t>a){const e=eo(P(t,a,a+.25));cue(a,'stamp');sv(()=>{g.beginPath();g.roundRect(x,y,130,112,18);g.clip();g.fillStyle=C.red;g.fillRect(x,y,130*k*e,112)})}T(x+65,y+70,44,''+(i+1),{a:'center',w:500,c:k==1&&t>a?'#fff':C.ink})}}},
{d:3.5,bg:C.navy,dk:1,f(t){dots('rgba(255,255,255,.05)',t);H(t,['A dane mogą','*przechodzić same.'],350,{s:112,c:'#fff',on:C.navy,t:.08});
 [['✉️','Mail',300,820],['⚙️','System',780,820]].forEach(([e,a,x,y],i)=>pop(t,.4+i*.15,x,y,()=>{rr(-190,-150,380,300,40,C.d2,'#3A4268',4);T(0,20,110,e,{a:'center'});T(0,105,48,a,{a:'center',c:'#fff'})}));
 ['Kowalski, Kraków','120 szt.','termin: piątek','cena: 4 354,20'].forEach((x,i)=>{const s=1+i*.35,k=io(P(t,s,s+.7)),y=1090+i*112;if(t<s-.2)return;cue(s,'swish');rr(L(90,500,k),y,490,90,22,k>.95?C.teal:'#fff');T(L(125,535,k),y+59,42,x,{w:600,f:PS,c:C.ink});chk(L(90,500,k)+440,y+45,26,P(t,s+.7,s+.9),C.navy)})}},
END('Pokaż nam, co przepisujecie.','Powiemy, co da się zautomatyzować.')]);
