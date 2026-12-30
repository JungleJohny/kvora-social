# Warsztat rolek Kvory

Rolki 1080×1920, około 25 s, rysowane w przeglądarce klatka po klatce, z lektorem, muzyką i dźwiękami.

## Pliki

| Plik | Co robi |
|---|---|
| `re2/kit.js`, `re2/lib.js` | rysowanie: postacie (`h` wykonawca w kasku, `u` urzędnik, `r` i `b` konkurenci, robot Kvory), tła, rekwizyty |
| `re2/sc.js` | około 45 scenek: `K.nazwa=(t,d,p,q)`; t = czas w scenie, d = długość, p = ustawienia, q = zdania lektora z czasami |
| `re2/sc2.js` | scenki historii: `okna`, `wir`, `lustro`, `samolot`, `okret`, `promo`, `mysliwiec`, `przelew`, `menu`, `arkusz`, `kladka`, `alarm`, `stadion` (rolki `z3`–`z5`, `b01`–`b05`) |
| `re2/spec.js` | scenariusze: id rolki → lista scen `[scenka, [numery zdań], {ustawienia}]` |
| `re2/fr_n7.json` | 5 historii z `sty/n7.mp3` (Patryk, 28.12.2026): `b01`–`b05` |
| `re2/fr_n4.json` | 12 historii z `hist/n4.mp3` jako jedna lista `h`, użycie `'h:55'` (numer = segment w `hist/n4.json`) |
| `re2/fr_sty.json`, `re2/fr_kr.json` | zdania lektora: id → `[plik, początek, koniec, tekst]` |
| `re2/czas.py` | przycina pauzy, układa zdania w kolejności ze scenariusza, zapisuje `os.json` i `os.js` |
| `re2/film.py` | `sheet plik.jpg id…` podgląd, `cues` dźwięki do scen, `film id…` nagranie do `v/id.mp4` |
| `re2/mix.py` | `mix.py id…` miks do `wav/id.wav` |
| `re2/sprawdz_mowe.py` | porównuje mowę w miksie z tekstem (potrzebuje modelu sherpa-onnx-whisper-small w `reels/`) |
| `sty/`, `reels/`, `hist/` | nagrania lektora, biblioteka dźwięków CC0, czcionki |

## Nowa rolka krok po kroku

1. Potrzebne: ffmpeg, playwright z Chrome, librosa, scipy, soundfile, pyloudnorm, opencv, czcionka Noto Color Emoji. Ścieżkę do Chrome sprawdź w `film.py`.
2. Nowe nagranie: rozpoznaj mowę, dopisz zdania z czasami do pliku `fr_*.json` (nowy plik mp3 dopisz do `SRC` w `czas.py` i `mix.py`). Bez nowego nagrania: użyj istniejących zdań, także z różnych rolek (`'s02:3'`).
3. Dopisz rolkę do `spec.js`. Pierwsza scena ma tytuł `h:['linia','*linia ozdobna']`.
4. `python3 czas.py`, `python3 film.py cues`, `python3 film.py sheet podglad.jpg id`, obejrzyj podgląd i popraw nakładające się napisy.
5. `python3 mix.py id`, `python3 film.py film id`, połącz: `ffmpeg -i v/id.mp4 -i wav/id.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest ../../rolki/nowe/MM-DD-GG-id.mp4`.

## Seria z prawdziwymi danymi („Kto wygrał”, „Otwarte teraz”)

