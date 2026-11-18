#!/bin/sh
# Reprise après redémarrage du conteneur à 02:35 (tirages 730..763 complets, 34 lignes valides). Même script, mêmes options.
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle1/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$D/final/bstar.json ebias=1 fb38=5"
for b in "764 6" "770 10" "780 10"; do set -- $b
  echo "FINAL_L2_730 reprise debut $1 $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
  nice -n 10 python $D/final/mc_final.py $C orb="NRHO L2" $F i0=$1 n=$2 out=FINAL_L2_730_789.jsonl >> $D/log_final.txt 2>&1
done
echo "FINAL_L2_730 FIN $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
