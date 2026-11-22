#!/bin/sh
# Instrumentation du PIRE temps d'appel du guidage (decision du cycle 1, 22 nov. 2026 ; manque n. 4 du papier). Prepare par l'Ingenieur au cycle 2.
# A lancer au cycle 3 APRES le mini-pilote htrn=5, sur UN coeur, l'autre AU REPOS (temps muraux non pollues). Code : COPIE du code fige + patch tinstr (DIFF_instr.diff),
# tinstr=0 => sortie identique au code fige (verifie a l'etape 0 par rejeu d'identite de la graine 1129, reference chk/CHK_L2_1129.jsonl du v3).
# Etape 1 : 30 tirages A3 (= A'' + nurel=1e-3, options du confirmatoire v3, NRHO L2), graines 2990-2999 et 3730-3749 (libres), tinstr=1, table DELTAS_instr.csv.
# [cycle 3] + etape 0b demandee par le Reviewer : graine 2800 du pilote nurel (options EXACTES de run_pil.sh : diag=1 nurel=1e-3, table DELTAS_PIL.csv) avec tinstr=1, contre PIL_N.jsonl.
# Usage : sh run_instr.sh ; DRY=1 : essai a blanc (bouchon ; l'etape 0 compare alors des lignes factices).
S=/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle3/ingenieur/instr
CODE=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21/cycle4/pilote/code
REF=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-22/confirmatoire/chk/CHK_L2_1129.jsonl
DV2=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21/confirmatoire/DELTAS_v2.csv
PIL=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21/cycle4/pilote
NOMD=${NOMD:-/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/run_v3}
D=${D:-/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle3/instr}
[ -e "$D" ] && { echo "ERREUR : $D existe deja (dossier neuf exige)"; exit 1; }
mkdir -p "$D" || exit 1
for f in mc_final_vert2.py mc_term_TR.py; do cp "$S/code_instr/$f" "$D/" || exit 1; done
for f in seq.py bstar.json; do cp "$CODE/$f" "$D/" || exit 1; done
for f in nominal_NRHO_L2.pkl nominal_Halo_P3_L1.pkl; do cp "$NOMD/$f" "$D/" || exit 1; done
for f in DELTAS_instr.csv gen_table_instr.py run_instr.sh cmp_id.py SHA_INSTR.txt; do cp "$S/$f" "$D/" || exit 1; done
cp "$DV2" "$D/DELTAS_v2.csv" && cp "$REF" "$D/REF_CHK_L2_1129.jsonl" && cp "$PIL/DELTAS_PIL.csv" "$D/DELTAS_PIL.csv" && cp "$PIL/PIL_N.jsonl" "$D/REF_PIL_N.jsonl" || exit 1
W=$D
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$W/DELTAS_instr.csv sb=9.80665e-4"
F2="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$W/DELTAS_v2.csv sb=9.80665e-4"
FP="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$W/DELTAS_PIL.csv sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
N3="nurel=1e-3"
P=$W/mc_final_vert2.py; PY="nice -n 10 python"
if [ "${DRY:-0}" = 1 ]; then cp "$S/../stub_mc.py" "$W/stub_mc.py"; P=$W/stub_mc.py; PY="python3"; fi
echo "CMD sh run_instr.sh (DRY=${DRY:-0}) C=[$C] F=[$F] A2=[$A2] N3=[$N3] tinstr=1 ; rejeu F2=[$F2] debut $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
( cd "$W" && sha256sum -c SHA_INSTR.txt ) >> $W/progress.txt 2>&1 || { echo "ERREUR sha256sum -c" >> $W/progress.txt; exit 1; }
( cd "$W" && python3 -I gen_table_instr.py DELTAS_regen.csv && cmp DELTAS_instr.csv DELTAS_regen.csv ) >> $W/progress.txt 2>&1 || { echo "ERREUR table non reproductible" >> $W/progress.txt; exit 1; }
nl() { [ -f "$1" ] && wc -l < "$1" || echo 0; }
run() {  # $1 etiquette  $2 fichier  $3 nombre attendu  reste : options
  tag=$1; out=$2; m=$3; shift 3
  n0=$(nl $W/$out)
  $PY $P "$@" out=$out >> $W/log_instr.txt 2>&1 || { echo "ERREUR $tag code $?" >> $W/progress.txt; exit 1; }
  n1=$(nl $W/$out)
  [ $((n1 - n0)) -eq $m ] || { echo "ERREUR $tag lignes $n0 -> $n1" >> $W/progress.txt; exit 1; }
  echo "$tag fin $(TZ=Europe/Paris date +%T) lignes $n1" >> $W/progress.txt
}
# Etape 0 : rejeu d'identite (A'', options v2b, comme run_chk_v3.sh) sans puis avec tinstr
run ID0 ID0_1129.jsonl 1 $C orb="NRHO L2" $F2 $A2 i0=1129 n=1 || exit 1
run ID1 ID1_1129.jsonl 1 $C orb="NRHO L2" $F2 $A2 tinstr=1 i0=1129 n=1 || exit 1
if [ "${DRY:-0}" != 1 ]; then
  ( cd "$W" && python3 -I cmp_id.py REF_CHK_L2_1129.jsonl ID0_1129.jsonl 1129 ) >> $W/progress.txt 2>&1 || { echo "ERREUR rejeu ID0 different de la reference" >> $W/progress.txt; exit 1; }
  ( cd "$W" && python3 -I cmp_id.py REF_CHK_L2_1129.jsonl ID1_1129.jsonl 1129 tinstr ) >> $W/progress.txt 2>&1 || { echo "ERREUR rejeu ID1 (tinstr) different de la reference" >> $W/progress.txt; exit 1; }
fi
# Etape 0b (Reviewer) : graine 2800 du pilote nurel, options exactes de run_pil.sh (diag=1 nurel=1e-3), avec tinstr=1
run ID2 ID2_2800.jsonl 1 $C orb="NRHO L2" $FP $A2 diag=1 nurel=1e-3 tinstr=1 i0=2800 n=1 || exit 1
if [ "${DRY:-0}" != 1 ]; then
  ( cd "$W" && python3 -I cmp_id.py REF_PIL_N.jsonl ID2_2800.jsonl 2800 tinstr ) >> $W/progress.txt 2>&1 || { echo "ERREUR rejeu ID2 (2800, nurel, tinstr) different de PIL_N" >> $W/progress.txt; exit 1; }
fi
# Etape 1 : 30 tirages A3 instrumentes, blocs de 5
for ids in 2990,2991,2992,2993,2994 2995,2996,2997,2998,2999 3730,3731,3732,3733,3734 3735,3736,3737,3738,3739 3740,3741,3742,3743,3744 3745,3746,3747,3748,3749; do
  run "TI $ids" TI_A3.jsonl 5 $C orb="NRHO L2" $F $A2 $N3 tinstr=1 ids=$ids || exit 1
done
echo "TERMINE $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
