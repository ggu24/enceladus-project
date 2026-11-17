#!/bin/sh
# Ingenieur 17 nov. : rejeu de 3 graines par configuration avec mc_final.py (homot=1 par defaut ; nominal en cache).
cd /home/claude/enceladus-project
I=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle1/ingenieur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
(nice -n 19 python $I/mc_final.py $C orb="NRHO L2" beta=0.02995 bprof=$I/bstar.json ids=120,121,122 out=R_BS.jsonl > $I/log_R_BS.txt 2>&1
 nice -n 19 python $I/mc_final.py $C orb="NRHO L2" fb38=5 fbth=-1 ids=120,121,122 out=R_FB5F.jsonl > $I/log_R_FB5F.txt 2>&1) &
nice -n 19 python $I/mc_final.py $C beta=0.02995 bprof=$I/bstar.json ebias=1 ids=109,40,42 out=R_EB.jsonl > $I/log_R_EB.txt 2>&1
nice -n 19 python $I/mk_nom.py orb="NRHO L2" tgit=1 nocache=1 nomcache=$I/junk.pkl > $I/nom_L2_tgit1_fail.txt 2>&1; echo rc=$? >> $I/nom_L2_tgit1_fail.txt
wait
