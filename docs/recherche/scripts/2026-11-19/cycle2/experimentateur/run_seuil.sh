#!/bin/sh
# Experimentateur cycle 2 nuit 19 nov. 2026 : seuil de deficit de poussee sans remede. PLAN.txt.
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$D/final/bstar.json ebias=1 fb38=5"
S=$D/final/mc_final_vert.py
for cas in S0 S05 S10 S15; do
  case $cas in S0) X="";; S05) X="dthr=0.005";; S10) X="dthr=0.010";; S15) X="dthr=0.015";; esac
  echo "$cas debut $(TZ=Europe/Paris date +%T) $X" >> $D/progress.txt
  nice -n 10 python $S $C $X orb="NRHO L2" $F i0=1030 n=30 out=SEUIL_$cas.jsonl >> $D/log_seuil.txt 2>&1
done
echo "FIN $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
