#!/bin/sh
# Experimentateur cycle 2 (17 nov. 2026). Usage : run2.sh <flux> <motif d'attente> ; <flux> = A ou B.
#  Flux A : (a) filet fb38=5 FORCE (fbth=-1) graines 440..499 -> FB5F_L2.jsonl ; puis (b) aimmap=1 graines 360..419 -> AIM1_L2_A.jsonl
#  Flux B : (b) aimmap=1 graines 210..359 -> AIM1_L2_B.jsonl
# Attend que le motif apparaisse dans cycle1/experimentateur/progress.txt (fin du balayage q_c sur un coeur).
cd /home/claude/enceladus-project
X=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle2/experimentateur
P1=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle1/experimentateur/progress.txt
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$X/bstar.json ebias=1 fb38=5"
until grep -q "$2" $P1; do sleep 15; done
blk() { # $1 sortie $2 i0 $3 options supplementaires
  echo "$FLUX $1 debut $2 $(TZ=Europe/Paris date +%T)" >> $X/progress.txt
  nice -n 10 python $X/mc_final_v2.py $C orb="NRHO L2" $F $3 i0=$2 n=10 out=$1 >> $X/log_$FLUX.txt 2>&1
}
FLUX=$1
if [ "$1" = A ]; then
  for i0 in $(seq 440 10 490); do blk FB5F_L2.jsonl $i0 "fbth=-1"; done
  echo "A FB5F_L2.jsonl FIN $(TZ=Europe/Paris date +%T)" >> $X/progress.txt
  for i0 in $(seq 360 10 410); do blk AIM1_L2_A.jsonl $i0 "aimmap=1"; done
else
  for i0 in $(seq 210 10 350); do blk AIM1_L2_B.jsonl $i0 "aimmap=1"; done
fi
echo "$1 FIN $(TZ=Europe/Paris date +%T)" >> $X/progress.txt
