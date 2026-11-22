#!/bin/sh
# Rejeu du defaut (plan v3 par. 7 etape 5) + calcul des nominaux (caches) avant le confirmatoire v3.
cd /home/claude/enceladus-project
W=/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/run_v3
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F0="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5"
F2="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$W/DELTAS_v2.csv sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
P=$W/mc_final_vert2.py
a() { nice -n 10 python $P $C orb="NRHO L2" $F0 dthr=0 i0=2000 n=1 out=CHK_P4_2000.jsonl >> $W/log_chk.txt 2>&1
      nice -n 10 python $P $C orb="NRHO L2" $F0 $A2 dthr=0.02 i0=2000 n=1 out=CHK_P1_2000.jsonl >> $W/log_chk.txt 2>&1
      nice -n 10 python $P $C orb="NRHO L2" $F2 $A2 i0=1129 n=1 out=CHK_L2_1129.jsonl >> $W/log_chk.txt 2>&1; echo "a fin $(TZ=Europe/Paris date +%T)" >> $W/chk_progress.txt; }
b() { nice -n 10 python $P $C orb="Halo P3 L1" $F2 $A2 i0=1500 n=1 out=CHK_P3_1500.jsonl >> $W/log_chkb.txt 2>&1; echo "b fin $(TZ=Europe/Paris date +%T)" >> $W/chk_progress.txt; }
echo "chk debut $(TZ=Europe/Paris date +%T)" >> $W/chk_progress.txt
a & b & wait
