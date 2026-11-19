#!/bin/sh
cd /home/claude/enceladus-project
I=/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$I/work/bstar.json ebias=1 fb38=5"
P=$I/work/mc_final_vert2.py
echo "debut $(TZ=Europe/Paris date +%T)" > $I/tests/progress.txt
# (tests jouets deja faits)
# (T_R4p_gb deja fait, hsub non concerne)


nice -n 10 python $P $C orb="NRHO L2" $F tmin=0 guard=1 dhat=3 dhf=rls gb=1 hsub=1 ids=1072 out=T_1072_A2P_d0.jsonl >> $I/tests/log.txt 2>&1
echo "fin $(TZ=Europe/Paris date +%T)" >> $I/tests/progress.txt
