#!/bin/sh
# Experimentateur cycle 3 (17 nov. 2026). Usage : run3.sh <flux> <script.py absolu> <sortie> <i_debut> <i_fin> "<options en plus>"
#  Lance <script> par blocs de 10 graines dans l'ordre, configuration finale commune C + orb="NRHO L2" + F, options en plus a la fin.
#  La sortie est ecrite par le script dans SON dossier (mc_final_v*.py : dirname(__file__)/out).
cd /home/claude/enceladus-project
X=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle3/experimentateur
D=$(dirname $2)
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$D/bstar.json ebias=1 fb38=5"
FLUX=$1
i0=$4
while [ $i0 -le $5 ]; do
  n=$(( $5 - i0 + 1 )); [ $n -gt 10 ] && n=10
  echo "$FLUX $3 debut $i0 $(TZ=Europe/Paris date +%T)" >> $X/progress.txt
  nice -n 10 python $2 $C orb="NRHO L2" $F $6 i0=$i0 n=$n out=$3 >> $X/log_$FLUX.txt 2>&1
  i0=$(( i0 + 10 ))
done
echo "$FLUX $3 FIN $(TZ=Europe/Paris date +%T)" >> $X/progress.txt
