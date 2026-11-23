#!/bin/sh
# Etapes 1 et 2 (copie adaptee de run_tw_rejeu.sh du 22 nov. c2 ; chemins de scratch remplaces)
W=$(dirname $(readlink -f $0)); cd /home/claude/enceladus-project; PY="nice -n 10 python"
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F2="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$W/DELTAS_v2.csv sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
echo "E1 nominal tmax=500 debut $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
$PY $W/nom_tw.py orb="NRHO L2" tmax=500 ref=$W/nominal_NRHO_L2.pkl >> $W/progress.txt 2>&1 || { echo "ERREUR nominal tmax=500 different" >> $W/progress.txt; exit 1; }
$PY $W/mc_final_vert2.py $C orb="NRHO L2" $F2 $A2 tmax=500 i0=1129 n=1 out=R1_1129.jsonl >> $W/log_tw.txt 2>&1 || { echo "ERREUR R1" >> $W/progress.txt; exit 1; }
( cd $W && python3 -I cmp_id.py REF_CHK_L2_1129.jsonl R1_1129.jsonl 1129 ) >> $W/progress.txt 2>&1 || { echo "ERREUR R1 different" >> $W/progress.txt; exit 1; }
echo "E1 fin $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
for o in "tmax=1000" "tmax=400" "tmax=400 tb=1950 tlead=1035" "tmax=400 tb=2400 tlead=1260"; do
  echo "E2 [$o] debut $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
  $PY $W/nom_tw.py orb="NRHO L2" $o >> $W/progress.txt 2>&1 || echo "NOTE nominal [$o] en erreur" >> $W/progress.txt
done
echo "TERMINE $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
