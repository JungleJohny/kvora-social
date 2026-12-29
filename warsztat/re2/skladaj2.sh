#!/bin/bash
# rolki bez wezwania: nowy obraz + dotychczasowy dźwięk
cd /home/claude/work/re2; D=/home/claude/kvora-social/rolki/2027; mkdir -p $D
for i in $(python3 -c "import json;print(' '.join(o['reel'] for o in json.load(open('../sched/nowe/posty.json')) if not o['cta']))") n03 n09 m12 m02 m22 n11;do
 o=$D/$i.mp4; case " n03 m12 m02 m22 " in *" $i "*) o=$D/$i-linkedin.mp4;; esac
 [ -f v2/$i.mp4 ] && [ ! -f $o ] && ffmpeg -y -loglevel error -nostdin -i v2/$i.mp4 -i wav/$i.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest $o && echo $(basename $o) $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 $o)
done
