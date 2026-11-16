#!/bin/sh
# Cycle 2 (16 nov.), Reviewer. Lancer depuis la racine du repo ; un seul MC a la fois, nice.
# Reference appariee : cycle1/reviewer/V1map_L2.jsonl (meme script sans bprof/no38, memes graines 40-119)
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle2/reviewer
nice -n 10 python $D/mc_ekf.py scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60 orb="NRHO L2" beta=0.02995 bprof=$D/bstar.json i0=40 n=80 out=BS_L2.jsonl > $D/log_BS.txt 2>&1
nice -n 10 python $D/mc_ekf.py scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60 orb="NRHO L2" no38=1 i0=40 n=40 out=N38_L2.jsonl > $D/log_N38.txt 2>&1
nice -n 10 python $D/mc_ekf.py scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60 orb="NRHO L2" no38=1 i0=80 n=40 out=N38_L2.jsonl >> $D/log_N38.txt 2>&1
