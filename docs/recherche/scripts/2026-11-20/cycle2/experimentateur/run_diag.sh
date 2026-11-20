#!/bin/sh
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$D/diag/bstar.json ebias=1 fb38=5"
echo "DIAG debut $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
nice -n 10 python $D/diag/mc_final_vert2.py $C orb="NRHO L2" $F dhat=3 dhf=rls gb=1 hsub=1 dthr=0.02 eu_ug=300 sbf_ug=300 tov=1 diag=1 ids=2009,2011,2017,2001 out=DIAG_S4.jsonl >> $D/log_diag.txt 2>&1
echo "DIAG fin $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
