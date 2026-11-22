#!/bin/sh
# Plan de rejeu d'identite du patch T/W (tmax=, tb=, tlead= ; DIFF_tw.diff) pour le run du 23 nov. Prepare par l'Ingenieur au cycle 2 (22 nov.). NE PAS LANCER cette nuit.
# Etape 0 : code_tw SANS option = code fige : graine 1129 (A'', options v2b) identique feuille a feuille a chk/CHK_L2_1129.jsonl.
# Etape 1 : tmax=500 explicite -> cache nominal_NRHO_L2_T500_tb1800_tl960.pkl RECALCULE ; attendu : nominal identique a nominal_NRHO_L2.pkl et graine 1129 identique.
#           (critere pre-declare : egalite exacte ; si le nominal differe, ARRET et diagnostic avant tout balayage)
# Etape 2 : faisabilite des nominaux 1000 N (tb=1800) et 400 N (tb=1800 puis tb=1950 tlead=1035 [SUPPOSE : allumage avance de la moitie de l'allongement]), sans MC.
# Usage : sh run_tw_rejeu.sh ; DRY=1 : essai a blanc (bouchon pour les tirages ; etapes nominales sautees). Duree estimee : 2 tirages (~40 s) + 4 nominaux (~15 s d'import + 10-30 s chacun) ~ 3-4 min sur 1 coeur.
S=/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle2/ingenieur/tw
CODE=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21/cycle4/pilote/code
REF=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-22/confirmatoire/chk/CHK_L2_1129.jsonl
DV2=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21/confirmatoire/DELTAS_v2.csv
NOMD=${NOMD:-/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/run_v3}
D=${D:-/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/run23/tw_rejeu}
[ -e "$D" ] && { echo "ERREUR : $D existe deja (dossier neuf exige)"; exit 1; }
mkdir -p "$D" || exit 1
cp "$S/code_tw/mc_final_vert2.py" "$S/code_tw/mc_term_TR.py" "$D/" || exit 1
for f in seq.py bstar.json; do cp "$CODE/$f" "$D/" || exit 1; done
for f in nominal_NRHO_L2.pkl nominal_Halo_P3_L1.pkl; do cp "$NOMD/$f" "$D/" || exit 1; done
for f in run_tw_rejeu.sh cmp_id.py nom_tw.py SHA_TW.txt; do cp "$S/$f" "$D/" || exit 1; done
cp "$DV2" "$D/DELTAS_v2.csv" && cp "$REF" "$D/REF_CHK_L2_1129.jsonl" || exit 1
W=$D
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F2="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$W/DELTAS_v2.csv sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
P=$W/mc_final_vert2.py; PY="nice -n 10 python"
if [ "${DRY:-0}" = 1 ]; then cp "$S/../stub_mc.py" "$W/stub_mc.py"; P=$W/stub_mc.py; PY="python3"; fi
echo "CMD sh run_tw_rejeu.sh (DRY=${DRY:-0}) C=[$C] F2=[$F2] A2=[$A2] debut $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
( cd "$W" && sha256sum -c SHA_TW.txt ) >> $W/progress.txt 2>&1 || { echo "ERREUR sha256sum -c" >> $W/progress.txt; exit 1; }
nl() { [ -f "$1" ] && wc -l < "$1" || echo 0; }
run() { tag=$1; out=$2; shift 2; n0=$(nl $W/$out)
  $PY $P "$@" i0=1129 n=1 out=$out >> $W/log_tw.txt 2>&1 || { echo "ERREUR $tag code $?" >> $W/progress.txt; exit 1; }
  n1=$(nl $W/$out); [ $((n1 - n0)) -eq 1 ] || { echo "ERREUR $tag lignes $n0 -> $n1" >> $W/progress.txt; exit 1; }
  echo "$tag fin $(TZ=Europe/Paris date +%T)" >> $W/progress.txt; }
chk() { [ "${DRY:-0}" = 1 ] && return 0; ( cd "$W" && python3 -I cmp_id.py REF_CHK_L2_1129.jsonl $1 1129 ) >> $W/progress.txt 2>&1 || { echo "ERREUR $1 different de la reference" >> $W/progress.txt; exit 1; }; }
run R0 R0_1129.jsonl $C orb="NRHO L2" $F2 $A2 || exit 1; chk R0_1129.jsonl || exit 1
if [ "${DRY:-0}" != 1 ]; then
  ( cd /home/claude/enceladus-project && $PY $W/nom_tw.py orb="NRHO L2" tmax=500 ref=$W/nominal_NRHO_L2.pkl ) >> $W/progress.txt 2>&1 || { echo "ERREUR nominal tmax=500 different (voir ecarts)" >> $W/progress.txt; exit 1; }
fi
run R1 R1_1129.jsonl $C orb="NRHO L2" $F2 $A2 tmax=500 || exit 1; chk R1_1129.jsonl || exit 1
if [ "${DRY:-0}" != 1 ]; then
  for o in "tmax=1000" "tmax=400" "tmax=400 tb=1950 tlead=1035"; do
    ( cd /home/claude/enceladus-project && $PY $W/nom_tw.py orb="NRHO L2" $o ) >> $W/progress.txt 2>&1 || echo "NOTE nominal [$o] en erreur (TargetingError ou infaisable) : voir log" >> $W/progress.txt
  done
fi
echo "TERMINE $(TZ=Europe/Paris date +%T)" >> $W/progress.txt
