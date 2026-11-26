#!/bin/sh
# Rejeu d'UNE graine du pilote C3 (bras A'' + filet fbv), commande extraite de /home/claude/enceladus-project/docs/recherche/scripts/2026-11-23/cycle2/ingenieur/run_fbv_bras.sh (fonction one)
# Usage : sh rejoue_C3.sh <graine de LISTE_FBV.txt> [dossier_code]
G=${1:-5006}; W=${2:-/tmp/claude-0/-home-claude-enceladus-project/f01efc5d-13f1-558d-b7bc-83507324f538/scratchpad/cycle1/ingenieur/code_papier}; cd /home/claude/enceladus-project
nice -n 10 python $W/mc_final_vert2.py scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60 orb="NRHO L2" beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=/home/claude/enceladus-project/docs/recherche/scripts/2026-11-23/cycle2/ingenieur/code/DELTAS_fbv.csv sb=9.80665e-4 dhat=3 dhf=rls gb=1 hsub=1 fbv=1 fbvk=1.5 fbv0=1.0 fbvh=20 ids=$G out=REJEU_C3_$G.jsonl
