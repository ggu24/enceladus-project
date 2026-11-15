#!/bin/sh
# Lancer depuis la racine du repo : cd /home/claude/enceladus-project
D=/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle2/reviewer
nice python $D/mc_ekf.py scen=B kappa=1.5 nav=ekf trace=1 htrn=30 ptrn=0.005 ids=0 out=CHK_base.jsonl
nice python $D/mc_ekf.py scen=B kappa=1.5 nav=ekf trace=1 htrn=30 ptrn=0.005 n=40 i0=0 soft=1 br=0.030 bv=0.0005 wg=0.1 out=R1.jsonl
nice python $D/mc_ekf.py scen=B kappa=1.5 nav=ekf trace=1 htrn=30 ptrn=0.005 n=40 i0=0 soft=1 br=0.030 bv=0.0005 wg=0.1 fb=1e-3 out=R2.jsonl
nice python $D/mc_ekf.py scen=B kappa=1.5 nav=ekf trace=1 htrn=30 ptrn=0.005 n=40 i0=0 soft=1 br=0.030 bv=0.0005 wg=0.1 fb=1e-3 kmaxl=10 out=R3.jsonl
nice python $D/mc_ekf.py scen=B kappa=1.5 nav=ekf trace=1 sub=9 halt=1000 palt=0.002 altmax=1 strn=5 ptrn=0.005 htrn=5 n=20 i0=0 soft=1 br=0.030 bv=0.0005 wg=0.1 fb=1e-3 kmaxl=10 out=NR_R3.jsonl
