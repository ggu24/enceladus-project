#!/bin/sh
# Mini-pilote EXPLORATOIRE htrn=5 (Q95 ; decision du cycle 1, 22 nov. 2026). Prepare par l'Ingenieur au cycle 2 ; a lancer au cycle 3 APRES la fin du confirmatoire v3.
# NRHO L2, A3 = A'' + nurel=1e-3 contre A'' apparie, graines 2930-2989 (60 paires), beta* gele (bstar.json du v3), options = run_confirmatoire_v3.sh sauf htrn=5 et la table.
# Usage : sh run_h5.sh 1 (2930-2959)  et  sh run_h5.sh 2 (2960-2989), un coeur chacun ; DRY=1 : essai a blanc (stub_mc.py, aucune simulation).
# Arret au premier ecart : dossier deja present, sha256sum -c, table non reproductible, code retour non nul, nombre de lignes different de +5 par bloc.
X=${1:?1 ou 2}; case $X in 1) G0=2930;; 2) G0=2960;; *) echo "argument 1 ou 2"; exit 2;; esac
S=/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle2/ingenieur/h5
CODE=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21/cycle4/pilote/code
NOMD=${NOMD:-/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/run_v3}
D=${D:-/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle3/h5_$X}
[ -e "$D" ] && { echo "ERREUR : $D existe deja (dossier neuf exige)"; exit 1; }
mkdir -p "$D" || exit 1
for f in mc_final_vert2.py mc_term_TR.py seq.py bstar.json; do cp "$CODE/$f" "$D/" || exit 1; done
for f in nominal_NRHO_L2.pkl nominal_Halo_P3_L1.pkl; do cp "$NOMD/$f" "$D/" || exit 1; done
for f in DELTAS_h5.csv gen_table_h5.py run_h5.sh SHA_H5.txt; do cp "$S/$f" "$D/" || exit 1; done
W=$D; T=$W/DELTAS_h5.csv
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=5 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$T sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
N3="nurel=1e-3"
P=$W/mc_final_vert2.py; PY="nice -n 10 python"
if [ "${DRY:-0}" = 1 ]; then cp "$S/../stub_mc.py" "$W/stub_mc.py"; P=$W/stub_mc.py; PY="python3"; fi
echo "CMD sh run_h5.sh $X (DRY=${DRY:-0}) graines $G0-$((G0+29)) C=[$C] F=[$F] A2=[$A2] N3=[$N3] debut $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
( cd "$W" && sha256sum -c SHA_H5.txt ) >> $W/progress.txt 2>&1 || { echo "ERREUR sha256sum -c" >> $W/progress.txt; exit 1; }
( cd "$W" && python3 -I gen_table_h5.py DELTAS_regen.csv && cmp DELTAS_h5.csv DELTAS_regen.csv ) >> $W/progress.txt 2>&1 || { echo "ERREUR table non reproductible" >> $W/progress.txt; exit 1; }
nl() { [ -f "$1" ] && wc -l < "$1" || echo 0; }
run() {
  arm=$1; out=$2; b=$3; shift 3
  n0=$(nl $W/$out)
  $PY $P "$@" i0=$b n=5 out=$out >> $W/log_H5.txt 2>&1 || { echo "ERREUR $arm $b code $?" >> $W/progress.txt; exit 1; }
  n1=$(nl $W/$out)
  [ $((n1 - n0)) -eq 5 ] || { echo "ERREUR $arm $b lignes $n0 -> $n1" >> $W/progress.txt; exit 1; }
  echo "$arm $b fin $(TZ=Europe/Paris date +%T) lignes $n1" >> $W/progress.txt
}
for b in $(seq $G0 5 $((G0 + 25))); do   # blocs de 5 graines, A3 puis A'' (appariement conserve si arret)
  run A3 C2_H5_A3.jsonl $b $C orb="NRHO L2" $F $A2 $N3 || exit 1
  run A2 C2_H5_A2.jsonl $b $C orb="NRHO L2" $F $A2 || exit 1
done
echo "TERMINE $X $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
