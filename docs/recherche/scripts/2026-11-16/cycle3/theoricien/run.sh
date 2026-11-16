#!/bin/sh
# Cycle 3 (16 nov.), Theoricien. Copies : mc_ekf.py, bstar.json (cycle2/reviewer) ; mc_term_TR.py avec nominal() par homotopie (homot=1, defaut).
D=/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle3/theoricien
cd $D
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
nice -n 10 python mc_ekf.py $C "orb=Halo P3 L1" beta=0.02995 bprof=$D/bstar.json i0=40 n=40 out=BS_P3.jsonl > log_BS_P3.txt 2>&1
nice -n 10 python mc_ekf.py $C "orb=Halo P3 L1" i0=40 n=40 out=V1_P3.jsonl > log_V1_P3.txt 2>&1
