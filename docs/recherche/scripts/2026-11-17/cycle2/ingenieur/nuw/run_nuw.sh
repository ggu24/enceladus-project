#!/bin/sh
cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle2/ingenieur/nuw
until grep -q "B FIN" /tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle2/experimentateur/progress.txt; do sleep 5; done
echo "debut $(TZ=Europe/Paris date +%H:%M:%S)" >> $D/progress.txt
C="scen=B kappa=1.5 nav=ekf soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$D/bstar.json ebias=1 fb38=5"
nice -n 10 python $D/mc_final_v3.py $C trace=1 orb="NRHO L2" $F ids=191 out=ID_191.jsonl > $D/log_id.txt 2>&1
echo "identite fin $(TZ=Europe/Paris date +%H:%M:%S)" >> $D/progress.txt
nice -n 10 python $D/mc_final_v3.py $C trace=2 orb="NRHO L2" $F nuw=2 nutau=90 ids=216,238,242,243,249,279,326,355,362,399,190,191,192,193,194,195,196,197,198,199 out=NUW2.jsonl > $D/log_nuw.txt 2>&1
echo "FIN $(TZ=Europe/Paris date +%H:%M:%S)" >> $D/progress.txt
