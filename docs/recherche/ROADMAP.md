# Feuille de route

*Réécrite le 13 nov. 2026, cycle 1 (journal : `journal/2026-11-13.md`). L'historique est dans les journaux.*

Sigles : HDA (Hazard Detection and Avoidance), TRN (Terrain Relative Navigation), RTI (Real-Time Iteration), DDTO (Deferred-Decision Trajectory Optimization), FDIR (Fault Detection, Isolation and Recovery), LCvx (Lossless Convexification), SCvx (Successive Convexification), MPC (Model Predictive Control), RL (Reinforcement Learning), BO (optimisation bayésienne), KKT (Karush-Kuhn-Tucker), IPOPT (Interior Point OPTimizer), CR3BP (Circular Restricted Three-Body Problem), NRHO (Near-Rectilinear Halo Orbit), TCM (Trajectory Correction Maneuver), MC (Monte Carlo), DPP (Disciplined Parametrized Programming), T/W (rapport poussée/poids).

## Phase

**Exploration** (11–14 nov.), puis faisabilité (15–16), décision d'Aug (~16), exécution jusqu'au 25, bilan le 26 (`CONSIGNES.md`). `DECISION.md` est attendu au run du 14.

## Où on en est

| Brique | État | Où |
|---|---|---|
| Dynamique de descente au site, conversions CR3BP ↔ site | fait ; **$J_2$ = 0,0025 probablement ~2,2× trop petit** (Q17) | `simulation/descent.py` |
| SCvx apoapse → repos au pôle Sud, CR3BP exact, $T_{\min}=0$, 4 orbites | [À CONSOLIDER] ; NRHO L2 219,6 kg (124 itérations, 116 s) | `autonomy/apoapsis_scvx.py` |
| Profil du freinage nominal | mesuré : 7 intervalles à $T_{\max}$, 4 de coast, puis **28 à $T_{\max}$ jusqu'à $t_f$** ($\bar\eta$ = 87,5 %) | journal 2026-11-12 |
| Freinage en RTI (une résolution par intervalle) | mesuré : ≤ 0,01 kg du convergé jusqu'à 20 km / 10 m/s, sans trust region étroite (P21) | journal 2026-11-13 |
| Sensibilité aux erreurs de modèle | mesurée (gravité, poussée, Isp, excentricité) ; scripts dans le scratch de la session | journal 2026-11-12 |

## Les 3 candidats pour `DECISION.md` (après le cycle 1 du 13)

1. **P19, relevé–engagement** (nouveau, seul candidat non scalaire en trois nuits) : choisir ensemble où, quand et sous quelle inclinaison relever la carte de dangers, puis quand et sur quel site s'engager, avec divert LCvx sous contrainte de chance, pour le lander L4 (et ENCORE en cas de stress). Appui : Konstantinidis 2020 plafonne à 94,1 % de succès avec une relaxation réglée à la main. Verrou : le gain n'existe que si l'information dépend de la géométrie (portée oblique, angle) ; il faut un modèle de capteur sourcé (lidar TSL). [À CREUSER]
2. **Papier d'ingénierie de bout en bout sur deux landers** (ENCORE 3 t, T/W 1,47 ; L4 ~600–800 kg, coupure + chute libre), avec une douzaine de sections chiffrées (dont, nouveau, la RTI du freinage à ≤ 0,01 kg du convergé). Risque faible, théorie mince. Socle de tout papier.
3. **P18 en lemme de section** (LCvx sans perte avec borne dépendant de la masse) — ou, si Aug préfère l'estimation, **P20/P11 : coupure et freinage robustes à une panne franche** (altimètre, poussée), plutôt FDIR.

## Ce qui est acquis pour le papier (résultats de section)

