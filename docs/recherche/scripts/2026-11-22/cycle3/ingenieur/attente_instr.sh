#!/bin/sh
# Lance run_instr.sh des que les DEUX progress.txt de h5 contiennent TERMINE (et aucun ERREUR) ; 1 coeur.
for d in /tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle3/h5_1 /tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle3/h5_2; do
  while ! grep -q TERMINE $d/progress.txt; do grep -q ERREUR $d/progress.txt && { echo "h5 en ERREUR ($d) : instr non lance $(TZ=Europe/Paris date +%T)" >> /tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle3/ingenieur/attente.txt; exit 1; }; sleep 15; done
done
echo "h5 TERMINE x2, lancement run_instr.sh $(TZ=Europe/Paris date +%T)" >> /tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle3/ingenieur/attente.txt
cd /home/claude/enceladus-project && sh /tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle3/ingenieur/instr/run_instr.sh; echo "run_instr.sh code $? $(TZ=Europe/Paris date +%T)" >> /tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle3/ingenieur/attente.txt
