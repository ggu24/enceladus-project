# autonomy — guidage convexe

Pour l'instant : port Python du guidage d'atterrissage SCvx (Successive Convexification) de T. Ishizuka
(`landing.m`, cas Ryugu / Hayabusa2), validé contre son code MATLAB. Prochaine étape : brancher la dynamique Encelade.

## Structure

| Fichier | Contenu |
|---|---|
| `scvx/discretization.py` | Discrétisation STM (State Transition Matrix) + terme affine pour des ΔV impulsionnels, propagation non linéaire. Générique. |
| `scvx/impulsive_landing.py` | Sous-problème SOCP (Second-Order Cone Program) de l'atterrissage (CVXPY) + boucle SCvx de `landing.m`. Générique. |
| `apoapsis_scvx.py` | SCvx sur la dynamique Encelade (`simulation/descent.py`) : apoapse d'une orbite de Boone → repos au pôle Sud, grille non uniforme (désorbitation / vol balistique / freinage), trust region, virtual control, altitude sphérique linéarisée. Journal `docs/recherche/journal/2026-11-10.md`. |
| `targeting.py` | Ciblage du périapse par désorbitation impulsionnelle à l'apoapse (Newton amorti avec homotopie, `target_homot`) et contrôle de convergence (`check_target`, `TargetingError` au-delà de 1 m au périapse). Utilisé par le MC de la recherche quotidienne ; tests `tests/test_targeting.py`. Journal `docs/recherche/journal/2026-11-17.md` (Q51). |
| (recherche) `docs/recherche/scripts/2026-11-21/cycle4/pilote/code/mc_term_TR.py` | Replanificateur SCvx/RTI du freinage utilisé par les MC (pas un module du paquet) : sous-problème SOCP reconstruit en CVXPY à chaque appel et résolu par CLARABEL (l. 89–132), commande virtuelle $\ell_1$, $\lambda=10^3$, porte molle ; dynamique = `apoapsis_scvx.model` ($J_2$ compris) ; temps mesurés : `docs/recherche/scripts/2026-11-22/cycle3/ingenieur/TEMPS_INSTR.txt`. |
| `ryugu/params.py` | Ryugu, Hayabusa2 (`para_*.m`). |
| `ryugu/ellipsoid_gravity.py` | Gravité d'ellipsoïde homogène (EGM de N. Baresi, intégrales de Carlson), compilée avec numba. |
| `ryugu/dynamics.py` | 2 corps en repère ACAF (Asteroid-Centered Asteroid-Fixed) + SRP (pression de radiation solaire), jacobienne, repères Hill ↔ ACAF. |
| `ryugu/landing.py` | Le scénario de `landing.m` (entrées, référence initiale, affichage, figure). |
| `ryugu/compare_reference.py` | Compare le port à une exécution de `landing.m`. |
| `ryugu/octave_reference/` | Shims pour faire tourner `landing.m` non modifié sous Octave + résultats de référence. |

## Lancer

```bash
python -m autonomy.ryugu.landing                 # résumé + figure (≈5 s)
python -m autonomy.ryugu.compare_reference       # port vs référence Octave
python -m pytest -q tests/test_ryugu_port.py     # tests (dont le run complet, marqué slow)
```

## Interface de la dynamique

Le SCvx ne connaît la dynamique qu'à travers deux fonctions, où `k` est l'indice de l'intervalle $[t_k, t_{k+1}]$
(pour des paramètres constants par morceaux, comme la direction du Soleil ici) :

```python
f(t, x, k)    # dx/dt, (6,)
jac(t, x, k)  # df/dx, (6, 6)
```

Sur chaque intervalle, avec $x_k^+ = x_k + B u_k$ :

$$x_{k+1} = \Phi_k\, x_k^+ + z_k, \qquad z_k = \Phi_k \int_{t_k}^{t_{k+1}} \Phi^{-1}(t)\,\big(f(\bar x) - A\,\bar x\big)\,dt$$

Pour Encelade, il suffira d'écrire `f` et `jac` pour le CR3BP (via SEMpy) dans `simulation/`.

## Validation

**Référence** : `landing.m` **non modifié**, exécuté sous Octave 8.4, avec les shims de `ryugu/octave_reference/` :
- `mosekopt` est remplacé par CVXPY/Clarabel ;
- `ode113` est remplacé par `lsode` en mode Adams, avec les mêmes tolérances ;
- `physconst`, `optimoptions` et `onEllipsoid` ont des shims triviaux.

