# enceladus-project

Guidage convexe d'atterrissage sur Encelade (projet de recherche 3A ISAE-SUPAERO, mission ESA L4).

## Structure

| Dossier | Contenu |
|---|---|
| `autonomy/` | Guidage convexe (code générique, `autonomy/scvx/`) + cas de validation Ryugu porté du MATLAB de Tomohiro (`autonomy/ryugu/`). Voir `autonomy/READ.md`. Peut importer `simulation` si besoin. |
| `simulation/` | Cas Saturne–Encelade : CR3BP via SEMpy, orbites de référence (NRHO de Boone), scénarios. |
| `sempy/` | Copie de SEMpy (branche `main` du GitLab ISAE-SUPAERO), importée comme `src`. |
| `tests/` | Vérifs (imports, NRHO L2 de Boone, port Ryugu). |

## Setup (une seule fois)

Dans ton venv activé :

```bash
./setup.sh
```

Ça installe le projet en mode editable (`pip install -e .`), télécharge `de430.bsp` (114 Mo, pas versionné) et lance les tests.
Ensuite, les imports marchent depuis n'importe quel fichier ou dossier, sans `PYTHONPATH` :

```python
from simulation.saturn_enceladus import saturn_enceladus_cr3bp  # depuis autonomy/ aussi
from src.orbits.halo import Halo                                 # SEMpy
```

Les nouveaux fichiers dans `autonomy/`, `simulation/` ou `sempy/src/` sont pris en compte sans réinstaller.
Seul l'ajout d'un **nouveau dossier à la racine** demande de relancer `pip install -e .`.
Chaque sous-dossier importé (ex. `autonomy/guidance/`) doit contenir un `__init__.py`.

## Modifications apportées à SEMpy

Repérables avec `grep -rn "enceladus-project" sempy/` :

- `src/utils/cspice_lib_loader.py` : si la lib CSPICE n'est pas trouvée (install hors conda), utilise celle fournie par `spiceypy`.
- `src/init/load_kernels.py` : un kernel absent (ex. `de430.bsp`) déclenche un warning au lieu de planter. Le CR3BP n'en a pas besoin.

SEMpy est sous licence AGPLv3.
