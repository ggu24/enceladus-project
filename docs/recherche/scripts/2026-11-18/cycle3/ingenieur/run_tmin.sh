#!/bin/sh
# Ingenieur nuit 18 nov. c3 : configuration finale A (run_mc.sh du cycle 1, options C et F) + tmin, NRHO L2, graines d'exploration 960..989.
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle3/ingenieur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$D/bstar.json ebias=1 fb38=5"
for tm in 0.2 0.4; do for i0 in 960 970 980; do
  echo "tmin=$tm debut $i0 $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
  nice -n 10 python $D/mc_final.py $C orb="NRHO L2" $F tmin=$tm i0=$i0 n=10 out=TMIN${tm}_L2_960_989.jsonl >> $D/log_mc_$tm.txt 2>&1
done; done
echo "FIN $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
