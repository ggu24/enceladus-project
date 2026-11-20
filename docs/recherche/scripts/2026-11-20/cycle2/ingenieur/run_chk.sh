#!/bin/sh
cd /home/claude/enceladus-project
I=/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/ingenieur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/ingenieur/CODE_CONFIRMATOIRE/bstar.json ebias=1 fb38=5"
P=/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/ingenieur/CODE_CONFIRMATOIRE/mc_final_vert2.py
echo "chk debut $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
nice -n 10 python $P $C orb="NRHO L2" $F dthr=0 i0=2000 n=1 out=CHK_P4_2000.jsonl >> $I/log_chk.txt 2>&1
nice -n 10 python $P $C orb="NRHO L2" $F dhat=3 dhf=rls gb=1 hsub=1 dthr=0.02 i0=2000 n=1 out=CHK_P1_2000.jsonl >> $I/log_chk.txt 2>&1
nice -n 10 python $P $C orb="NRHO L2" $F dhat=3 dhf=rls gb=1 hsub=1 tov=1 dtab=$I/tests/dtab_eu.csv ids=2000,2001 out=CHK_dtab_eu.jsonl >> $I/log_chk.txt 2>&1
echo "chk fin $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
