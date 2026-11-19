#!/bin/sh
# Ingenieur 19 nov. c3 : PLAN.txt (sha dans SHA_PLAN.txt). Un seul processus, nice -n 10. Attend la fin des tests.
cd /home/claude/enceladus-project
I=/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$I/work/bstar.json ebias=1 fb38=5"
P=$I/work/mc_final_vert2.py
while pgrep -f run_tests.sh >/dev/null; do sleep 2; done
for b in 2000 2010 2020; do
 for cas in P1 P2 P3 P4; do
  case $cas in P1) X="dhat=3 dhf=rls gb=1 hsub=1 dthr=0.02" ;; P2) X="dhat=1 dthr=0.02" ;; P3) X="dhat=3 dhf=rls gb=1 hsub=1 dthr=0" ;; P4) X="dthr=0" ;; esac
  echo "$cas $b debut $(TZ=Europe/Paris date +%T) $X" >> $I/progress.txt
  nice -n 10 python $P $C orb="NRHO L2" $F $X i0=$b n=10 out=A2P_$cas.jsonl >> $I/log_mc_$cas.txt 2>&1
 done
done
echo "P5 debut $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
nice -n 10 python $P $C orb="NRHO L2" $F dhat=3 dhf=rls gb=1 hsub=1 dthr=0.008 i0=2000 n=30 out=A2P_P5.jsonl >> $I/log_mc_P5.txt 2>&1
echo "FIN $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
