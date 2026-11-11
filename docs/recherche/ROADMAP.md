# Feuille de route

*Réécrite le 11 nov. 2026, cycle 1 (journal : `journal/2026-11-11.md`). L'historique est dans les journaux.*

Sigles : SCvx (Successive Convexification), LCvx (Lossless Convexification), CS (covariance steering), TCM (Trajectory Correction Maneuver), OD (Orbit Determination), SDP (Semidefinite Programming), SOCP (Second-Order Cone Program), CR3BP (Circular Restricted Three-Body Problem), NRHO (Near-Rectilinear Halo Orbit), STM (State Transition Matrix), MC (Monte Carlo), MPC (Model Predictive Control), RL (Reinforcement Learning), RCS (Reaction Control System), DPP (Disciplined Parametrized Programming), T/W (rapport poussée/poids).

## Phase

**Exploration** (11–14 nov.), puis faisabilité (15–16), décision d'Aug (~16), exécution jusqu'au 25, bilan le 26 (`CONSIGNES.md`).

## Où on en est

| Brique | État | Où |
|---|---|---|
| Dynamique de descente au site, conversions CR3BP ↔ site | fait | `simulation/descent.py` |
| SCvx apoapse → repos au pôle Sud, CR3BP exact, $T_{\min}=0$, 4 orbites | [À CONSOLIDER] ; **linéarisation corrigée le 11 nov.** (`EXACT_T`, `zoh_holdT`) : NRHO L2 224,5 → ~219,4 kg | `autonomy/apoapsis_scvx.py`, `tests/test_apoapsis_exactT.py` |
| Profil de calcul du SCvx | mesuré : discrétisation 88 %, CVXPY 11 %, solveur CLARABEL 1 % (25–33 ms par SOCP, 7096 non-zéros) | journal 2026-11-11 |
| Vitesse au sol par la constante de Jacobi | script | `simulation/scripts/jacobi_ground_speed.py` |

## Les 3 problèmes les plus prometteurs (`PROBLEMES.md`)

1. **P1. TCM autonomes pendant le vol balistique, par CS autour du SCvx nominal** [piste sérieuse] : cible = dispersion que le freinage à T/W 1,47 peut absorber ; ergols ≤ 274 kg en probabilité (il ne reste que ~41–70 m/s au-delà du nominal). Gaussianité vérifiée jusqu'à $\sigma_{\delta v} \approx 1$ m/s ; covariance pleine singulière (cond ~$10^{19}$) → $N_s \ge 8$ segments ou forme Cholesky.
2. **P2. Boucle fermée pendant le freinage, marge de poussée faible** [à creuser] : Doll et al. 2024 (SPLICE) mesurent 25–48 % de violations terminales sur l'état vrai sans marges.
3. **P3. Budget de calcul par phase** [à creuser, résultat de section] : SCvx complet pendant le vol balistique (minutes sur processeur durci, estimé), re-résolution courte pendant le freinage.

Écartés cette nuit : solveur rapide / GPU / FPGA, warm start appris, divert avec atteignabilité (déjà résolus), « float32 impossible sur l'arc » (réfuté par mesure).

## Ce qu'il faut pour un papier IAC 2027

- Nominal propre : $t_c$, $t_b$ libres (dilatation par phase), glide slope sphérique, critère d'arrêt, 4 orbites relancées avec le correctif.
- La couche incertitude (P1, éventuellement P2) : c'est elle qui rend le papier nouveau ; le nominal seul est [À CONSOLIDER].
- Une référence non convexe (IPOPT) et un MC non linéaire.
- Sources ENCORE ($T_{\max}$, Isp, $m_0$, RCS) et hypothèses de navigation (`QUESTIONS.md` Q8, Q9).

## Recommandation

Orienter le papier vers **« nominal SCvx de bout en bout + corrections autonomes sous incertitude pendant le vol balistique »** (P1), avec P3 comme section chiffrée (« ça tient à bord ») et P2 comme extension. Les cycles suivants : (a) lire en entier Oguri & Lantoine 2026 et chercher Tomita 2026 / Martinelli 2026 pour vérifier la nouveauté ; (b) premier test de CS segmenté sur l'arc NRHO L2 (1–3 TCM → $\Delta V_{99}$, 3σ à $t_c$) ; (c) relancer les 4 orbites avec le correctif.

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

