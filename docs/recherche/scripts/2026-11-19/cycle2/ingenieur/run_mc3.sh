#!/bin/sh
# Ingenieur 19 nov. c2 : amendement 2. Attend la fin de R2 (pid 6910), puis R3 (1000-1009), R4' (1000-1029), R3b (1010-1029). nice -n 10, un processus.
cd /home/claude/enceladus-project
I=/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$I/work/bstar.json ebias=1 fb38=5"
while kill -0 6910 2>/dev/null; do sleep 2; done
echo "R2 fin $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
for cas in R3 R4p R3b; do
  case $cas in R3) X="dhat=1 dthr=0.02"; A="i0=1000 n=10" ;; R4p) X="dhat=2 dthr=0.02 dh0=0.02"; A="i0=1000 n=30" ;; R3b) X="dhat=1 dthr=0.02"; A="i0=1010 n=20" ;; esac
  echo "$cas debut $(TZ=Europe/Paris date +%T) $X $A" >> $I/progress.txt
  nice -n 10 python $I/work/mc_final_vert2.py $C $X orb="NRHO L2" $F $A out=APRIME_$cas.jsonl >> $I/log_mc_$cas.txt 2>&1
done
echo "FIN $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
