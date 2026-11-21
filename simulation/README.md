# `simulation/` : le modèle physique

`simulation/` ne guide rien et n'optimise rien. Ce dossier répond à une seule question : **comment bouge le lander
autour d'Encelade ?** Il fournit :

- le système Saturne–Encelade au format SEMpy (CR3BP) ;
- les orbites de départ (Table 5 de Boone) ;
- la dynamique du lander dans le repère du site, sous forme non linéaire (`f`, `propagate`) et linéarisée (`jac_x`, `B`, `linearize`) ;
- des outils d'analyse sur la marée de Saturne (`perturbations.py`, `scripts/`).

`autonomy/` (le guidage) s'appuie sur ce dossier (voir [`autonomy/README.md`](../autonomy/README.md)). Pour le flux
`from_cr3bp → linearize → propagate → to_cr3bp`, voir aussi [`flux_descent.md`](flux_descent.md).

---

## Vue d'ensemble

```
config/parametres.yaml ──► config/__init__.py  (P = dict des constantes)
                                  │
         ┌────────────────────────┼──────────────────────────────┐
         ▼                        ▼                              ▼
 saturn_enceladus.py          boone.py                       descent.py
 MU, LU, TU, rayons           BOONE_TABLE5                   G0, J2_BOONE, Lander, LandingSite
 saturn_enceladus_cr3bp() ──► boone_orbits(cr3bp) ──────┐    EnceladusDescent
         │                    (orbites SEMpy)           │      ├── accel, f          (dynamique)
         │                                              │      ├── jac_x, B          (linéarisation)
         └──► perturbations.SystemParams ───────────────┼────► ├── from/to_cr3bp     (changement de repère)
              (mu, a, n, GM, Gm, R en km, s)            │      └── propagate         (intégration)
              + formules de marée, modèles comparés     │
                                                        └──► état de départ du lander, via from_cr3bp
```

SEMpy est importé sous le nom `src` (dossier `sempy/src`). `import simulation` seul ne charge pas SEMpy : il faut
importer les sous-modules (`from simulation.descent import EnceladusDescent`).

---

## `config/` : les constantes

| Fichier | Rôle |
|---|---|
| `parametres.yaml` | Toutes les constantes physiques : CR3BP, `j2`, `g0`, `lander`, `site`, `orbites_boone`. |
| `__init__.py` | Lit le YAML une fois et expose `P` (un dict). Utilisation : `from simulation.config import P`. |

Les modules ci-dessous **lisent ces valeurs à l'import** et les gardent sous leurs anciens noms (`MU`, `G0`,
`Lander().isp`…). Modifier le YAML change donc les valeurs par défaut dans tout le repo.

| Section YAML | Lue par | Devient |
|---|---|---|
| `cr3bp.mu, lu, tu, r_saturne, r_encelade` | `saturn_enceladus.py` | `MU, LU, TU, R_SATURN, R_ENCELADUS` |
| `orbites_boone` | `boone.py` | `BOONE_TABLE5` |
| `g0`, `j2` | `descent.py` | `G0`, `J2_BOONE` |
| `lander.*` | `descent.py` | valeurs par défaut de `Lander(m0, m_dry, isp, T_max, T_min)` |
| `site.*` | `descent.py` | valeurs par défaut de `LandingSite(lat_deg, lon_deg, altitude)` |

> Format YAML : écrire `1.0e-4` et pas `1e-4`. Sans le point, PyYAML lit la valeur comme du texte.

---

## `saturn_enceladus.py` : le système à trois corps

SEMpy ne connaît pas Encelade : son `Primary` est un Enum fermé. On construit donc l'objet `Cr3bp` à la main.

