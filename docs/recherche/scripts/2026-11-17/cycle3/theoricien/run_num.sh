#!/bin/sh
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle3/theoricien
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
while pgrep -f run_d.sh > /dev/null; do sleep 5; done
echo "num debut $(TZ=Europe/Paris date +%T)" >> $D/progress_d.txt
nice -n 19 python $D/nuw_num.py $C orb="NRHO L2" homot=0 ids=161,158,145 out=NUM_V1.jsonl > $D/log_NUM.txt 2>&1
echo "num fin $(TZ=Europe/Paris date +%T)" >> $D/progress_d.txt
