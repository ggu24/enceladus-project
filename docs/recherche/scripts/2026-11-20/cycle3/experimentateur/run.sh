#!/bin/sh
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle3/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
A2="dhat=3 dhf=rls gb=1 hsub=1"
echo "CHK debut $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
nice -n 10 python $D/ts/mc_final_vert2.py $C orb="NRHO L2" beta=0.02995 bprof=$D/ts/bstar.json ebias=1 fb38=5 $A2 dthr=0.02 eu_ug=300 sbf_ug=300 tov=1 i0=2000 n=1 out=CHK_2000.jsonl >> $D/log.txt 2>&1
for s in 2000 2010; do
 echo "TS $s debut $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
 nice -n 10 python $D/ts/mc_final_vert2.py $C orb="NRHO L2" beta=0.02995 bprof=$D/ts/bstar.json ebias=1 fb38=5 $A2 dthr=0.02 eu_ug=300 sbf_ug=300 euf=site tov=1 i0=$s n=10 out=TSITE.jsonl >> $D/log.txt 2>&1
done
for s in 2300 2310 2320; do
 echo "STRESS $s debut $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
 nice -n 10 python $D/fus/mc_final_vert2.py $C orb="NRHO L2" beta=0.02995 bprof=$D/fus/bstar.json ebias=1 fb38=5 $A2 dmf=1 tov=1 dtab=$D/STRESS.csv i0=$s n=10 out=STRESS.jsonl >> $D/log.txt 2>&1
done
echo "FIN $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
