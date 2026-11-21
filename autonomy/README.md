# `autonomy/` : le guidage (v2, formulation v0)

`autonomy/` calcule **comment piloter le lander**, de la NRHO jusqu'au sol. La physique vient entièrement de
`simulation/` (voir [`simulation/README.md`](../simulation/README.md)) : ce dossier ne réécrit aucune équation du
mouvement. Il les utilise à travers `EnceladusDescent` (`f`, `jac_x`, `B`, `propagate`, `from_cr3bp`).

**v0** : déterministe (aucune erreur de navigation), freinage SCvx de l'allumage jusqu'au sol, durée de freinage fixe.

## Organisation

```
autonomy/
├── config/      autonomy.yaml (paramètres du guidage) et son chargeur
├── guidage/     le logiciel de guidage : ciblage, etat_initial, discretisation, reference, sous_probleme, scvx, lqr
├── analyse/     évaluation : monte_carlo
├── figures/     scripts de figures : plan, monte_carlo, balistique (sorties de balistique : figures/sorties/)
├── tests/       un dossier test_auto_<nom>/ par test : script, config et résultats à plat (voir tests/LISEZMOI.md)
└── cache/       états d'allumage déjà calculés
```

## État d'avancement

| Bloc | Fichier | Statut |
|---|---|---|
| Désorbitation + état d'allumage | `ciblage.py`, `etat_initial.py` | fait |
| 1. Discrétisation exacte et linéarisation | `discretisation.py` | fait, testé (`tests/test_auto_linearisation/test_auto_linearisation.py`) |
| 2. Sous-problème convexe (SOCP) | `sous_probleme.py`, `reference.py` | fait, testé (`tests/test_auto_sous_probleme/test_auto_sous_probleme.py`) |
| 3. Boucle SCvx (itérations, région de confiance) | `scvx.py` | fait, testé (`tests/test_auto_scvx/test_auto_scvx.py`) |
| 4. Cône d'approche (glide slope) | `sous_probleme.py`, `scvx.py` | fait, testé (`tests/test_auto_cone/test_auto_cone.py`) |
| 5. Monte Carlo en boucle ouverte | `monte_carlo.py`, `figure_monte_carlo.py` | fait (`tests/test_auto_monte_carlo_ouvert/test_auto_monte_carlo_ouvert.py`) |
| 6. Suivi du plan par LQR (Riccati, gains variables) | `guidage/lqr.py` | fait (`tests/test_auto_lqr/test_auto_lqr.py`) |
| 7. Boucle fermée par recalcul du SCvx en vol | — | **à faire** |

---

## La chaîne de calcul

```
                       autonomy/config/autonomy.yaml  (+ tests/test_auto_<nom>/test_auto_<nom>.yaml par-dessus)
                                     │
                                     ▼
                       config  ── modele() ──► EnceladusDescent (simulation/)
                                     │
  ┌──────────────────────────────────┴────────────────────────────────────────────┐
  │ PHASE 1 : de la NRHO à l'allumage                    etat_initial._charge     │
  │                                                                               │
  │  ciblage.etat_apoapse      apoapse de la NRHO, repère du site          x0     │
  │          │                                                                    │
  │  ciblage.temps_periapse    instant du passage naturel au plus près     t_p    │
  │          │                                                                    │
  │  ciblage.cibler            Newton + homotopie : Δv pour passer à h_p   dv, T  │
  │          │                 au-dessus du site, à l'instant T                   │
  │  ciblage.verifier          ciblage convergé ? sinon TargetingError            │
  │          │                                                                    │
  │  Tsiolkovski               masse après Δv                                     │
  │          │                                                                    │
  │  ciblage.ball              vol balistique jusqu'à t_i = T − t_lead      x_i   │
  │          │                                                                    │
  │  grille t_0..t_N           linspace(t_i, t_i + t_b, n+1)                t     │
  │          ▼                                                                    │
  │  cache/allumage_<orbite>_<empreinte>.npz                                      │
  └──────────────────────────────────┬────────────────────────────────────────────┘
                                     │  etat_allumage() → (x_i, t)
  ┌──────────────────────────────────┴────────────────────────────────────────────┐
  │ PHASE 2 : freinage (SCvx)                                                     │
  │                                                                               │
  │  reference.reference_initiale   (Xb, Wb) : « ligne droite » vers le site      │
  │          │                                                                    │
  │  ┌──► discretisation.discretise    A_k, B_k, c_k autour de (Xb, Wb)           │
  │  │       │                                                                    │
  │  │   sous_probleme.sous_probleme   SOCP → nouveau plan (X, W), nu             │
  │  │       │                                                                    │
  │  │   discretisation.rejeu          vrai X obtenu avec W (dynamique exacte)    │
  │  │       │                                                                    │
  │  └── scvx.scvx : rho = gain réel / prévu → accepter (Xb ← X) / rejeter, Delta │
  └───────────────────────────────────────────────────────────────────────────────┘
```

