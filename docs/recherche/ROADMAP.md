# Feuille de route

*Réécrite le 11 nov. 2026, cycle 5 (journal : `journal/2026-11-11.md`). L'historique est dans les journaux.*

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

## Les 3 problèmes les plus prometteurs (`PROBLEMES.md`, après le cycle 5)

**Bilan de la nuit du 11 (5 cycles)** : aucun problème « piste sérieuse ». Les candidats se sont dissous un par un : solveur (1 % du temps), ergols en probabilité (inactifs), falaise du freinage (artefact de $t_f$ fixé), $T_{\min} > 0$ (sans enjeu), réserve par sensibilité (déjà couverte par la commande optimale voisine, et fausse dans le mode horaire). Ce qui reste :

1. **C1′** [à creuser, nouveauté à vérifier] : sensibilité non lisse du SCvx à temps libre au mur de durée minimale, avec réduction de phase (le mode horaire domine la dispersion).
2. **P1(c)** [à creuser, faible] : calendrier d'OD optique et TCM sous éclipses de Saturne et Soleil rasant.
3. **Changer d'angle** (recommandé pour les nuits du 12–14) : incertitudes de modèle (gravité, marées, panaches), re-résolution embarquée pendant le freinage (MPC, éventuellement réglé par RL), objets propres au T/W faible.

**Préalables** (`QUESTIONS.md` Q14, Q16) : le T/W de 1,47 est le plus bas de tous les landers publiés (1,8–3,3 ; Orbilander 2,6 pour ~3 t) et ses paramètres n'ont aucune source publique.

## Ce qui est acquis pour le papier (résultats de section)

- Un seul SCvx apoapse → repos au pôle Sud en CR3BP exact, 4 orbites de Boone, correctif de linéarisation ; coût fixé par la constante de Jacobi.
- **Étude en T/W** : 1,47 → 273 m/s ; 2,95 → 242 m/s ; 5,53 → 243 m/s (borne impulsionnelle ~230 m/s) ; le gain sature vers T/W ≈ 3 ; à T/W élevé, l'optimum colle au mur de durée minimale.
- **$t_f$ libre indispensable à tout T/W** : la dispersion du vol balistique est une erreur d'horaire (97 % le long du flot) ; à $t_f$ fixé, +25 kg (T/W 1,47) à +41 kg ou infaisable (T/W 2,95) à +20 km ; à $t_f$ libre, ≤ +1 kg. Pire cas 3σ pessimiste : +6,9 kg avec $t_f$ libre.
- Sensibilité duale validée à 1 % à l'optimum en $t_f$ ; Taylor d'ordre 2 à ~2 kg dans le plan orthogonal au flot, faux dans le mode horaire.
- $T_{\min}=0$ justifié (Malyuta & Açıkmeşe) ; 150 N continu sans perte.
- Budget de calcul : solveur 1 %, ×12 en compilé, ~20–50 min par SCvx sur RAD750.

## Ce qu'il faut pour un papier IAC 2027

- Nominal avec $t_f$ libre (dilatation du temps), critère d'arrêt KKT, recherche dorée sur $t_f$, démarrage à chaud ; le bruit SCvx (2–4 kg, minima locaux) est aujourd'hui du même ordre que les effets mesurés.
- MC non linéaire (≥ 1000 tirages) avec navigation optique (cas de base 300 m) et loi $t_f(\hat x)$.
- Référence non convexe (IPOPT) ; balayage T/W ; sources du lander.

## Recommandation

Cœur IAC proposé : **« guidage convexe de bout en bout de la NRHO au sol d'Encelade : temps final libre, choix du T/W, robustesse au vol balistique »**. Honnête et solide, mais d'ingénierie : le dire à Aug. Pour la théorie, les nuits du 12–14 changent d'angle (voir ci-dessus) ; C1′ seulement si la veille confirme qu'il est ouvert. À demander aux encadrants avant le 14 : source de la masse et de la poussée du lander, fenêtre d'arrivée admissible (±300 s ?), contrainte sur l'allumage, covariance de navigation réaliste à l'apoapse.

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
| $s$ (dans les journaux) | décalage de l'allumage — **collision** avec $s=\hat D\cdot\vec r$ de la note ; à renommer $\delta t_c$ dans le papier | 2026-11-11 |
| $g$ | gradient de l'ergol de freinage par rapport à $x(t_c)$ (multiplicateur dual) — distinct de $g_0$, $g_\oplus$ | 2026-11-11 |
| $\tau$ (journaux, cycle 5) | écart de $\Delta t_f$ à l'optimum nominal — **collision** avec le temps normalisé (Q2) | 2026-11-11 |
