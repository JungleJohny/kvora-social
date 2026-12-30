#!/bin/bash
cd /home/claude/work/re2; D=/home/claude/kvora-social/rolki/2027; mkdir -p $D/fb wav wav_cta
A="d01 d03 d05 d07 d09 d11"; B="d02 d04 d06 d08 d10 d12"
( VD=v2 python3 film.py film $A > r9a.log 2>&1 ) &
( VD=v2 python3 film.py film $B > r9b.log 2>&1 ) &
wait
python3 mix.py $A $B > mix9.log 2>&1
OSJ=os_cta CUJ=cues_cta WD=wav_cta python3 mix.py d01 d02 d03 d04 d05 d06 d07 d08 > mix9c.log 2>&1
python3 cta.py d01 d02 d03 d04 d05 d06 d07 d08 > cta9.log 2>&1
echo KONIEC > r9.done