---

## `config/` : les paramètres

| Fichier | Rôle |
|---|---|
| `autonomy.yaml` | Valeurs par défaut : `mission`, `ciblage` (Newton), `scvx`. |
| `__init__.py` | Charge le YAML et expose les variables ci-dessous. Fournit `modele()`. |

### `charge(nom=None)`
Relit `autonomy.yaml`, puis applique la config de test `nom` par-dessus si elle est donnée. `trouve_config(nom)`
accepte le `__file__` d'un test (→ le `.yaml` du même nom à côté), un chemin `.yaml`, ou un nom court cherché dans
tous les dossiers de `tests/`. Une config peut commencer par `herite: <autre config>`. `resultats(__file__)` donne le
dossier de résultats d'un test : celui de la config chargée. La fusion est récursive (`_fusionne`) : seules les clés présentes sont écrasées, et **une clé
inconnue lève `KeyError`**, ce qui attrape les fautes de frappe. Elle est appelée une fois à l'import avec les
défauts.

Variables exposées après `charge` :

| Variable | Clé YAML | Sens |
|---|---|---|
| `ORBITE` | `mission.orbite` | Orbite de Boone de départ (`'NRHO L2'`). |
| `H_P` | `mission.h_p` | km : altitude du périapse visé, à la verticale du site. |
| `T_LEAD` | `mission.t_lead` | s : l'allumage a lieu `T_LEAD` secondes avant le périapse visé. |
| `T_B` | `mission.t_b` | s : durée du freinage. |
| `N` | `mission.n` | Nombre d'intervalles (nœuds uniformes, pas = `T_B/N`). |
| `T_MIN` | `simulation.lander.t_min` | N : poussée minimale. |
| `SIM` | `simulation` | Copie de `simulation/config/parametres.yaml`, avec la section `simulation:` de la config de test par-dessus. |
| `CIBLAGE` | `ciblage` | dict, lu par `ciblage.py`. |
| `ARRIVEE` | `arrivee` | état visé à $t_N$ : `position_m`, `vitesse_ms` (repère du site, x sud, y est, z verticale). `config.x_but()` le donne en km, km/s ; utilisé par `sous_probleme` (contrainte $x_N = x_{but}$), `reference_initiale` (ligne droite vers ce point) et le Monte Carlo (écart et erreur de vitesse mesurés par rapport à lui). Par défaut, le site au repos. |
| `CONE` | `cone` | dict, lu par `sous_probleme.py` et `scvx.py` : `actif`, `angle_deg`, `noeuds`, `tol_m`. |
| `MONTE_CARLO` | `monte_carlo` | dict, lu par `monte_carlo.py` : `n_tirages`, `n_par_erreur`, `graine`, `sigma` (8 erreurs), `succes` (critères). |
| `BOUCLE` | `boucle` | dict, lu par `scvx.py` : itmax, Delta (0, min, max), seuils de rho, tolérances d'arrêt. |
| `SCVX` | `scvx` | dict, lu par `sous_probleme.py` et `reference.py`. |
| `P` | tout | Le dict complet. |

Les modules lisent `config.CIBLAGE[...]` et `config.SCVX[...]` **au moment de l'appel**, pas à l'import. Un
`config.charge(...)` fait en début de script s'applique donc partout.

### `cr3bp()`, `orbites()`
CR3BP Saturne–Encelade et table des orbites de Boone construits avec `SIM`. `ciblage.etat_apoapse` et
`figure_balistique` les utilisent à la place des valeurs figées à l'import de `simulation/`.

### `modele() → EnceladusDescent`
Modèle de vérité **et** de guidage en v0 : `saturn='exact'` (CR3BP complet), `J2 = J2_BOONE`,
lander, site, J2 et CR3BP tirés de `SIM` (donc modifiables par une config de test),
`length_unit = 1e3` (tout en km, km/s, km/s²).

