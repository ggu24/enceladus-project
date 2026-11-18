#!/bin/bash
# usage: run_mc.sh OUT "options" i0 n   (avec bruit : EKF + dispersions, memes tirages que mc_final_v4)
cd /home/claude/enceladus-project
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle1/ingenieur/bstar.json ebias=1 guid=p63 p63tgo=jerk p63tgo2=jerk p63h=1000 p63d=1000 p63vz=5 p63vh=10 p63az=0.03 p63sw=150 p63klump=1 p63thr=0.78"
nice -n 10 python /tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle1/ingenieur/mc_klumpp.py $C orb="NRHO L2" $F $2 i0=$3 n=$4 out=$1 > /tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle1/ingenieur/log_$1.txt 2>&1
