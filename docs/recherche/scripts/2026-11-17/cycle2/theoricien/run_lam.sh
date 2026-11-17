#!/bin/sh
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle2/theoricien
until grep -q "V1 FIN" $D/progress.txt; do sleep 5; done
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$D/bstar.json ebias=1 fb38=5"
nice -n 10 python $D/cert_lam.py $C orb="NRHO L2" $F ids=216,243,362,279 out=LAM_L2.jsonl > $D/log_LAM.txt 2>&1
echo "LAM FIN $(date)" >> $D/progress.txt
