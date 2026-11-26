#!/bin/sh
# (1) graine L2 1100 de C1 (A'', sans nurel, DELTAS_v2) avec le code du papier ; (2) graine P3 3500 de C2 (A''', Halo P3 L1)
cd /home/claude/enceladus-project
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
A2="dhat=3 dhf=rls gb=1 hsub=1"
F2="beta=0.02995 bprof=/tmp/claude-0/-home-claude-enceladus-project/f01efc5d-13f1-558d-b7bc-83507324f538/scratchpad/cycle1/ingenieur/code_papier/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21/confirmatoire/DELTAS_v2.csv sb=9.80665e-4"
F3="beta=0.02995 bprof=/tmp/claude-0/-home-claude-enceladus-project/f01efc5d-13f1-558d-b7bc-83507324f538/scratchpad/cycle1/ingenieur/code_papier/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-22/confirmatoire/DELTAS_v3.csv sb=9.80665e-4"
nice -n 10 python /tmp/claude-0/-home-claude-enceladus-project/f01efc5d-13f1-558d-b7bc-83507324f538/scratchpad/cycle1/ingenieur/code_papier/mc_final_vert2.py $C orb="NRHO L2" $F2 $A2 i0=1100 n=1 out=REJEU_C1_1100.jsonl
nice -n 10 python /tmp/claude-0/-home-claude-enceladus-project/f01efc5d-13f1-558d-b7bc-83507324f538/scratchpad/cycle1/ingenieur/code_papier/mc_final_vert2.py $C orb="Halo P3 L1" $F3 $A2 nurel=1e-3 i0=3500 n=1 out=REJEU_C2P3_3500.jsonl
