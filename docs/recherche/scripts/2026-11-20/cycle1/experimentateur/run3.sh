#!/bin/sh
cd /home/claude/enceladus-project
E=/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle1/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$E/work/bstar.json ebias=1 fb38=5"
A2="dhat=3 dhf=rls gb=1 hsub=1"
P=$E/work/mc_final_vert2.py
while ! grep -q "^FIN" $E/progress.txt; do sleep 2; done
echo "E2 2080 debut (run3) $(TZ=Europe/Paris date +%T)" >> $E/progress.txt
nice -n 10 python $P $C orb="NRHO L2" $F $A2 dthr=-0.01 dmf=1 tov=1 i0=2080 n=10 out=E2.jsonl >> $E/log.txt 2>&1
for s in 2010 2020; do echo "E4 $s debut (run3) $(TZ=Europe/Paris date +%T)" >> $E/progress.txt
nice -n 10 python $P $C orb="NRHO L2" $F $A2 dthr=0.02 eu_ug=100 tov=1 i0=$s n=10 out=E4.jsonl >> $E/log.txt 2>&1; done
echo "FIN3 $(TZ=Europe/Paris date +%T)" >> $E/progress.txt
