// v = napis na ekranie, l = tekst dla lektora (gdy inny)
const KV='Dokumenty przeczyta za Ciebie Kvora, Twój prywatny asystent AI. Kvora.pl.';
const HIST=[
{id:'h01',w:'rzeka',ti:'Zbudowali most, a rzeka sobie poszła',cap:'Honduras, 1998. Nowy most przetrwał huragan, ale rzeka wyżłobiła nowe koryto obok niego. W przetargu dokumentacja też potrafi się zmienić przed terminem.',tg:['ciekawostki','most'],s:[
 {v:'Zbudowali most, a rzeka sobie poszła.'},
 {v:'Honduras, rok 1998. Nowy most miał wytrzymać nawet huragan.',l:'Honduras, rok tysiąc dziewięćset dziewięćdziesiąty ósmy. Nowy most miał wytrzymać nawet huragan.'},
 {v:'I wytrzymał. Huragan przeszedł, a most stoi.'},
 {v:'Tylko rzeka wyżłobiła nowe koryto. Obok mostu.'},
 {v:'W przetargu warunki też się zmieniają. Przed wysłaniem oferty sprawdź, czy masz aktualną dokumentację.'}]},
{id:'h02',w:'jezioro',ti:'Wiercili w jeziorze. Jezioro zniknęło',cap:'Luizjana, 1980. Wiertło przebiło się do kopalni soli pod dnem i jezioro spłynęło w dół. Wszyscy zdążyli uciec. W przetargu też sprawdź, co jest pod spodem: w załącznikach.',tg:['ciekawostki','jezioro'],s:[
 {v:'Wiercili dziurę w jeziorze. Jezioro zniknęło.'},
 {v:'Luizjana, rok 1980. Szukali ropy.',l:'Luizjana, rok tysiąc dziewięćset osiemdziesiąty. Szukali ropy.'},
 {v:'Ale pod dnem była kopalnia soli. Wiertło przebiło się do środka.'},
 {v:'Wir wciągnął platformę, 11 barek i kawał brzegu. Wszyscy zdążyli uciec.',l:'Wir wciągnął platformę, jedenaście barek i kawał brzegu. Wszyscy zdążyli uciec.'},
 {v:'W przetargu najgorsze też siedzi pod spodem. W załącznikach. Przeczytaj je, zanim podasz cenę.'}]},
{id:'h03',w:'okret',ti:'Okręt podwodny, który mógł nie wypłynąć',cap:'Hiszpania, okręt S-80. Najpierw za ciężki o ponad 70 ton, po wydłużeniu za długi do portu. Poprawiasz jeden plik w ofercie? Sprawdź pozostałe.',tg:['ciekawostki','okręt podwodny'],s:[
 {v:'Okręt podwodny, który mógł już nie wypłynąć.'},
 {v:'Hiszpania projektuje nowy okręt. Podobno ktoś źle postawił przecinek.'},
 {v:'Okręt wyszedł za ciężki. O ponad 70 ton.',l:'Okręt wyszedł za ciężki. O ponad siedemdziesiąt ton.'},
 {v:'Więc go wydłużyli. I przestał mieścić się w porcie.'},
 {v:'Z ofertą jest tak samo. Poprawiasz jeden plik? Sprawdź wszystkie pozostałe.'}]},
{id:'h04',w:'wiezowiec',ti:'Jedno pytanie studenta i wieżowiec w strachu',cap:'Nowy Jork, 1978. Po pytaniu studenta projektant znalazł słaby punkt wieżowca. Spawali nocami, a sprawa wyszła na jaw w 1995 roku. Masz wątpliwość w przetargu? Zapytaj zamawiającego, póki jest czas.',tg:['ciekawostki','wieżowiec'],s:[
 {v:'Ten wieżowiec mógł się przewrócić. Zaczęło się od telefonu studenta.'},
 {v:'Nowy Jork, rok 1978. Projektant liczy wszystko jeszcze raz.',l:'Nowy Jork, rok tysiąc dziewięćset siedemdziesiąty ósmy. Projektant liczy wszystko jeszcze raz.'},
 {v:'Zamiast spawów dali śruby. Silny wiatr mógł je zerwać.'},
 {v:'Naprawiali nocami, po cichu. Świat dowiedział się po 17 latach.',l:'Naprawiali nocami, po cichu. Świat dowiedział się po siedemnastu latach.'},
 {v:'Coś Ci nie gra w przetargu? Zadaj pytanie zamawiającemu, póki jest czas.'}]},
{id:'h05',w:'sklejka',ti:'Z tego wieżowca wypadały okna',cap:'Boston, lata 70. Szyby po ponad 200 kg spadały na ulicę, a dziury zasłonięto sklejką. Wymieniono wszystkie, ponad 10 tysięcy. Oferujesz zamiennik? Sprawdź, czy spełnia wymagania.',tg:['ciekawostki','budownictwo'],s:[
 {v:'Z tego wieżowca wypadały okna.'},
 {v:'Boston, lata 70. Każda szyba ważyła ponad 200 kilogramów.',l:'Boston, lata siedemdziesiąte. Każda szyba ważyła ponad dwieście kilogramów.'},
 {v:'Dziury zasłonili sklejką. Ludzie nazwali go Pałacem ze Sklejki.'},
 {v:'W końcu wymienili wszystkie szyby. Ponad 10 tysięcy.',l:'W końcu wymienili wszystkie szyby. Ponad dziesięć tysięcy.'},
 {v:'Oferujesz w przetargu zamiennik? Najpierw sprawdź, czy spełnia każde wymaganie.'}]},
{id:'h06',w:'jaguar',ti:'Wieżowiec, który stopił samochód',cap:'Londyn, 2013. Wygięta szklana ściana skupiła słońce na ulicy i stopiła części Jaguara. Zapis w umowie też działa inaczej w praktyce: policz karę, zanim podpiszesz.',tg:['ciekawostki','Londyn'],s:[
 {v:'Ten wieżowiec stopił samochód.'},
 {v:'Londyn, rok 2013. Szklana ściana jest wygięta jak lustro.',l:'Londyn, rok dwa tysiące trzynasty. Szklana ściana jest wygięta jak lustro.'},
 {v:'Zebrała słońce w jeden punkt. Akurat stał tam Jaguar.'},
 {v:'Stopiło się lusterko i kawałki karoserii. Wieżowiec dostał osłony.'},
 {v:'Na papierze wszystko grało. Dlatego policz, ile kosztuje kara z umowy, zanim ją podpiszesz.'}]},
{id:'h07',w:'samolot',ti:'Samolotowi skończyło się paliwo. W powietrzu',cap:'Kanada, 1983. Paliwo policzono w funtach zamiast w kilogramach i zabrakło go na 12 kilometrach. Wszyscy przeżyli. W kosztorysie też sprawdź jednostki.',tg:['ciekawostki','samolot'],s:[
 {v:'Samolot, któremu w powietrzu skończyło się paliwo.'},
 {v:'Kanada, rok 1983. Na pokładzie 69 osób.',l:'Kanada, rok tysiąc dziewięćset osiemdziesiąty trzeci. Na pokładzie sześćdziesiąt dziewięć osób.'},
 {v:'Paliwo policzyli w funtach zamiast w kilogramach. Zatankowali mniej niż połowę.'},
 {v:'Silniki zgasły. Pilot doleciał jak szybowcem i wszyscy przeżyli.'},
 {v:'W kosztorysie też sprawdź jednostki. Sztuka to nie komplet, a metr to nie metr kwadratowy.'}]},
{id:'h08',w:'odkurzacz',ti:'Kup odkurzacz, leć za darmo do Ameryki',cap:'Wielka Brytania, 1992. Hoover dał dwa bilety do USA za zakupy od 100 funtów. Zgłosiło się około 300 tysięcy osób, a strata sięgnęła około 50 mln funtów. Zanim podasz cenę, policz pełny koszt.',tg:['ciekawostki','marketing'],s:[
 {v:'Kup odkurzacz, leć za darmo do Ameryki.'},
 {v:'Tak w 1992 roku reklamował się Hoover w Wielkiej Brytanii.',l:'Tak w dziewięćdziesiątym drugim roku reklamował się Huwer w Wielkiej Brytanii.'},
 {v:'Zakupy za 100 funtów. Bilety warte około 600.',l:'Zakupy za sto funtów. Bilety warte około sześciuset.'},
 {v:'Zgłosiło się 300 tysięcy osób. Strata? Około 50 milionów funtów.',l:'Zgłosiło się trzysta tysięcy osób. Strata? Około pięćdziesięciu milionów funtów.'},
 {v:'Zanim wpiszesz cenę w ofercie, policz, ile naprawdę kosztuje to, co obiecujesz.'}]},
{id:'h09',w:'serwery',ti:'45 minut i 460 milionów dolarów straty',cap:'USA, 2012. Firma giełdowa Knight Capital wgrała nowy program na 7 z 8 serwerów. Na ósmym ruszył stary kod. W przetargu jeden stary formularz też może wszystko popsuć.',tg:['ciekawostki','giełda'],s:[
 {v:'45 minut. 460 milionów dolarów straty.',l:'Czterdzieści pięć minut. Czterysta sześćdziesiąt milionów dolarów straty.'},
 {v:'Rok 2012. Firma giełdowa wgrywa nowy program na 8 serwerów.',l:'Rok dwa tysiące dwunasty. Firma giełdowa wgrywa nowy program na osiem serwerów.'},
 {v:'Wgrali go na 7. O jednym ktoś zapomniał.',l:'Wgrali go na siedem. O jednym ktoś zapomniał.'},
 {v:'Ruszył stary kod i wysłał na giełdę 4 miliony zleceń.',l:'Ruszył stary kod i wysłał na giełdę cztery miliony zleceń.'},
 {v:'W przetargu jeden stary plik też może wszystko popsuć. Sprawdź, czy masz aktualny formularz.'}]},
{id:'h10',w:'teleskop',ti:'Teleskop za 1,5 miliarda dolarów, który źle widział',cap:'NASA, 1990. Lustro teleskopu Hubble miało zły kształt, o 1/50 grubości włosa. Naprawili go astronauci w 1993 roku. Oferty po terminie tak nie poprawisz.',tg:['ciekawostki','kosmos'],s:[
 {v:'Teleskop za półtora miliarda dolarów, który źle widział.'},
 {v:'Rok 1990. Hubble leci w kosmos, a zdjęcia wychodzą rozmazane.',l:'Rok tysiąc dziewięćset dziewięćdziesiąty. Teleskop Habla leci w kosmos, a zdjęcia wychodzą rozmazane.'},
 {v:'Lustro miało zły kształt. O jedną pięćdziesiątą grubości włosa.'},
 {v:'Po trzech latach astronauci założyli mu okulary.'},
 {v:'Oferty po terminie już nie poprawisz. Daj ją komuś do sprawdzenia, zanim klikniesz wyślij.'}]},
{id:'h11',w:'wypozyczalnia',ti:'Mogli kupić Netflixa za 50 milionów. Odmówili',cap:'Rok 2000. Blockbuster miał tysiące wypożyczalni i odrzucił ofertę kupna Netflixa za 50 mln dolarów. W 2010 roku ogłosił upadłość. Nie skreślaj szansy po pierwszym wrażeniu.',tg:['ciekawostki','Netflix'],s:[
 {v:'Mogli kupić Netflixa za 50 milionów dolarów. Odmówili.',l:'Mogli kupić Netfliksa za pięćdziesiąt milionów dolarów. Odmówili.'},
 {v:'Rok 2000. Blockbuster ma tysiące wypożyczalni. Netflix wysyła płyty pocztą.',l:'Rok dwutysięczny. Blokbaster ma tysiące wypożyczalni. Netfliks wysyła płyty pocztą.'},
 {v:'Netflix proponuje sprzedaż. Słyszy: nie, dziękujemy.',l:'Netfliks proponuje sprzedaż. Słyszy: nie, dziękujemy.'},
 {v:'10 lat później Blockbuster ogłasza upadłość.',l:'Dziesięć lat później Blokbaster ogłasza upadłość.'},
 {v:'Nie skreślaj szansy po pierwszym wrażeniu. Zanim odpuścisz przetarg, sprawdź warunki.'}]},
{id:'h12',w:'mysliwiec',ti:'Myśliwiec za punkty z napojów',cap:'USA, 1996. Pepsi pokazała w reklamie myśliwiec za 7 milionów punktów. Student wysłał czek na 700 tysięcy dolarów. Sąd uznał, że to był żart. W przetargu liczą się dokumenty, nie sam nagłówek.',tg:['ciekawostki','Pepsi'],s:[
 {v:'Chciał odebrać myśliwiec za punkty z napojów.'},
 {v:'Rok 1996. Pepsi żartuje w reklamie: myśliwiec za 7 milionów punktów.',l:'Rok tysiąc dziewięćset dziewięćdziesiąty szósty. Pepsi żartuje w reklamie: myśliwiec za siedem milionów punktów.'},
 {v:'Student wyliczył, że punkty można kupić. Wysłał czek na 700 tysięcy dolarów.',l:'Student wyliczył, że punkty można kupić. Wysłał czek na siedemset tysięcy dolarów.'},
 {v:'Sprawa trafiła do sądu. Wyrok: to był żart.'},
 {v:'W przetargu nie wierz samemu nagłówkowi. Liczy się to, co jest w środku.'}]},
];
HIST.forEach(h=>h.s.push({v:KV,l:KV}));
if(typeof module!='undefined')module.exports=HIST;
