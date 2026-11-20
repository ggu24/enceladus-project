#!/bin/sh
# Confirmatoire A'' (21 nov.) -- PLAN_CONFIRMATOIRE_A2P_v2.md. 2 processus, nice -n 10. Copier CODE_CONFIRMATOIRE et DELTAS_v2.csv dans $W, verifier les sha avant.
cd /home/claude/enceladus-project
W=${W:-/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/ingenieur/CODE_CONFIRMATOIRE}; T=${T:-/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/reviewer/DELTAS_v2.csv}
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$T sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
P=$W/mc_final_vert2.py
p1() { for b in 2240; do nice -n 10 python $P $C orb="NRHO L2" $F $A2 i0=$b n=1 out=CONF_L2.jsonl >> $W/log_p1.txt 2>&1; echo "L2 $b fin $(TZ=Europe/Paris date +%T)" >> $W/progress.txt; done; }
p2() { for b in 2241; do nice -n 10 python $P $C orb="NRHO L2" $F i0=$b n=1 out=CONF_A.jsonl >> $W/log_p2.txt 2>&1; echo "A $b fin $(TZ=Europe/Paris date +%T)" >> $W/progress.txt; done
       for b in 2242; do nice -n 10 python $P $C orb="halo P3" $F $A2 i0=$b n=1 out=CONF_P3.jsonl >> $W/log_p2.txt 2>&1; echo "P3 $b fin $(TZ=Europe/Paris date +%T)" >> $W/progress.txt; done; }
p1; p2; echo "DRY FIN $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
# [Ingenieur, essai a blanc] P3 avec le nom d'orbite du 17 nov.
nice -n 10 python $P $C orb="Halo P3 L1" $F $A2 i0=2242 n=1 out=CONF_P3_nomcorrige.jsonl >> $W/log_p3c.txt 2>&1; echo "P3 corrige fin $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
