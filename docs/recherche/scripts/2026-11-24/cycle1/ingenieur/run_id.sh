#!/bin/sh
W=/tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur/code; P=/tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur/progress.txt; cd /home/claude/enceladus-project
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F2="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$W/DELTAS_v2.csv sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
echo "ID0 debut $(TZ=Europe/Paris date +%T)" >> $P
nice -n 10 python $W/mc_final_vert2.py $C orb="NRHO L2" $F2 $A2 i0=1129 n=1 out=ID0_1129.jsonl > /tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur/log_id0.txt 2>&1 || echo "ERREUR ID0" >> $P
echo "ID0 fin $(TZ=Europe/Paris date +%T)" >> $P
( cd /tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur && python3 -I cmp_id.py ID_1129.jsonl code/ID0_1129.jsonl 1129 ; python3 -I cmp_id.py V4_1129.jsonl code/ID0_1129.jsonl 1129 ) >> $P 2>&1
