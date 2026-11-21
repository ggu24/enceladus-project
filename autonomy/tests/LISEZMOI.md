# Tests de `autonomy/`

Ce sont des scripts (pas des tests pytest) : ils s'exécutent de haut en bas et affichent leurs résultats. Chaque test
a sa config **à côté de lui, avec le même nom** (`test_cone.py` → `test_cone.yaml`), et écrit ses résultats dans
`autonomy/resultats/`, **rangés comme les tests** (`tests/guidage/test_cone.py` → `resultats/guidage/cone/`).

```
autonomy/tests/
├── briques/          les morceaux du guidage, vérifiés un par un
│   ├── linearisation/          la linéarisation (A, B, c) est exacte au 1er ordre
│   └── sous_probleme/          une seule itération du SOCP, depuis la ligne droite
├── guidage/          des trajectoires complètes, valeurs nominales
│   ├── scvx/                   boucle SCvx jusqu'à convergence
│   └── cone/                   idem + cône d'approche à 30°
└── robustesse/       le même guidage face aux erreurs
    ├── monte_carlo_ouvert/     Monte Carlo, plan rejoué en boucle ouverte
    └── lqr/                    Monte Carlo, plan suivi par LQR, comparé à la boucle ouverte
```

Chaque dossier de test contient `test_<nom>.py`, sa config `test_<nom>.yaml` et, une fois lancé, `resultats/`.

| Test | Lancer | Figures |
|---|---|---|
| linéarisation | `python -m autonomy.tests.briques.linearisation.test_linearisation` | affichées seulement |
| sous-problème | `python -m autonomy.tests.briques.sous_probleme.test_sous_probleme` | `python -m autonomy.figures.plan autonomy/tests/briques/sous_probleme/resultats` |
| SCvx | `python -m autonomy.tests.guidage.scvx.test_scvx` | `python -m autonomy.figures.plan autonomy/tests/guidage/scvx/resultats` |
| cône | `python -m autonomy.tests.guidage.cone.test_cone` | `python -m autonomy.figures.plan autonomy/tests/guidage/cone/resultats` |
| Monte Carlo ouvert | `python -m autonomy.tests.robustesse.monte_carlo_ouvert.test_monte_carlo_ouvert` | `python -m autonomy.figures.monte_carlo autonomy/tests/robustesse/monte_carlo_ouvert/resultats` |
| LQR | `python -m autonomy.tests.robustesse.lqr.test_lqr` | `python -m autonomy.figures.monte_carlo autonomy/tests/robustesse/lqr/resultats` |
| LQR, mesures parfaites | `python -m autonomy.tests.robustesse.lqr.test_lqr sans_mesure` | `python -m autonomy.figures.monte_carlo autonomy/tests/robustesse/lqr/resultats/sans_mesure` |

Chaque test affiche à la fin la commande exacte pour tracer ses figures.

## Configs

Chaque test charge sa config au début :

```python
from autonomy import config
config.charge(sys.argv[1] if len(sys.argv) > 1 else __file__)   # __file__ : le .yaml à côté du test
```

Le fichier ne contient que les clés à changer : tout le reste vient de `autonomy/config/autonomy.yaml` (guidage) et de
`simulation/config/parametres.yaml` (physique). Une clé mal orthographiée lève une erreur au lieu d'être ignorée.

Pour essayer une variante sans toucher au test : créer un `.yaml` n'importe où dans `autonomy/tests/` (par exemple
`guidage/cone/cone_60deg.yaml`), puis le donner par son nom :

```bash
python -m autonomy.tests.guidage.cone.test_cone cone_60deg
```

Le nom est cherché dans tous les dossiers de `autonomy/tests/`. Un chemin vers un `.yaml` marche aussi. Les résultats
d'une variante vont dans un sous-dossier à son nom (`guidage/cone/resultats/cone_60deg/`) : ceux de la config par défaut
ne sont pas écrasés.

Une variante peut **hériter** d'une autre config et ne contenir que ce qui change :

```yaml
# autonomy/tests/robustesse/lqr/sans_mesure.yaml
herite: test_lqr             # reprend tout test_lqr.yaml (cône, réglage du LQR...)
monte_carlo:
  sigma:
    mesure_position_m: 0.0
    mesure_vitesse_ms: 0.0
    mesure_masse_kg: 0.0
```

`python -m autonomy.tests.robustesse.lqr.test_lqr sans_mesure` → résultats dans `robustesse/lqr/resultats/sans_mesure/`.

L'état d'allumage est mis en cache par jeu de paramètres (`autonomy/cache/allumage_<orbite>_<empreinte>.npz`) :
changer `h_p`, `t_lead`, `t_b`, `n`, le ciblage ou la simulation relance le calcul (~5 s), revenir en arrière
réutilise l'ancien.

## Changer la simulation pour un test

Tout ce qui est dans `simulation/config/parametres.yaml` se change dans une section `simulation:`, avec la même
structure :

```yaml
simulation:
  lander:
    t_max: 272.0
    t_min: 0.0
  site:
    altitude: 0.0
  j2: 0.0
```

Le changement vaut pour tout ce que le test construit via `config` (`config.modele()`, `config.cr3bp()`,
`config.SIM`) : lander, site, J2, g0, CR3BP et orbites de Boone. `parametres.yaml`, les scripts de `simulation/` et
pytest ne sont pas touchés.

## Ajouter un test

1. Choisir le thème (`briques/`, `guidage/`, `robustesse/`), ou en créer un.
2. Créer le dossier `<thème>/<nom>/`, avec `test_<nom>.py` et `test_<nom>.yaml` dedans. Dans le script :
   `config.charge(sys.argv[1] if len(sys.argv) > 1 else __file__)`, et `config.resultats(__file__)` pour le dossier de
   résultats (`<thème>/<nom>/resultats/`, créé automatiquement).
3. L'ajouter au tableau ci-dessus.
