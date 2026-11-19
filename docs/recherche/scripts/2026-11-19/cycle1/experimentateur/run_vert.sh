#!/bin/sh
# Experimentateur nuit 19 nov. 2026 cycle 1 : voie verticale (Q68). Configuration finale A, NRHO L2, graines 1000..1029. PLAN.txt.
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$D/final/bstar.json ebias=1 fb38=5"
S=$D/final/mc_final_vert.py
echo "CHK1000 debut $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
nice -n 10 python $D/final/mc_final.py $C orb="NRHO L2" $F i0=1000 n=1 out=CHK1000_orig.jsonl >> $D/log_vert.txt 2>&1
for cas in iv vii v vi vii3 viii; do
  case $cas in
    iv)   X="" ;;
    vii)  X="dthr=0.02" ;;
    v)    X="asc=0.01 abias=5" ;;
    vi)   X="aloss=2000" ;;
    vii3) X="dthr=0.03" ;;
    viii) X="aout=38 aoutk=10" ;;
  esac
  echo "VERT_$cas debut $(TZ=Europe/Paris date +%T) $X" >> $D/progress.txt
  nice -n 10 python $S $C $X orb="NRHO L2" $F i0=1000 n=30 out=VERT_$cas.jsonl >> $D/log_vert.txt 2>&1
done
echo "VERT FIN $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
