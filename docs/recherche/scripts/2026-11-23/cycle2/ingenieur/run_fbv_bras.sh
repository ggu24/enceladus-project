#!/bin/sh
# Pilote filet releve (23 nov. 2026, cycle 2, Ingenieur) -- bras A'' + fbv=1 (fbvk=1.5 fbv0=1.0 fbvh=20, valeurs du plan v0 par. 1, passees explicitement).
# Attend FIN_A2_p1 et FIN_A2_p2 (ou s'arrete sur ERREUR dans progress.txt), puis rejoue les graines ou le bras A'' a declenche le filet
# (champ fb38 non nul) + les 10 graines de controle fixees AVANT les tirages (amendement v1) ; 2 processus (liste coupee en 2, alternee).
I=$(dirname $(readlink -f $0)); W=$I/code; T=$W/DELTAS_fbv.csv; cd /home/claude/enceladus-project; PG=$I/progress.txt
CTRL="5007 5049 5091 5133 5175 5217 5259 5301 5343 5385"
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$T sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"; FV="fbv=1 fbvk=1.5 fbv0=1.0 fbvh=20"
echo "FBV attente debut $(TZ=Europe/Paris date '+%F %T')" >> $PG
while [ ! -f $I/FIN_A2_p1 ] || [ ! -f $I/FIN_A2_p2 ]; do
  grep -q "^ERREUR A2\|^ERREUR sha" $PG && { echo "FBV abandon : erreur bras A2 $(TZ=Europe/Paris date +%T)" >> $PG; exit 1; }
  sleep 60
done
( cd $I && sha256sum -c SHA_CODE.txt ) > /dev/null 2>&1 || { echo "ERREUR sha code FBV" >> $PG; exit 1; }
python3 -I - $W/FBV_A2_p1.jsonl $W/FBV_A2_p2.jsonl $CTRL > $I/LISTE_FBV.txt <<'PY' || { echo "ERREUR liste FBV" >> $PG; exit 1; }
import json, sys
R = [json.loads(l) for f in sys.argv[1:3] for l in open(f)]; ids = sorted(r['i'] for r in R)
assert ids == list(range(5000, 5400)), 'bras A2 incomplet ou doublons'
fil = sorted(r['i'] for r in R if r.get('fb38') is not None); ctrl = [int(s) for s in sys.argv[3:]]
tous = sorted(set(fil) | set(ctrl))
print('filet', len(fil), ','.join(map(str, fil))); print('controle', len(ctrl), ','.join(map(str, ctrl)))
print('controle_avec_filet', ','.join(str(c) for c in ctrl if c in fil) or '-')
print('L1', ','.join(map(str, tous[0::2]))); print('L2', ','.join(map(str, tous[1::2])))
PY
L1=$(sed -n 's/^L1 //p' $I/LISTE_FBV.txt); L2=$(sed -n 's/^L2 //p' $I/LISTE_FBV.txt)
echo "CMD FBV C=[$C] F=[$F] A2=[$A2] FV=[$FV] L1=[$L1] L2=[$L2] debut $(TZ=Europe/Paris date '+%F %T')" >> $PG
one() { # $1 tag $2 liste
  for g in $(echo $2 | tr ',' ' '); do
    nice -n 10 python $W/mc_final_vert2.py $C orb="NRHO L2" $F $A2 $FV ids=$g out=FBV_V_$1.jsonl >> $I/log_V_$1.txt 2>&1 || { echo "ERREUR FBV $1 $g" >> $PG; exit 1; }
    echo "FBV $1 $g fin $(TZ=Europe/Paris date +%T)" >> $PG
  done; echo "FBV $1 TERMINE $(TZ=Europe/Paris date '+%F %T')" >> $PG; date > $I/FIN_FBV_$1; }
one q1 "$L1" & one q2 "$L2" & wait
echo "FBV TERMINE $(TZ=Europe/Paris date '+%F %T')" >> $PG
python3 -I $I/cmp_bras.py $W > $I/CMP_BRAS_sortie.txt 2>&1; echo "CMP_BRAS code $? $(TZ=Europe/Paris date +%T)" >> $PG; date > $I/FIN_TOUT
