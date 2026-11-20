#!/bin/sh
cd /home/claude/enceladus-project
I=/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/ingenieur
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=$I/run/bstar.json ebias=1 fb38=5"
P=$I/run/mc_final_vert2.py
while pgrep -f run_chk.sh >/dev/null; do sleep 1; done
python3 $I/chk_fields.py /home/claude/enceladus-project/docs/recherche/scripts/2026-11-19/cycle3/ingenieur/work/A2P_P4.jsonl /tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/ingenieur/CODE_CONFIRMATOIRE/CHK_P4_2000.jsonl 2000 > $I/chk/CHK_DEFAUT.txt
python3 $I/chk_fields.py /home/claude/enceladus-project/docs/recherche/scripts/2026-11-19/cycle3/ingenieur/work/A2P_P1.jsonl /tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/ingenieur/CODE_CONFIRMATOIRE/CHK_P1_2000.jsonl 2000 > $I/chk/CHK_P1.txt
if grep -q "differents : \[\] ; ajoutes : \[\] ; manquants : \[\]" $I/chk/CHK_DEFAUT.txt && grep -q "differents : \[\] ; ajoutes : \[\] ; manquants : \[\]" $I/chk/CHK_P1.txt; then
for b in 2005 2010 2015 2020 2025; do
 for d in 0 2; do
  echo "CERT d$d bloc $b debut $(TZ=Europe/Paris date +%T) (npz : $I/run/cert_CERT_d${d}_<graine>.npz)" >> $I/progress.txt
  nice -n 10 python $P $C orb="NRHO L2" $F dhat=3 dhf=rls gb=1 hsub=1 dthr=0.0$( [ $d = 2 ] && echo 2 || echo 0 ) dumpcert=1 i0=$b n=5 out=CERT_d$d.jsonl >> $I/log_cert.txt 2>&1
  echo "CERT d$d bloc $b fin $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
 done
done
else echo "CHK NON IDENTIQUE : CERT non lance" >> $I/progress.txt; fi
echo "CERT FIN $(TZ=Europe/Paris date +%T)" >> $I/progress.txt
