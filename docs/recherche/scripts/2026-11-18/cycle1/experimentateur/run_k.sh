#!/bin/sh
# Branche K (PREREG amendement A2). usage : run_k.sh <flux 1|2> <i_debut> <i_fin>
cd /home/claude/enceladus-project
E=/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle1/experimentateur
K=$E/K
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$K/bstar.json ebias=1 fb38=5 guid=p63 p63tgo=jerk p63tgo2=jerk p63jz=3e-4 p63h=1000 p63d=1000 p63vz=5 p63vh=10 p63az=0.03 p63sw=150 p63klump=1 p63thr=0.78 p63igm=demand p63ignthr=0.88 p63tgoc=10"
i0=$2
while [ $i0 -le $3 ]; do
  echo "K f$1 debut $i0 $(TZ=Europe/Paris date +%T)" >> $E/progress.txt
  nice -n 10 python $K/mc_klumpp.py $C orb="NRHO L2" $F i0=$i0 n=10 out=K_L2_730_789_f$1.jsonl >> $E/log_k_f$1.txt 2>&1
  i0=$(( i0 + 10 ))
done
echo "K f$1 FIN $(TZ=Europe/Paris date +%T)" >> $E/progress.txt
