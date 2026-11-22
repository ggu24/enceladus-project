#!/bin/sh
# Mini-pilotes du cycle 2 (22 nov. 2026, ~04:45-07:00), prepares par l'Ingenieur au cycle 1. NE PAS lancer avant la fin du confirmatoire v3.
#  a : P3 (Halo P3 L1), A3 = A'' + nurel=1e-3 contre A'' apparie, graines 2900-2929 (plage exploratoire 2000-2999, Q80 ; libre : scan_graines.py)
#  b : htrn=5 (TRN sous 5 km, Q95), NRHO L2, A3 contre A'' apparie, graines 2930-2959
# Configuration = run_confirmatoire_v3.sh (C, F, A2, N3) ; seuls changent : table DELTAS_c2.csv, graines, orbite (a) ou htrn=5 (b), noms de fichiers.
# Usage : sh run_c2.sh a  et  sh run_c2.sh b  (en parallele, 1 coeur chacun) ; DRY=1 : essai a blanc avec stub_mc.py (aucune simulation).
# Arret au premier ecart : dossier deja present, sha256sum -c, code retour non nul, nombre de lignes different de +5 par bloc.
X=${1:?a ou b}; case $X in a|b) ;; *) echo "argument a ou b"; exit 2;; esac
S=/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle1/ingenieur/cycle2
CODE=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21/cycle4/pilote/code
NOMD=${NOMD:-/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/run_v3}
D=${D:-/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle2/pil_$X}
[ -e "$D" ] && { echo "ERREUR : $D existe deja (dossier neuf exige)"; exit 1; }
mkdir -p "$D" || exit 1
for f in mc_final_vert2.py mc_term_TR.py seq.py bstar.json; do cp "$CODE/$f" "$D/" || exit 1; done
for f in nominal_NRHO_L2.pkl nominal_Halo_P3_L1.pkl; do cp "$NOMD/$f" "$D/" || exit 1; done
for f in DELTAS_c2.csv gen_table_c2.py run_c2.sh SHA_C2.txt; do cp "$S/$f" "$D/" || exit 1; done
W=$D; T=$W/DELTAS_c2.csv
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$T sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
N3="nurel=1e-3"
if [ "$X" = a ]; then ORB="Halo P3 L1"; G0=2900; CC=$C; TAG=P3
else ORB="NRHO L2"; G0=2930; CC=$(echo "$C" | sed 's/htrn=30/htrn=5/'); TAG=H5
  echo "$CC" | grep -q ' htrn=5 ' || { echo "ERREUR substitution htrn" >> $W/progress.txt; exit 1; }; fi
P=$W/mc_final_vert2.py; PY="nice -n 10 python"
if [ "${DRY:-0}" = 1 ]; then cp "$S/stub_mc.py" "$W/stub_mc.py"; P=$W/stub_mc.py; PY="python3"; fi
echo "CMD sh run_c2.sh $X (DRY=${DRY:-0}) ORB=[$ORB] graines $G0-$((G0+29)) C=[$CC] F=[$F] A2=[$A2] N3=[$N3] debut $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
( cd "$W" && sha256sum -c SHA_C2.txt ) >> $W/progress.txt 2>&1 || { echo "ERREUR sha256sum -c" >> $W/progress.txt; exit 1; }
( cd "$W" && python3 -I gen_table_c2.py DELTAS_regen.csv && cmp DELTAS_c2.csv DELTAS_regen.csv ) >> $W/progress.txt 2>&1 || { echo "ERREUR table non reproductible" >> $W/progress.txt; exit 1; }
nl() { [ -f "$1" ] && wc -l < "$1" || echo 0; }
run() { # $1 bras  $2 fichier  $3 i0  reste : options
  arm=$1; out=$2; b=$3; shift 3
  n0=$(nl $W/$out)
  $PY $P "$@" i0=$b n=5 out=$out >> $W/log_$TAG.txt 2>&1 || { echo "ERREUR $arm $b code $?" >> $W/progress.txt; exit 1; }
  n1=$(nl $W/$out)
  [ $((n1 - n0)) -eq 5 ] || { echo "ERREUR $arm $b lignes $n0 -> $n1" >> $W/progress.txt; exit 1; }
  echo "$arm $b fin $(TZ=Europe/Paris date +%T) lignes $n1" >> $W/progress.txt
}
for b in $(seq $G0 5 $((G0 + 25))); do   # blocs de 5 graines, bras A3 puis A'' (appariement conserve si arret)
  run A3 C2_${TAG}_A3.jsonl $b $CC orb="$ORB" $F $A2 $N3 || exit 1
  run A2 C2_${TAG}_A2.jsonl $b $CC orb="$ORB" $F $A2 || exit 1
done
echo "TERMINE $X $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
