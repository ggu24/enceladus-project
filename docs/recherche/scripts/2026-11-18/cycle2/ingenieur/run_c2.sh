#!/bin/bash
# usage: run_c2.sh SCRIPT OUT "options en plus" i0 n   (options K figees de cycle1/ingenieur/FIGE.txt, chemins de CE dossier)
D=/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle2/ingenieur
cd /home/claude/enceladus-project && nice -n 10 python $D/$1 scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60 orb="NRHO L2" beta=0.02995 bprof=$D/bstar.json ebias=1 fb38=5 guid=p63 p63tgo=jerk p63tgo2=jerk p63jz=3e-4 p63h=1000 p63d=1000 p63vz=5 p63vh=10 p63az=0.03 p63sw=150 p63klump=1 p63thr=0.78 p63igm=demand p63ignthr=0.88 p63tgoc=10 $3 i0=$4 n=$5 out=$2 > $D/log_$2.txt 2>&1
