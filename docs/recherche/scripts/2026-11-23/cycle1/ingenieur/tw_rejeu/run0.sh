#!/bin/sh
# Etape 0 (copie adaptee de run_tw_rejeu.sh, 22 nov. c2) : code_tw sans option, nominal recalcule par homotopie (cache absent)
W=$(dirname $(readlink -f $0)); cd /home/claude/enceladus-project
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F2="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$W/DELTAS_v2.csv sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
echo "R0 debut $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
nice -n 10 python $W/mc_final_vert2.py $C orb="NRHO L2" $F2 $A2 i0=1129 n=1 out=R0_1129.jsonl >> $W/log_tw.txt 2>&1 || { echo "ERREUR R0 $?" >> $W/progress.txt; exit 1; }
echo "R0 fin $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