---

## `guidage/ciblage.py` : désorbitation par Newton + homotopie

Inconnues $y = (\Delta v \in \mathbb R^3\ [\text{km/s}],\ \tau\ [\text{s}])$. On ajoute $\Delta v$ à l'apoapse, on
vole sans poussée pendant $\tau$, et on veut :

$$F(y) = \begin{bmatrix} r(\tau) - P \\ 100\,(r(\tau) - r_c)\cdot v(\tau) \end{bmatrix} = 0$$

- 1re ligne : être au point visé $P$ (repère du site, km) ;
- 2e ligne : y être à un **vrai périapse** (vitesse ⟂ rayon), avec $r_c = (0, 0, -R/L)$ le centre d'Encelade vu du
  site. Le facteur 100 équilibre les deux lignes.

### `ball(m, x, t0, t1) → x(t1)`
Arc balistique : `m.propagate` avec une commande nulle, `rtol = atol = 1e-11`. Renvoie `x` tel quel si `t1 == t0`.
**Appelée par** : `cibler.F`, `etat_initial._charge`.

### `etat_apoapse(m, orbite) → x0`
1. `saturn_enceladus_cr3bp()` puis `boone_orbits(cr, [orbite])` : orbite recorrigée par SEMpy.
2. Point de `state_vec` le plus **loin** d'Encelade : $\arg\max \lVert r - r_{m_2}\rVert$.
3. `m.from_cr3bp(...)` : état `[r, v, ln m0]` dans le repère du site.

**Appelée par** : `etat_initial._charge`.

### `temps_periapse(m, x0, tmax=None, n=None) → t_p`
Propage l'arc naturel (sans Δv) sur `n` instants de `[0, tmax]` et renvoie l'instant où $\lVert r\rVert$ (distance au
**site**) est minimale. C'est le point de départ de Newton.
Config : `ciblage.horizon_periapse` (9 h) et `ciblage.n_points_periapse` (2001).

### `cibler(m, x0, h_p, t_p, n_etapes=None, itmax=None) → (dv, tau, err_m, rv)`
- **Homotopie** : la cible part de $P_0$ = où passe l'arc naturel à $t_p$, et va jusqu'à $P_f = (0, 0, h_p)$ en
  `n_etapes`, avec $P_\kappa = (1-\kappa)P_0 + \kappa P_f$ et $\kappa = 1/n, \dots, 1$. Chaque Newton repart de la
  solution précédente. On démarre de $y = (0, 0, 0, t_p)$ : ne rien faire et arriver au passage naturel.
- **`newton(P, y)`**, au plus `itmax` itérations :
  1. arrêt si $\lVert F_{1:3}\rVert$ < `tol_position` **et** $\lvert F_4\rvert$ < `tol_periapse` ;
  2. jacobienne 4×4 par **différences finies avant**, pas `pas_dv` sur Δv et `pas_tau` sur τ ;
  3. $\delta y = -J^{-1}F$ ;
  4. **amortissement** : $\delta y$ réduit pour que $\lvert\delta\tau\rvert$ ≤ `max_pas_tau` et
     $\lVert\delta\Delta v\rVert$ ≤ `max_pas_dv` ;
  5. **recherche linéaire** : on divise le pas par 2 tant que $\lVert F\rVert$ n'a pas diminué, jusqu'à `s_min`.
- Renvoie Δv (km/s), τ (s), l'erreur de position finale en **mètres** et $\lvert F_4\rvert$.

**Appelée par** : `etat_initial._charge`.

### `verifier(err_m, rv, quoi) → err_m`
Lève `TargetingError` si `err_m` n'est pas fini, si `err_m > ciblage.tol_m` ou si `rv > ciblage.tol_rv`. On évite
ainsi de construire tout le freinage sur un ciblage raté.

---

## `guidage/etat_initial.py` : l'état d'allumage (avec cache)

### `_charge(m, recalcul) → dict`
1. **Empreinte** : md5 de `mission` (sans `t_min`, qui ne change pas l'arc), `ciblage`, `m0` et `isp`. Ce sont tous
   les paramètres dont dépend le résultat. Fichier : `cache/allumage_<orbite>_<empreinte>.npz`. S'il existe (et que
   `recalcul` est faux), on le relit.
