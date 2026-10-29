# enceladus-project

Guidage convexe d'atterrissage sur Encelade (projet de recherche 3A ISAE-SUPAERO, mission ESA L4).

## Structure

| Dossier | Contenu |
|---|---|
| `autonomy/` | Guidage convexe (code générique). Peut importer `simulation` si besoin. |
| `simulation/` | Cas Saturne–Encelade : CR3BP via SEMpy, orbites de référence (NRHO de Boone), scénarios. |
| `sempy/` | Copie de SEMpy (branche `main` du GitLab ISAE-SUPAERO), importée comme `src`. |
| `docs/` | Notes (Obsidian, maths en `$…$`) et figures générées par les scripts. |
| `tests/` | Vérifs rapides (imports, NRHO L2 de Boone, formules de marée). |

## Marée de Saturne et choix du modèle

Note : [`docs/maree-saturne-modele-dynamique.md`](docs/maree-saturne-modele-dynamique.md) (dérivations, sphères classiques, littérature, critère de durée, Hill vs CR3BP).

| Fichier | Rôle |
|---|---|
| `simulation/perturbations.py` | Marée, rapport marée/gravité, sphères, critère de durée ; modèles 2 corps / Hill / CR3BP centrés sur Encelade, propagés avec SEMpy |
| `simulation/boone.py` | Les 4 orbites de la Table 5 de Boone recorrigées avec SEMpy |
| `simulation/scripts/tidal_ratio.py` | Rapport marée/gravité en fonction de l'altitude → `docs/figures/tidal_ratio.png` |
| `simulation/scripts/model_error.py` | Erreur 2 corps et Hill vs CR3BP en fonction de la durée → `docs/figures/model_error.png` |
| `simulation/scripts/gravity_vs_saturn.py` | Accélérations vs altitude et carte du rapport marée/gravité autour d'Encelade → `docs/figures/gravity_vs_saturn.png` |
| `simulation/scripts/error_vs_tdyn.py` | Erreur 2 corps vs CR3BP en fonction de t / t_dyn → `docs/figures/error_vs_tdyn.png` |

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
