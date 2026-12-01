# Balayages de paramètres

Un balayage lance un test de `autonomy/tests/` sur une grille de valeurs de la config, plusieurs runs en parallèle,
et rassemble les grandeurs clés de chaque run pour voir l'influence des paramètres.

Un dossier par balayage : `autonomy/balayages/<nom>/<nom>.yaml`.

```yaml
# autonomy/balayages/t_b/t_b.yaml
test: test_auto_scvx              # script lancé à chaque point (autonomy/tests/<test>/<test>.py)
herite: test_auto_scvx            # config de base (optionnel ; défaut : celle du test)
config:                           # changements fixes, communs à tous les points (optionnel, même structure qu'une config de test)
  scvx:
    marge_poussee: 0.05
balayage:                         # clés de la config écrites « a.b.c »
  mission.t_b: {de: 1800, a: 2000, pas: 4}       # a inclus ; entiers si de, a, pas sont entiers
  # scvx.marge_poussee: [0.0, 0.05, 0.10]        # ou une liste
  # simulation.lander.t_max: {de: 120, a: 160, n: 5}   # ou n valeurs régulières
combinaison: grille               # grille : toutes les combinaisons ; zip : les listes avancent ensemble
processus: 8                      # runs en parallèle (la machine a 10 cœurs)
```

Lancer depuis la racine du repo :

```
python -m autonomy.analyse.balayage t_b                 # nom court, dossier ou .yaml
python -m autonomy.analyse.balayage t_b --reprendre     # ne relance pas les points déjà faits (prolonger un balayage)
python -m autonomy.analyse.balayage t_b -j 4            # nombre de runs en parallèle
python -m autonomy.figures.balayage autonomy/balayages/t_b   # retracer les figures seulement
```

Toutes les configs des points sont vérifiées **avant** de lancer quoi que ce soit (faute de frappe, valeur interdite).
Un point qui ne converge pas ou qui plante n'arrête pas les autres.

## Résultats

Dans `autonomy/balayages/<nom>/` :

- `balayage.npz` : tout le balayage, à exploiter pour d'autres figures :
  `cles` (paramètres), `params` (n_points × n_paramètres), `grandeurs` (noms), `valeurs` (n_points × n_grandeurs,
  NaN si le test a planté), `statut`, `message` (erreur éventuelle), `labels`, `points` (dossier de chaque point),
  `duree_run_s`, `combinaison`, `test` ;
- `resume.csv` : le même tableau, une ligne par point ;
- `balayage.png` : chaque grandeur en fonction du paramètre (1 paramètre) ou une carte par grandeur (2 paramètres en
  grille) ; au-delà, `balayage_<paramètre>.png`. Orange : non convergé ou échec ;
- `points/<label>/` (non suivi par git) : `point.yaml`, la sortie du test (`sortie.txt`) et **tous** ses résultats
  habituels (`plan.npz`, `monte_carlo.npz`, `resume.json`...). Pour regarder un point en détail :
  `python -m autonomy.figures.plan autonomy/balayages/t_b/points/t_b=1840`
  (ou `autonomy.figures.monte_carlo` pour un Monte Carlo).

## Grandeurs rassemblées

Chaque test écrit `resume.json` dans son dossier de résultats (`config.ecrit_resume`) :

- plan SCvx (`test_auto_scvx`, `cone`, `stationnaire_50m`, `sous_probleme`, via `scvx.sauve`) : statut, itérations,
  ergols, marge d'ergols, poussée max, durée à la poussée max du plan, |nu| max, défauts, durée de calcul, erreur du
  rejeu à t_N ;
- Monte Carlo (`test_auto_monte_carlo_ouvert`, `test_auto_lqr`) : les grandeurs du plan nominal, plus succès (%),
  écart médian et 99e percentile, erreur de vitesse au 99e percentile, ergols restants min, hauteur min ; pour le LQR,
  correction max (99e pct) et saturation moyenne, et les mêmes grandeurs en boucle ouverte suffixées `_bo`.
  Le nombre de tirages est celui de la config : rien n'est réduit pendant un balayage.

Pour balayer une **variante** (`test_auto_lqr_sans_mesure`...) : son script force sa propre config, donc mettre
`test: test_auto_lqr` et `herite: test_auto_lqr_sans_mesure`.

## Balayages existants

| Balayage | Test | Paramètres |
|---|---|---|
| `t_b` | `test_auto_scvx` | `mission.t_b` de 1800 à 2000 s, pas de 4 s (51 points, ~2,5 min) |
| `lqr_marge_poussee` | `test_auto_lqr` (Monte Carlo complet) | `scvx.marge_poussee` 0 à 0,10 (5 points) |
