#!/bin/bash
cd /home/claude/work/b3d
for s in s6 s2 s1 s5 s4 s7 s3; do n=0; until ./env/bin/python r3d.py f $s 75 5 k/$s > log_$s.txt 2>&1; do n=$((n+1)); [ $n -ge 3 ] && break; done; echo "$s $(date +%T) $(ls k/$s | wc -l)" >> gotowe.txt; done
