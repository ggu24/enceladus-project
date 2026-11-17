#!/bin/sh
# Q50 exploratoire : attend la fin du flux $1 (ligne "$1 FIN" dans progress.txt) puis balaye les couples (qm,ebs) donnes en $2..
# NRHO L2, graines 420..439, configuration finale sauf qm/ebs. Sorties QC_qm<qm>_ebs<ebs>.jsonl.
cd /home/claude/enceladus-project
I=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle1/ingenieur
D=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle1/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$I/bstar.json ebias=1 fb38=5"
W=$1; shift
until grep -q "$W FIN" $D/progress.txt; do sleep 20; done
for c in "$@"; do
  qm=${c%%,*}; ebs=${c##*,}
  echo "QC qm=$qm ebs=$ebs debut $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
  nice -n 10 python $I/mc_final.py $C orb="NRHO L2" $F qm=$qm ebs=$ebs i0=420 n=20 out=../experimentateur/QC_qm${qm}_ebs${ebs}.jsonl >> $D/log_QC.txt 2>&1
done
echo "QC FIN ($W) $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
