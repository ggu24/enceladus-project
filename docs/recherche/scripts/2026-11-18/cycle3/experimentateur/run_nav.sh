#!/bin/sh
# Experimentateur nuit 18 nov. 2026 cycle 3 : sensibilite navigation (ANGLE (a)). Configuration finale A (= run_mc.sh, options C et F), NRHO L2, graines 960..989.
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle3/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0"
F="beta=0.02995 bprof=$D/final/bstar.json ebias=1 fb38=5"
S=$D/final/mc_final_trnx.py
# controle de defaut identique : script d'origine (sha a7ec109b) sur la graine 960, cas (iv)
echo "CHK960 debut $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
nice -n 10 python $D/final/mc_final.py $C smap=40 smapz=60 orb="NRHO L2" $F i0=960 n=1 out=CHK960_orig.jsonl >> $D/log_nav.txt 2>&1
for cas in iv i iii ii; do
  case $cas in
    iv)  X="smap=40 smapz=60" ;;
    i)   X="smap=80 smapz=120" ;;
    iii) X="smap=40 smapz=60 ebs=80 ebsz=120" ;;
    ii)  X="smap=40 smapz=60 trnx=2" ;;
  esac
  echo "NAV_$cas debut $(TZ=Europe/Paris date +%T) $X" >> $D/progress.txt
  nice -n 10 python $S $C $X orb="NRHO L2" $F i0=960 n=30 out=NAV_$cas.jsonl >> $D/log_nav.txt 2>&1
done
echo "NAV FIN $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
