# Rolki 3D w Blenderze (próbka: m11, odśnieżanie, 27.12.2026)

- Blender jako paczka Pythona: `pip install bpy` (5.3.1, Python 3.13). Render: Cycles na procesorze, 75% rozmiaru, 5 próbek + odszumianie.
- `swiat.py`: gotowe modele (traktor, ludzik w kasku i w czapce, robot Kvora, domy, choinki, stodoła w s5, koperty, monety, napisy 3D), światło, kamera.
- `ujecia.py`: siedem ujęć, każde to funkcja, która buduje scenę i zwraca `upd(t)`.
- `r3d.py`: `p` = próbne kadry, `f` = film do klatek. Gdy kamera stoi, liczy tylko wycinek, w którym coś się rusza.
- `nakl.js` + `zloz.py`: napisy, nagłówki, śnieg i dźwięk na gotowe klatki 3D (korzysta z `warsztat/re2` i `wav/m11.wav`).
- Cały film 23,8 s renderuje się około 45 minut na dwóch rdzeniach.
