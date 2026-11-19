#!/bin/sh
cd /home/claude/enceladus-project
I=/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$I/base/bstar.json ebias=1 fb38=5"
nice -n 10 python $I/base/mc_final.py $C orb="NRHO L2" $F i0=1060 n=1 out=CHK1060_base.jsonl > $I/log_chk.txt 2>&1
nice -n 10 python $I/work/mc_final.py $C orb="NRHO L2" $F guard=0 i0=1060 n=1 out=CHK1060_work_g0.jsonl >> $I/log_chk.txt 2>&1
nice -n 10 python $I/work/mc_final.py $C orb="NRHO L2" $F tmin=0.6 i0=1060 n=1 out=SMOKE1060_t06.jsonl >> $I/log_chk.txt 2>&1
echo FIN >> $I/log_chk.txt
