import json,re,hashlib,os
P=json.load(open('plan0.json'));OSJ={o['id']:o for o in json.load(open('os.json'))}
R={r['id']:r['at'] for r in json.load(open('../sty/dane.json'))};N={x[0]:x for x in json.load(open('../sty/n3names.json'))}
at={i:(N[i][1] if i in N else R[i]) for i in OSJ if i in R}
at.update({'2612':'2026-12-26 17:00','1801':'2026-12-26 20:00','2101':'2026-12-27 14:00','x1':'2026-12-27 18:00','2812':'2026-12-28 17:00','1401':'2026-12-29 17:00','2501':'2026-12-29 20:00','3012':'2026-12-30 17:00','0201':'2027-01-02 17:00','x2':'2027-01-03 18:00','x3':'2027-01-08 07:30','1101':'2027-01-11 17:00','1301':'2027-01-13 17:00','x4':'2027-01-15 07:30','x5':'2027-01-22 07:30','2701':'2027-01-27 17:00','2801':'2027-01-28 17:00','x6':'2027-01-29 07:30'})
at['p06']='2027-01-14 17:00'
BY={v:k for k,v in at.items()}
AS='Kvora to Twój prywatny asystent AI do przetargów.';LK='Plan za 0 zł, 3 analizy w miesiącu: https://kvora.pl';AI='🎙️ Lektor: głos AI'
SEND=['Wyślij to komuś, kto składa oferty. 👇','Zapisz na następny przetarg i wyślij wspólnikowi. 👇','Kto w Twojej firmie powinien to zobaczyć? Wyślij mu to. 👇']
SRC='Źródła, stan na 22.12.2026, ceny netto: '
OV={
'k01':'Ile płacisz za samo szukanie przetargów?\n\nOferent: 2000 zł za rok, ma też zlecenia prywatne.\nBiznes Polska: 1900 zł za rok, ma też ogłoszenia z prasy.\nKvora: plan za 0 zł i 3 analizy AI w miesiącu.\n\n'+SRC+'oferent.com.pl, biznes-polska.pl, kvora.pl/cennik',
'k02':'Mimira, Minerva czy Kvora?\n\nMimira: wycena indywidualna, możesz pracować z ekspertem.\nMinerva: cena na zapytanie, ma rynki zagraniczne.\nKvora: konto od ręki i plan za 0 zł.\n\nWszystkie trzy analizują dokumentację.\n\n'+SRC+'mimira.eu, useminerva.com, kvora.pl/cennik',
'k03':'Oferent: 20 dni testu, potem od 900 zł za kwartał. W cenie masz też zlecenia prywatne.\nKvora: plan darmowy bez limitu czasu, 3 analizy w miesiącu.\n\n'+SRC+'oferent.com.pl, kvora.pl/cennik',
'k04':'Postanowienie na 2027: nie płacę za samo szukanie przetargów. Ogłoszenia są jawne, tylko rozrzucone po wielu stronach.\n\nJakie jest Twoje postanowienie dla firmy? 👇',
'k05':'Oferent: zlecenia prywatne, duże archiwum i 2000 zł za rok.\nKvora: zamówienia publiczne, asystent AI do SWZ i plan za 0 zł.\n\nCzego szukasz częściej? 👇\n\n'+SRC+'oferent.com.pl, kvora.pl/cennik',
'k06':'Trzy lata po 2000 zł w Oferencie to 6000 zł. Masz tam za to zlecenia prywatne i archiwum.\nTrzy lata planu darmowego w Kvorze to 0 zł, z limitem 3 analiz w miesiącu.\n\n'+SRC+'oferent.com.pl, kvora.pl/cennik',
'k07':'Minerva: rynki zagraniczne i integracje, cena na zapytanie, rozliczenie w kredytach.\nKvora: konto od ręki, plan za 0 zł i 3 analizy w miesiącu.\n\nStartujesz w Polsce czy za granicą? 👇\n\n'+SRC+'useminerva.com, kvora.pl/cennik',
'k08':'Trzy pytania do każdego serwisu z przetargami: ile kosztuje rok, czy umowa sama się przedłuża i czy AI czyta dokumentację.\n\nZadaj je każdemu. Nam też.',
'k09':'Mimira: ekspert może poprowadzić przetarg za Ciebie, wycena jest indywidualna.\nKvora: robisz to sam, z asystentem AI, od planu za 0 zł.\n\nWolisz sam czy z ekspertem? 👇\n\n'+SRC+'mimira.eu, kvora.pl/cennik',
'k10':'Oferent: 2000 zł za rok, zlecenia prywatne.\nBiznes Polska: 1900 zł za rok, ogłoszenia z prasy.\nMimira: wycena indywidualna, ekspert.\nMinerva: cena na zapytanie, zagranica.\nKvora: plan za 0 zł, 3 analizy w miesiącu.\n\nZapisz, zanim kupisz.\n\n'+SRC+'cenniki tych firm',
'k11':'Biznes Polska: baza za 1900 zł za rok, z ogłoszeniami z prasy. Plan z analizą AI od 529 zł miesięcznie, z wyższymi limitami niż nasz darmowy.\nKvora: 0 zł i 3 analizy w miesiącu.\n\nIle ofert składasz w roku? 👇\n\n'+SRC+'biznes-polska.pl, biznes-polska.ai, kvora.pl/cennik',
'k13':'Nie lubisz „zostaw numer, oddzwonimy”? W Kvorze cennik jest na stronie, a pierwszy plan kosztuje 0 zł.\n\n'+SRC+'mimira.eu, useminerva.com, kvora.pl/cennik',
'k14':'Zlecenia prywatne: Oferent. Praca z ekspertem: Mimira. Zagranica: Minerva. Start za 0 zł: Kvora.\n\nTo nasza ocena, a Kvora to nasz produkt. Ty co wybierasz? 👇',
'p13':'Sprawdziłem 8 aplikacji do pracy z przetargami. Patrzę na 3 rzeczy: czy czyta dokumenty, czy pilnuje terminów i czy pokazuje źródło.\n\nRobimy Kvorę, więc sprawdź nas tak samo. O co Ty pytasz? 👇',
'p14':'Sprawdziłem 8 aplikacji do przetargów i każdej zadałem to samo pytanie: kto przeczyta za mnie 120 stron SWZ?\n\nRobimy Kvorę, więc nie wierz na słowo. Zadaj to pytanie i nam. 👇',
'p09':'Najgorsza w ofercie jest pusta strona. Kvora przygotuje projekt oferty na podstawie dokumentacji, a Ty go sprawdzasz, poprawiasz i podpisujesz.\n\nProjekty ofert są w płatnych planach.',
'x1':'120 stron dokumentacji. Jeden wieczór. Brzmi znajomo? 😅\n\nKvora czyta SWZ i wypisuje wadium, terminy, warunki i kary, z cytatami. Ty decydujesz, czy startować.',
's01':'Francja, 2014. Nowe pociągi okazały się za szerokie i trzeba było przerobić około 1300 peronów.\n\nW przetargu też najpierw sprawdź wymiary, potem licz cenę. Jaki wymiar Cię kiedyś zaskoczył? 👇',
's02':'Japonia, 2005. Miała iść na sprzedaż 1 akcja za 610 000 jenów. Poszło 610 000 akcji po 1 jenie.\n\nJaka literówka kosztowała Cię najwięcej? 👇',
's03':'Jeden brakujący przecinek w przepisie i ugoda na 5 mln dolarów z kierowcami mleczarni.\n\nWyślij to komuś, kto pisze umowy. 👇',
's04':'Ariane 5, 1996. Oprogramowanie skopiowano ze starszej rakiety. Lot trwał około 40 sekund.\n\nKopiujesz starą ofertę? Sprawdź datę, nazwę urzędu i zakres. Co Ci kiedyś zostało po poprzednim kliencie? 👇',
's05':'Szwecja, 1628. Próbę stabilności przerwano, bo okręt za mocno się przechylał. A potem i tak wypłynął.\n\nWidziałeś kiedyś projekt, o którym wszyscy wiedzieli, że zatonie? 👇',
's06':'Berlin. Lotnisko miało ruszyć w 2011 roku, otwarto je w 2020. Jedną z głównych przyczyn były problemy z ochroną przeciwpożarową.\n\nJakie było Twoje największe opóźnienie na budowie? 👇',
}
used={};
def intro(t):
    t=re.split(r'\n\n(?:Więcej: |Teraz za darmo: |Za darmo: |Załóż konto: |Start za 0 zł: |Sprawdź swoją branżę: |Sprawdź, za ile wygrywają inni: )?https://kvora\.pl',t)[0];return re.sub(r'\n\n#.*$','',t).strip()
