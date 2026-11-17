#!/bin/sh
# Rejeu des graines critiques 158, 161 (V1 seul, crashs du 16 ; cycle3/reviewer/V13_L2.jsonl) avec mc_final.py, homot=1 par defaut.
cd /home/claude/enceladus-project
I=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle1/ingenieur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
until grep -q "jsonl FIN" /tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle1/experimentateur/progress.txt; do sleep 20; done
nice -n 19 python $I/mc_final.py $C orb="NRHO L2" ids=158,161 out=R_V13_158_161.jsonl > $I/log_R_V13.txt 2>&1
