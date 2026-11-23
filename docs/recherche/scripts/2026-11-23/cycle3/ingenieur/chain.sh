#!/bin/sh
# Cycle 3 Ingenieur : (a) rejeu 4220 sans fbv (code TW+fbv, fbv=0) vs TW_T400 ; (b) 6 graines filet avec fbv ; (c) v4 : identite 1129 et 3214.
D=$(dirname $(readlink -f $0)); W=$D/tw_fbv; V=$D/v4; P=$D/progress.txt; cd /home/claude/enceladus-project
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$W/DELTAS_tw.csv sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"; N3="nurel=1e-3"; TW="tmax=400 tb=2400 tlead=1260"; FBV="fbv=1 fbvk=1.5 fbv0=1.0 fbvh=20"
( cd $D && sha256sum -c SHA_PREVISION.txt ) >> $P 2>&1 || { echo "ERREUR sha prevision" >> $P; exit 1; }
echo "CMD C=[$C] F=[$F] A2=[$A2] N3=[$N3] TW=[$TW] FBV=[$FBV] debut $(TZ=Europe/Paris date +%T)" >> $P
nice -n 10 python $W/mc_final_vert2.py $C orb="NRHO L2" $F $A2 $N3 $TW i0=4220 n=1 out=R0_4220.jsonl >> $D/log_R0.txt 2>&1 || { echo "ERREUR R0" >> $P; exit 1; }
echo "R0 4220 fin $(TZ=Europe/Paris date +%T)" >> $P
( cd $D && python3 -I cmp_id.py tw_fbv/TW_T400.jsonl tw_fbv/R0_4220.jsonl 4220 fbtrace ) >> $P 2>&1
for g in 4220 4221 4223 4225 4227 4229; do
  nice -n 10 python $W/mc_final_vert2.py $C orb="NRHO L2" $F $A2 $N3 $TW $FBV i0=$g n=1 out=FBV_T400.jsonl >> $D/log_fbv.txt 2>&1 || { echo "ERREUR fbv $g" >> $P; exit 1; }
  echo "FBV $g fin $(TZ=Europe/Paris date +%T)" >> $P
done
F2="beta=0.02995 bprof=$V/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$V/DELTAS_v2.csv sb=9.80665e-4"
F3="beta=0.02995 bprof=$V/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$V/DELTAS_v3.csv sb=9.80665e-4"
nice -n 10 python $V/mc_final_vert2.py $C orb="NRHO L2" $F2 $A2 i0=1129 n=1 out=V4_1129.jsonl >> $D/log_v4.txt 2>&1 || { echo "ERREUR v4 1129" >> $P; exit 1; }
echo "V4 1129 fin $(TZ=Europe/Paris date +%T)" >> $P
( cd $D && python3 -I cmp_id.py v4/ID_1129.jsonl v4/V4_1129.jsonl 1129 ) >> $P 2>&1
nice -n 10 python $V/mc_final_vert2.py $C orb="NRHO L2" $F3 $A2 i0=3214 n=1 out=V4_3214.jsonl >> $D/log_v4.txt 2>&1 || { echo "ERREUR v4 3214" >> $P; exit 1; }
echo "V4 3214 fin $(TZ=Europe/Paris date +%T)" >> $P
( cd $D && python3 -I cmp_id.py v4/ID_3214.jsonl v4/V4_3214.jsonl 3214 ) >> $P 2>&1
echo "TOUT TERMINE $(TZ=Europe/Paris date +%T)" >> $P
