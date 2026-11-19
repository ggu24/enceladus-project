#!/bin/sh
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$D/final/bstar.json ebias=1 fb38=5"
for cas in a b; do
  case $cas in a) X="dthr=0.02 dmf=1" ;; b) X="dthr=0.02 dcomp=1" ;; esac
  echo "CTRL_$cas debut $(TZ=Europe/Paris date +%T) $X" >> $D/progress.txt
  nice -n 10 python $D/final/mc_final_vert2.py $C $X orb="NRHO L2" $F i0=1000 n=5 out=CTRL_$cas.jsonl >> $D/log_ctrl.txt 2>&1
done
echo "CTRL FIN $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