2. Sinon : `etat_apoapse` → `temps_periapse` → `cibler(m, x0, H_P, t_p)` → `verifier`.
3. Masse après Δv (Tsiolkovski) : $m_1 = m_0\,e^{-\Delta v/(I_{sp} g_0)}$, d'où $z = \ln m_1$.
4. $t_i = T - T_{LEAD}$, puis `ball(x1, 0, t_i)` → $x_i$ ; grille `t = linspace(t_i, t_i + T_B, N + 1)`.
5. Sauvegarde `xi, t, x0, dv, T, dv_ms`.

Changer un paramètre crée un nouveau fichier ; revenir en arrière réutilise l'ancien. L'ancien
`cache/allumage_NRHO_L2.npz`, sans empreinte, n'est plus lu.

### `etat_allumage(m=None, recalcul=False) → (x_i, t)`
État d'allumage `[r (km), v (km/s), ln m]` et grille $t_0..t_N$ (s). **Point d'entrée de la phase 2.**

### `desorbitation(m=None, recalcul=False) → (x0, dv, T)`
État à l'apoapse, Δv (km/s) et instant du périapse visé. Utilisée par `figure_balistique.py`.

---

## `guidage/discretisation.py` : bloc 1, pas exact et linéarisation

Notations : $x = (r, v, z)$ et $w = (u, \sigma)$. Sur $[t_k, t_{k+1}]$, on tient constantes la **poussée**
$T_k = m_k u_k$ et $\Gamma_k = m_k \sigma_k$, comme un vrai moteur. Donc $u(t) = T_k/m(t)$ et
$\sigma(t) = \Gamma_k/m(t)$ : $u$ grandit pendant l'intervalle à mesure que la masse baisse.

`NX, NW = 7, 4`.

### `pas_exact(m, x, w, t0, t1) → x(t1)`
$p = e^{z}\,w = (T_k, \Gamma_k)$, puis intègre $\dot y = f(y,\ p\,e^{-y_z})$ avec DOP853 (`rtol = atol = 1e-11`).
**C'est la « vraie » dynamique discrète** : celle contre laquelle on vérifie tout.
**Appelée par** : `rejeu`, `tests/test_auto_linearisation/test_auto_linearisation.py`.

### `rejeu(m, t, x0, W) → X (N+1, 7)`
Enchaîne `pas_exact` sur tous les intervalles : ce que donne réellement la suite de commandes `W`. Pas encore appelée : elle servira à la boucle SCvx (bloc 3).

### `discretise(m, t, Xb, Wb) → (A, B, c)`
Linéarisation **exacte au premier ordre** de `pas_exact` autour de la référence :
$$x_{k+1} \approx A_k x_k + B_k w_k + c_k \qquad (\text{égalité exacte en } x_k = \bar x_k,\ w_k = \bar w_k).$$

Sur chaque intervalle, on intègre l'état et ses sensibilités, soit 7 + 49 + 28 équations :
- $\Phi = \partial x(t)/\partial x(t_k)$ : $\dot\Phi = J\,\Phi$, $\Phi(t_k) = I$ ;
- $\Psi = \partial x(t)/\partial p$ : $\dot\Psi = J\,\Psi + B_c\,e^{-z}$, $\Psi(t_k) = 0$ ;

avec $J$ = `m.jac_x(x)` complété des termes dus à $w = p\,e^{-z}$ : $\partial\dot v/\partial z = -T e^{-z}$ et
$\partial\dot z/\partial z = +\alpha L\,\Gamma e^{-z}$. $B_c$ = `m.B()`.

On remonte ensuite de $p$ à $(x_k, w_k)$ par $p = e^{z_k}w_k$ :
- $A_k = \Phi$, avec $\Psi p$ ajouté à la colonne $z$ (car $\partial p/\partial z_k = p$) ;
- $B_k = \Psi\, e^{\bar z_k}$ (car $\partial p/\partial w_k = m_k I$) ;
- $c_k = \bar x_{k+1} - A_k\bar x_k - B_k\bar w_k$.

Tolérances `rtol = 1e-10`, `atol = 1e-12`. **Appelée par** les tests (et, plus tard, la boucle SCvx).

---

## `guidage/reference.py` : la référence initiale du SCvx

