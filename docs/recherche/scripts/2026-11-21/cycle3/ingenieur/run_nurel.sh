#!/bin/sh
# [Ingenieur 21 nov. nuit c3] EXPLORATOIRE, NON LANCE : rejeu des 9 filets L2 + 2 temoins avec diag=1 nurel=1e-3 (liberation de la reserve beta si nu > 1e-3). Prealable : rejouer 1 graine SANS nurel avec ce code (doit reproduire CONF_L2, diag seul ajout).
# [Ingenieur 21 nov. nuit c2] Rejeu instrumente (diag=1) de graines du confirmatoire L2, options EXACTES de run_confirmatoire_v2b.sh (C, F, A2, orb="NRHO L2").
# NON LANCE. A lancer APRES la fin de P3 (regle CPU v2c). Un tirage ~15-20 s (+ calcul du nominal au 1er appel, dossier neuf).
# Usage : sh run_diag.sh [graines...]   (defaut : 3 echecs 1129 1169 1173, 1 filet reussi 1148, 1 temoin a nu transitoire 1159, 1 temoin propre 1104)
# Controle : chaque ligne diag=1 doit reproduire la ligne de res_L2A/CONF_L2.jsonl champ par champ (chk_fields.py du 20 c3) ; seul ajout attendu : 'diag'.
set -e
I=/tmp/claude-0/-home-claude-enceladus-project/dfd3a9e4-a1f8-586b-ab9e-41fef5afc2b1/scratchpad/cycle3/ingenieur
R=/home/claude/enceladus-project/docs/recherche/scripts
CC=$R/2026-11-20/cycle2/ingenieur/CODE_CONFIRMATOIRE; CF=$R/2026-11-21/confirmatoire
W=$I/work_nurel; mkdir -p $W
[ -f $W/mc_final_vert2.py ] || { cp $CC/mc_final_vert2.py $CC/mc_term_TR.py $CC/seq.py $CC/bstar.json $CF/DELTAS_v2.csv $W/ && (cd $W && git apply $I/diag_nurel.diff); }
sha256sum $W/*.py $W/bstar.json $W/DELTAS_v2.csv $I/diag_nurel.diff > $I/SHA_CODE_NUREL.txt
grep -q 2aaabc61389acfd4 $I/SHA_CODE_NUREL.txt && grep -q d0b76ac62df43f97 $I/SHA_CODE_NUREL.txt && grep -q e3928d65a6b6423b $I/SHA_CODE_NUREL.txt || { echo "bstar/DELTAS/seq differents du confirmatoire : ARRET"; exit 1; }
T=$W/DELTAS_v2.csv
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$T sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
G=$I/progress_nurel.txt; LOG=$I/log_nurel.txt
SEEDS=${*:-"1129 1169 1173 1115 1123 1131 1135 1148 1195 1159 1104"}
cd /home/claude/enceladus-project
for s in $SEEDS; do
  echo "DIAG $s debut $(TZ=Europe/Paris date +%T)" >> $G
  nice -n 10 python $W/mc_final_vert2.py $C orb="NRHO L2" $F $A2 diag=1 nurel=${NUREL:-1e-3} i0=$s n=1 out=NUREL.jsonl >> $LOG 2>&1 || { echo "ERREUR $s" >> $G; exit 1; }
  python $R/2026-11-20/cycle3/ingenieur/chk_fields.py $CF/res_L2A/CONF_L2.jsonl $W/NUREL.jsonl $s >> $I/CMP_NUREL.txt   # differences ATTENDUES (remede) : sert de comparaison appariee
  echo "DIAG $s fin $(TZ=Europe/Paris date +%T)" >> $G
done
[ -f $W/nominal_NRHO_L2.pkl ] && sha256sum $W/nominal_NRHO_L2.pkl >> $I/SHA_CODE_NUREL.txt   # confirmatoire : 29e25737b85c16fd... (indicatif ; la preuve est CHK_DIAG.txt)
echo "attendu dans CHK_DIAG.txt : 'differents : []' et 'ajoutes : ['diag']' pour chaque graine" >> $G
