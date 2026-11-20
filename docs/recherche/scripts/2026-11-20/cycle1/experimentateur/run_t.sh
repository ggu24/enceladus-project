#!/bin/sh
cd /home/claude/enceladus-project
E=/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle1/experimentateur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$E/work/bstar.json ebias=1 fb38=5"
A2="dhat=3 dhf=rls gb=1 hsub=1 dthr=0.02 tov=1"
P=$E/work/mc_final_vert2.py
echo "T CHK debut $(TZ=Europe/Paris date +%T)" >> $E/progress.txt
nice -n 10 python $P $C orb="NRHO L2" $F $A2 eu_ug=100 i0=2000 n=1 out=T_CHK.jsonl >> $E/log_t.txt 2>&1
for cas in Ti Tii Tiii Tiv; do
 case $cas in Ti) X="eu_ug=100 eum=mech";; Tii) X="eu_ug=100 eum=obs";; Tiii) X="eu_ug=100 sbf_ug=100";; Tiv) X="eu_ug=30";; esac
 echo "$cas debut $(TZ=Europe/Paris date +%T) $X" >> $E/progress.txt
 nice -n 10 python $P $C orb="NRHO L2" $F $A2 $X i0=2000 n=10 out=$cas.jsonl >> $E/log_t.txt 2>&1
done
echo "FINT $(TZ=Europe/Paris date +%T)" >> $E/progress.txt