def tags(t):return re.findall(r'#\w+',t)
def build(i,p,k):
    t=p['text'];b=OV.get(i) or intro(t);h=tags(t)[:5]
    if i[0]=='v' or i in('3012','1301','2701'):parts=[b.replace(' A, B czy C? Napisz w komentarzu, dlaczego.',''),'A, B czy C? Napisz w komentarzu i dodaj jedno zdanie, dlaczego. 👇',AS]
    elif i[0]=='s':parts=[b,AS+' Czyta dokumentację i wypisuje terminy, warunki i kary.']
    elif i[0]=='e' or i in('2612','1801','2101','2812','1401','2501','0201','1101','2801'):parts=[b,SEND[k%3],AS]
    elif i in('x2','x5','x6','x4','x3'):parts=[b,{'x2':'Załóż konto: https://kvora.pl','x3':LK,'x4':'Sprawdź, za ile wygrywają inni: https://kvora.pl','x5':'Sprawdź swoją branżę: https://kvora.pl','x6':'Wszystkie plany: https://kvora.pl/cennik'}[i]]
    else:parts=[b]+([] if 'asystent' in b.lower() else [AS])+[LK]
    if i[0]=='k':parts=[b,(AS[:-1]+': https://kvora.pl') if 'analizy w miesiącu' in b or i in('k02',) else AS+'\n'+LK]
    if i=='1101':parts=[b,AS]
    return '\n\n'.join(parts+[AI,' '.join(h)])
