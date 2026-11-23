#!/bin/sh
# Pilote filet releve (23 nov. 2026, cycle 2, Ingenieur) -- bras A'' (filet d'origine, SANS fbv), NRHO L2, graines 5000-5399.
# Options = bras A2 de run_confirmatoire_v3.sh (2026-11-22/confirmatoire) a l'identique ; seule la table change (DELTAS_fbv.csv, SeedSequence(20261130)).
# Usage : sh run_bras_A2.sh <p1|p2>   (p1 : 5000-5199 ; p2 : 5200-5399), lots de 10, controle du nombre de lignes, FIN_A2_<p> a la fin.
I=$(dirname $(readlink -f $0)); W=$I/code; T=$W/DELTAS_fbv.csv; cd /home/claude/enceladus-project
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$T sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
p=$1; case $p in p1) b0=5000;; p2) b0=5200;; *) echo "usage p1|p2"; exit 2;; esac
out=FBV_A2_$p.jsonl; PG=$I/progress.txt
( cd $I && sha256sum -c SHA_CODE.txt ) > /dev/null 2>&1 || { echo "ERREUR sha code $p $(TZ=Europe/Paris date +%T)" >> $PG; exit 1; }
echo "CMD A2 $p graines $b0-$((b0+199)) C=[$C] F=[$F] A2=[$A2] debut $(TZ=Europe/Paris date '+%F %T')" >> $PG
nl() { [ -f "$1" ] && wc -l < "$1" || echo 0; }
for b in $(seq $b0 10 $((b0 + 190))); do
  n0=$(nl $W/$out)
  nice -n 10 python $W/mc_final_vert2.py $C orb="NRHO L2" $F $A2 i0=$b n=10 out=$out >> $I/log_A2_$p.txt 2>&1 || { echo "ERREUR A2 $p $b code $?" >> $PG; exit 1; }
  n1=$(nl $W/$out)
  [ $((n1 - n0)) -eq 10 ] || { echo "ERREUR A2 $p $b lignes $n0 -> $n1" >> $PG; exit 1; }
  echo "A2 $p $b fin $(TZ=Europe/Paris date +%T) lignes $n1" >> $PG
done
echo "A2 $p TERMINE $(TZ=Europe/Paris date '+%F %T')" >> $PG; date > $I/FIN_A2_$p
