# Rolki Convert Studio

Osobny zestaw, niezależny od Kvory. Nie mieszać marek, kolorów ani postaci.

## Pliki
- `rolki/ID.mp4` gotowe rolki 1080×1920, 14–17 s, bez lektora (napisy, muzyka CC0, efekty). `okladki/ID.jpg` okładki.
- `warsztat/kit.js` silnik: `H` nagłówek (linia z `*` = pasek z akcentem), `card`, `win`, `phone`, `cur`, `chk`, `crs`, `pop`, `small`, `END`. `r1.js`, `r2.js` scenariusze. Nowe rolki dopisuj w `r3.js`, `r4.js`… (pliki `r<cyfra>*.js` wczytują się same).
- `warsztat/plan.py` opisy, daty i linki z pierwszej serii.

## Nowa rolka
1. `pip install --break-system-packages playwright librosa soundfile pyloudnorm scipy opencv-python-headless`; potrzebne też ffmpeg, /usr/bin/google-chrome i Noto Color Emoji.
2. `reel('id','utwór z freepd',sekunda okładki,[sceny…, END('linia 1','linia 2')])`. Scena: `{d:czas, bg:kolor, dk:1 gdy ciemne tło, f(t){…}}`.
3. W katalogu `warsztat`: `python3 film.py cues`, `python3 film.py sheet /tmp/p.jpg id` (obejrzyj!), `python3 mix.py id`, `python3 film.py film id`, `python3 film.py cover id`.
4. `ffmpeg -i v/id.mp4 -i wav/id.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest ../rolki/id.mp4`, okładkę z `okl/` skopiuj do `../okladki/`. Nie wysyłaj na GitHuba katalogów `v`, `wav`, `okl` ani `cues.json`.

## Lektor i napisy (od 30.12.2026)
- Jan nagrywa lektora w ElevenLabs (głos Patryk) z jednego pliku txt: rolki oddzielone pustą linią, bez tytułów, liczby słownie, KSeF jako „Kasef”, „AI” zwyczajnie. Około 40 słów na rolkę, każda kończy się „Convert Studio.”. Pierwsza seria: `warsztat/2027-01/`.
- `align.py` (sherpa-onnx, model whisper-small z GitHuba k2-fsa w `asr/`) zamienia `vo.mp3` i tekst na `seg.json`. `glos.py`: lista `ID`, kotwice scen `PL` (zdanie.ułamek → czas w animacji), pauzy `G`, zamiana słów na cyfry w napisach → `glos.js`, `glos.json`. Potem jak zwykle: `film.py cues`, `sheet`, `mix.py`, `film`.
- Dla nowej serii podmień `vo.mp3`, plik tekstu, `ID` i `PL`. Rolka bez wpisu w `glos.js` renderuje się bez głosu i napisów (głośniejsza muzyka).
- Przegląd tygodniowy: nowe rolki zrób i zaplanuj najpierw bez głosu, a Janowi wyślij jeden plik txt z tekstem lektora do nich (około 40 słów na rolkę). Gdy odeśle mp3 w tym czacie, zrób wersje z głosem i napisami i podmień film w zaplanowanych postach (updateScheduledPost, reszta posta bez zmian).
- Gotowe rolki z głosem: `rolki/ID-glos.mp4`. W opisie posta „🎙️ Lektor: głos AI”.

## Zasady
- Marka: turkus #41B7AE, granat #0A0A14, mocne jednolite tła (żółty, koralowy, lila, mięta), Space Grotesk + IBM Plex Sans. Każda rolka ma własny pomysł wizualny: przedmiot albo ekran, który coś robi. Bez ludzików i bez zdjęć stockowych.
- Klatka zero pokazuje cały nagłówek i ruch. Pierwsze zdanie to konkretna, znajoma sytuacja właściciela małej firmy.
- 18–23 s z lektorem albo 14–17 s bez, jedna myśl, na końcu jedno zdanie o tym, co robi Convert Studio.
- Ważne rzeczy między 230 a 1550 px wysokości. Nic pod dolnym paskiem Facebooka.
- Liczby tylko ze źródłem na ekranie. Dane zmyślone podpisuj „przykład”. Bez obietnic wyników.
- Convert Studio nie prowadzi klientom social mediów, więc tego nie oferuj. Nie pokazuj systemów klientów zamkniętych (NDA).
- Opis: krótka historia, bez próśb typu „wpisz słowo w komentarzu”, na końcu jedno prawdziwe pytanie, 3–4 hashtagi. Link do artykułu w pierwszym komentarzu.
- Każda historia i każdy fakt raz. Wykorzystane: ksef, agent2341, trzysekundy, cennik, halucynacja, kwadrans, formularz, pytaai, koszyk, muzeum, klucze, umowa, pierwszy.

## Punkt odniesienia (30.12.2026)
- Grafiki na Facebooku: 2–40 wyświetleń. Nie robić nowych.
- Rolki: „Poniedziałek, 8:00” (chaos w firmie, potem ta sama firma z AI) 33 869 wyświetleń, dwie o CRM 205 i 250. Średni czas oglądania każdej: 3 s. Cel: co najmniej 6 s.
