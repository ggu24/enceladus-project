#!/bin/sh
# Cycle 4 (16 nov.), Theoricien, Q50. Copies : mc_ekf.py (+ ebias), mc_term_TR.py, bstar.json, nominal_NRHO_L2.pkl (cycle2/reviewer). Un seul MC, nice.
D=/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle4/theoricien
cd $D
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"   # orb par defaut = NRHO L2
B="beta=0.02995 bprof=$D/bstar.json"
p(){ echo "$1 $(TZ=Europe/Paris date +%T)" >> progress.txt; }
p NR;  nice -n 10 python mc_ekf.py $C $B ids=109,40 out=NR.jsonl > log_NR.txt 2>&1
p Z0;  nice -n 10 python mc_ekf.py $C $B smapz=0 ids=109,41,42,111 out=Z0.jsonl > log_Z0.txt 2>&1
p EB;  nice -n 10 python mc_ekf.py $C $B ebias=1 ids=109 out=EB.jsonl > log_EB.txt 2>&1
p EB20; nice -n 10 python mc_ekf.py $C $B ebias=1 i0=40 n=20 out=EB.jsonl >> log_EB.txt 2>&1
p FIN