- Un seul SCvx apoapse → repos au pôle Sud en CR3BP exact, 4 orbites de Boone ; coût fixé par la constante de Jacobi.
- Étude en T/W (1,47 → 273 m/s ; 2,95 → 242 m/s ; saturation vers T/W ≈ 3) ; $t_f$ libre indispensable contre l'erreur d'horaire.
- **Nouveau (12 nov.)** : asymétrie excès / déficit de poussée ; un déficit tardif non couvert est irrattrapable même avec $t_f$ libre ; une réserve uniforme $\beta \approx \bar\delta$ suffit par monotonie (~0,3 kg par %, moins chère à T/W élevé) ; une baisse prévisible de $T_{\max}$ (blow-down) coûte +11 kg et impose $t_b$ ; gravité négligeable une fois $J_2$ corrigé.
- **Nouveau (12 nov., cycle 4)** : blow-down de bout en bout : $k$ = 0,2 faisable à $t_b$ = 1800 s pour +8 kg, $k$ = 0,4 infaisable avec 500 N ; lander de 800 kg : 54,9 kg d'ergols ; lemme LCvx avec borne dépendant de la masse.
- **Nouveau (12 nov., cycle 3)** : nombre de tirs limité par le T/W, pas par les réservoirs (2 tirs +0,4 à +1,4 kg, coût unimodal en l'instant de commutation) ; coupure + chute libre = une contrainte conique, l'altimétrie décide ($\sigma_h \lesssim$ 1 m pour 1 m/s).
- $T_{\min}=0$ justifié ; budget de calcul (solveur 1 %, ~20–50 min par SCvx sur RAD750).

## Ce qu'il faut pour un papier IAC 2027

- Nominal avec $t_f$ libre (dilatation du temps), critère d'arrêt KKT, $J_2$ corrigé.
- Scénario de défaut moteur d'ENCORE (nombre de moteurs, modulation, alimentation) : sans lui, P11 reste une section.
- MC non linéaire (≥ 1000 tirages) avec navigation et dispersion de poussée ; référence IPOPT ; balayage T/W.

## Recommandation

**Après trois nuits** : la phase de freinage ne contient pas de problème de recherche pour nous (tout y est un réglage scalaire, et même le calcul embarqué suffit : P21). La raison structurelle est que **l'information y est indépendante de la trajectoire**. Le seul endroit où une décision non scalaire apparaît est la phase terminale, quand ce que le lander sait dépend de là où il va regarder : P19. Je recommande de l'emmener dans `DECISION.md` en n° 1, à condition que le cycle 2 de cette nuit montre un gain ≥ 5 % avec un modèle de capteur sourcé, et de garder le papier d'ingénierie comme socle (P19 en serait la contribution).

**Cycle 2 de la nuit** : P19 dans le bon régime (valeurs de Konstantinidis, SPLICE, lidar TSL), comparé à trois références (engagement unique à altitude fixe, DDTO, relevé au nadir puis bissection) ; lecture de HALO / Adaptive-DDTO en entier. **À demander à Tomohiro** : capteur HDA de L4 et s'il est lié au corps (Q23), exigence de succès (Q25), lander de référence (Q21), et s'il accepte un problème de décision résolu par énumération + LCvx (Q24).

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
| $\delta$ | déficit relatif de poussée (poussée réelle = $(1-\delta)$ × commandée) | 2026-11-12 |
| $\bar\delta$ | déficit maximal à tolérer | 2026-11-12 |
| $\beta$, $\beta(t)$ | réserve de poussée du nominal : $\lVert T\rVert \le (1-\beta)T_{\max}$ | 2026-11-12 |
| $\tau$ (journal du 12) | instant de détection / re-résolution, compté depuis $t_c$ — **collision** avec le temps normalisé et le $\tau$ du cycle 5 du 11 ; à renommer $t_d$ dans le papier | 2026-11-12 |
| $J$, $J_{\text{past}}(\tau)$, $J_{\text{rem}}(\tau)$ | impulsion de freinage (N·s), totale, avant et après $\tau$ — **collision** avec le coût $J^*$ de C1 ; à renommer $I$ dans le papier | 2026-11-12 |
| $\bar\eta = J/(T_{\max}t_b)$ | fraction moyenne de poussée utilisée | 2026-11-12 |
| $\delta_{\text{imp}}(\tau)$, $\delta_{\max}(\tau)$ | déficit absorbable : borne nécessaire par impulsion, valeur vraie | 2026-11-12 |
| $N_t$ | nombre de tirs du freinage | 2026-11-12 |
| $m_{\text{tank}}$, $m_{s,j}$, $k$ | capacité d'un tampon, masse au début du tir $j$, pente du blow-down ($T_{\max} = T_0(1-k\,\Delta m/m_{\text{tank}})$) — **collision** : $k$ désigne aussi le facteur de marée (note) ; à renommer $\kappa_b$ dans le papier | 2026-11-12 |
| $\Delta c$ | durée minimale de coast imposée entre deux tirs | 2026-11-12 |
| $h_c$, $v_c$, $v_i$ | altitude et vitesse à la coupure moteur, vitesse d'impact après chute libre | 2026-11-12 |
| $\sigma_h$, $\sigma_v$ | écarts-types d'estimation de l'altitude et de la vitesse à la coupure | 2026-11-12 |
| $h_d$ | hauteur de divert (début du divert terminal) | 2026-11-13 |
| $k_c$ | instant (nœud) d'engagement sur un site | 2026-11-13 |
| $x_h$ | décalage latéral du lander au moment du relevé | 2026-11-13 |
| $\theta_t$ | inclinaison du vecteur poussée (= pointage du capteur lié au corps) ; écrit $\theta$ dans le journal du 13 — **collision** avec l'angle $\theta$ de la note | 2026-11-13 |
| $D_s$ | demi-distance entre deux sites candidats ; écrit $D$ dans le journal du 13 — **collision** avec $\vec D$ de la note | 2026-11-13 |
| $\varepsilon_{\text{risk}}$ | budget de risque d'une contrainte de chance ; écrit $\varepsilon$ dans les journaux — **collision** avec $\varepsilon$ de la note | 2026-11-13 |
| $\sigma_{\text{rel}}$ | erreur de position relative au site dans la carte lidar (distincte de l'erreur de navigation absolue) | 2026-11-13 |
| $\lambda_{\text{risk}}$ | prix d'un échec dans un coût pénalisé (distinct de $\lambda$ du virtual control) | 2026-11-13 |
| $K$ | nombre d'itérations SCvx avant troncature | 2026-11-13 |
