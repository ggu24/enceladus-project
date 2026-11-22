# enceladus-project

Guidage convexe d'atterrissage sur Encelade (projet de recherche 3A ISAE-SUPAERO, mission ESA L4).

## Structure

| Dossier | Contenu |
|---|---|
| `autonomy/` | Guidage convexe (code générique, `autonomy/scvx/`) + cas de validation Ryugu porté du MATLAB de Tomohiro (`autonomy/ryugu/`). Voir `autonomy/READ.md`. Peut importer `simulation` si besoin. |
| `simulation/` | Cas Saturne–Encelade : CR3BP via SEMpy, orbites de référence (NRHO de Boone), scénarios. |
| `sempy/` | Copie de SEMpy (branche `main` du GitLab ISAE-SUPAERO), importée comme `src`. |
| `docs/` | Notes (Obsidian, maths en `$…$`) et figures générées par les scripts. |
| `tests/` | Vérifs rapides (imports, NRHO L2 de Boone, formules de marée, port Ryugu). |

## Pas de dynamique pour le LCvx, le SCvx et le SDP

| Fichier | Rôle |
|---|---|
| `simulation/descent.py` | Descente dans le repère du site (sud, est, haut ; au pôle Sud : vers Saturne, +η, haut) : gravité d'Encelade + J2, marée de Saturne (`'exact'`, `'hill'` ou `'none'`), Coriolis et centrifuge ; lander ENCORE ; propagation non linéaire (u ou T tenu) |
| `autonomy/steps.py` | Pas discrets $x_{k+1} = A_k x_k + B_k w_k + c_k$ : LTI exact pour le LCvx (`lcvx_steps`), LTV autour d'une référence pour le SCvx ou le SDP (`scvx_steps`), bruit $W_k$ (Van Loan), propagation de covariance |
| `autonomy/lcvx_example.py` | Ton LCvx avec ces pas, rejoué dans la dynamique complète (`python -m autonomy.lcvx_example`) |
| `autonomy/apoapsis_scvx.py` | SCvx (trust region + virtual control) de l'apoapse d'une orbite de Boone jusqu'au repos au pôle Sud, $T_{\min}=0$, marée exacte (`python -m autonomy.apoapsis_scvx "NRHO L2" apo`) ; recherche quotidienne, statut à consolider |

```python
from simulation.descent import EnceladusDescent        # site = pôle Sud, lander ENCORE par défaut
from autonomy.steps import lcvx_steps, scvx_steps

model = EnceladusDescent(saturn='hill')                # 'exact' pour la vérité et le SCvx
x0 = model.from_cr3bp(state_sempy)                     # état SEMpy/Boone -> repère du site (et to_cr3bp pour revenir)
steps = lcvx_steps(model, tf=300.0, N=60, accel_psd=1e-8)
rk1, vk1, zk1 = steps.dynamics(k, r[:, k], v[:, k], z[k], u[:, k], sigma[k])   # dans le LCvx
p = steps.params        # z0, z_max, mu1, mu2, alpha, rho1, rho2, z_init, z_dry, g_site, saturn_direction…
steps.A[k], steps.B[k], steps.W[k]                     # pour le SDP (covariance steering)
```

## Marée de Saturne et choix du modèle

Note : [`docs/maree-saturne-modele-dynamique.md`](docs/maree-saturne-modele-dynamique.md) (dérivations, sphères classiques, littérature, critère de durée, Hill vs CR3BP).

| Fichier | Rôle |
|---|---|
| `simulation/perturbations.py` | Marée, rapport marée/gravité, sphères, critère de durée ; modèles 2 corps / Hill / CR3BP centrés sur Encelade, propagés avec SEMpy |
| `simulation/boone.py` | Les 4 orbites de la Table 5 de Boone recorrigées avec SEMpy |
| `simulation/scripts/tidal_ratio.py` | Rapport marée/gravité en fonction de l'altitude → `docs/figures/tidal_ratio.png` |
| `simulation/scripts/model_error.py` | Erreur 2 corps et Hill vs CR3BP en fonction de la durée → `docs/figures/model_error.png` |
| `simulation/scripts/gravity_vs_saturn.py` | Accélérations vs altitude et carte du rapport marée/gravité autour d'Encelade → `docs/figures/gravity_vs_saturn.png` |
| `simulation/scripts/jacobi_ground_speed.py` | Vitesse balistique au pôle Sud fixée par la constante de Jacobi, 4 orbites de Boone |
| `simulation/scripts/error_vs_tdyn.py` | Erreur 2 corps vs CR3BP en fonction de t / t_dyn → `docs/figures/error_vs_tdyn.png` |

## Recherche nocturne (scripts datés)

Les campagnes Monte Carlo de la recherche sont dans `docs/recherche/scripts/<date>/` (journal : `docs/recherche/journal/`, état : `docs/recherche/ROADMAP.md`).

| Dossier | Contenu |
|---|---|
| `docs/recherche/scripts/2026-11-21/cycle4/pilote/code/` | Code figé de la chaîne guidage + EKF (`mc_final_vert2.py`, `mc_term_TR.py`, `seq.py`, `bstar.json`) utilisé par le confirmatoire v3 ; sous-problème SOCP en CVXPY + CLARABEL, commande virtuelle pénalisée en $\ell_1$ ($\lambda = 10^3$) |
| `docs/recherche/scripts/2026-11-22/confirmatoire/` | Confirmatoire pré-enregistré v3 de A‴ (= A″ + `nurel=1e-3`) : L2 390/390, P3 230/230, paires contre A″ 7 contre 0 ; `res/` = jsonl et sorties de `stats_conf3.py`, `chk_conf3.py`, `recalc_v3_rev.py` |
| `docs/recherche/scripts/2026-11-22/cycle{1,2,3}/` | Livrables des agents : figures du papier (`cycle2/experimentateur/fig_papier.py`, `cycle3/ingenieur/fig_conf3_en.py`), temps de calcul (`cycle1/ingenieur/temps_calcul.py`, `cycle2/ingenieur/instr/`, mesures `cycle3/instr/TI_A3.jsonl`), mini-pilote `htrn=5` (`cycle2/ingenieur/h5/`, données `cycle3/h5/`), patch T/W pour le 23 (`cycle2/ingenieur/tw/`) |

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
