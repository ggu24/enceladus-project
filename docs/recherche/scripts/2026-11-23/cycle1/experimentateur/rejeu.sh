#!/bin/sh
# Rejeu des graines du bras A'' du confirmatoire v3 (options exactes de run_confirmatoire_v3.sh, bras A2) ; $1 = dossier code, $2 = ids, $3 = sortie, reste = options en plus
P=$1; ids=$2; out=$3; shift 3; W=$P; T=$W/DELTAS_v3.csv
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$T sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
cd /home/claude/enceladus-project
nice -n 10 python $P/mc_final_vert2.py $C orb="NRHO L2" $F $A2 ids=$ids out=$out "$@"