- Scenki: `wynik` (jeden wynik: `e` emoji, `t` nazwa, `z` zamawiający, `n` i `o` liczba ofert, `lo` wygrana, `hi` najdroższa, `r` podpis różnicy, `s` źródło), `oglo` (jedno otwarte ogłoszenie, `d` termin), `karty` (3–5 kart `[emoji, tytuł, podpis, cena albo termin]`, `nr:1` numeruje, `gr:1` zielone ceny). `mn` w ustawieniach sceny = najkrótszy czas trwania.
- Przykłady w `spec.js`: `w1`, `w2`, `w3` (wyniki), `o1`, `o2`, `o3` (otwarte).
- Wyniki: Biuletyn Zamówień Publicznych, ogłoszenia o wyniku, pola 6.1, 6.2, 6.3, 6.4, 7.3.1, 8.2. Odczytaj dwa razy, numery ogłoszeń podaj w opisie.
- Nazwy zwycięzców tylko spółek. Przy jednoosobowych firmach i spółkach cywilnych sama cena i liczba ofert.
- Nigdy nie sugeruj, że zwycięzca korzysta z Kvory.
- Otwarte przetargi: strony kvora.pl/przetargi/<branża> i /przetargi/<województwo>/<branża>. Na ekranie i w opisie „stan na …”, w opisie „termin sprawdź u zamawiającego”. Rolka wychodzi co najmniej 5 dni przed najbliższym terminem.
- Teksty lektora do serii: `teksty/lektor-wykonawcy.txt` (12 scenariuszy po około 25 s, razem do 4500 znaków).

## Zasady, które działają

- Długość: około 25 s (życzenie Jana z 26.12.2026). Muzyka ma być słyszalna: `mix.py` daje ją około 9–10 dB pod lektorem (`MZ=-24`), utwory CC0 z freepd.com.
- Pierwsza klatka: człowiek z konkretnym problemem albo kwota. Coś rusza się od zerowej sekundy.
- Najmocniejsze zdanie na początku, pauzy wycięte, około 25 s, krótka końcówka przechodząca w początek.
- Jedna rolka = jedna historia. Lekcja o przetargach dopiero po niej.
- Opis kończy się jednym prawdziwym pytaniem do widza. Bez „wyślij to…”, „oznacz…” i „udostępnij” (decyzja z 30.12.2026).
- Kvora to „Twój prywatny asystent AI do przetargów”.

## Zasady prawne

- Plan darmowy: „plan za 0 zł, 3 analizy w miesiącu”, nie samo „za darmo”. Projekty ofert są tylko w płatnych planach.
- Porównania z innymi (od 30.12.2026 nie robimy nowych): tylko sprawdzone ceny, data sprawdzenia na ekranie i w opisie, zawsze podaj też, co mają lepszego.
- W opisie „🎙️ Lektor: głos AI”, na TikToku i Instagramie oznaczenie AI, na TikToku także własnej marki.
- Dane i historie tylko ze źródeł. Zmyślone przykłady podpisuj „przykład”.
- Muzyka i dźwięki tylko CC0 (lista w `reels/fin/`).

## Wezwanie „napisz kvora” (przygotowane 29.12.2026)

- Scenka `cta` w `re2/styl.js`: plansza „Bezpłatny dostęp do wyszukiwarki przetargów”, pole komentarza, odpowiedź Kvory. Tekst lektora: `teksty/lektor-napisz-kvora.txt`.
- `re2/cta_plan.json`: rolka → wariant tekstu `v`, numer sceny `i`, przed którą wchodzi wezwanie (tuż przed zdaniem o Kvorze albo przed planszą końcową, gdy zdanie o Kvorze łączy się z poprzednim).
- `python3 wstaw.py cta_plan.json glosy.json` układa czasy (`os_cta.json`), `OSJ=os_cta CUJ=cues_cta python3 film.py cues`, `python3 cta.py id…` dokleja scenę do gotowego filmu, `OSJ=os_cta CUJ=cues_cta WD=wav_cta python3 mix.py id…` robi dźwięk.
- Bez wezwania zostają: głosowania A/B/C, rolki z inną prośbą o komentarz, porównania z konkurencją i rolki sprzedażowe.

