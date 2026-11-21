#!/bin/sh
# [Experimentateur c2, 21 nov.] Plan de verification du diagnostic des filets (DIAG_FILET.md, section 5). 60 tirages.
# [rev. 03:2x, critique croisee] + bloc T-k (5 tirages, code patche tk/tk.diff, option ksig=2) ; N_L reduit de 10 a 6 graines (budget 60).
# A LANCER SEULEMENT APRES LA FIN DE P3 (les 2 coeurs libres). Ne touche ni au repo ni a run_conf.
# Code = CODE_CONFIRMATOIRE copie a l'identique (sha verifie ci-dessous) ; options de base = run_confirmatoire_v2b.sh (C, F, A2).
# Un seul facteur change par bloc. Ordre : R0 seul (cree le cache nominal), puis 2 flux en parallele.
set -u
V=/tmp/claude-0/-home-claude-enceladus-project/dfd3a9e4-a1f8-586b-ab9e-41fef5afc2b1/scratchpad/cycle2/experimentateur/verif
SRC=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-20/cycle2/ingenieur/CODE_CONFIRMATOIRE
W=$V/code; mkdir -p $W
for f in mc_final_vert2.py mc_term_TR.py seq.py bstar.json; do [ -f $W/$f ] || cp $SRC/$f $W/; done
( cd $W && sha256sum -c - ) <<EOF || { echo "SHA FAUX" >> $V/progress.txt; exit 1; }
48a7df2bd573c61915184047a23241db3ca55c440018a5fcc100f633192df6e5  mc_final_vert2.py
57cbdfc8eb7f03a01ee32b014dcd7fcdc7110ee7b1d829563a71e9764ce2a1f7  mc_term_TR.py
e3928d65a6b6423bcb0b8ffb0c7d5a08a538168906faef2ec092dd2231e8e61c  seq.py
2aaabc61389acfd489a9b5f2133988f7bc4a5a5f24f8b5f92088a1bcd7d209e6  bstar.json
EOF
cd /home/claude/enceladus-project
T=$V/VERIF_DELTAS.csv; T0=$V/VERIF_DELTA0.csv
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
FB="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 tov=1"
A2="dhat=3 dhf=rls gb=1 hsub=1"
P=$W/mc_final_vert2.py
WK=$V/code_tk; mkdir -p $WK; for f in mc_term_TR.py seq.py bstar.json; do [ -f $WK/$f ] || cp $W/$f $WK/; done; [ -f $WK/mc_final_vert2.py ] || cp $V/tk/b/mc_final_vert2.py $WK/
echo "959b86c4c00c63140f7dcfce63dd4bfe91a9f441765409d31d2a5bcb029b6c72  $WK/mc_final_vert2.py" | sha256sum -c - || { echo "SHA TK FAUX" >> $V/progress.txt; exit 1; }
# base du confirmatoire : $C orb $FB dmf=1 dtab=$T sb=9.80665e-4 $A2   (les options ajoutees APRES remplacent : kw = dict, la derniere gagne)
r() { # $1 bloc  $2 graine  reste : options supplementaires (remplacent la base)
  b=$1; g=$2; shift 2
  nice -n 10 python $P $C orb="NRHO L2" $FB dmf=1 dtab=$T sb=9.80665e-4 $A2 "$@" i0=$g n=1 out=V_$b.jsonl >> $V/log_$b.txt 2>&1 \
    && echo "$b $g ok $(TZ=Europe/Paris date +%T)" >> $V/progress.txt || echo "$b $g ERREUR $(TZ=Europe/Paris date +%T)" >> $V/progress.txt
}
REJ="1129 1169 1173 1115 1148 1126 1153 1132"; FIL="1129 1169 1173 1115 1148"
echo "DEBUT $(TZ=Europe/Paris date +%T)" >> $V/progress.txt
r R0 1173                                            # reproductibilite : doit redonner la ligne 1173 de CONF_L2.jsonl
s1() {
  for g in $REJ; do r F1_sb31 $g sb=3e-4; done                        # IMU 31 ug : prior ET biais vrai (x 0,306, memes tirages normaux)
  for g in $REJ; do r F3_prior31 $g sbf_ug=30.59; done                # prior du filtre 31 ug, biais vrai 100 ug
  for g in $FIL; do r F4_vrai31 $g sb=3e-4 sbf_ug=100; done           # biais vrai 31 ug, prior 100 ug
  r F6_oracle 1129 dhf=ema dhg=0 dh0=0.014670                         # dhat fige a delta vrai (pas de fuite du biais dans dhat) ; delta>0 seulement (ema borne [0 ; 0,2])
  r F6_oracle 1169 dhf=ema dhg=0 dh0=0.014076
  r F6_oracle 1115 dhf=ema dhg=0 dh0=0.009093
  r F6_oracle 1148 dhf=ema dhg=0 dh0=0.002379
  for g in $FIL; do   # T-k : borne min(1-beta_j, 1-dhat-2 sigma_dhat(j)) (code_tk ; ksig=0 y redonne la base)
    nice -n 10 python $WK/mc_final_vert2.py $C orb="NRHO L2" beta=0.02995 bprof=$WK/bstar.json ebias=1 fb38=5 tov=1 dmf=1 dtab=$T sb=9.80665e-4 $A2 ksig=2 i0=$g n=1 out=V_Tk.jsonl >> $V/log_Tk.txt 2>&1 \
      && echo "Tk $g ok $(TZ=Europe/Paris date +%T)" >> $V/progress.txt || echo "Tk $g ERREUR $(TZ=Europe/Paris date +%T)" >> $V/progress.txt
  done
  echo "S1 FIN $(TZ=Europe/Paris date +%T)" >> $V/progress.txt
}
s2() {
  # F2 (dmf=0) RETIRE par le coordinateur a 03:2x (critique du Reviewer : aucun mecanisme, dmf=1 ne doit pas changer)
  for g in $REJ; do r F5_delta0 $g dtab=$T0; done                     # delta = 0, tout le reste identique
  for g in 2403 2439 2444 2524 2545 2550 2597 2608 2610 2613; do r N_H $g; done   # neuves, bz>100 et bh>150 ug (base du confirmatoire)
  for g in 2400 2401 2404 2405 2406 2408; do r N_L $g; done   # neuves, bz<-50 ug (6 premieres de VERIF_DELTAS.csv, budget)
  echo "S2 FIN $(TZ=Europe/Paris date +%T)" >> $V/progress.txt
}
s1 & s2 & wait
echo "FIN $(TZ=Europe/Paris date +%T)" >> $V/progress.txt
