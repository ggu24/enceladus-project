#!/bin/sh
# [Ingenieur 21 nov. nuit c1] Lanceur parametrable des tests de biais (filtre x verite x graines). NON LANCE. A utiliser APRES la fin du confirmatoire.
# Code : CODE_CONFIRMATOIRE (mc_final_vert2.py sha256 48a7df2b...) + bframe24_eufsite.diff (bframe=1 du 20 c3, bframe=2 [6 etats], bframe=4 [4 etats], euf=site du 20 c3).
# Usage :
#   sh run_bf.sh chk                                   -> prepare le code, REJOUE LE DEFAUT (2 tirages) ; cree work_bf/CHK_OK si identique champ par champ. Obligatoire en tete.
#   sh run_bf.sh <filtre> <verite> <i0> <n> [cfg] [sbv] [dthr]
#      filtre : 0 (defaut, b_s seul) | 1 (prototype 20 c3) | 2 (6 etats b_s + b_v) | 4 (4 etats b_s + b_par)
#      verite : facile (100 ug fixe site, sb) | axial100 | axial300 (e_u le long de la poussee, prior sbf egal) | site300 (e_u fixe dans le site, euf=site)
#      cfg    : c20 (defaut ; options des series S/B/TSITE du 20 nov., appariement avec elles) | conf (options du confirmatoire : dmf=1 tov=1 sb=9.80665e-4)
#      sbv    : prior de b_v / b_par en ug (filtres 2 et 4 ; defaut 300) ; dthr : deficit de poussee (defaut 0.02 ; facile en c20 : 0)
#   Sortie : work_bf/F<filtre>_<verite>_<cfg>_<i0>.jsonl (append) ; progression dans progress_bf.txt. Deux appels en parallele = 2 coeurs.
set -e
I=/tmp/claude-0/-home-claude-enceladus-project/dfd3a9e4-a1f8-586b-ab9e-41fef5afc2b1/scratchpad/cycle1/ingenieur
R=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-20
CC=$R/cycle2/ingenieur/CODE_CONFIRMATOIRE
W=$I/work_bf; P=$W/mc_final_vert2.py; G=$I/progress_bf.txt; LOG=$I/log_bf.txt
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5"
A2="dhat=3 dhf=rls gb=1 hsub=1"
cd /home/claude/enceladus-project
if [ "$1" = chk ]; then
  mkdir -p $W; cp $CC/mc_term_TR.py $CC/seq.py $CC/bstar.json $CC/mc_final_vert2.py $W/
  (cd $W && git apply $I/bframe24_eufsite.diff)
  sha256sum $W/*.py $I/bframe24_eufsite.diff > $I/SHA_CODE_BF.txt
  echo "CHK debut $(TZ=Europe/Paris date +%T)" >> $G
  rm -f $W/CHK_OK $W/CHK_P4_2000.jsonl $W/CHK_P1_2000.jsonl
  nice -n 10 python $P $C orb="NRHO L2" $F dthr=0 i0=2000 n=1 out=CHK_P4_2000.jsonl >> $LOG 2>&1
  nice -n 10 python $P $C orb="NRHO L2" $F $A2 dthr=0.02 i0=2000 n=1 out=CHK_P1_2000.jsonl >> $LOG 2>&1
  python $R/cycle3/ingenieur/chk_fields.py $CC/CHK_P4_2000.jsonl $W/CHK_P4_2000.jsonl 2000 > $I/CHK_DEFAUT_BF.txt
  python $R/cycle3/ingenieur/chk_fields.py $CC/CHK_P1_2000.jsonl $W/CHK_P1_2000.jsonl 2000 >> $I/CHK_DEFAUT_BF.txt
  if [ "$(grep -c 'differents : \[\] ; ajoutes : \[\] ; manquants : \[\]' $I/CHK_DEFAUT_BF.txt)" = 2 ] && [ "$(grep -c 'differentes \[\] manquantes \[\] ajoutees \[\]' $I/CHK_DEFAUT_BF.txt)" = 2 ]; then
    touch $W/CHK_OK; echo "CHK OK $(TZ=Europe/Paris date +%T)" >> $G
  else echo "DEFAUT MODIFIE : ARRET $(TZ=Europe/Paris date +%T)" >> $G; exit 1; fi
  exit 0
fi
[ -f $W/CHK_OK ] || { echo "lancer d'abord : sh run_bf.sh chk"; exit 1; }
FI=$1; VE=$2; I0=$3; N=$4; CFG=${5:-c20}; SBV=${6:-300}; DT=$7
case $FI in 0) FO="";; 1) FO="bframe=1";; 2|4) FO="bframe=$FI sbv_ug=$SBV";; *) echo "filtre inconnu $FI"; exit 1;; esac
case $CFG in c20) CO="";; conf) CO="dmf=1 tov=1 sb=9.80665e-4";; *) echo "cfg inconnue $CFG"; exit 1;; esac
case $VE in
  facile)   VO="sb=9.80665e-4"; [ -z "$DT" ] && { [ $CFG = c20 ] && DT=0 || DT=0.02; };;
  axial100) VO="eu_ug=100 sbf_ug=100";;
  axial300) VO="eu_ug=300 sbf_ug=300";;
  site300)  VO="eu_ug=300 sbf_ug=300 euf=site";;
  *) echo "verite inconnue $VE"; exit 1;;
esac
DT=${DT:-0.02}
[ $CFG = c20 ] && CO="tov=1"
OUT=F${FI}_${VE}_${CFG}_${I0}.jsonl
echo "$OUT debut $(TZ=Europe/Paris date +%T) : $A2 dthr=$DT $VO $CO $FO i0=$I0 n=$N" >> $G
nice -n 10 python $P $C orb="NRHO L2" $F $A2 dthr=$DT $VO $CO $FO i0=$I0 n=$N out=$OUT >> $LOG 2>&1 || { echo "ERREUR $OUT" >> $G; exit 1; }
echo "$OUT fin $(TZ=Europe/Paris date +%T)" >> $G
