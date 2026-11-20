#!/bin/sh
cd /home/claude/enceladus-project
I=/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle1/ingenieur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$I/work2/bstar.json ebias=1 fb38=5"
P=$I/work2/mc_final_vert2.py
R=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-19/cycle3/ingenieur/work
while pgrep -f run_q1.sh >/dev/null; do sleep 2; done
echo "tests debut $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
nice -n 10 python $P $C orb="NRHO L2" $F dthr=0 i0=2000 n=1 out=CHK2_P4_2000.jsonl >> $I/log_c2.txt 2>&1
nice -n 10 python $P $C orb="NRHO L2" $F dhat=3 dhf=rls gb=1 hsub=1 dthr=0.02 i0=2000 n=1 out=CHK2_P1_2000.jsonl >> $I/log_c2.txt 2>&1
python3 $I/chk_fields.py $R/A2P_P4.jsonl $I/work2/CHK2_P4_2000.jsonl 2000 > $I/CHK2_DEFAUT.txt
python3 $I/chk_fields.py $R/A2P_P1.jsonl $I/work2/CHK2_P1_2000.jsonl 2000 > $I/CHK2_P1.txt
# tests 1021 R4' : gbt avant (code du 19, work/) et apres (work2/) ; hsub=2 vs hsub=1 (T_R4p_gb_hsub du 19)
nice -n 10 python $I/work/mc_final_vert2.py $C orb="NRHO L2" $F dhat=2 dh0=0.02 dthr=0.02 gb=1 hsub=1 gbt=2e-3 ids=1021 out=T_1021_gbt_AVANT.jsonl >> $I/log_c2.txt 2>&1
nice -n 10 python $P $C orb="NRHO L2" $F dhat=2 dh0=0.02 dthr=0.02 gb=1 hsub=1 gbt=2e-3 ids=1021 out=T_1021_gbt.jsonl >> $I/log_c2.txt 2>&1
nice -n 10 python $P $C orb="NRHO L2" $F dhat=2 dh0=0.02 dthr=0.02 gb=1 hsub=2 ids=1021 out=T_1021_hsub2.jsonl >> $I/log_c2.txt 2>&1
echo "tests fin $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
echo "Q2 debut $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
nice -n 10 python $I/work/mc_final_vert2.py $C orb="NRHO L2" beta=0.02995 bprof=$I/work/bstar.json ebias=1 fb38=5 dhat=3 dhf=rls gb=1 hsub=1 dhs=1 dthr=0.02 i0=2000 n=30 out=Q2.jsonl >> $I/log_q2.txt 2>&1
echo "Q2 fin $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
if grep -q "differents : \[\] ; ajoutes : \[\] ; manquants : \[\]" $I/CHK2_DEFAUT.txt && grep -q "differents : \[\] ; ajoutes : \[\] ; manquants : \[\]" $I/CHK2_P1.txt; then
for b in 2120 2130 2140; do
 for cas in C2_P08 A2_P08 C2_P00 A2_P00; do
  case $cas in C2_P08) X="dhat=4 dpri=0.008 dpk=0.0024 dhf=rls gb=1 hsub=1 dthr=0.008" ;; A2_P08) X="dhat=3 dhf=rls gb=1 hsub=1 dthr=0.008" ;; C2_P00) X="dhat=4 dpri=0.008 dpk=0.0024 dhf=rls gb=1 hsub=1 dthr=0" ;; A2_P00) X="dhat=3 dhf=rls gb=1 hsub=1 dthr=0" ;; esac
  echo "$cas $b debut $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
  nice -n 10 python $P $C orb="NRHO L2" $F $X i0=$b n=10 out=$cas.jsonl >> $I/log_c2.txt 2>&1
 done
done
else echo "CHK2 NON IDENTIQUE : C2 non lance" >> $I/progress.txt; fi
echo "FIN $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
