# Feuille de route

*Réécrite le 11 nov. 2026, cycle 3 (journal : `journal/2026-11-11.md`). L'historique est dans les journaux.*

Sigles : LTV (Linear Time-Varying), KKT (Karush-Kuhn-Tucker), IPOPT (Interior Point OPTimizer), SCvx (Successive Convexification), LCvx (Lossless Convexification), CS (covariance steering), TCM (Trajectory Correction Maneuver), OD (Orbit Determination), SDP (Semidefinite Programming), SOCP (Second-Order Cone Program), CR3BP (Circular Restricted Three-Body Problem), NRHO (Near-Rectilinear Halo Orbit), STM (State Transition Matrix), MC (Monte Carlo), MPC (Model Predictive Control), RL (Reinforcement Learning), RCS (Reaction Control System), DPP (Disciplined Parametrized Programming), T/W (rapport poussée/poids).

## Phase

**Exploration** (11–14 nov.), puis faisabilité (15–16), décision d'Aug (~16), exécution jusqu'au 25, bilan le 26 (`CONSIGNES.md`).

## Où on en est

| Brique | État | Où |
|---|---|---|
| Dynamique de descente au site, conversions CR3BP ↔ site | fait | `simulation/descent.py` |
| SCvx apoapse → repos au pôle Sud, CR3BP exact, $T_{\min}=0$, 4 orbites | [À CONSOLIDER] ; **linéarisation corrigée le 11 nov.** (`EXACT_T`, `zoh_holdT`) : NRHO L2 224,5 → 219,2 kg ; L1 222,0 → 219,5 ; halo 221,3 → 216,5 ; butterfly 243,1 → 235,7 kg (non convergés au sens KKT) | `autonomy/apoapsis_scvx.py`, `tests/test_apoapsis_exactT.py` |
| Profil de calcul du SCvx | mesuré : discrétisation 88 %, CVXPY 11 %, solveur CLARABEL 1 % (25–33 ms par SOCP, 7096 non-zéros) | journal 2026-11-11 |
| Vitesse au sol par la constante de Jacobi | script | `simulation/scripts/jacobi_ground_speed.py` |

## Les 3 problèmes les plus prometteurs (`PROBLEMES.md`, après le cycle 3)

**Ce que la nuit du 11 a établi** : la dispersion du vol balistique (17 km en 3σ à $t_c$ sans correction au niveau de navigation « DSN lunaire ») est à 97,7 % une **erreur d'horaire** le long de la trajectoire ; avec l'instant d'arrivée $t_f$ libre, le freinage l'absorbe pour < 1 kg à +20 km, et la section transverse reste presque linéaire (≤ +6,5 kg à ±20 km). La « falaise » du cycle 2 venait de $t_f$ fixé. Avec une navigation optique à bord (site éclairé après 2054, cadre ESA), l'erreur de connaissance à $t_c$ tombe à ~50–300 m. **Aucun des problèmes explorés n'est aujourd'hui une piste sérieuse** au sens « nouveau et publiable » ; ce qui reste :

1. **P1′ réduit** [à creuser, conditionnel] : politique d'arrivée $t_f(\hat x)$ et corrections de la seule section transverse, dans un CS sur l'état estimé ; nouveau seulement si la section transverse cesse d'être linéaire (cas pessimiste) ou si une fenêtre d'arrivée est imposée.
2. **P10. $T_{\min} > 0$ ou fenêtre d'arrivée imposée** [à creuser] : l'arc nul qui absorbe l'avance disparaît, l'allumage redevient une décision.
3. **P1(c). Calendrier d'OD optique et TCM** [à creuser, affaibli] : petit problème linéaire si les amers sont visibles.

**Préalable** (`QUESTIONS.md` Q14, Q15, Q1) : lander ENCORE (3 t, T/W 1,47) ou lander L4 de l'ESA (~800 kg, T/W ~4× plus grand) ; $T_{\min}$ ; fenêtre d'arrivée.

Résultats de section (plus des problèmes) : la falaise expliquée par $t_f$ ; P3 (calcul embarqué : ~9–18 s par itération, ~20–50 min par SCvx sur RAD750) ; P4 (critère d'arrêt : écarts ≤ 0,02 kg avec le critère du Théoricien).

## Ce qu'il faut pour un papier IAC 2027

- Nominal propre avec **$t_f$ libre** (dilatation du temps ou recherche linéaire sur $t_f$), critère d'arrêt (KKT ou celui du cycle 3), glide slope sphérique ; 4 orbites relancées avec le correctif (L1 219,5 kg, L2 219,2 kg, halo 216,5 kg, butterfly 235,7 kg, non convergés).
- La robustesse : MC non linéaire (≥ 1000 tirages) du vol balistique + freinage, avec navigation optique à bord et 1–3 TCM, montrant que $t_f$ libre absorbe l'erreur d'horaire.
- Une référence non convexe (IPOPT) ; le budget de calcul embarqué.
- Sources ENCORE ($T_{\max}$, Isp, $m_0$, RCS) ou bascule vers le lander L4.

## Recommandation

En l'état, le papier le plus honnête est **« guidage convexe de bout en bout de la NRHO au sol d'Encelade, avec robustesse au vol balistique et budget de calcul embarqué »** : solide, mais d'ingénierie plutôt que de théorie. Pour trouver une vraie contribution théorique (goûts d'Aug : incertitude, MPC+RL), les nuits du 12 au 14 doivent **changer d'angle** plutôt que creuser P1′ : (a) $T_{\min} > 0$ et commandes semi-continues avec allumage libre (P10) ; (b) incertitudes de **modèle** (gravité d'Encelade, marées, panaches) plutôt que de navigation ; (c) un contexte où un MPC à poids réglés par RL se justifie (re-résolution pendant le freinage, où le SCvx complet ne tient pas sur RAD750).

