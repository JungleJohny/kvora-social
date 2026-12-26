import json
T={
'n01':['8 firm chciało zrobić jedną drogę.','Najdroższa oferta?','Prawie 14 milionów.','Wygrała firma, która dała niecałe 11.','Ta sama droga.','Te same dokumenty.','Prawie 3 miliony różnicy.','Zanim wpiszesz swoją cenę, sprawdź, za ile wygrywali inni.','Kvora, Twój prywatny asystent AI do przetargów,','ma te ceny w jednym miejscu.','Kvora.pl.'],
'n02':['Ile kosztuje rok sprzątania basenu?','No, zgadnij.','100 tysięcy?','200?','526 tysięcy złotych.','Tyle zapłaci ośrodek sportu w Czechowicach-Dziedzicach.','Chętne były tylko 3 firmy.','Masz firmę sprzątającą?','Kvora, Twój prywatny asystent AI, pokaże Ci, które przetargi na sprzątanie są dziś otwarte.','Kvora.pl.'],
'n03':['7 firm złożyło ofertę na jedną ulicę.','4 odpadły.','I nie dlatego, że ktoś był tańszy.','Ich oferty zostały odrzucone.','Cała praca do kosza.','Boli,','prawda?','Dlatego zanim policzysz cenę, sprawdź, za co urząd może Cię odrzucić.','Kvora, Twój prywatny asystent AI do przetargów, wypisze Ci warunki z całej dokumentacji.','Kvora.pl.'],
'n04':['Alejki w krakowskim parku.','Jedna firma chce za nie milion 200 tysięcy.','Inna milion 850.','To nie literówka.','To oferty z jednego przetargu.','Jak zwycięzca zszedł tak nisko?','Poproś urząd o jego ofertę i sprawdź.','To legalne.','I uczy więcej niż niejedno szkolenie.','Zapisz to na następny przetarg i wyślij wspólnikowi.'],
'n05':['Wawel szukał firmy przewozowej.','Do dzieł sztuki.','Służba Więzienna szukała kogoś, kto poprowadzi 60 kursów zawodowych.','Siedlce szukały opieki dla bezdomnych zwierząt.','Dalej myślisz, że przetargi są tylko dla budowlanki?','Kvora, Twój prywatny asystent AI, pokaże Ci, czego urzędy szukają w Twojej branży.','Kvora.pl.'],
'n06':['Jesteś elektrykiem?','To pytanie do Ciebie.','Kto robił instalację w szkole obok?','A oświetlenie na Twojej ulicy?','Jakaś firma wygrała przetarg i dostała to zlecenie.','Może stąd.','A może z drugiego końca Polski.','Następnym razem możesz to być Ty.','Kvora, Twój prywatny asystent AI, pokaże Ci przetargi z Twojego województwa.','Kvora.pl.'],
'n07':['Robisz strony, programy albo sieci?','I czekasz na klientów z polecenia?','Urzędy, szkoły i szpitale też kupują informatykę.','I nie pytają, kogo znasz.','Pytają, czy spełniasz warunki i za ile to zrobisz.','To chyba uczciwy układ?','Kvora, Twój prywatny asystent AI do przetargów, znajdzie ogłoszenie i przeczyta te warunki za Ciebie.','Kvora.pl.'],
'n08':['Gotujesz dla ludzi?','Szkoły, przedszkola i szpitale też zlecają obiady.','Dzień w dzień, przez cały rok.','To klient, który nie odwołuje stolika.','Sprawdź, czy ktoś w Twojej okolicy właśnie szuka takiej firmy jak Twoja.','Kvora,','Twój prywatny asystent AI do przetargów,','pokaże Ci otwarte ogłoszenia i przypomni o terminie.','Kvora.pl.'],
'n09':['Dwie ekipy. Jeden szef.','Zero czasu na papiery.','W dzień budowa. Wieczorem wyceny.','A przetarg?','Może kiedyś.','Znasz to?','To poznaj Kvorę.','To Twój prywatny asystent AI do przetargów.','Szuka ogłoszeń, czyta dokumentację i pilnuje terminów.','Ty mówisz tylko: startujemy.','Albo: odpuszczamy.','Wyślij to szefowi, który robi wszystko sam.'],
'n10':['Piątek, 15:30.','Szef pisze:','jest fajny przetarg, rzucisz okiem?','Otwierasz.','180 stron.','Termin w poniedziałek rano.','Weekend skończył się, zanim się zaczął.','Następnym razem daj to do przeczytania Kvorze,','asystentowi AI do przetargów.','Wypisze terminy, warunki i kary.','Z cytatami.','A Ty idź do domu.','Kvora.pl.'],
'n11':['Są 3 zdania, których nienawidzi każdy kosztorysant.','Pierwsze:','rzuć jakąś cenę z głowy.','Drugie:','dokumentacja właśnie się zmieniła.','Trzecie:','termin jest dzisiaj.','Które słyszysz najczęściej?','Śmiało, napisz w komentarzu.','I nie licz w ciemno.','Ceny z podobnych przetargów ma Kvora,','Twój prywatny asystent AI.','Kvora.pl.'],
'n12':['Kto w Twoim województwie wygrywa przetargi?','I za ile?','Napisz w komentarzu tylko 2 rzeczy.','Branżę i województwo.','Wybierzemy jedną odpowiedź i pokażemy prawdziwe wyniki.','Ceny, liczbę ofert i kto wygrał.','Bez zgadywania,','wszystko z oficjalnych ogłoszeń.','Kvora to Twój prywatny asystent AI do przetargów.']}
s=[x for b in json.load(open('../sty/n5.json')) for x in b]
n=sum(map(len,T.values()));assert n==len(s),(n,len(s))
from difflib import SequenceMatcher as SM
i=0;O={}
for k,L in T.items():
    O[k]=[]
    for t in L:
        a,b,x=s[i];i+=1;O[k].append(['n5',a,b,t]);r=SM(None,t.lower(),x.lower()).ratio()
        if r<.6:print(k,round(r,2),t,'|',x)
json.dump(O,open('fr_n5.json','w'),ensure_ascii=False)
