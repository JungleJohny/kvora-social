#!/bin/bash
# wersje na Facebooka: nowy wygląd, bez wezwania
cd /home/claude/work/re2; D=/home/claude/kvora-social/rolki/2027/fb; mkdir -p $D; n=0
for i in $(python3 -c "import json;print(' '.join(o['reel'] for o in json.load(open('../sched/nowe/posty.json')) if o['cta']))");do
 [ -f v2/$i.mp4 ] && [ ! -f $D/$i.mp4 ] && ffmpeg -y -loglevel error -nostdin -i v2/$i.mp4 -i $( [ -f wav/$i.wav ] && echo wav/$i.wav || echo /home/claude/kvora-social/rolki/nowe/*-$i.mp4 ) -map 0:v -map 1:a -c:v libx264 -crf 24 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 160k -ar 48000 -movflags +faststart -shortest /tmp/fb_$i.mp4 && mv /tmp/fb_$i.mp4 $D/$i.mp4 && n=$((n+1)); [ $n -ge ${1:-99} ] && break
done; ls $D | wc -l
