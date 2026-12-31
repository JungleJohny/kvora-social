cd /home/claude/work/f3
sed 's/p\.html/pB.html/g' f3.py > f3B.py
(python3 f3.py v 0 450 A.mp4 > A.log 2>&1) & (python3 f3B.py v 450 865 B.mp4 > B.log 2>&1) & wait
