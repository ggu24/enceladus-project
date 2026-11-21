#!/bin/sh
cd /home/claude/enceladus-project
W=/tmp/claude-0/-home-claude-enceladus-project/dfd3a9e4-a1f8-586b-ab9e-41fef5afc2b1/scratchpad/cycle4/pilote/code; T=/tmp/claude-0/-home-claude-enceladus-project/dfd3a9e4-a1f8-586b-ab9e-41fef5afc2b1/scratchpad/cycle4/pilote/DELTAS_PIL.csv
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$T sb=9.80665e-4"
A2="dhat=3 dhf=rls gb=1 hsub=1"
X=$W/mc_final_vert2.py
run() { for s in $(seq $1 $2); do nice -n 10 python $X $C orb="NRHO L2" $F $A2 diag=1 nurel=1e-3 i0=$s n=1 out=PIL_N.jsonl >> /tmp/claude-0/-home-claude-enceladus-project/dfd3a9e4-a1f8-586b-ab9e-41fef5afc2b1/scratchpad/cycle4/pilote/log_$1.txt 2>&1 || echo "ERREUR N $s" >> /tmp/claude-0/-home-claude-enceladus-project/dfd3a9e4-a1f8-586b-ab9e-41fef5afc2b1/scratchpad/cycle4/pilote/progress.txt; nice -n 10 python $X $C orb="NRHO L2" $F $A2 diag=1 i0=$s n=1 out=PIL_0.jsonl >> /tmp/claude-0/-home-claude-enceladus-project/dfd3a9e4-a1f8-586b-ab9e-41fef5afc2b1/scratchpad/cycle4/pilote/log_$1.txt 2>&1 || echo "ERREUR 0 $s" >> /tmp/claude-0/-home-claude-enceladus-project/dfd3a9e4-a1f8-586b-ab9e-41fef5afc2b1/scratchpad/cycle4/pilote/progress.txt; echo "$1 $s $(TZ=Europe/Paris date +%T)" >> /tmp/claude-0/-home-claude-enceladus-project/dfd3a9e4-a1f8-586b-ab9e-41fef5afc2b1/scratchpad/cycle4/pilote/progress.txt; done; }
run 2800 2829 & run 2830 2859 & wait; echo "FIN $(TZ=Europe/Paris date +%T)" >> /tmp/claude-0/-home-claude-enceladus-project/dfd3a9e4-a1f8-586b-ab9e-41fef5afc2b1/scratchpad/cycle4/pilote/progress.txt
