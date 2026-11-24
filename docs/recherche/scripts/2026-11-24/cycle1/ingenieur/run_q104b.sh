#!/bin/sh
W=/tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur/code; P=/tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur/progress.txt; cd /home/claude/enceladus-project
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$W/DELTAS_fbv.csv sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"; FV="fbv=1 fbvk=1.5 fbv0=1.0 fbvh=20"
run() { tag=$1; g=$2; shift 2; nice -n 10 python $W/mc_final_vert2.py $C orb="NRHO L2" "$@" $A2 i0=$g n=1 out=Q104_$tag.jsonl >> /tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur/log_$tag.txt 2>&1 || echo "ERREUR $tag $g" >> $P; echo "$tag $g fin $(TZ=Europe/Paris date +%T)" >> $P; }
if [ "$1" = a ]; then
  run WN 5078 $F wvp=1; ( cd /tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur && python3 -I cmp_id.py FBV_A2_p1.jsonl code/Q104_WN.jsonl 5078 wvp ) >> $P 2>&1
  for g in 5053 5072 5204 5347 5387; do run FW $g $F $FV wvp=1; done
else
  run WN 5159 $F wvp=1; ( cd /tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur && python3 -I cmp_id.py FBV_A2_p1.jsonl code/Q104_WN.jsonl 5159 wvp ) >> $P 2>&1
  for g in 5110 5352 5394 5056 5229; do run FW $g $F $FV wvp=1; done
fi
echo "VOIE2 $1 TERMINEE $(TZ=Europe/Paris date +%T)" >> $P
