#!/bin/sh
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle2/theoricien
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$D/bstar.json ebias=1 fb38=5"
date > $D/progress.txt
nice -n 10 python $D/cert_run.py $C orb="NRHO L2" $F ids=216,238,242,243,249,279,326,355,362,399,190,200,210,220,250,280,300,330,370,410 out=CERT_L2.jsonl > $D/log_CERT_L2.txt 2>&1
echo "L2 FIN $(date)" >> $D/progress.txt
nice -n 10 python $D/cert_run.py $C orb="NRHO L2" ids=158,161 out=CERT_V1_158_161.jsonl > $D/log_CERT_V1.txt 2>&1
echo "V1 FIN $(date)" >> $D/progress.txt
