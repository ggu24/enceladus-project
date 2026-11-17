#!/bin/sh
# Experimentateur cycle 3 : travailleur a file partagee pour (b) (blocs de 10 graines 500..720, reservation atomique par mkdir claims/<i0>).
# Usage : runq.sh <flux> [pid a attendre]. Flux A : avant chaque bloc, si p63/GO.sh existe (ecrit a la main apres amendement), lance (a) une fois.
cd /home/claude/enceladus-project
X=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle3/experimentateur
FLUX=$1
[ -n "$2" ] && while kill -0 $2 2>/dev/null; do sleep 5; done
mkdir -p $X/claims
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$X/v4/bstar.json ebias=1 fb38=5 nuwk=1 nuc=1.5 einfo=1"
for i0 in $(seq 500 10 720); do
  if [ "$FLUX" = A ] && [ -f $X/p63/GO.sh ] && mkdir $X/claims/p63 2>/dev/null; then
    echo "A P63 debut $(TZ=Europe/Paris date +%T)" >> $X/progress.txt; sh $X/p63/GO.sh >> $X/log_P63.txt 2>&1
    echo "A P63 FIN $(TZ=Europe/Paris date +%T)" >> $X/progress.txt
  fi
  mkdir $X/claims/$i0 2>/dev/null || continue
  echo "$FLUX V4_L2.jsonl debut $i0 $(TZ=Europe/Paris date +%T)" >> $X/progress.txt
  nice -n 10 python $X/v4/mc_final_v4.py $C orb="NRHO L2" $F i0=$i0 n=10 out=V4_L2.jsonl >> $X/log_$FLUX.txt 2>&1
done
if [ "$FLUX" = A ] && [ -f $X/p63/GO.sh ] && mkdir $X/claims/p63 2>/dev/null; then
  echo "A P63 debut $(TZ=Europe/Paris date +%T)" >> $X/progress.txt; sh $X/p63/GO.sh >> $X/log_P63.txt 2>&1; echo "A P63 FIN $(TZ=Europe/Paris date +%T)" >> $X/progress.txt
fi
echo "$FLUX FIN file $(TZ=Europe/Paris date +%T)" >> $X/progress.txt
