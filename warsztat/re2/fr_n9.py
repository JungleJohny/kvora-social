# dzieli nagranie n9 na zdania; napisy z cyframi
import json,librosa,numpy as np
y,_=librosa.load('../sty/n9.mp3',sr=16000);h=160;n=len(y)//h;e=np.sqrt((y[:n*h].reshape(n,h)**2).mean(1));e/=np.percentile(e,95)
S=json.load(open('n9.json'))
T={
'd01':['Zbudowali dom na cudzej działce.','A potem pozwali właścicielkę.','Hawaje.','Kobieta kupuje pustą ziemię za 22,5 tysiąca dolarów.','Kilka lat później stoi na niej dom za pół miliona.','Firma pomyliła działki, bo szukała ich po słupach telefonicznych.','Sąd kazał dom rozebrać.','Potem strony się dogadały.','Wygrałeś przetarg na budowę?','Sprawdź numer działki, zanim wjedzie koparka.'],
'd02':['Jedna litera pogrążyła firmę, która działała 124 lata.','Walia, rok 2009.','Urząd wpisuje do rejestru:','firma w likwidacji.','Tylko że chodziło o inną, z prawie taką samą nazwą.','Klienci się wystraszyli.','Dostawcy też.','Pracę straciło około 250 osób.','Sąd przyznał firmie rację dopiero w 2015.','Sprawdź nazwę, NIP i KRS w każdym dokumencie oferty.'],
'd03':['Naprawa za 10 tysięcy dolarów.','Odłożyli ją na później.','Strata?','Prawie 2 miliardy.','Chicago, rok 1992.','Nowe pale przy moście uszkodziły stary tunel pod rzeką.','Urzędnicy wiedzieli.','I zwlekali.','W kwietniu rzeka wlała się do piwnic w centrum miasta.','W piwnicach pływały ryby.','Widzisz problem na budowie?|Zgłoś go zamawiającemu od razu.|Na piśmie.'],
'd04':['Urząd pomylił centy z euro.','I wypłacił 188 milionów.','Amsterdam, rok 2013.','Około 10 tysięcy rodzin czeka na dodatek do mieszkania.','Ktoś ma dostać 155 euro.','Dostaje 15,5 tysiąca.','Program liczył w centach.','Nikt nie zauważył na czas.','Większość pieniędzy udało się odzyskać.','W ofercie też sprawdź przecinki, zanim klikniesz „wyślij”.'],
'd05':['Rakieta za setki milionów dolarów.','Zepsuła się po 37 sekundach.','Rok 1996,|pierwszy lot Ariane\u00a05.','Część programu wzięli ze starszej rakiety.','Tam działał bez zarzutu.','Ale nowa leciała szybciej i komputer się pogubił.','Rakieta wybuchła.','Kopiujesz starą ofertę do nowego przetargu?','Przeczytaj każde zdanie jeszcze raz.'],
'd06':['Stadion miał dach.','A mecz i tak utonął.','Warszawa, październik 2012.','Polska gra z Anglią.','Prognoza mówi: deszcz.','Dach zostaje otwarty.','Zaczyna lać, a w deszczu zamknąć go już nie można.','Na murawie stoi woda.','Mecz przełożono na następny dzień.','W przetargu Twoją prognozą jest termin składania ofert.','Nie czekaj, aż zacznie padać.'],
'd07':['Ukryte wiersze w Excelu.','179 umów, których nikt nie chciał.','Rok 2008.','Upada bank Lehman Brothers, a Barclays kupuje jego część.','Prawnicy mają czas do północy.|Plik wysyłają o 23:37.','Po zamianie na PDF ukryte wiersze stały się widoczne.|I niechciane umowy trafiły na listę zakupów.','Otwórz gotowy PDF, zanim go wyślesz.','To jego zobaczy zamawiający, nie Twój arkusz.'],
'd08':['Kopiuj, wklej i 24 miliony dolarów w plecy.','Kanada, rok 2003.','Firma energetyczna wysyła arkusz z cenami na aukcję.|Ktoś źle wkleił dane i wiersze się rozjechały.','Ceny trafiły nie do tych umów.','Firma kupiła więcej, niż chciała.|I drożej, niż chciała.','Masz w ofercie kosztorys na 300 wierszy?','Niech przed wysłaniem sprawdzi go druga osoba.'],
'd09':['Urząd wymaga od Ciebie za dużo?','Od 1 stycznia musi się wytłumaczyć.','Chodzi o nowe przetargi na drogi, mosty, wodociągi, kanalizację, tory tramwajowe i budynki.','Wymagane doświadczenie firmy mierzy się teraz gotowymi poziomami z rozporządzenia.','Zamawiający może od nich odejść.|Ale tylko wyjątkowo.','I musi napisać w dokumentacji dlaczego.','Nie widzisz uzasadnienia?|Zadaj pytanie, zanim minie termin.'],
'd10':['Mała firma?','Od 1 stycznia tracisz ulgę na faktury.|Do tej pory przy fakturach do 10 tysięcy złotych miesięcznie można było działać poza KSeF.','Ten limit właśnie znika.|Paragon z NIP też przestaje być fakturą.','Kary przesunięto na 2028 rok.|Ale obowiązek zostaje.','Wygrasz przetarg?','Fakturę dla urzędu też wystawisz w KSeF.','Sprawdź dostęp teraz, nie w dniu odbioru robót.'],
'd11':['Od stycznia Twoi ludzie kosztują więcej.','A umowa z gminą? Dalej ta sama kwota.','Najniższa pensja to teraz 4950 złotych brutto.|Stawka godzinowa: 32,30 zł.','Masz umowę na ponad rok?|Muszą w niej być zasady zmiany wynagrodzenia, gdy rośnie płaca minimalna.|Znajdź ten punkt i sprawdź, do kiedy złożyć wniosek.','Nikt nie zrobi tego za Ciebie.'],
'd12':['3 miesiące za 0 zł.','Gdzie haczyk?','Zbudowaliśmy Kvorę, asystenta AI do przetargów.','Szuka ogłoszeń i czyta dokumentację.','Teraz chcemy usłyszeć od firm, co w niej nie działa.|Dlatego kto założy konto do 31 stycznia, przez 3 miesiące nie płaci nic.','Napiszesz nam szczerą, konkretną opinię?|Najlepiej krytyczną?|Korzystasz za darmo tak długo, jak działa Kvora.']}
# długość mówiona, nie zapisana cyframi
SAY={'Plik wysyłają o 23:37.':46,'Najniższa pensja to teraz 4950 złotych brutto.':76,'Stawka godzinowa: 32,30 zł.':62,'Kary przesunięto na 2028 rok.':49,'Dlatego kto założy konto do 31 stycznia, przez 3 miesiące nie płaci nic.':92,'Rok 1996,':44,'pierwszy lot Ariane\u00a05.':26,'Od 1 stycznia tracisz ulgę na faktury.':46,'Do tej pory przy fakturach do 10 tysięcy złotych miesięcznie można było działać poza KSeF.':98}
flat=[(k,s) for k,v in T.items() for s in v];assert len(flat)==len(S),(len(flat),len(S))
F={}
for (k,s),(a,b,tx) in zip(flat,S):
    p=s.split('|');L=[SAY.get(x,len(x)) for x in p];c=[a]
    for i in range(1,len(p)):
        m=a+(b-a)*sum(L[:i])/sum(L);best=None
        for j in range(int(max(c[-1]+.5,m-.9)*100),int(min(b-.4,m+.9)*100)):
            w=e[j:j+10].mean()+.02*abs(j/100-m)
            if best is None or w<best[0]:best=(w,j/100+.05)
        c.append(best[1])
    c.append(b)
    for i,x in enumerate(p):
        # zdejmij ciszę z brzegów
        A,B=c[i],c[i+1]
        if len(p)>1:
            i0,i1=int(A*100),int(B*100)
            while e[i0]<.045 and i0<i1:i0+=1
            while e[i1-1]<.045 and i1>i0:i1-=1
            A,B=i0/100,i1/100
        F.setdefault(k,[]).append(['n9',round(A,2),round(B,2),x])
json.dump(F,open('fr_n9.json','w'),ensure_ascii=False)
for k,v in F.items():
    print(k,round(sum(b-a for _,a,b,_ in v),1))
    for i,(f,a,b,x) in enumerate(v):print('  ',i,a,b,round(b-a,2),x)
