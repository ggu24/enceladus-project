# Critique croisée, cycle 2 — Ingénieur (22 nov. 2026, 03:32–03:37 Paris)

Fait sans rien lire de `run_v3` hormis la copie du `nominal_NRHO_L2.pkl`, et sans `mc_final_vert2.py`. Script : `hl/test_hlambda.py`, sortie dans `hl/test_hlambda_sortie.txt` (≈ 40 s CLARABEL, `nice -n 19`).

## (1) Hypothèse (Hλ)

**La pénalité est bien $\ell_1$** [VÉRIFIÉ : lecture de `mc_term_TR.py`] :
- coût `-(m_N-m_0)·100 + lam·Σ|ν| + Jg` (l. 130), avec `lam = 1e3` (l. 89 ; `scvx`, l. 160) ;
- $\nu\in\mathbb R^{N\times7}$ n'entre **que** dans la dynamique, sous la forme `Sx ⊙ ν` (l. 97) ;
- le replanificateur appelle `M.sub(t[j:], …)` sans passer `lam`, donc avec `lam = 1e3` (`mc_final_vert2.py`, l. 403, 412).

La condition exacte (stationnarité en $\nu$) est donc $\lambda \ge \max_{k,i}\lvert S_{x,i}\,y_{k,i}\rvert$.

**Test sans simulation.** Sur une copie du code, j'ai ajouté une option pour résoudre le sous-problème sans $\nu$ et lire les multiplicateurs.
- Point de départ : SCvx à l'allumage depuis le nominal, avec TF = 1 − β₀ (17 itérations, $\lVert\nu\rVert_\infty$ = 3,5e-13).
- Remarque : le nominal brut est infaisable sans $\nu$, car `seq.brake` l'a calculé sans réserve (`seq.py`, l. 69).
- Ensuite, sous-problèmes perturbés aux nœuds 0, 16, 28 et 36, avec ou sans déficit δ = 2 %.

| Cas | Sans ν | Avec ν | max \|Sx·y\| (r ; v ; z) |
|---|---|---|---|
| allumage, nominal | faisable, même J | ν = 4e-13 | 0,04 ; 3,8 ; **100** |
| nœud 16, 100 m / 0,1 m/s | faisable | ν = 7e-13 | 0,04 ; 3,3 ; 100 |
| nœud 28, 50 m / 0,05 m/s | faisable | ν = 7e-12 | 0,02 ; 2,4 ; 100 |
| nœud 36, 20 m / 0,02 m/s | faisable | ν = 1e-11 | 0,01 ; 2,2 ; 100 |
| nœud 36, idem + δ = 2 % | faisable | ν = 4e-11 | 6,3 ; **100** ; 100 |
| nœud 28, idem + δ = 2 % | **infaisable** | ν = 7,4e-3 | — |
| allumage, 300 m / 0,3 m/s | infaisable | **infaisable aussi** | — |

**Bilan.** (Hλ) est vérifiée sur les 5 cas faisables : $\max\lvert S_x y\rvert$ = 100 < λ = 1000, soit une marge d'un facteur 10. Dans chaque cas, le plan avec $\nu$ a $\nu\approx0$ et le même coût que le plan sans $\nu$ [VÉRIFIÉ : script]. Dans le cas infaisable, $\nu\ne0$, comme prévu.

- La composante z vaut exactement 100, soit le poids des ergols dans le coût.
- Dans le cas proche de la saturation (nœud 36 avec δ = 2 %), les composantes de vitesse atteignent 80–100. C'est la pente de la porte molle, $W_g\lambda$ = 100.
- [SUPPOSÉ] Les multiplicateurs semblent bornés par les pentes du coût, mais une contrainte dure active (boîte de la porte `|dr| ≤ BR`, plancher, région de confiance) pourrait les faire grossir. C'est le point 2 de la Veille. Je n'ai testé que 7 cas.

**Nuance pour la prop. N.** $\nu$ ne relâche que la dynamique. La région de confiance, la boîte de porte, le plancher et la masse restent des contraintes dures. Le sous-problème peut donc être infaisable **avec** $\nu$, comme le cas à 300 m (le code le traite par `Xn is None`). « ν ≠ 0 ⇔ infaisable » ne vaut que pour une infaisabilité qui passe par la dynamique.

## (2) $J_2$ dans la dynamique du freinage : OUI
- `EnceladusDescent(..., J2=J2_BOONE)` avec J2_BOONE = 0,0025 et `gravity='central'` par défaut (`simulation/descent.py`, l. 28, 82–83 ; accélération l. 113–114, gradient par différences finies l. 124).
- Le modèle unique `autonomy/apoapsis_scvx.py:25` ne surcharge pas $J_2$. C'est le même modèle pour la vérité, la propagation et la linéarisation (`seq.model = A.model`).

[VÉRIFIÉ : grep]

## (3) Jugements brefs

**`fig_papier.py` F1 : correct.**
- 1800 s, freinage 211,34 kg (L2) et 211,99 kg (P3), désorbitation 5,44 et 5,30 kg, total 216,8 et 217,3 kg : tout concorde avec les pkl [VÉRIFIÉ].
- Altitude : la formule de la figure (repère du site, $e_3$ vers le haut) diffère du `hgt` du code d'au plus 6e-14 km ($C$ = diag(−1, 1, −1), $r_{site}$ = (0, 0, −R)) [VÉRIFIÉ].
- Unités de la manette correctes (km/s², L = 1 km) ; 99,8 % à l'allumage.
- **À corriger dans la légende** : le nominal est planifié **sans réserve β** et vole jusqu'à 100 % de $T_{\max}$, alors que les plans exécutés sont bornés à $(1-\beta_j)$. Sinon le lecteur croira que la figure montre la loi volée.
- Utilité 4.

**`NOUVEAUTE_v4.md` §3 : juste sur le fond.**
- §3.1 : le passage de Kerrigan–Maciejowski au cas convexe est ce que je mesure ici, avec marge ×10.
- §3.3 : **résolu**, la pénalité du replanificateur est $\ell_1$ (`mc_term_TR.py`, l. 130).
- §3.4 : confirmé, et à compléter par la nuance ci-dessus (contraintes dures non relâchées par $\nu$).
- §3.2 : prudence justifiée. Je propose de citer « marge mesurée ×10 sur 5 sous-problèmes, dont un en quasi-saturation », plutôt qu'une borne universelle.
- Utilité 4.