| | landing.m (Octave) | Port Python |
|---|---|---|
| Itérations SCvx | 7 | 7 |
| ΔV total | 0.883627 m/s | 0.883627 m/s |
| Erreur d'atterrissage | 6.49 cm | 6.50 cm |
| Nœuds des TCM (Trajectory Correction Maneuvers) | 1, 2, 3, 8, 17, 18, 70, 73, 78 | idem |
| $\max_k \lVert u_k^{ref} - u_k^{py} \rVert$ | — | 4.9e-8 m/s |
| $\max_k \lVert r_k^{ref} - r_k^{py} \rVert$ | — | 2.5e-5 m |
| Temps de calcul | ~165 s | ~5 s |

Le déroulé est identique : échec du solveur à l'itération 2, violations de l'impulsion min aux itérations 5 et 6, convergence à la 7.

**À faire** : comparer aussi avec le vrai MATLAB + MOSEK. Après `landing.m` :
`save('matlab_result.mat','U_msk_opt','X_msk_opt','dV_total','i_scvx','X_opt_acaf','Xf','Ntcm')`, puis
`python -m autonomy.ryugu.compare_reference matlab_result.mat`.

## Écarts du MATLAB reproduits volontairement (`[MATLAB]` dans le code)

Le port est fidèle pour pouvoir être validé. Ces points sont à corriger ensuite :

1. **Pas de trust region ni de virtual control.** `eta_trust` est mis à jour mais n'est jamais imposé (le cône `FQ4` est vide). Ça marche ici parce que la dynamique de Ryugu est quasi linéaire.
2. **Jacobienne figée** : elle est évaluée en `X_ref[k]` et gardée constante sur l'intervalle. L'option `SCvxOptions(frozen_jacobian=False)` l'évalue le long de la trajectoire.
3. **Activation de la KOZ (Keep-Out Zone)** : le test « dans la sphère d'approche » utilise l'indice resté de la boucle précédente, c'est-à-dire le dernier nœud. La KOZ est donc éteinte à l'itération 1, puis active sur tous les nœuds avant le waypoint.
4. **Référence initiale** : la direction du Soleil utilisée est celle du dernier nœud, sur toute la propagation.
5. **u_0 et u_{N-1} n'entrent pas dans la dynamique** (structure de `Bd`). La 1re impulsion utile a lieu au nœud 1.
6. **Après une violation de l'impulsion min**, `U_ref` est mis à jour mais pas `X_ref`.
7. **Gravité (EGM de Baresi)** :
   - `Rc.m` teste `s <= ERRTOL` sans valeur absolue. L'erreur va jusqu'à 1e-5 pour des arguments quelconques, mais elle est négligeable pour Ryugu (6e-16).
   - À l'intérieur de l'ellipsoïde, le gradient de gravité garde des termes en $\partial\lambda/\partial x$ qui devraient s'annuler. **Le site d'atterrissage est à l'intérieur de l'ellipsoïde**, donc la jacobienne est fausse sur la fin de la descente. Ça ne touche pas la dynamique non linéaire.

## Différences d'implémentation (sans effet sur le résultat)

- **Intégrateur** : DOP853 au lieu de `ode113`, à la même tolérance (3e-14). L'accord est à 1e-14 près sur une propagation de 600 s.
- **Racine λ** : Newton au lieu de `roots` sur le polynôme cubique. C'est la même racine.
- **Conditionnement** : le SOCP est posé en km et m/s au lieu de km/s.
- **Solveur** : Clarabel au lieu de MOSEK.
- **Composantes forcées** : celles forcées à 0 (|u| ≤ s = 0) sont remises à 0 exactement, comme le ferait le presolve de MOSEK. Sinon un solveur à point intérieur rend des ~1e-12, qui déclenchent le test `0 < |u| < ΔV_min` à chaque itération.
- **`acaf_to_hill`** : c'est l'inverse exacte. `acaf2hillRotMat.m` renvoie la transposée de la matrice 6×6, qui n'est pas son inverse (sortie inutilisée dans `landing.m`).
- **Grille temporelle** : si `t_wp` ne tombe pas sur un nœud, une erreur explicite est levée (au lieu d'un plantage).

## Ce que le run montre sur la formulation

- **Glide slope violée entre les nœuds** : elle n'est imposée qu'aux nœuds. Sur la trajectoire non linéaire, l'angle monte à 13° (hors dernier mètre) pour une limite de 10°.
- **Contraintes saturées** : la vitesse au contact (0.100 m/s) et le waypoint (9.97 m sur 10 m) sont actifs.
- **Itération 2 toujours infaisable** : après l'itération 1, forcer à 0 toutes les composantes sous $\Delta V_{min}$ rend le problème infaisable. Il est alors relâché.
