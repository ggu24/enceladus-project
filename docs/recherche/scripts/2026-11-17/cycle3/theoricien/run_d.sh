#!/bin/sh
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle3/theoricien
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
echo "debut $(TZ=Europe/Paris date +%T)" > $D/progress_d.txt
nice -n 19 python $D/cert_run.py $C orb="NRHO L2" homot=0 beta=0.02995 bprof=$D/bstar.json ids=149,161 out=CERT_BS16.jsonl > $D/log_CERT_BS16.txt 2>&1
echo "BS fin $(TZ=Europe/Paris date +%T)" >> $D/progress_d.txt
nice -n 19 python $D/cert_run.py $C orb="NRHO L2" homot=0 ids=149,135,145,154,142,143,147,162,170,179,180,181 out=CERT_V116.jsonl > $D/log_CERT_V116.txt 2>&1
echo "V1 fin $(TZ=Europe/Paris date +%T)" >> $D/progress_d.txt
