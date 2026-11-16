# Feuille de route

*Réécrite le 16 nov. 2026, cycles 1–4 (journal : `journal/2026-11-16.md`). L'historique est dans les journaux.*

Sigles : CR3BP (Circular Restricted Three-Body Problem), NRHO (Near-Rectilinear Halo Orbit), SCvx (Successive Convexification), LCvx (Lossless Convexification), RTI (Real-Time Iteration), MC (Monte Carlo), TRN (Terrain-Relative Navigation), RF (lien radio lander–orbiteur), EKF (filtre de Kalman étendu), KF (filtre de Kalman linéaire), CC (contrainte de chance), IPOPT (Interior Point OPTimizer), MPC (Model Predictive Control), RL (Reinforcement Learning), T/W (rapport poussée/poids).

## Phase

**Faisabilité, dernier run** (16 nov.). « Problème choisi » toujours vide dans `CONSIGNES.md` : **au run du 17, la nuit prend le n° 1 de `DECISION.md`** et passe en exécution (jusqu'au 25 ; bilan le 26).

## Où on en est (16 nov., cycle 1)

| Brique | État | Où |
|---|---|---|
| Chaîne séquentielle (ciblage du périapse, freinage SCvx, $t_f$ libre) | [À CONSOLIDER] ; 215,37 kg (L2) | `scripts/2026-11-13/cycle5/`, `scripts/2026-11-14/cycle1/` |
| Navigation filtrée dans la boucle (EKF 9 états) | 100 % avec capteurs sourcés (5 s) ; cas dégradé (45 s) traité par V1 | `scripts/2026-11-15/cycle1/` |
| **V1** (porte molle + atterrir où l'on est), nouvelles graines + biais de carte 40 m | **80/80 repère carte**, 73/80 site vrai (plafond ~93–96 %), 59/59 sans biais [À CONSOLIDER : n = 80] | `scripts/2026-11-16/cycle1/reviewer/` |
| Orbites de Boone | NRHO L2 et L1 (L1 ≈ miroir de L2) ; **halo P3** : nominal corrigé au cycle 3 (le Newton du cycle 2 n'avait pas convergé), 40/40 carte ; butterfly à faire | `scripts/2026-11-16/cycle{1,2}/` |
| **Confirmatoire pré-enregistré** (cycle 3, L2, 70 graines neuves) | V1 + $\beta^\star$ : 70/70 carte, 0 crash, $h_{\min}$ ≥ 30,8 m ; V1 : 2 crashs ; $\nu_{36}$ 14 → 2 (p = 4,9e-4) ; halo P3 corrigée (6,417 m/s, 217,29 kg) : 40/40 carte, marge 43 kg [À CONSOLIDER : n < 230] | `scripts/2026-11-16/cycle3/` |
| **V1 + $\beta^\star$** (référence proposée) | hors échantillon : $\nu_{36}$ 17 → 5 / 80 ; succès + $h_{\min}$ > 10 m 72/80 contre 69/80 (non significatif) ; carte 79/80 ; +1,1 kg ; plan figé au nœud 36 : 3 crashs ([ÉCARTÉ]) | `scripts/2026-11-16/cycle2/reviewer/` |
| P25 : sûreté | $h_{\min}$ jusqu'à 0,87 m pendant le freinage, cause $\nu$ aux nœuds 36/38 | `reviewer/CRITIQUE.md` |
| P25 : lemme | exact : 0 faux « faisable » / 800 ; couverture 3–21 % ; preuve de Grönwall encore esquissée | `scripts/2026-11-16/cycle1/theoricien/`, `scripts/2026-11-15/cycle3/theoricien/lemme_P25.md` |
| P25 : réserve | garantie à 95 % impossible (37 %) ; $\beta^\star$ à budget 3 % : $\nu_{36}$ 8 → 2 / 40, +1 kg, succès égal | `theoricien/l4_alloc.py` |
| Taille de MC | règle de Hanson & Beard : 45 tirages sans échec pour 95 %, 230 pour 99 % | `veilleB/scripts/mc_plans.py` |

## Le problème (n° 1 de `DECISION.md`)

**Papier d'application** : chaîne convexe séquentielle vérifiable des orbites de Boone au pôle Sud, MC avec filtre, deux critères de précision (repère de la carte, site vrai), carte de trivialité ; sous-section **P25** (faisabilité de fin d'horizon : lemme + porte molle + réserve) ; section navigation (ancien n° 2). [PISTE SÉRIEUSE], recommandé. Les n° 2 et 3 sont absorbés ou écartés.

## Ce qu'il faut pour un papier IAC 2027

- Critère pré-enregistré : succès au contact, $h_{\min} > 10$ m, précision dans le repère de la carte (principal) et au site vrai (secondaire) (Q44, Q45).
- Les 4 orbites de Boone (P3 et butterfly manquent), L4 en lander principal, ENCORE en stress.
- MC : ≥ 230 tirages sans échec par variante pour démontrer 99 % (repère carte), 2000 sur le cas final.
- P25 : garder la replanification du nœud 38 (Q46 tranchée), $\beta^\star$ en référence, lemme avec tolérance en vitesse et preuve de Grönwall rédigée, situé par rapport à vanleeuwen2025shmpc et Leung & Kolmanovsky 2023.
- Référence IPOPT ; $J_2$ corrigé ; comparaison à Lu & Davami 2024 (à trouver).

## Recommandation

**Candidat 1** (pris par défaut au run du 17 si Aug n'a pas choisi). Prochaines expériences (run du 17, exécution) : (1) homotopie par défaut + test de convergence dans `seq.target` (Q51) ; (2) critère figé avant le run (repère carte ET $h_{\min}$ > 10 m ET aucun crash, règle d'arrêt écrite), puis V1 + $\beta^\star$ sur graines ≥ 190, 230 tirages sans échec par orbite (L2, P3 ; 1 à 2,5 h par orbite et par processus), V1 apparié sur ≥ 150 graines ; (3) EKF à biais de carte (`ebias=1`, cycle 4 : NEES 6,9 au lieu de 143) par défaut, avec balayage de $q_c$ (Q50) ; (4) filet `fb38=5` pré-enregistré tel quel, confirmé sur graines neuves + test forcé sur ≥ 50 graines (Q49 ; la loi P66 simple a échoué) ; (5) lots figés de biais à 98 et 121 m ; (6) butterfly ; (7) leung2023tdo dès qu'Aug le dépose. Convention commune : Clopper-Pearson **unilatérale à 90 %**. À demander à Tomohiro : Q39, Q44, Q45, Q47 (et Q24, Q29, Q33, Q36, Q38, Q40). Pas de MPC + RL (`DECISION.md` §6).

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
| $\Phi_{\text{cov}}$ | rapport de couverture d'un relevé au nadir, $(D_s+\rho_{\text{ld}})/(\rho_{\max}\tan(\alpha/2))$ (distinct de la STM $\Phi$) | 2026-11-13 |
| $\Pi$ | nombre d'autorité $aD_s/\bar v^2$ (inspecter peut battre « garder deux sites » seulement si $\Pi > 2$) | 2026-11-13 |
| $\rho_{\max}$ | portée utile du lidar pour un danger de taille $d_h$ : $d_h\sin\gamma/(k_{px}\iota)$ | 2026-11-13 |
| $d_h$, $k_{px}$, $\iota$, $N_{px}$, $\gamma$, $\alpha$ | taille de danger, pixels requis pour le détecter, IFOV, pixels sur le côté de l'empreinte, angle de visée sur le sol, champ du capteur | 2026-11-13 |
| $\rho_{\text{ld}}$, $\bar v$, $a$, $h_R$, $p_h$ | rayon d'empreinte du lander, vitesse moyenne de descente, autorité latérale, dernière altitude où un site reste atteignable, prior « site dangereux » | 2026-11-13 |
| $h_p$ | altitude du périapse ciblé par la désorbitation, au-dessus du site | 2026-11-13 |
| $t_{f,0}$ | instant d'arrivée nominal de la chaîne séquentielle (le coût n'en dépend que par lui) | 2026-11-13 |
| $\tau$ (journal du 14) | déphasage de l'orbiteur relais par rapport au lander sur l'orbite de Boone (h) — **collision** avec le temps normalisé et les $\tau$ des 11–12 ; à renommer $\delta t_o$ dans le papier | 2026-11-14 |
| $\Lambda_0$, $\Lambda_i$ | matrice d'information de l'état à l'apoapse et à l'allumage | 2026-11-14 |
| $H_k$, $R$ (journal du 14) | jacobienne et covariance du bruit de mesure au nœud $k$ — **collision** : $R$ est aussi le rayon d'Encelade ; à renommer $R_y$ dans le papier | 2026-11-14 |
| $c$, $s$ (journal du 14) | direction de la contrainte de chance sur la covariance et sa borne — **collision** avec $s$ de la note ; local au journal | 2026-11-14 |
| $q = R_E + h_p$ | rayon du périapse ciblé (profil de chute) | 2026-11-14 |
| $\sigma_{h_p}$ | écart-type de l'altitude du périapse balistique prédite à l'allumage | 2026-11-14 |
| $h_{\text{TRN}}$ | altitude à laquelle la TRN atteint le niveau de connaissance du scénario A | 2026-11-14 |
| $\Delta_j$, $\Delta_0$, $\kappa$ | trust region de la replanification $j$, valeur plancher, gain sur l'innovation — **collision** : $\kappa$ est aussi une constante de Newton chez Frey et al. ; $\Delta$ est déjà le rayon de trust region (cohérent) | 2026-11-14 |
| $\bar x_j$ | référence propagée à la replanification $j$ (distincte de $\hat x_j$, l'estimé) | 2026-11-14 |
| $r_x$ | rayon de saut d'état sous lequel la RTI reste stable (Frey et al. 2024, Th. 6) | 2026-11-14 |
| $v_{\max}$ | vitesse d'impact admissible (jambes) | 2026-11-14 |
| $H^*$ | hauteur de coupure maximale à vitesse d'impact $v_{\max}$ : $(v_{\max}^2 - v_c^2)/(2g)$ | 2026-11-14 |
| $h_{\text{alt}}$ | altitude à partir de laquelle l'altimètre fournit des mesures | 2026-11-15 |
| $\sigma_{\text{carte}}$ | écart-type du biais de la carte de référence de la TRN (biais corrélé, distinct du bruit de mesure TRN) | 2026-11-15 |
| $\mathcal S$ | région de perturbation de Buerger & Cannon 2025 (équivalent de notre trust region) ; local au journal du 15 | 2026-11-15 |
| $\mu_j$ | marge d'accélération de poussée libérée au nœud $j$ par rapport au plan de référence : $(\beta_{j-4}-\beta_j)\rho$ avec la réserve décroissante | 2026-11-15 |
| $w_r$, $w_v$ (alias $B_r$, $B_v$) | demi-largeurs de la porte en boîte (30 m, 0,5 m/s) | 2026-11-15 |
| $w_g$ | poids de la pénalité ℓ1 sur l'écart à la porte (relatif à $\lambda$) | 2026-11-15 |
| $k_p$ | gain de rappel horizontal de la loi verticale sous la porte ($k_p$ = 0 : atterrir où l'on est) | 2026-11-15 |
| $\gamma_T$ | facteur de correction de gravité (Grönwall) dans le lemme de faisabilité | 2026-11-15 |
| $e_N^r$, $\tilde w_r$ | écart terminal de la référence dans la boîte, demi-largeur effective $w_r - \lVert e_N^r\rVert$ | 2026-11-15 |
| $q_j$ | quantile de la statistique du saut d'estimé au nœud $j$ (contrainte de chance sur la faisabilité) | 2026-11-15 |
| $F_j(r)$ | probabilité que le lemme garantisse le nœud $j$ quand on libère la réserve $r$ | 2026-11-16 |
| $r_j = \beta_{j'} - \beta_j$ | libération de réserve au nœud $j$ | 2026-11-16 |
| $B_0$ | budget total de réserve de l'allocation à budget fixe | 2026-11-16 |
| $\lambda_B$ | multiplicateur de la contrainte de budget (écrit $\lambda$ dans le rapport du Théoricien du 16 — **collision** avec $\lambda$ du virtual control) | 2026-11-16 |
| $\beta^\star$ | profil de réserve obtenu par l'allocation log-concave à budget fixe | 2026-11-16 |
| $N_0$ | T/W (rapport poussée/poids à la gravité d'Encelade) dans la borne 1-D $\beta(h)=(1-1/N_0)\Delta h/h$ | 2026-11-16 |
| $\Delta h$ | décalage d'altitude révélé par une correction de navigation | 2026-11-16 |
| $b$, $b_h$, $b_z$ | biais de carte tiré par graine (horizontal, vertical) | 2026-11-16 |
| $e_z$, $e_{v_z}$ | erreur verticale d'estimation (position, vitesse) à la porte | 2026-11-16 |
| $h_{\min}$ | hauteur vraie minimale pendant le freinage | 2026-11-16 |
| $b_c$, $\hat b_c$ | biais de carte vrai (3 composantes, repère du site ; `BMAP` dans le code) et son estimée par l'EKF à 12 états (distinct de $b$ du cycle 1 : même objet, notation à unifier en $b_c$ dans le papier) | 2026-11-16 |
| $\sigma_{b_h}$, $\sigma_{b_z}$ | écarts-types estimés du biais de carte, horizontal et vertical | 2026-11-16 |
| $q_c$ | densité spectrale de la marche aléatoire du biais de carte (m²/s) | 2026-11-16 |
