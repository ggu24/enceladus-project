#!/bin/sh
cd /home/claude/enceladus-project
for THR in "$@"; do
  echo "KT $THR debut $(TZ=Europe/Paris date +%T)" >> /tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle2/experimentateur/progress.txt
  nice -n 10 python /tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle2/ingenieur/mc_klumpp_c2.py scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60 beta=0.02995 bprof=/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle2/ingenieur/bstar.json ebias=1 fb38=5 guid=p63 p63tgo=jerk p63tgo2=jerk p63jz=3e-4 p63h=1000 p63d=1000 p63vz=5 p63vh=10 p63az=0.03 p63sw=150 p63klump=1 p63thr=0.78 p63igm=demand p63tgoc=10 orb="NRHO L2" p63ignthr=$THR i0=930 n=30 out=KT_${THR}_930_959.jsonl > /tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle2/experimentateur/log_KT_$THR.txt 2>&1
done
echo "KT FIN $(TZ=Europe/Paris date +%T)" >> /tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle2/experimentateur/progress.txt
