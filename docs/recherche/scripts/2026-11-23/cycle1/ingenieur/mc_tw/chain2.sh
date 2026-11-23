#!/bin/sh
W=$(dirname $(readlink -f $0)); T=$W/../tw_rejeu
while ! grep -q "T1000 TERMINE" $W/progress.txt; do grep -q "ERREUR" $W/progress.txt && exit 1; sleep 5; done
cp $T/nominal_NRHO_L2_T400_tb2400_tl1260.pkl $W/
sh $W/run_mc_tw.sh T400 4220 ${N400:-6} tmax=400 tb=2400 tlead=1260