## Notations ajoutées par la recherche quotidienne

Les notations de `docs/maree-saturne-modele-dynamique.md` font foi. Nouveaux symboles :

| Symbole | Signification | Introduit le |
|---|---|---|
| $t_c$ | instant de début du freinage (fin du vol balistique) | 2026-11-10 |
| $t_b$ | durée de la phase de freinage | 2026-11-10 |
| $t_{\text{lead}}$ | avance du début du freinage sur le périapse naturel ($t_c = t_p - t_{\text{lead}}$) | 2026-11-10 |
| $t_p$ | instant du périapse naturel de l'orbite | 2026-11-10 |
| $N_b$ | nombre d'intervalles de la phase de freinage | 2026-11-10 |
| $\bar z_k$ | $\ln m$ de la référence (itéré précédent), point de Taylor de la borne haute | 2026-11-10 |
| $z_{0,k}$ | profil de référence de Taylor du LCvx, borné par $\ln m_{\text{dry}}$ | 2026-11-10 |
| $\Delta$ | rayon de la trust region (SCvx) | 2026-11-10 |
| $\lambda$ | poids de la pénalité de virtual control | 2026-11-10 |
| $a_T = T/m$ | accélération de poussée | 2026-11-10 |
| $C$ | constante de Jacobi ($C = 2\Omega - v^2$, unités CR3BP) | 2026-11-10 |
| $\Omega$ | potentiel effectif du CR3BP | 2026-11-10 |
| $v_{\text{sol}}$ | vitesse synodique balistique au sol au pôle Sud | 2026-11-10 |
| $\Gamma$ | fonction de commutation du PMP ($\lVert p_v\rVert + \alpha p_z$) | 2026-11-10 |
| $p_r, p_v, p_z$ | adjoints (PMP) | 2026-11-10 |
| $s$, $\tau$ (à venir) | dilatation du temps et temps normalisé — **collision** : $s$ désigne déjà $\hat D\cdot\vec r$ dans la note, voir `QUESTIONS.md` Q2 | 2026-11-10 |
| $\Psi_k = m_k\sigma_k$ | débit « tenu » de la relaxation dans `zoh_holdT` (le code l'appelle `Gamma` ; $\Gamma$ est déjà la fonction de commutation) | 2026-11-11 |
| $\Phi$, $\Phi_k$ | STM de l'arc balistique complet, d'un segment $k$ | 2026-11-11 |
| $N_s$ | nombre de segments de l'arc balistique (pour la covariance) | 2026-11-11 |
| $P_0$ | covariance de l'état à l'apoapse | 2026-11-11 |
| $\sigma_{\delta v}$, $\sigma_{\delta r}$ | écarts-types de dispersion en vitesse et en position (indice obligatoire, distinct de la variable d'écart $\sigma_k$) | 2026-11-11 |
| $\rho$ | rapport réduction réelle / prédite du SCvx — **collision** avec $\rho_E$ (densité, note) ; voir `QUESTIONS.md` Q2 | 2026-11-11 |
| $\Delta V_{99}$ | $\Delta V$ de correction au 99e centile | 2026-11-11 |
| $\mathcal A$, $\mathcal A_\lambda$ | ensemble des états à $t_c$ que le freinage absorbe (ergols ≤ 274 kg) ; version en boucle fermée avec probabilité ≥ $\lambda$ | 2026-11-11 |
| $\Phi_{\mathcal N}^{-1}$ | quantile de la loi normale (distinct de la STM $\Phi$) | 2026-11-11 |
| $\sigma_1, \sigma_2, \sigma_3, \sigma_4$ | erreurs d'exécution de Gates : amplitude fixe / proportionnelle, pointage fixe / proportionnel (indices 1–4, distincts de $\sigma_k$) | 2026-11-11 |
| $t_f = t_c + t_b$ | instant d'arrivée au site | 2026-11-11 |
| $\Delta t_f$ | décalage de l'instant d'arrivée par rapport au nominal | 2026-11-11 |
| $\hat x$ | état estimé (navigation) | 2026-11-11 |