### `reference_initiale(m, xi, t, m_brulee=None) → (Xb, Wb)`
Il faut seulement que la référence respecte les deux bouts (départ $x_i$, arrivée au site au repos). Elle n'a pas
besoin d'être réalisable : la commande virtuelle ν absorbe l'écart.
- Position et vitesse : arc balistique depuis $x_i$, ramené linéairement vers 0 :
  $\bar x(t_k) = (1 - s_k)\,x_{bal}(t_k)$ avec $s_k = (t_k - t_0)/t_b$.
- Masse : $\bar z$ linéaire de $\ln m_i$ à $\ln(m_i - m_{brûlée})$, avec `scvx.m_brulee` par défaut.
- Commande par différences finies : $\bar u_k = (\bar v_{k+1} - \bar v_k)/\Delta t - a(\bar r_k, \bar v_k)$ (via
  `m.accel`) et $\bar\sigma_k = \lVert\bar u_k\rVert$.

---

## `guidage/sous_probleme.py` : bloc 2, le SOCP d'une itération

### `altitude_lin(m, rb) → (h, n)`
$\rho = r_{site}/L + C\,\bar r$ (position vue du centre d'Encelade), $h = \lVert\rho\rVert - R/L$, et la verticale
locale $n = C^\top\rho/\lVert\rho\rVert = \nabla h$ dans le repère du site.

### `sous_probleme(m, x_init, Xb, Wb, A, B, c, Delta, h_plancher=0, x_but=None, lam=None) → dict`

$$\min\ -100\,(z_N - z_0) + \lambda\sum_k\lVert\nu_k\rVert_1$$

| Contrainte | Forme | Rôle |
|---|---|---|
| départ | $x_0 = x_i$ | |
| dynamique | $x_{k+1} = A_k x_k + B_k w_k + c_k + S_x\nu_k$ | linéarisée (bloc 1) + commande virtuelle ν |
| relaxation | $\lVert u_k\rVert \le \sigma_k$ | LCvx (sans perte) |
| poussée max | $\sigma_k \le T_{max} e^{-\bar z_k}(1 - (z_k - \bar z_k))$ | $e^{-z}$ linéarisé : conservatif |
| poussée min (si $T_{min} > 0$) | $\sigma_k \ge T_{min} e^{-\bar z_k}(1 - d + d^2/2)$, $d = z_k - \bar z_k$ | développement d'ordre 2 de $e^{-z}$, convexe |
| masse sèche | $z_k \ge \ln m_{dry}$ | |
| sol ($k \ge 1$) | $h(\bar r_k) + n_k\cdot(r_k - \bar r_k) \ge h_{plancher}$ | altitude linéarisée ; relâchée si $h(\bar r_k) < 0$ |
| arrivée | $x_N[:6] = x_{but}$ (site au repos par défaut) | |
| région de confiance | $\lVert (x_k - \bar x_k)/S_x\rVert_\infty \le \Delta$ | |
| cône d'approche (si `cone.actif`, nœuds $k \ge N -$ `noeuds`) | $\tan(a)\,\lVert (r_1, r_2)_k\rVert - r_{3,k} \le s_k$, $s_k \ge 0$, $+\lambda\sum s_k$ dans le coût | le lander reste au-dessus d'une pente $a$ vue du site ; la marge $s_k$ garde le SOCP faisable quand la référence est hors du cône |

- **Mise à l'échelle** : le solveur voit `Xs = X/SX`, `Us = U/SU` et `Ss = σ/SU`, d'ordre 1 (`scvx.sx`, `scvx.su`).
- $T_{max}, T_{min}$ sont divisés par $L$ : N/kg → km/s² une fois divisés par la masse.
- Poids : `scvx.poids_ergols` (100) et `scvx.lambda` (1e3, ou l'argument `lam`). Solveur : `scvx.solveur`
  (CLARABEL).
- Renvoie `statut`, et si le problème est résolu : `X (N+1, 7)`, `W (N, 4)`, `nu`, `nu_max`, `cout_predit`.

---

## `figures/balistique.py` : la figure de la phase 1

Trace (a) la NRHO et l'arc balistique en vue depuis Saturne (η, ζ), et (b) l'altitude en fonction du temps (échelle
log), avec l'allumage et le périapse visé. Données : `desorbitation()`, puis le même calcul que `_charge` (Tsiolkovski,
`propagate`). `python -m autonomy.figures.balistique [sortie.png]`.

---

## `guidage/scvx.py` : bloc 3, la boucle SCvx

### `defauts(m, t, X, W) → D (N, 7)`
$D_k$ = `pas_exact(X[k], W[k])` − $X_{k+1}$ : de combien la vraie dynamique s'écarte du plan sur un pas. C'est ce
que ν compense dans le SOCP.

### `cout_reel(X, D, x_init) → J`
$J = -\text{poids}\,(z_N - z_0) + \lambda\sum_k \lVert D_k / s_x\rVert_1$ : le coût du SOCP où ν est remplacé
par les vrais défauts. Les unités sont les mêmes que `cout_predit`, donc les deux sont comparables.

### `scvx(m, xi, t, Xb=None, Wb=None, h_plancher=0, x_but=None, verbose=True) → dict`
Part de `reference_initiale` si aucune référence n'est donnée. À chaque itération :
1. `discretise` autour de (Xb, Wb), sauf si le plan précédent a été rejeté : on garde alors (A, B, c) ;
2. `sous_probleme` avec Δ, puis `verifier_solution` (erreur explicite si le SOCP est infaisable) ;
3. défauts et coût réel $J$ du plan ; $\rho = (J_{réf} - J_{plan}) / (J_{réf} - L_{prédit})$ ;
4. $\rho$ < `rho_rejet` : rejet, Δ / `facteur_delta` ; sinon le plan devient la référence, et si
   $\rho$ > `rho_bon`, Δ × `facteur_delta` (au plus `delta_max`) ;
5. arrêt **convergé** si, pour un plan accepté, défaut max < `tol_defaut_r` (m) et < `tol_defaut_v` (m/s),
   changement du plan < `tol_dx`, et violation du cône < `cone.tol_m` (si actif). Sinon arrêt sur `itmax` ou sur Δ < `delta_min`.

Renvoie `statut`, `X, W, nu, D` (dernier plan accepté), `Xb0, Wb0` (référence initiale), `iterations` et
`historique` (J, L, ρ, Δ, ν, défauts, |ΔX| et ergols, par itération). Avec `verbose`, une ligne par itération.

---

## `analyse/monte_carlo.py` : bloc 5, Monte Carlo en boucle ouverte

Le plan (X, W) est calculé **une fois** avec les valeurs nominales (ce que le guidage croit). Il est ensuite volé dans
`n_tirages` « réalités » tirées au hasard, avec des gaussiennes centrées d'écart-type `monte_carlo.sigma`. Un σ à 0
désactive l'erreur correspondante.

| Fonction | Rôle |
|---|---|
| `tire(rng, sigma, N)` | Une réalité : `dr`, `dv` (navigation, par axe), `dm` (masse), `biais` (poussée, constant), `bruit` (poussée, retiré à chaque intervalle), `pointage` (petite rotation constante), `e_isp`, `e_j2` (relatifs). |
| `rotation(a)` | Matrice de rotation d'un vecteur rotation `a` (Rodrigues). |
| `vol(m, cr, t, xi, X, W, e)` | Vraie dynamique avec Isp et J2 tirés ; état initial perturbé ; à chaque intervalle, le moteur exécute la **poussée** du plan $T_k = m_k u_k$ (en N), multipliée par $(1 + \text{biais} + \text{bruit}_k)$ et tournée par le pointage. Une erreur de masse change donc l'accélération réelle. |
| `mesures(m, Xv, mv)` | À $t_N$ : position finale (x, y), écart au site, hauteur, vitesse (descente, horizontale), ergols restants, hauteur minimale aux nœuds. |
| `succes(r)` | Écart ≤ `succes.ecart_m`, \|v\| ≤ `succes.vitesse_ms`, ergols ≥ 0 et jamais sous le sol (sphère du niveau du site) aux nœuds. |
| `monte_carlo(m, t, xi, X, W, n, sigma, graine)` | n vols ; renvoie les mesures (tableaux), `succes` et les tirages. Même graine = mêmes tirages. |
| `une_erreur_a_la_fois(...)` | Pour chaque erreur seule (les autres σ à 0), `n_par_erreur` vols : quelle erreur domine. |

`figures/monte_carlo.py` lit `monte_carlo.npz` dans un dossier de test (ex. `tests/test_auto_lqr/`) et écrit dans ce même dossier : `monte_carlo.png` (positions à
$t_N$ vues de dessus, histogrammes de l'écart, de la vitesse et des ergols), `sensibilite.png` (écart médian et au
99e percentile pour chaque erreur seule) et `tirages.csv` (une ligne par vol).

---

## `guidage/lqr.py` : suivi du plan par LQR

Le plan (X, W) du SCvx est figé. À chaque nœud, on mesure l'état et on corrige la poussée tenue sur l'intervalle :
$T_k = T_{k,\text{plan}} - K_k\,(x_\text{mesuré} - X_k)$, puis on sature à $[T_{min}, T_{max}]$ (dans `analyse/monte_carlo.vol`).

| Fonction | Rôle |
|---|---|
| `poids()` | (Q, QN, R) en SI depuis `lqr` : mode `diag` → $Q = \rho\,\mathrm{diag}(q)$, $Q_N = \rho\,\mathrm{diag}(q_n)$, $R = \mathrm{diag}(r)$ ; mode `complet` → matrices `Q` (7×7), `QN` (7×7), `R` (3×3). |
| `modele_ecart(m, t, X, W)` | (A, B) de l'écart au plan **à poussée tenue**, tirés de `discretise` : $A_T = A - (B w)\,e_z^\top$ ; $B_T = B_u/m_k + B_\Gamma/m_k\,\hat T^\top$ (débit massique, $\Gamma = \lVert T\rVert$). |
| `gains(m, t, X, W)` | Riccati discrète rétrograde : $P_N = Q_N$, $K_k = (R + B^\top P_{k+1} B)^{-1} B^\top P_{k+1} A$, $P_k = Q + A^\top P_{k+1}(A - B K_k)$. Q, R convertis du SI (m, m/s ; N) aux unités du modèle (km). |

Le Monte Carlo (`monte_carlo(..., K=K)`) vole alors le plan en boucle fermée : état mesuré = état vrai + bruit
(`sigma.mesure_*`), erreurs moteur appliquées après la correction. Même graine que la boucle ouverte = mêmes réalités.
`figures/monte_carlo.py` trace en plus `comparaison.png` (courbes cumulées boucle ouverte vs LQR) et compare les deux
dans `sensibilite.png`.

---

## `figures/plan.py` : voir un plan du SCvx

Lit `plan.npz` dans un dossier de test (`tests/test_auto_sous_probleme/`, `tests/test_auto_scvx/`, `tests/test_auto_cone/`…). Affiche un tableau nœud par nœud et écrit dans ce même dossier :

| Fichier | Contenu |
|---|---|
| `trajectoire.png` | Trajectoire dans le plan (y, z) du site, avec la surface et les flèches de poussée. |
| `erreur.png` | Vraie dynamique − plan. **Cumulée** : rejeu complet depuis x_i, montre où on finit vraiment. **D'un pas** : `pas_exact` depuis X[k] comparé à X[k+1], montre où le plan triche (ν + erreur de linéarisation). |
| `poussee.png` | T selon x (e1, sud), y (e2, est), z (e3, verticale du site), puis \|T\|, avec ±T_max. |
| `direction.png` | Cosinus directeurs de T dans le repère du site ; angles avec −v et avec la verticale locale du lander. |
| `etat.png` | Altitude vraie, vitesse, masse, \|ν\|. |
| `arrivee.png` | Pour les plans de `guidage/` : rejeu en continu sur les 3 derniers intervalles. Vue de côté, zoom sur les 2,5 derniers mètres, pente d'arrivée γ, angle de la poussée et vitesses en fonction de la distance au site. |
| `convergence.png` | Pour les plans de `guidage/` : ν, défauts et changement du plan à chaque itération (acceptée / rejetée). |
| `valeurs.csv` | Toutes les valeurs nœud par nœud (r, v, masse, T, direction, angles, ν, rejeu, erreurs). |

Trois courbes reviennent sur les figures : la **référence** Xb, le **plan** X (SOCP) et le **rejeu** (les mêmes
poussées dans la vraie dynamique). Tant que ν ≠ 0, le plan et le rejeu diffèrent : le plan n'est pas réalisable.
`python -m autonomy.figures.plan [plan.npz]`.

---

## `tests/` : un dossier par test

Ce sont des scripts (pas des tests pytest) : ils s'exécutent de haut en bas et affichent leurs résultats. Chaque test a
son dossier `tests/test_auto_<nom>/`, avec le script, sa config (même nom, `.yaml`) et ses résultats (png, npz, csv),
tout à plat. Commandes et mode d'emploi des configs : [`tests/LISEZMOI.md`](tests/LISEZMOI.md).

| Test | Ce qu'il vérifie | Doit afficher |
|---|---|---|
| `test_auto_linearisation` | Référence = 60 % de T_max opposée à la vitesse. (1) $A\bar x + B\bar w + c$ redonne l'état suivant ; (2) perturbation de taille ε → erreur en ε². | écart ~1e-11 m, rapport ≈ 4,00 |
| `test_auto_sous_probleme` | Depuis la ligne droite : (1) SOCP faisable grâce à ν pour Δ = 1 et 0,1 ; (2) poussée ≤ T_max, $\sigma - \lVert u\rVert$ ≈ 0, arrivée au point visé ; (3) une référence absurde (reste en $x_i$) → infaisable. | `optimal`, …, `infeasible` |
| `test_auto_scvx` | Boucle SCvx complète depuis la ligne droite, puis rejeu du plan final depuis $x_i$. | `convergé`, ν ~ 1e-12, rejeu à < 1 mm du point visé |
| `test_auto_cone` | Boucle SCvx avec cône à 30° sur les 8 derniers nœuds : élévation β aux nœuds et en continu sur l'arrivée, rejeu. | `convergé`, β ≥ 30° partout |
| `test_auto_stationnaire_50m` | Comme `cone` (hérite de sa config), arrivée en stationnaire à 50 m au-dessus du site. | `convergé`, rejeu au point visé |
| `test_auto_monte_carlo_ouvert` | Plan nominal (SCvx + cône), puis Monte Carlo en boucle ouverte et une erreur à la fois. | taux de succès, statistiques à $t_N$, classement des erreurs |
| `test_auto_lqr` | Même Monte Carlo, plan suivi par LQR (gains de Riccati), comparé à la boucle ouverte sur les mêmes tirages ; une erreur à la fois pour les deux. | sans erreur : correction ~0 ; succès, médiane et 99e pct côte à côte |
| `test_auto_lqr_sans_mesure` | Comme `lqr` (hérite de sa config), erreurs de mesure à zéro. | idem |

```bash
python -m autonomy.tests.test_auto_cone.test_auto_cone
python -m autonomy.figures.plan autonomy/tests/test_auto_cone
```

---

## Vérifications et messages d'erreur

Les erreurs qui donnaient un message obscur (ou un résultat faux sans prévenir) lèvent maintenant une erreur qui dit
quoi changer.

| Où | Ce qui est vérifié | Erreur |
|---|---|---|
| `simulation/config` (au chargement) | nombre écrit `1e-4` (lu comme du texte) ; `0 < m_dry < m0` ; `isp, t_max > 0` ; `0 <= t_min <= t_max` ; latitude du site | `ValueError` avec la clé fautive |
| `autonomy/config.charge` | clé inconnue (faute de frappe) ; fichier de test absent (liste ceux qui existent) ; `1e-4` sans point ; orbite inconnue ; `h_p, t_lead, t_b > 0` ; `n`, `itmax`, `n_etapes` entiers ≥ 1 ; `t_min <= t_max` ; `sx` à 7 valeurs > 0 ; `m_brulee` ≤ ergols du lander | `KeyError`, `FileNotFoundError`, `ValueError` |
| `etat_initial._charge` | allumage avant la désorbitation (`t_lead` trop grand) | `ValueError` |
| `ciblage.verifier` | Newton non convergé | `TargetingError` |
| `reference.reference_initiale` | `m_brulee` > ergols restants **après** la désorbitation (la référence passerait sous la masse sèche) | `ValueError` avec la valeur max possible |
| `discretisation.pas_exact`, `discretise` | intégration `solve_ivp` ratée | `RuntimeError` avec l'intervalle |
| `sous_probleme` | tailles de `Xb, Wb, A, B, c` ; `Delta > 0` | `ValueError` |
| `sous_probleme` (SOCP infaisable) | renvoie `statut` + `diagnostic` : référence qui ne part pas de `x_init`, qui ne finit pas au but, ou qui passe sous la masse sèche, de plus de `Delta` | dans le dict |
| `verifier_solution(r)` | à appeler sur le résultat de `sous_probleme` quand on a besoin de la solution | `SousProblemeError` avec le diagnostic |
