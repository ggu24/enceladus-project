#!/bin/sh
E=$(dirname $(readlink -f $0)); W=$E/code; cd /home/claude/enceladus-project
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$W/DELTAS_fbv.csv sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
while read tag k h g; do
  nice -n 10 python $W/mc_final_vert2.py $C orb="NRHO L2" $F $A2 fbv=1 fbvk=$k fbv0=1.0 fbvh=$h ids=$g out=S_$tag.jsonl >> $E/log_$1.txt 2>&1 || echo "ERREUR $tag $g" >> $E/progress.txt
  echo "$tag $g fin $(TZ=Europe/Paris date +%T)" >> $E/progress.txt
done < $E/jobs$1.txt
echo "TERMINE $1 $(TZ=Europe/Paris date +%T)" >> $E/progress.txt
