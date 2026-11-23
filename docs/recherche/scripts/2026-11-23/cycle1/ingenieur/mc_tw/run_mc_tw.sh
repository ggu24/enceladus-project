#!/bin/sh
# Test de stress T/W (exploratoire, beta* gele) ; PREVISIONS_TW.md hache avant (SHA_PREVISIONS.txt). Usage : sh run_mc_tw.sh <tag> <i0> <n> <options T/W...>
W=$(dirname $(readlink -f $0)); cd /home/claude/enceladus-project
tag=$1; i0=$2; n=$3; shift 3
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$W/DELTAS_tw.csv sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"; N3="nurel=1e-3"
( cd $W && sha256sum -c SHA_PREVISIONS.txt ) >> $W/progress.txt 2>&1 || { echo "ERREUR sha" >> $W/progress.txt; exit 1; }
echo "CMD $tag i0=$i0 n=$n [$*] C=[$C] F=[$F] A2=[$A2] N3=[$N3] debut $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
b=$i0; e=$((i0 + n))
while [ $b -lt $e ]; do
  nice -n 10 python $W/mc_final_vert2.py $C orb="NRHO L2" $F $A2 $N3 "$@" i0=$b n=1 out=TW_$tag.jsonl >> $W/log_$tag.txt 2>&1 || { echo "ERREUR $tag $b" >> $W/progress.txt; exit 1; }
  echo "$tag $b fin $(TZ=Europe/Paris date +%T)" >> $W/progress.txt; b=$((b + 1))
done
echo "$tag TERMINE $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
