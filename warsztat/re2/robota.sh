#!/bin/bash
# wezwania: obraz, dźwięk, złożenie; w kolejności dat, gdy gotowy jest film bazowy
cd /home/claude/work/re2; D=/home/claude/kvora-social/rolki/2027; mkdir -p $D
IDS=$(python3 -c "import json;print(' '.join(o['reel'] for o in json.load(open('../sched/nowe/posty.json')) if o['cta']))")
OSJ=os_cta CUJ=cues_cta WD=wav_cta python3 mix.py $IDS > mix_cta.log 2>&1
( python3 cta.py $IDS > cta.log 2>&1 ) &
for i in $IDS;do while [ ! -f v_cta/$i.mp4 ];do sleep 3;done; ffmpeg -y -loglevel error -nostdin -i v_cta/$i.mp4 -i wav_cta/$i.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest $D/$i.tmp.mp4 && mv $D/$i.tmp.mp4 $D/$i.mp4 && echo $i;done
wait; echo KONIEC
