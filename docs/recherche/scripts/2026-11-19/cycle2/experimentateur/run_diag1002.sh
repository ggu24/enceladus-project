#!/bin/sh
# Diagnostic (hors MC, 2 tirages) : graine 1002 cas (v) du cycle 1 decompose : abias seul puis asc seul.
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$D/final/bstar.json ebias=1 fb38=5"
nice -n 10 python $D/final/mc_final_vert.py $C abias=5 orb="NRHO L2" $F i0=1002 n=1 out=DIAG1002_abias.jsonl >> $D/log_diag.txt 2>&1
nice -n 10 python $D/final/mc_final_vert.py $C asc=0.01 orb="NRHO L2" $F i0=1002 n=1 out=DIAG1002_asc.jsonl >> $D/log_diag.txt 2>&1