### Jak dodać wezwanie do nowej rolki (nagranie jest od 29.12.2026)
- Głos: `sty/n8.mp3` (Patryk), zdania z czasami w `re2/glosy_u.json`. Wariant 1 kończy się „odezwiemy się do Ciebie”, bo ten sam film idzie na Instagram, TikTok i YouTube, a YouTube nie ma wiadomości prywatnych.
- Kolejność: film bazowy `VD=v2 python3 film.py film ID`, wpis w `cta_plan.json`, `wstaw.py`, `mix.py` z `OSJ=os_cta CUJ=cues_cta WD=wav_cta`, `cta.py ID`. Całość opisuje `re2/robota.sh`.
- Kalendarz: rolka z wezwaniem to DWA posty o tej samej godzinie. Pierwszy: Instagram, TikTok, YouTube, film `rolki/2027/ID.mp4`, w opisie „napisz w komentarzu KVORA”. Drugi: Facebook, film `rolki/2027/fb/ID.mp4` bez wezwania (składa go `skladaj_fb.sh`), opis bez prośby o słowo w komentarzu. Powód: Facebook obniża zasięg postów, które proszą o komentarz (about.fb.com, „engagement bait”).
- Rolka bez wezwania to jeden post na cztery sieci.

## Wygląd nowej strony (od 29.12.2026)

- Kolory: fiolet `#5734B5`, bursztyn `#FFB64E`, tekst `#201934`, tło `#F6F5FB`, ramki `#C7C1D7`. Czcionki: Manrope (nagłówki) i Inter (`re2/font/`, licencja OFL).
- `re2/styl.js` nadpisuje scenki pokazujące stronę: `board` (lista „Otwarte przetargi”), `scan` (SWZ.pdf z zaznaczonymi cytatami), `end`, `cta`. Panorama miasta w tle końcówki i wezwania jest własnym rysunkiem.
- Kolor i czcionka w innych scenkach idą z `C` i `F` w `kit.js`. `python3 kraw.py` szuka napisów wychodzących poza kadr.
- `VD=v2 python3 film.py film id…` zapisuje obraz do `v2/`.
- Decyzja z 29.12.2026: grafik, karuzel i PDF-ów zaplanowanych w starym wyglądzie strony nie przerabiamy. Każda nowa grafika, karuzela i rolka powstaje już w nowym wyglądzie.

## Okładki rolek (od 29.12.2026)

- Każda rolka ma własną okładkę: `okladki/ID.jpg`, 1080x1920. Duży tekst (2–5 słów, pytanie, liczba albo zaskoczenie), postać z miną i jeden przedmiot na jaskrawym tle.
- Okładka zapowiada to, co naprawdę jest w rolce. Bez obietnic wygranej i bez liczb, których nie ma w filmie.
- Nowa okładka: dopisz linię w `re2/okl_a.js` (lista `SP`): `[id, tło, mina, kto, strona postaci, przedmiot, linie tekstu]`. Tło: `p a r t b g n`. Linia z `*` to żółty pasek, z `!` czerwony, z `~` mniejszy tekst. Potem `mkdir -p okl && python3 okl.py all ID`, obejrzyj obraz i skopiuj do `okladki/`.
- Tekst musi się mieścić w środkowym polu 3:4 (wysokość 240–1680), bo Instagram przycina siatkę profilu. Nic ważnego na samej górze i na dole.
- Metricool: pole `videoThumbnailUrl` = `https://raw.githubusercontent.com/JungleJohny/kvora-social/main/okladki/ID.jpg`, bez `videoCoverMilliseconds`. Plik musi być już wysłany na GitHuba. Dwa posty tej samej rolki (z wezwaniem i Facebook) dostają tę samą okładkę.
- Gdzie widać: Instagram, Facebook i LinkedIn od razu. YouTube Shorts po weryfikacji kanału telefonem (youtube.com/verify). TikTok tylko na koncie firmowym podłączonym do Metricoola, na zwykłym zostaje pierwsza klatka.
- Okładek już opublikowanych rolek nie da się zmienić z Metricoola, tylko ręcznie w aplikacji.

