#!/bin/sh
cd /home/claude/enceladus-project
I=/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle3/ingenieur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$I/work/bstar.json ebias=1 fb38=5"
A2="dhat=3 dhf=rls gb=1 hsub=1"
P=$I/work/mc_final_vert2.py
echo "B4 debut $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
nice -n 10 python $P $C orb="NRHO L2" $F $A2 dthr=0.02 eu_ug=300 sbf_ug=300 tov=1 bframe=1 i0=2000 n=10 out=B4.jsonl >> $I/log_bf.txt 2>&1 || echo "ERREUR B4" >> $I/progress.txt
echo "B1 debut $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
nice -n 10 python $P $C orb="NRHO L2" $F $A2 dthr=0.02 eu_ug=100 sbf_ug=100 tov=1 bframe=1 i0=2010 n=10 out=B1.jsonl >> $I/log_bf.txt 2>&1 || echo "ERREUR B1" >> $I/progress.txt
echo "B2 debut $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
nice -n 10 python $P $C orb="NRHO L2" $F $A2 sb=9.80665e-4 tov=1 bframe=1 i0=2060 n=10 out=B2.jsonl >> $I/log_bf.txt 2>&1 || echo "ERREUR B2" >> $I/progress.txt
echo "FIN $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
