# Feuille de route

*Réécrite le 11 nov. 2026, cycle 4 (journal : `journal/2026-11-11.md`). L'historique est dans les journaux.*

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

## Les 3 problèmes les plus prometteurs (`PROBLEMES.md`, après le cycle 4)

**Bilan de la nuit du 11** : quatre cycles ont dissous les candidats un par un. Le solveur ne pèse que 1 % du temps (cycle 1) ; les corrections du vol balistique avec ergols en probabilité ont une contrainte inactive (cycle 2) ; la « falaise » du freinage était un artefact de l'instant d'arrivée imposé (cycle 3) ; $T_{\min} > 0$ ne coûte rien (cycle 4). **Aucune piste sérieuse à ce stade.** Ce qui reste :

1. **C1** [à creuser] : réserve d'ergols et $t_f(\hat x)$ par sensibilité duale, avec certification dans le cas non lisse. Classique au premier ordre ; réserve inactive à T/W 1,47.
2. **P1(c)** [à creuser, faible] : calendrier d'OD optique et TCM sous éclipses de Saturne (~2052–2057) et Soleil rasant.
3. **Changer d'angle** (recommandé) : voir ci-dessous.

**Préalables** (`QUESTIONS.md` Q14, Q16) : les paramètres 3 t / 500 N / 370 s / 274 kg n'ont **aucune source publique** ; or toute la difficulté vient du T/W de 1,47. Balayer T/W ∈ {1,47 ; 2,9 ; 5,5}.

Résultats de section acquis (utiles au papier) : SCvx apoapse → sol en CR3BP exact, correctif de linéarisation ; budget de calcul (solveur 1 %, ×12 en compilé, ~20–50 min par SCvx sur RAD750) ; dispersion du vol balistique = erreur d'horaire absorbée par $t_f$ libre (+0,8 kg à +20 km ; ≤ +6,3 kg à 3σ pessimiste) ; $T_{\min}=0$ justifié par Malyuta & Açıkmeşe pour un moteur rallumable, 150 N continu sans perte ; meilleur nominal NRHO L2 au freinage : 214,73 kg à $\Delta t_f$ = −50 s.

## Ce qu'il faut pour un papier IAC 2027

- Nominal avec **$t_f$ libre** (dilatation du temps), critère d'arrêt (celui du cycle 3, écarts ≤ 0,02 kg), fonction de mérite qui inclut toutes les contraintes linéarisées, glide slope sphérique ; 4 orbites ; T/W balayé.
- MC non linéaire (≥ 1000 tirages) du vol balistique + freinage avec navigation optique (cas de base 300 m) et 1–3 TCM.
- Référence non convexe (IPOPT) ; budget de calcul embarqué.
- Sources ENCORE ou bascule vers le lander L4.

## Recommandation

Le papier « de bout en bout » est solide mais d'ingénierie. Pour une contribution théorique dans les goûts d'Aug, les nuits du 12 au 14 doivent **explorer un autre angle**, pas creuser celui-ci : (a) **incertitudes de modèle** plutôt que de navigation (gravité et forme d'Encelade, marées de Saturne, poussée des panaches près des tiger stripes) et ce qu'elles font au SCvx/à la robustesse ; (b) **re-résolution pendant le freinage** sur processeur de vol (une seule résolution convexe par intervalle de 45 s sur RAD750) : là un MPC à poids/horizon réglés par RL a une justification ; (c) **T/W faible comme objet** (ce que T/W 1,47 change à la structure de la solution, au mur de durée minimale). Demander à Aug et Tomohiro les sources des paramètres du lander avant le 14.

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
