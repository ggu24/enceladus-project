#!/bin/sh
# Experimentateur cycle 1 (17 nov.) : flux $1 = "NRHO L2" ou "Halo P3 L1", sortie $2 ; graines 190..419 par blocs de 10.
cd /home/claude/enceladus-project
I=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle1/ingenieur
D=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle1/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$I/bstar.json ebias=1 fb38=5"
for i0 in $(seq 190 10 410); do
  echo "$2 debut $i0 $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
  nice -n 10 python $I/mc_final.py $C orb="$1" $F i0=$i0 n=10 out=../experimentateur/$2 >> $D/log_$2.txt 2>&1
done
echo "$2 FIN $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
