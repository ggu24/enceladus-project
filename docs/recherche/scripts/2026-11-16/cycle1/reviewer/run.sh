#!/bin/sh
# Lancer depuis la racine du repo (un seul processus MC a la fois, nice)
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle1/reviewer
nice -n 10 python $D/mc_ekf.py scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60 orb="NRHO L2" i0=40 n=80 out=V1map_L2.jsonl > $D/log_L2.txt 2>&1
nice -n 10 python $D/mc_ekf.py scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60 orb="NRHO L1" i0=40 n=20 out=V1map_L1.jsonl > $D/log_L1.txt 2>&1
nice -n 10 python $D/mc_ekf.py scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=0 smapz=0 orb="NRHO L2" i0=40 n=80 out=V1nomap_L2.jsonl > $D/log_L2nomap.txt 2>&1
