#!/bin/sh
# Confirmatoire A'' (21 nov. 2026) -- PLAN_CONFIRMATOIRE_A2P_v2.md + AMENDEMENT_v2a (A1 nom d'orbite, A2 erreurs visibles + controle +10 lignes, A3 dossier neuf, B1 commande en tete).
# Derive de run_confirmatoire.sh (sha 00e9edcc...) ; seuls changent : chemins W/T, A1, A2, B1.
cd /home/claude/enceladus-project
W=${W:?W requis}; T=$W/DELTAS_v2.csv
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$T sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
P=$W/mc_final_vert2.py
echo "CMD C=[$C] F=[$F] A2=[$A2] debut $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
nl() { [ -f "$1" ] && wc -l < "$1" || echo 0; }
run() { # $1 tag  $2 out  $3 i0  reste : options
  tag=$1; out=$2; b=$3; shift 3
  n0=$(nl $W/$out)
  nice -n 10 python $P "$@" i0=$b n=10 out=$out >> $W/log_$tag.txt 2>&1 || { echo "ERREUR $tag $b code $?" >> $W/progress.txt; exit 1; }
  n1=$(nl $W/$out)
  [ $((n1 - n0)) -eq 10 ] || { echo "ERREUR $tag $b lignes $n0 -> $n1" >> $W/progress.txt; exit 1; }
  echo "$tag $b fin $(TZ=Europe/Paris date +%T) lignes $n1" >> $W/progress.txt
}
p1() { for b in $(seq 1100 10 1480); do run L2 CONF_L2.jsonl $b $C orb="NRHO L2" $F $A2 || exit 1; done; echo "P1 TERMINE $(TZ=Europe/Paris date +%T)" >> $W/progress.txt; }
p2() { for b in $(seq 1100 10 1190); do run A CONF_A.jsonl $b $C orb="NRHO L2" $F || exit 1; done
       for b in $(seq 1500 10 1720); do run P3 CONF_P3.jsonl $b $C orb="Halo P3 L1" $F $A2 || exit 1; done; echo "P2 TERMINE $(TZ=Europe/Paris date +%T)" >> $W/progress.txt; }
p1 & p2 & wait
