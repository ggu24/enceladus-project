#!/usr/bin/env bash
# Setup en une commande (a lancer une fois, dans ton venv active) : ./setup.sh
set -euo pipefail
cd "$(dirname "$0")"

# 1. installe le projet en mode editable : les modifs de code (et les nouveaux fichiers dans
#    autonomy/, simulation/, sempy/src/) sont pris en compte sans reinstaller
python -m pip install -e ".[dev]"

# 2. kernel d'ephemerides DE430 (114 Mo, pas versionne car > limite GitHub)
KERNEL=sempy/src/init/kernels/spk/de430.bsp
if [ ! -f "$KERNEL" ]; then
    echo "Telechargement de $KERNEL ..."
    curl -fL -o "$KERNEL" https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de430.bsp
fi

# 3. verification
python -m pytest -q