def info(p,text,media=None,cover=None,ai=False):
    d={'autoPublish':True,'draft':False,'media':media or p['media'],'providers':[{'network':q['network']} for q in p['providers']],'publicationDate':p['publicationDate'],'text':text}
    if p.get('mediaAltText') and any(p['mediaAltText']):d['mediaAltText']=p['mediaAltText']
    c=cover if cover is not None else p.get('videoCoverMilliseconds')
    if c is not None:d['videoCoverMilliseconds']=c
    n=[q['network'] for q in p['providers']]
    if 'facebook' in n:d['facebookData']={k:v for k,v in p['facebookData'].items() if k in('type','title')}
    if 'instagram' in n:d['instagramData']={**{k:v for k,v in p['instagramData'].items() if k in('type','showReelOnFeed','collaborators','carouselTags')},**({'isAiGenerated':True} if ai else {})}
    if 'tiktok' in n:d['tiktokData']={**{k:v for k,v in p['tiktokData'].items() if k!='photoCoverIndex' or v},'commercialContentOwnBrand':True,**({'isAigc':True} if ai else {})}
    if 'youtube' in n:d['youtubeData']={k:v for k,v in p['youtubeData'].items() if k in('title','type','privacy','tags','category','madeForKids')}
    if 'linkedin' in n:d['linkedinData']={**p['linkedinData'],'type':'post'}
    return d
BASE='https://raw.githubusercontent.com/JungleJohny/kvora-social/main/'
NAMES={i:n for i,n in json.load(open('../sty/names.json'))}
W=[];k=0
for p in P:
    d=p['publicationDate']['dateTime'][:16].replace('T',' ');vid=any('.mp4' in str(m) for m in p['media']);n=[q['network'] for q in p['providers']]
    if vid and d in BY and n!=['facebook']:
        i=BY[d];f=f'rolki/nowe/{d[5:7]}-{d[8:10]}-{d[11:13]}-{i}.mp4';used[i]=f
        if n==['linkedin']:
            t=p['text'].replace('Obecnie wszystkie funkcje są bezpłatne: https://kvora.pl','Plan darmowy obejmuje 3 analizy w miesiącu: https://kvora.pl');t=re.sub(r'\n\n(#\S+)',r'\n\n'+AI+r'\n\n\1',t,count=1)
        else:t=build(i,p,k);k+=1
        s0=OSJ[i]['s'][0] if i in OSJ else None;cv=1000 if not s0 else round(1000*s0['d']*(.8 if s0['k'] in('num','cal','coins','env','chart','podium','pile','phone','tabs','list','apps') else .5));W.append((i+('L' if n==['linkedin'] else ''),p,info(p,t,[BASE+f],cv,True)))
    elif vid and n!=['facebook']:   # historie i stare hooki: tylko tekst
        t=p['text'].replace('Za darmo: https://kvora.pl',LK).replace(' #Netflix','').replace(' #Pepsi','');t=re.sub(r'\n\n(#\S+)',r'\n\n'+AI+r'\n\n\1',t,count=1)
        q=info(p,t,None,None,True)
        if 'youtubeData' in q:q['youtubeData']['tags']=[x for x in q['youtubeData'].get('tags',[]) if x.lower() not in('netflix','pepsi')]
        W.append(('h'+d[5:13].replace(' ','_'),p,q))
    elif p['id']==478449683:W.append(('wadium',p,info(p,p['text'].replace('zamiast pieniędzy można użyć m.in. gwarancji bankowej lub ubezpieczeniowej, jeśli dopuszcza ją SWZ,','formę wybiera wykonawca: pieniądze, gwarancja bankowa, gwarancja ubezpieczeniowa albo poręczenie z listy w art. 97 ust. 7 Prawa zamówień publicznych,'))))
    elif p['id'] in(481160109,481161192):
        t=p['text'].replace('Biznes Polska AI, plan z analizą AI: 726 zł i większe limity.','Biznes Polska AI, plan z analizą AI: 726 zł miesięcznie (są też warianty od 529 zł), bezpłatny test i dużo wyższe limity.') if p['id']==481160109 else p['text'];W.append(('bp'+str(p['id'])[-3:],p,info(p,t)))
json.dump({'used':used},open('uzyte.json','w'));print(len(W),len(used),[i for i in at if i not in used and i in OSJ])
os.makedirs('/home/claude/work/re2/inf',exist_ok=True);IX=[]
for n,p,d in W:
    s=json.dumps(d,ensure_ascii=False,indent=1);s+=' '*max(0,2300-len(s));f=f'/home/claude/work/re2/inf/{n}.json';open(f,'w').write(s);IX.append([n,p['id'],p['uuid'],hashlib.sha256(s.encode()).hexdigest(),d['publicationDate']['dateTime'][5:16]])
json.dump(IX,open('ix.json','w'))
if __name__=='__main__':
    import sys
    for n,p,d in W:
        if n in sys.argv[1:]:print('##',n,'\n'+d['text'],'\n')
