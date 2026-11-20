#!/bin/sh
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$D/work/bstar.json ebias=1 fb38=5"
A2="dhat=3 dhf=rls gb=1 hsub=1"
P=$D/work/mc_final_vert2.py
for st in "S1 2010" "S2 2060" "S3 2060" "S1 2020" "S2 2070" "S3 2070" "S2 2080" "S3 2080" "S4 2000" "S4 2010"; do
 set -- $st; cas=$1; s=$2
 case $cas in
  S1) X="$A2 dthr=0.02 eu_ug=100 sbf_ug=100 tov=1";;
  S2) X="$A2 sb=9.80665e-4 tov=1";;
  S3) X="sb=9.80665e-4 tov=1";;
  S4) X="$A2 dthr=0.02 eu_ug=300 sbf_ug=300 tov=1";;
 esac
 echo "$cas $s debut $(TZ=Europe/Paris date +%T) $X" >> $D/progress.txt
 nice -n 10 python $P $C orb="NRHO L2" $F $X i0=$s n=10 out=$cas.jsonl >> $D/log.txt 2>&1
done
echo "FIN $(TZ=Europe/Paris date +%T)" >> $D/progress.txt
