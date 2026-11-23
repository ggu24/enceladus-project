#!/bin/sh
W=$(dirname $(readlink -f $0)); T=$W/../tw_rejeu
while ! grep -q TERMINE $T/progress.txt; do sleep 5; done
cp $T/nominal_NRHO_L2_T1000_tb1800_tl960.pkl $W/
sh $W/run_mc_tw.sh T1000 4200 20 tmax=1000
