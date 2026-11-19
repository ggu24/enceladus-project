#!/bin/sh
# Ingenieur 19 nov. c1 : PLAN.txt (sha dans SHA_PLAN.txt). Un seul processus, nice -n 10.
cd /home/claude/enceladus-project
I=/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$I/work/bstar.json ebias=1 fb38=5"
for tm in 0.6 0; do
  case $tm in 0.6) O=TMIN06_T06_1060_1089.jsonl ;; 0) O=TMIN06_T00_1060_1089.jsonl ;; esac
  echo "tmin=$tm debut $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
  nice -n 10 python $I/work/mc_final.py $C orb="NRHO L2" $F tmin=$tm guard=1 i0=1060 n=30 out=$O >> $I/log_mc_$tm.txt 2>&1
done
echo "FIN $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
