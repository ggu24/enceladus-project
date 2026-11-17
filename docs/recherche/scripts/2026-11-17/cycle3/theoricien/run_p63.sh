#!/bin/sh
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle3/theoricien

echo "p63 debut $(TZ=Europe/Paris date +%T)" >> $D/progress_d.txt
nice -n 19 python $D/p63_bound.py beta=0.03 shifts=0,200,400 nb=4 > $D/log_P63.txt 2>&1
echo "p63 fin $(TZ=Europe/Paris date +%T)" >> $D/progress_d.txt
