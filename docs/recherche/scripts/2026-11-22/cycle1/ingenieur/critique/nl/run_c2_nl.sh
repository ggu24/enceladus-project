#!/bin/sh
# Pilote NL (nurel LOCAL, Theoricien 22 nov. c1, prop. N), A RETENIR PAR LE REVIEWER AVANT LANCEMENT. Prepare par l'Ingenieur (critique croisee c1). Ne pas lancer pendant le v3.
# NRHO L2, htrn=30 (configuration du v3), graines 4000-4029 (libres dans les 467 jsonl du depot), table DELTAS_nl.csv (SeedSequence(20261126)).
# Bras : A3 = A'' + nurel=1e-3 (code fige, nurl absent) contre NL = A3 + nurl=1, sur le MEME code patche (nurl=0 => code d'origine par lecture).
# Code : CODEB (defaut : code_b2 = patch du Theoricien + reinitialisation de TFV deplacee APRES le garde-fou) ; seq.py, bstar.json : code fige.
# Usage : sh run_c2_nl.sh 1  et  sh run_c2_nl.sh 2  (deux coeurs : 4000-4014 / 4015-4029) ; DRY=1 : essai a blanc (stub_mc.py).
X=${1:?1 ou 2}; case $X in 1) G0=4000;; 2) G0=4015;; *) echo "argument 1 ou 2"; exit 2;; esac
S=/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle1/ingenieur/critique/nl
CODE=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21/cycle4/pilote/code
CODEB=${CODEB:-$S/code_b2}
NOMD=${NOMD:-/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/run_v3}
D=${D:-/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle2/pil_nl_$X}
[ -e "$D" ] && { echo "ERREUR : $D existe deja (dossier neuf exige)"; exit 1; }
mkdir -p "$D" || exit 1
for f in mc_final_vert2.py mc_term_TR.py; do cp "$CODEB/$f" "$D/" || exit 1; done
for f in seq.py bstar.json; do cp "$CODE/$f" "$D/" || exit 1; done
for f in nominal_NRHO_L2.pkl nominal_Halo_P3_L1.pkl; do cp "$NOMD/$f" "$D/" || exit 1; done
for f in DELTAS_nl.csv gen_table_nl.py run_c2_nl.sh SHA_NL.txt; do cp "$S/$f" "$D/" || exit 1; done
W=$D; T=$W/DELTAS_nl.csv
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$T sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
N3="nurel=1e-3"; NL="nurl=1"
P=$W/mc_final_vert2.py; PY="nice -n 10 python"
if [ "${DRY:-0}" = 1 ]; then cp "$S/../../cycle2/stub_mc.py" "$W/stub_mc.py"; P=$W/stub_mc.py; PY="python3"; fi
echo "CMD sh run_c2_nl.sh $X (DRY=${DRY:-0}) CODEB=$CODEB graines $G0-$((G0+14)) C=[$C] F=[$F] A2=[$A2] N3=[$N3] NL=[$NL] debut $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
( cd "$W" && sha256sum -c SHA_NL.txt ) >> $W/progress.txt 2>&1 || { echo "ERREUR sha256sum -c" >> $W/progress.txt; exit 1; }
( cd "$W" && python3 -I gen_table_nl.py DELTAS_regen.csv && cmp DELTAS_nl.csv DELTAS_regen.csv ) >> $W/progress.txt 2>&1 || { echo "ERREUR table non reproductible" >> $W/progress.txt; exit 1; }
nl() { [ -f "$1" ] && wc -l < "$1" || echo 0; }
run() {
  arm=$1; out=$2; b=$3; shift 3
  n0=$(nl $W/$out)
  $PY $P "$@" i0=$b n=5 out=$out >> $W/log_NL.txt 2>&1 || { echo "ERREUR $arm $b code $?" >> $W/progress.txt; exit 1; }
  n1=$(nl $W/$out)
  [ $((n1 - n0)) -eq 5 ] || { echo "ERREUR $arm $b lignes $n0 -> $n1" >> $W/progress.txt; exit 1; }
  echo "$arm $b fin $(TZ=Europe/Paris date +%T) lignes $n1" >> $W/progress.txt
}
for b in $(seq $G0 5 $((G0 + 10))); do
  run A3 C2_NL_A3.jsonl $b $C orb="NRHO L2" $F $A2 $N3 || exit 1
  run NL C2_NL_NL.jsonl $b $C orb="NRHO L2" $F $A2 $N3 $NL || exit 1
done
echo "TERMINE $X $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
