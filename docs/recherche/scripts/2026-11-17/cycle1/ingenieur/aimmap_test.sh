#!/bin/sh
# Ingenieur cycle 1 (17 nov.), EXPLORATOIRE POST HOC (pas dans le PREREG) : configuration finale L2 + aimmap=1 (patch Reviewer,
# mc_final_v2.py), graines 190-209 appariees a experimentateur/FINAL_L2.jsonl. Attend la ligne "FINAL_L2.jsonl FIN" (un coeur libre).
cd /home/claude/enceladus-project
I=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle1/ingenieur
D=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle1/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$I/bstar.json ebias=1 fb38=5"
until grep -q "jsonl FIN" $D/progress.txt; do sleep 20; done
echo "AIMMAP debut $(TZ=Europe/Paris date +%T)" >> $I/progress_aimmap.txt
nice -n 10 python $I/mc_final_v2.py $C orb="NRHO L2" $F aimmap=1 i0=190 n=20 out=AIM1_L2.jsonl > $I/log_AIM1.txt 2>&1
echo "AIMMAP FIN $(TZ=Europe/Paris date +%T)" >> $I/progress_aimmap.txt
