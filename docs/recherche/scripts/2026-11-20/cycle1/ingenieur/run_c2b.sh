#!/bin/sh
cd /home/claude/enceladus-project
I=/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle1/ingenieur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$I/work3/bstar.json ebias=1 fb38=5"
P=$I/work3/mc_final_vert2.py
X2="dhat=4 dpri=0.008 dpk=0.0024 dhf=rls gb=1 hsub=1"; XA="dhat=3 dhf=rls gb=1 hsub=1"
echo "C2b 2120 debut $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
nice -n 10 python $P $C orb="NRHO L2" $F $X2 dthr=0.008 i0=2120 n=10 out=C2b_P08.jsonl >> $I/log_c2b.txt 2>&1
nice -n 10 python $P $C orb="NRHO L2" $F $X2 dthr=0 i0=2120 n=10 out=C2b_P00.jsonl >> $I/log_c2b.txt 2>&1
echo "C2b 2130 debut $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
for i in 2130 2131 2132 2133 2134; do
nice -n 10 python $P $C orb="NRHO L2" $F $X2 dthr=0.008 ids=$i out=C2b_P08.jsonl >> $I/log_c2b.txt 2>&1
nice -n 10 python $P $C orb="NRHO L2" $F $XA dthr=0.008 ids=$i out=A2b_P08.jsonl >> $I/log_c2b.txt 2>&1
nice -n 10 python $P $C orb="NRHO L2" $F $X2 dthr=0 ids=$i out=C2b_P00.jsonl >> $I/log_c2b.txt 2>&1
nice -n 10 python $P $C orb="NRHO L2" $F $XA dthr=0 ids=$i out=A2b_P00.jsonl >> $I/log_c2b.txt 2>&1
echo "graine $i fin $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
done
echo "FIN C2b $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