### `saturn_enceladus_cr3bp(mu, lu, tu, r1, r2) → Cr3bp`
- Crée un `Cr3bp` sans appeler son `__init__` (`Cr3bp.__new__`), puis remplit ses champs.
- $GM_{tot} = LU^3 / TU^2$. Saturne : $GM_1 = (1-\mu)\,GM_{tot}$. Encelade : $GM_2 = \mu\,GM_{tot}$ (km³/s²).
- `c.L = LU` (km) ; `c.T = 2π TU` (convention SEMpy : `T` est la période orbitale d'Encelade, donc $n = 1/TU$).
- Rayon de Hill adimensionné $r_h = (\mu/3)^{1/3}$, points de Lagrange `l1`…`l5` calculés par SEMpy.
- `d_man = 1 km` : décalage pour les variétés (le défaut de SEMpy, 100 km, est trop grand pour Encelade).
- **Appelée par** : `boone.py` (indirectement), `perturbations.SystemParams.from_cr3bp`, `EnceladusDescent.__init__`,
  `autonomy/ciblage.py`, `autonomy/figure_balistique.py`.

---

## `boone.py` : les orbites de départ

### `BOONE_TABLE5`
`{nom: (x0, z0, vy0, tau, point_de_Lagrange)}` pour `NRHO L1`, `NRHO L2`, `Halo P3 L1` et `Butterfly`. Ce sont des
conditions initiales adimensionnées dans le repère synodique, avec l'origine au barycentre.

### `boone_orbits(cr3bp, names=None) → {nom: Halo}`
- Pour chaque orbite : `Halo(cr3bp, point_L, northern, state0=[x0, 0, z0, 0, vy0, 0])`, avec la demi-période
  `T12 = tau/2`, puis `orbit.computation(fix_dim=min_norm)`. Cette **correction différentielle SEMpy** recale
  l'état initial pour que l'orbite se referme exactement dans *notre* CR3BP.
- Résultat utile : `orbit.state_vec`, l'échantillonnage de l'orbite (N × 6, adimensionné, barycentrique).
- **Appelée par** : `autonomy/ciblage.etat_apoapse`, `autonomy/figure_balistique.py`, les scripts.

### `periapsis_state(orbit) → état (6)`
Point de `state_vec` le plus proche d'Encelade, soit $\arg\min \lVert r - r_{m_2} \rVert$. **Appelée par** `scripts/periapsis_braking.py`,
`model_error.py`, `error_vs_tdyn.py`.

---

## `descent.py` : la dynamique du lander (cœur du dossier)

### Variables (notation LCvx, Açıkmeşe & Ploen 2007)

| | Composantes | Unités (`length_unit = L`) |
|---|---|---|
| état `x` | `r` (3), `v` (3), `z = ln m` | L, L/s, — |
| commande `w` | `u = T/m` (3), `σ = Γ/m` | L/s², L/s² |

Dynamique : $\dot r = v$, $\quad \dot v = a(r, v) + u$, $\quad \dot z = -\alpha\,\sigma$ avec
$\alpha = 1/(I_{sp}\,g_0)$. La contrainte $\lVert u \rVert \le \sigma$ est la relaxation sans perte.

**Repère du site** : origine au site, `e1` = sud, `e2` = est, `e3` = verticale locale. Au pôle Sud, où sud et est ne
sont pas définis : `e1` = vers Saturne (−ξ), `e2` = +η, `e3` = haut (−ζ). Encelade est en rotation synchrone, donc le
repère synodique est lié à la surface et le site y est **fixe**. Le passage synodique ↔ site est une translation
`r_site` et une rotation constante `C` (colonnes `e1, e2, e3`).

**Unités** : SI en interne (m, s, kg, N). `length_unit = 1e3` exprime r, v, u, σ en km, km/s, km/s² pour le
conditionnement du solveur. Masses et temps restent en kg et s. `autonomy/` utilise toujours `length_unit = 1e3`.

### Constantes et classes de données

| Nom | Contenu |
|---|---|
| `G0` | 9,80665 m/s², seulement pour convertir l'Isp. |
| `J2_BOONE` | J2 d'Encelade (Boone, Table 1). |
| `Lander` (frozen) | `m0, m_dry, isp, T_max, T_min` (défauts lus dans le YAML) ; propriété `alpha = 1/(isp·G0)` en s/m. |
| `LandingSite` (frozen) | `lat_deg, lon_deg, altitude` ; longitude comptée depuis l'anti-Saturne (+ξ), positive vers +η. |

### `site_frame(site) → (u_site, C)`
- $e_3 = (\cos\phi\cos\lambda,\ \cos\phi\sin\lambda,\ \sin\phi)$ : verticale locale en synodique.
- $e_2 = \zeta \times e_3$ normalisé (l'est), sauf au pôle où l'on prend $e_2 = +\eta$.
- $e_1 = e_2 \times e_3$ (le sud). Renvoie `u_site = e3` et `C = [e1 e2 e3]`.

### `class EnceladusDescent`

**`__init__(site, lander, saturn='exact', J2=J2_BOONE, gravity='central', rotation=True, length_unit=1.0, cr3bp=None)`**
- Récupère `SystemParams` depuis le CR3BP et convertit en SI : `n`, `Gm`, `GM` (m³/s²), `R`, `a` (m), `mu`.
- `C` et `r_site = (R + altitude)·u_site` viennent de `site_frame`.
- `omega = (0, 0, n)` si `rotation`, sinon 0. `D = (−a, 0, 0)` : vecteur Encelade → Saturne.
- `g_site` : gravité au site, utilisée si `gravity='uniform'`.
- Options de modèle : `saturn ∈ {'exact', 'hill', 'none'}` et `gravity ∈ {'central', 'uniform'}`.

**Accélérations en synodique (SI), méthodes privées**

| Méthode | Formule | Utilisée par |
|---|---|---|
| `_gravity_syn(r)` | $-Gm\,r/\lVert r\rVert^3$ + terme J2 (axe ζ) : $k\,[x(1-5s^2),\ y(1-5s^2),\ z(3-5s^2)]$, $k = -\tfrac32 J_2 Gm R^2/r^5$, $s = z/r$ | `accel`, `g_site`, `_gravity_gradient_syn` |
| `_gravity_gradient_syn(r)` | Point-masse : $Gm(3\hat r\hat r^\top - I)/r^3$. **Si J2 ≠ 0**, remplacé entièrement par des différences finies centrées de `_gravity_syn` (pas de 1 m). | `jac_x` |
| `_tide_syn(r)` | `exact` : $GM\,[(D-r)/\lVert D-r\rVert^3 - D/a^3]$ ; `hill` : $n^2(2\xi, -\eta, -\zeta)$ ; `none` : 0 | `accel` |
| `_tide_gradient_syn(r)` | `exact` : $GM(3\hat d\hat d^\top - I)/d^3$ avec $d = D - r$ ; `hill` : $n^2\,\mathrm{diag}(2,-1,-1)$ | `jac_x` |

**Dynamique dans le repère du site**

| Méthode | Ce qu'elle fait | Appelée par |
|---|---|---|
| `accel(r, v)` | $r_{syn} = r_{site} + C\,L\,r$ et $v_{syn} = C\,L\,v$, puis $a = g + \text{marée} - 2\omega\times v - \omega\times(\omega\times r)$, puis retour par $C^\top a / L$. Accélération **hors poussée**. | `f`, `autonomy/reference.py` |
| `f(x, w)` | $\dot x = [v,\ \text{accel}(r,v) + u,\ -\alpha L\,\sigma]$. Le facteur $L$ ramène σ en m/s². | `propagate`, `linearize`, `autonomy/discretisation.py` |
| `jac_x(x)` | $\partial f/\partial x$ (7×7) : bloc $\partial \dot r/\partial v = I$ ; bloc $\partial\dot v/\partial r = C^\top(G_{marée} + G_{grav} - W^2)C$ (centrifuge $-W^2$, avec $W = [\omega]_\times$) ; bloc $\partial\dot v/\partial v = C^\top(-2W)C$ (Coriolis). Ne dépend pas de la commande. | `linearize`, `autonomy/discretisation.discretise` |
| `B()` | $\partial f/\partial w$ (7×4), constante : $I_3$ sur (v, u) et $-\alpha L$ sur (z, σ). | `linearize`, `autonomy/discretisation.discretise` |
| `linearize(x_lin)` | Modèle affine $\dot x = Ax + Bw + c$ avec $c = f(x_{lin}, 0) - A\,x_{lin}$, exact en `x_lin`. Pour un LCvx à dynamique LTI. | `scripts/linearization_error.py` |

**Utilitaires et changements de repère**

| Méthode | Ce qu'elle fait | Appelée par |
|---|---|---|
| `state(r, v, m)` | Construit `[r, v, ln m]`. | `x_site`, `from_cr3bp` |
| `x_site(m=None)` | Le site au repos (masse `m0` par défaut). | `scripts/linearization_error.py` |
| `saturn_direction()` | $C^\top D/a$ : direction de Saturne dans le repère du site. | personne pour l'instant |
| `from_cr3bp(s, m=None)` | État CR3BP adimensionné (barycentrique) → `x`. 1) Translation vers Encelade : $\xi = x - (1-\mu)$, puis passage en SI (× a pour les positions, × a·n pour les vitesses). 2) $r = C^\top(r_{Enc} - r_{site})/L$ et $v = C^\top v_{Enc}/L$. Masse `m0` par défaut. | `autonomy/ciblage.etat_apoapse`, `figure_balistique` |
| `to_cr3bp(x)` | Inverse de `from_cr3bp` (6 composantes). | `tests/test_steps.py` |
| `propagate(x0, t, W, hold='u', rtol, atol, n_dense=0)` | Intègre `f` avec DOP853, intervalle par intervalle, la commande `W[k]` étant tenue sur $[t_k, t_{k+1}]$. `hold='u'` tient $u = T/m$ (comme le LCvx discret) ; `hold='T'` tient la poussée $T = m_k u_k$. Renvoie les états aux nœuds (N+1, 7), plus une sortie dense si `n_dense > 0`. | `autonomy/ciblage` (arcs balistiques), `reference.py`, `figure_balistique` |

