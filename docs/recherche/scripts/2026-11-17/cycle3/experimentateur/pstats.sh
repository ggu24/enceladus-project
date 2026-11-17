#!/bin/sh
# stats partielles (lecture seule) -> stats_partiel.txt
X=/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle3/experimentateur
cd $X
{ echo "stats partielles $(TZ=Europe/Paris date +%T)"; nice -n 19 python stats3.py c C_L2.jsonl; echo; nice -n 19 python stats3.py b v4/V4_L2.jsonl;
  [ -f p63/P63_L2.jsonl ] && { echo; nice -n 19 python stats3.py a p63/P63_L2.jsonl; }; } > stats_partiel.txt 2>&1
