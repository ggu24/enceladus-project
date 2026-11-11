# Feuille de route

*Réécrite le 11 nov. 2026, cycle 2 (journal : `journal/2026-11-11.md`). L'historique est dans les journaux.*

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

## Les 3 problèmes les plus prometteurs (`PROBLEMES.md`, après le cycle 2)

1. **P1′. Ensemble d'entrée absorbable par le freinage à T/W 1,47, et TCM/OD du vol balistique qui y amènent l'état** [piste sérieuse, sous condition de navigation] : sans TCM, 3σ = 17 km à $t_c$ au niveau de navigation nominal (1 km, 1 cm/s) ; la sensibilité du freinage devient non linéaire et asymétrique au-delà de ~5 km (+25 kg à +20 km dans une direction). Briques connues séparément (Oguri & Lantoine 2026 : CS vers une cible donnée ; Kamath et al. 2025 : tubes du freinage lunaire ; Woffinden & Barton : placement des TCM) ; personne ne les couple (recherche non exhaustive ; Tomita 2026, Martinelli 2026 en abstract).
2. **P1(c). Co-conception du calendrier d'OD et des TCM** [à creuser] : le plancher de dispersion vient de l'OD juste avant $t_c$ ; le $\Delta V_{99}$ varie d'un facteur 3 avec le calendrier.
3. **P4. Précision et arrêt du SCvx** [à creuser, prérequis] : deux runs « équivalents » diffèrent de 0,5–0,8 kg ; il faut un critère KKT avant de publier des sensibilités au kg.

Résultats de section (plus des problèmes) : P3 (budget de calcul : ~9–18 s par itération et ~20–50 min par SCvx sur RAD750 d'après Dueri ×230 et la version compilée). Écartés : P1 d'origine (ergols en probabilité : contrainte inactive), P2 générique (Kamath 2025), solveur rapide, warm start appris, divert, float32.

## Ce qu'il faut pour un papier IAC 2027

- Nominal propre : 4 orbites relancées avec le correctif (fait au cycle 1, non convergé au sens KKT : L1 219,5 kg, L2 219,2 kg, halo 216,5 kg, butterfly 235,7 kg), $t_c$ et $t_b$ libres, glide slope sphérique, critère d'arrêt.
- La carte de l'ensemble absorbable du freinage (P1′), puis le CS du vol balistique vers cet ensemble, validé par MC non linéaire (≥ 1000 tirages) avec une OD crédible.
- Une référence non convexe (IPOPT) ; les chiffres de calcul embarqué (P3).
- Sources ENCORE ($T_{\max}$, Isp, $m_0$, RCS) et hypothèses de navigation (`QUESTIONS.md` Q8, Q9).

## Recommandation

Viser un papier **« de l'orbite au sol sous incertitude : quel état d'entrée le freinage à faible poussée peut-il absorber, et comment le vol balistique de 6 h l'y amène »**. Prochaines expériences : (a) cartographier la falaise du freinage par fonctions support SCvx (version compilée), en décalant $t_c$ ; (b) refaire le CS du vol balistique en forme Cholesky, sur l'état estimé, avec la cible polytopique ; (c) lire en entier Chung et al. 2025 (arXiv:2503.11862), obtenir Tomita 2026 et Martinelli 2026.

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
