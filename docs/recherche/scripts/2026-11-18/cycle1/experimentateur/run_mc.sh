#!/bin/sh
# Experimentateur nuit 18 nov. cycle 1 : configuration finale (identique au confirmatoire du 17), NRHO L2, graines 730..789 par blocs de 10,
# puis Q56 (nuwk=0/1, einfo=2) sur 514, 521, 527.
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle1/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$D/final/bstar.json ebias=1 fb38=5"
for i0 in 730 740 750 760 770 780; do
  echo "FINAL_L2_730 debut $i0 $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
  nice -n 10 python $D/final/mc_final.py $C orb="NRHO L2" $F i0=$i0 n=10 out=FINAL_L2_730_789.jsonl >> $D/log_final.txt 2>&1
done
echo "FINAL_L2_730 FIN $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
F4="beta=0.02995 bprof=$D/v4/bstar.json ebias=1 fb38=5"
for s in 514 521 527; do for w in 0 1; do
  echo "Q56 $s nuwk=$w debut $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
  nice -n 10 python $D/v4/mc_final_v4.py $C orb="NRHO L2" $F4 nuwk=$w einfo=2 i0=$s n=1 out=Q56_nuwk${w}_E2.jsonl >> $D/log_q56b.txt 2>&1
done; done
echo "Q56 FIN $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