> `propagate(hold='T')` met $\sigma = \lVert T\rVert/m$. `autonomy/discretisation.pas_exact` est la version du guidage :
> elle tient $(T_k, \Gamma_k)$ séparément.

---

## `perturbations.py` : marée de Saturne vs gravité d'Encelade

Outil d'analyse, pas utilisé par le guidage (sauf `SystemParams`, qu'utilise `EnceladusDescent`). Les dérivations sont
dans [`docs/maree-saturne-modele-dynamique.md`](../docs/maree-saturne-modele-dynamique.md). Unités : km, s.

| Fonction / classe | Calcul |
|---|---|
| `SystemParams` (`from_cr3bp`) | `mu`, `a = L`, `n = 2π/T`, `GM`, `Gm`, `R` ; propriétés `g0 = Gm/R²` et `hill_length` = $(Gm/n^2)^{1/3}$. |
| `tidal_acc_exact(p, r, D_hat)` | $GM[(D-r)/\lVert D-r\rVert^3 - D/a^3]$ |
| `tidal_acc_linear(p, r, D_hat)` | $(GM/a^3)(3 s\hat D - r)$, $s = \hat D\cdot r$ |
| `tidal_ratio(p, r, k)` | $\varepsilon = k n^2 r^3/Gm$ (k = 2 sur l'axe, k = 1 au pôle) |
| `tidal_ratio_exact_axis(p, r, toward_saturn)` | Rapport exact sur l'axe : $GM\lvert 1/(a\mp r)^2 - 1/a^2\rvert/(Gm/r^2)$ |
| `radius_for_ratio(p, eps, k)` | $r_\varepsilon = (\varepsilon Gm/(k n^2))^{1/3}$ |
| `j2_radial_ratio_pole(p, r, J2)` | $3 J_2 (R/r)^2$ |
| `hill_radius`, `laplace_soi`, `chebotarev_radius` | $a(\mu/3)^{1/3}$, $a\mu^{2/5}$, $a\sqrt\mu$ |
| `t_dyn(p, r)` | $\sqrt{r^3/Gm}$ |
| `drift_position`, `drift_velocity` | $\tfrac12 k n^2 r t^2$, $k n^2 r t$ (dérive due à la marée si on l'ignore) |
| `t_max(p, r, tol, k)` | $\sqrt{2\,tol/(k n^2 r)}$ : durée maximale pendant laquelle on peut ignorer Saturne |
| `kozai_timescale(p, r)` | $1/(t_{dyn} n^2)$ |
| `eom_cr3bp`, `eom_hill`, `eom_2body`, `MODELS` | Trois modèles comparés, en unités CR3BP, centrés sur Encelade. `eom_cr3bp` appelle `eqm_6_synodic` de SEMpy. |
| `EnceladusCenteredPropagator(model, mu)` | Propagateur SEMpy branché sur un des `MODELS`. |
| `impact_event(R_adim)` | Événement terminal : $\lVert r\rVert = R$. |
| `barycentric_to_enceladus(state, mu)` | $x \mapsto x - (1-\mu)$. |
| `model_error(s0, t_grid, mu, R_adim, models, reference)` | Propage avec chaque modèle et renvoie $\lVert r_{modèle} - r_{CR3BP}\rVert$, coupé à l'impact. |

---

## `scripts/` : figures et vérifications (à lancer à la main)

| Script | Ce qu'il montre |
|---|---|
| `check_boone.py` | Recalcule les 4 orbites de la Table 5 avec SEMpy et compare aux valeurs de Boone. |
| `nrho_family.py` | Famille halo L2 → NRHO par continuation pseudo-arclength. |
| `tidal_ratio.py` | $\varepsilon(h)$ sur l'axe et au pôle, J2, sphères classiques → `docs/figures/tidal_ratio.png`. |
| `gravity_vs_saturn.py` | Accélérations en fonction de l'altitude, carte marée/gravité dans le plan (ξ, ζ) → `docs/figures/gravity_vs_saturn.png`. |
| `model_error.py` | Erreur 2 corps / Hill vs CR3BP en fonction du temps → `docs/figures/model_error.png`. |
| `error_vs_tdyn.py` | La même erreur en fonction de $t/t_{dyn}$ (courbe universelle) → `docs/figures/error_vs_tdyn.png`. |
| `linearization_error.py` | Erreur de la gravité linéarisée au site, comparée à la marée. |
| `jacobi_ground_speed.py` | Vitesse balistique au pôle Sud fixée par la constante de Jacobi. |
| `periapsis_braking.py` | Position au périapse des orbites de Boone, puis freinage brut pleine poussée. |

Lancer depuis la racine : `python simulation/scripts/<nom>.py`.
