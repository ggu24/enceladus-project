# Tests de `autonomy/`

Un dossier par test, tous au même niveau. Chaque dossier `test_auto_<nom>/` contient :
- `test_auto_<nom>.py` : le script (pas un test pytest : il s'exécute de haut en bas et affiche ses résultats) ;
- `test_auto_<nom>.yaml` : sa config (seulement ce qui change par rapport aux valeurs par défaut) ;
- une fois lancé, ses résultats **directement dans le dossier** : `.npz`, `.csv`, et les `.png` une fois les figures
  tracées.

| Test | Ce qu'il fait | Lancer | Figures |
|---|---|---|---|
| `test_auto_linearisation` | la linéarisation (A, B, c) est exacte au 1er ordre | `python -m autonomy.tests.test_auto_linearisation.test_auto_linearisation` | affichées seulement |
| `test_auto_sous_probleme` | une seule itération du SOCP, depuis la ligne droite | `python -m autonomy.tests.test_auto_sous_probleme.test_auto_sous_probleme` | `python -m autonomy.figures.plan autonomy/tests/test_auto_sous_probleme` |
| `test_auto_scvx` | boucle SCvx jusqu'à convergence | `python -m autonomy.tests.test_auto_scvx.test_auto_scvx` | `python -m autonomy.figures.plan autonomy/tests/test_auto_scvx` |
| `test_auto_cone` | SCvx + cône d'approche à 30° | `python -m autonomy.tests.test_auto_cone.test_auto_cone` | `python -m autonomy.figures.plan autonomy/tests/test_auto_cone` |
| `test_auto_stationnaire_50m` | comme `cone`, mais fin en stationnaire à 50 m au-dessus du site | `python -m autonomy.tests.test_auto_stationnaire_50m.test_auto_stationnaire_50m` | `python -m autonomy.figures.plan autonomy/tests/test_auto_stationnaire_50m` |
| `test_auto_waypoint` | SCvx jusqu'au waypoint (h_w, descente à v_d) + segment vertical analytique, comparé à l'ancienne arrivée | `python -m autonomy.tests.test_auto_waypoint.test_auto_waypoint` | `python -m autonomy.figures.plan autonomy/tests/test_auto_waypoint` |
| `test_auto_ccsoc` | CCSOC étape A (pilotage de covariance, SDP) autour du nominal waypoint + cône, comparé au LQR sur les mêmes tirages (dispersion initiale seule) | `python -m autonomy.tests.test_auto_ccsoc.test_auto_ccsoc` | `ccsoc.png`, tracée par le test |
| `test_auto_ccsoc_b` | CCSOC étape B : Gates, contraintes en probabilité (cône au waypoint, poussée), boucle sur les marges du nominal ; calibration et comparaison LQR / étape A / étape B | `python -m autonomy.tests.test_auto_ccsoc_b.test_auto_ccsoc_b` | `ccsoc_b.png`, `calibration.png`, tracées par le test |
| `test_auto_vol_complet` | un seul SCvx de l'apoapse de la NRHO au waypoint (vol_complet.actif), comparé à la chaîne actuelle (ergols, rejeu de bout en bout, profil de poussée) | `python -m autonomy.tests.test_auto_vol_complet.test_auto_vol_complet` | `vol_complet.png`, tracée par le test |
| `test_auto_monte_carlo_ouvert` | Monte Carlo, plan rejoué en boucle ouverte | `python -m autonomy.tests.test_auto_monte_carlo_ouvert.test_auto_monte_carlo_ouvert` | `python -m autonomy.figures.monte_carlo autonomy/tests/test_auto_monte_carlo_ouvert` |
| `test_auto_lqr` | Monte Carlo, plan suivi par LQR, comparé à la boucle ouverte | `python -m autonomy.tests.test_auto_lqr.test_auto_lqr` | `python -m autonomy.figures.monte_carlo autonomy/tests/test_auto_lqr` |
| `test_auto_lqr_sans_mesure` | comme `lqr`, erreurs de mesure à zéro | `python -m autonomy.tests.test_auto_lqr_sans_mesure.test_auto_lqr_sans_mesure` | `python -m autonomy.figures.monte_carlo autonomy/tests/test_auto_lqr_sans_mesure` |

Chaque test affiche à la fin la commande exacte pour tracer ses figures.

## Configs

Chaque `test_auto_<nom>.yaml` ne contient que les clés à changer : tout le reste vient de
`autonomy/config/autonomy.yaml` (guidage) et de `simulation/config/parametres.yaml` (physique, à changer dans une
section `simulation:`). Une clé mal orthographiée lève une erreur au lieu d'être ignorée.

Une config peut **hériter** d'une autre et ne contenir que ce qui change :

```yaml
# autonomy/tests/test_auto_lqr_sans_mesure/test_auto_lqr_sans_mesure.yaml
herite: test_auto_lqr        # reprend tout test_auto_lqr.yaml (cône, réglage du LQR...)
monte_carlo:
  sigma:
    mesure_position_m: 0.0
    mesure_vitesse_ms: 0.0
    mesure_masse_kg: 0.0
```

Exemple pour changer la simulation :

```yaml
simulation:
  lander:
    t_max: 272.0
  j2: 0.0
```

L'état d'allumage est mis en cache par jeu de paramètres (`autonomy/cache/allumage_<orbite>_<empreinte>.npz`) :
changer `h_p`, `t_lead`, `t_b`, `n`, le ciblage ou la simulation relance le calcul (~5 s), revenir en arrière
réutilise l'ancien.

## Ajouter un test

**Un nouveau script :** créer `autonomy/tests/test_auto_<nom>/` avec `test_auto_<nom>.py` et `test_auto_<nom>.yaml`.
Dans le script :

```python
from autonomy import config
config.charge(sys.argv[1] if len(sys.argv) > 1 else __file__)   # le .yaml à côté du script
...
out = config.resultats(__file__)                                # = le dossier de la config chargée
```

**Une variante d'un test existant** (même script, autre config) : créer `autonomy/tests/test_auto_<nom>/` avec
`test_auto_<nom>.yaml` (qui commence par `herite: test_auto_<parent>`) et un `test_auto_<nom>.py` de 3 lignes qui
relance le script parent avec cette config ; copier celui de `test_auto_lqr_sans_mesure/`. Les résultats vont dans
le dossier de la variante.

Puis l'ajouter au tableau ci-dessus.

## Balayages

Pour lancer un test sur une grille de paramètres (plusieurs runs en parallèle, résultats rassemblés) : voir
`autonomy/balayages/LISEZMOI.md`. Chaque test écrit pour cela un `resume.json` (grandeurs clés) dans son dossier.
