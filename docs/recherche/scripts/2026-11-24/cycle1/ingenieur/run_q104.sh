#!/bin/sh
# Q104 exploratoire : wvp (prototype) ; voie $1 = a|b
W=/tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur/code; P=/tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur/progress.txt; cd /home/claude/enceladus-project
( cd /tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur && sha256sum -c SHA_PREVISION_Q104.txt 2>/dev/null | grep -v OK$ | grep -v horodatage ) >> $P
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$W/DELTAS_fbv.csv sb=9.80665e-4"
F2="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$W/DELTAS_v2.csv sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"; FV="fbv=1 fbvk=1.5 fbv0=1.0 fbvh=20"
run() { tag=$1; g=$2; shift 2; nice -n 10 python $W/mc_final_vert2.py $C orb="NRHO L2" "$@" $A2 i0=$g n=1 out=Q104_$tag.jsonl >> /tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur/log_$tag.txt 2>&1 || echo "ERREUR $tag $g" >> $P; echo "$tag $g fin $(TZ=Europe/Paris date +%T)" >> $P; }
if [ "$1" = a ]; then
  run ID0 1129 $F2 wvp=0
  ( cd /tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur && python3 -I cmp_id.py V4_1129.jsonl code/Q104_ID0.jsonl 1129 ) >> $P 2>&1
  run W 5006 $F wvp=1; run FW 5006 $F $FV wvp=1
  for g in 5053 5072 5204 5347 5387; do run W $g $F wvp=1; done
else
  run IDF 5006 $F wvp=0
  ( cd /tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur && python3 -I cmp_id.py FBV_A2_p1.jsonl code/Q104_IDF.jsonl 5006 ; python3 -I cmp_id.py FBV_A2_p1.jsonl code/Q104_IDF.jsonl 5006 fbtrace ) >> $P 2>&1
  run W 5089 $F wvp=1; run FW 5089 $F $FV wvp=1
  for g in 5110 5352 5394 5056 5229; do run W $g $F wvp=1; done
fi
echo "VOIE $1 TERMINEE $(TZ=Europe/Paris date +%T)" >> $P
