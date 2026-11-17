#!/bin/sh
# stats partielles (lecture seule) -> stats_partiel.txt
X=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle2/experimentateur
R=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle1/experimentateur/FINAL_L2.jsonl
cd $X; touch AIM1_L2_A.jsonl AIM1_L2_B.jsonl FB5F_L2.jsonl
{ echo "stats partielles $(TZ=Europe/Paris date +%T)"; nice -n 19 python stats2.py fb FB5F_L2.jsonl $R 440 499; echo; nice -n 19 python stats2.py aim $R 210 419 AIM1_L2_B.jsonl AIM1_L2_A.jsonl; } > stats_partiel.txt 2>&1