## Kierunek od 30.12.2026 (decyzja Jana)
- Najwyżej 3 rolki dziennie, na każdej platformie. 
- Bez porównań z konkurencją i bez jej nazw. Stare porównania są w Metricool jako szkice. Nie włączaj ich.
- Bez nowych grafik i karuzeli. Nowe rzeczy to rolki.
- Najwięcej historii: prawdziwych, z co najmniej dwóch źródeł, z lekcją o przetargach na końcu.
- Zmiany w prawie też, ale tylko takie, które naprawdę obowiązują: z aktu albo strony urzędu, z datą.
- Mocny początek: pierwsze zdanie to najdziwniejszy fakt, z liczbą albo skutkiem. Bez wstępu, daty i nazwy miejsca na początku. Pierwsza klatka od razu pokazuje to samo.
- Cel: na Instagramie średnio co najmniej 10 sekund oglądania. Rolki poniżej tego zwykle nie przekraczały 300 osób.
- Promocja: 3 miesiące za 0 zł dla firm, które założą konto do 31.01.2027. Za konstruktywną opinię darmowy dostęp tak długo, jak działa Kvora. Nie pisz „plan Pro”. Po 31.01.2027 nie wspominaj o niej w nowych treściach. Rolka: `rolki/2027/promo1.mp4`.
- Rolka bez lektora: `mix_m.py` (sama muzyka, głośniej), dane w `os_promo.json`.
- Po zmianie danych skasuj stary plik z `v2/`, bo `film.py film` pomija gotowe filmy.

### Zużyte historie (nie powtarzać)
Mars Climate Orbiter, opera w Sydney, jezioro Peigneur, wieżowiec Walkie-Talkie, francuskie pociągi, Citicorp, okna Hancock Tower, szybowiec z Gimli, loty Hoovera, hiszpański okręt, brakujący przecinek, „londyński wieloryb”, akcje J-Com, Vasa, lotnisko w Berlinie, most Choluteca, Hubble, Knight Capital, Pepsi i Harrier, Blockbuster i Netflix, wieża Eiffla, Citibank i Revlon, Excel i Covid, Millennium Bridge, fałszywy alarm na Hawajach, igrzyska w Montrealu, Van Halen, most w Laufenburgu (54 cm).
Teksty z 30.12.2026 (`teksty/historie-styczen-luty/`): dom na cudzej działce, Taylor & Sons, powódź w Chicago, centy i euro w Amsterdamie, Ariane 5, „Basen Narodowy”, Barclays i Lehman, TransAlta.

### Seria d01–d12 (nagranie z 30.12.2026)
- Głos: `sty/n9.mp3` (Patryk), zdania z czasami robi `re2/fr_n9.py` → `fr_n9.json`. Napisy mają cyfry, lektor czyta słowa („Kasef” = KSeF).
- Scenariusze: `re2/spec9.js`. Nowe scenki w `re2/sc3.js`: `dzialka`, `pozew`, `litera`, `zaklad`, `tunel`, `piwnica`, `mecz`, `wiersze`, `zegar`, `kopiuj`, `schody`, postać kobiety `kob`. `hall` z `fl:1` ma flagę bez barw Polski (historie z zagranicy).
- Całość (obraz, dźwięk, wezwanie): `re2/robota9.sh`. Opisy i terminy: `teksty/historie-styczen-luty/opisy.py`.
- Wezwanie „napisz kvora” mają d01–d08. Zmiany w prawie i promocja są bez wezwania.
- Stara rolka o Ariane 5 (s04) jest szkicem, bo zastąpiła ją d05.
- Kalendarz jest pełny po 3 rolki do 19.02.2027, 20.02 jedna o 13:00.

## Opisy, grafiki i LinkedIn (decyzja Jana z 30.12.2026)
- Facebook: opis bez linku i bez próśb o wysłanie, oznaczenie albo wpisanie słowa. Zamiast adresu „Link w profilu.”.
- Instagram: zamiast adresu strony „Link w profilu.”. Gdy opis byłby wspólny z TikTokiem, zrób osobny wpis: jeden Facebook i Instagram, drugi TikTok i YouTube.
- TikTok: nic nie zmieniaj. Publikowanie z automatu i opisy zostają takie, jakie są.
- Grafiki na Facebooku i Instagramie: najwyżej jedna w tygodniu.
- LinkedIn, strona Kvory: najwyżej 2 posty w tygodniu, najpierw zmiany w prawie i prawdziwe wyniki przetargów. Posty na profil Jana są w dokumencie „Audyt social mediów Kvory”, Jan wkleja je sam.
- Szkiców w Metricool z 30.12.2026 nie włączaj.
