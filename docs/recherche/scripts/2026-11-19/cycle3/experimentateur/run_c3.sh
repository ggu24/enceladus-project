#!/bin/sh
# Experimentateur cycle 3 nuit 19 nov. 2026 : PLAN.txt. Un seul processus sequentiel (nice -n 10).
cd /home/claude/enceladus-project
E=/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
FV="beta=0.02995 bprof=$E/vert/bstar.json ebias=1 fb38=5"
FR="beta=0.02995 bprof=$E/rejeu/bstar.json ebias=1 fb38=5"
echo "CHK730 debut $(TZ=Europe/Paris date +%T)" >> $E/progress.txt
nice -n 10 python $E/rejeu/mc_final.py $C orb="NRHO L2" $FR guard=0 i0=730 n=1 out=REJEU_730_789.jsonl >> $E/log_rejeu.txt 2>&1
for cas in R0 M10 P08; do
  case $cas in R0) X="";; M10) X="dthr=-0.01";; P08) X="dthr=0.008";; esac
  echo "$cas debut $(TZ=Europe/Paris date +%T) $X" >> $E/progress.txt
  nice -n 10 python $E/vert/mc_final_vert.py $C $X orb="NRHO L2" $FV i0=2060 n=30 out=ENV_$cas.jsonl >> $E/log_env.txt 2>&1
done
echo "REJEU debut $(TZ=Europe/Paris date +%T)" >> $E/progress.txt
for s in $(seq 731 789); do
  nice -n 10 python $E/rejeu/mc_final.py $C orb="NRHO L2" $FR guard=0 i0=$s n=1 out=REJEU_730_789.jsonl >> $E/log_rejeu.txt 2>&1
done
echo "FIN $(TZ=Europe/Paris date +%T)" >> $E/progress.txt
