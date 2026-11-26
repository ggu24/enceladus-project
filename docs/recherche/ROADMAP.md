# Feuille de route

*Mise à jour le 26 nov. 2026, cycle 1 (journal : `journal/2026-11-26.md`). Le bilan complet des nuits du 10 au 26 est dans [`BILAN.md`](BILAN.md) ; l'historique jour par jour dans les journaux.*

Sigles : CR3BP (Circular Restricted Three-Body Problem), NRHO (Near-Rectilinear Halo Orbit), SCvx (Successive Convexification), EKF (filtre de Kalman étendu), MC (Monte Carlo), CP (borne de Clopper-Pearson unilatérale à 90 %), MPC (Model Predictive Control), IMU (centrale inertielle), TRN (Terrain-Relative Navigation), IAC (International Astronautical Congress), JGCD (Journal of Guidance, Control, and Dynamics).

## Phase

**Bilan** (run du 26 nov.), puis exécution sur le même problème sauf consigne contraire. « Problème choisi » étant vide dans `CONSIGNES.md`, les nuits travaillent depuis le 17 sur **le n° 1 de `DECISION.md`, pris par défaut** : papier d'application, chaîne SCvx des orbites de Boone au sol du pôle Sud, EKF dans la boucle, MC pré-enregistrés, sous-section P25.

## Où on en est (26 nov.)

| Brique | État | Verdict |
|---|---|---|
| Confirmatoire C2 (A‴ = A″ + `nurel`) | NRHO L2 390/390 (CP 99,41 %), halo P3 230/230 (99,00 %) au site cartographié ; site vrai 370/390 (93,13 %) ; H2′ 7 contre 0 ($p$ = 0,0078) | [PUBLIABLE] sous portée |
| Confirmatoire C1 (A″) | futilité (99/102) ; H2 30 contre 1 ($p=1{,}5\cdot10^{-8}$) | [PUBLIABLE] |
| C0 (A) et campagne v4 | 350/350, 230/230 ; v4 230/230 ; plans de C0 « hachés puis amendés » ou non hachés | [PUBLIABLE] avec statut, non décisionnels |
| Pilote `fbv` (C3) | 25/25 contre 13/25 ($p=2{,}4\cdot10^{-4}$), conditionnel au filet | [À CONSOLIDER] |
| Seuil de déficit sans remède | succès ≈ 50 % entre 0,5 et 0,8 % | [À CONSOLIDER] |
| Théorie | Lemme 1 de P25 relu (R1–R3 à reporter), Prop. 1, Lemme A.1 [PUBLIABLE] ; (C), (Hλ′), Prop. A.2 ($\delta\le8{,}7$ %) [À CONSOLIDER] ; faisabilité récursive sous `nurel` non établie | voir `BILAN.md` §4 |
| Nouveauté | Açıkmeşe 2011 (abstract), Carson 2008 (résumé d'outil) non lus ; CORTEX, Leung & Kolmanovsky, MASTO : réserve fixe déjà connue | [EXPLORATOIRE] |
| Reproductibilité | rejeux exacts de 4 graines (C1, C2 L2/P3, C3) ; 6 échecs SHA hors confirmatoire ; versions non figées ; C0 non rejoué | [À CONSOLIDER] |
| Papier | v0.4 (16 176 mots, §2 partiel, §5 vide) ; abstract v2.5 (310 mots) dans `BILAN.md` §7 | à couper vers ≈ 8 000 mots |

## Ce qu'il faut pour un papier IAC 2027

Abstract probablement dû **fin février 2027** [SUPPOSÉ : 28 février en 2025 et 2026] ; congrès à Poznań du 27 sept. au 1er oct. 2027.

1. Lire Açıkmeşe, Carson & Bayard 2011 et la thèse de Carson 2008 (Aug) ; réécrire le positionnement.
2. Décisions d'Aug : critère (Q103), lander (Q109).
3. Papier v0.5 : corrections du bilan (statut de C0, ligne v4, R1–R3, Prop. A.2, seuil $a_{zc}/k_v$, (Hλ′), F2), §2 et §5, coupe.
4. Exploratoire déclaré « réserve constante plus grande sans `nurel` » (≤ 60 graines), ou « not tested ».

## Recommandation (à ajuster par Aug)

| Run | Travail |
|---|---|
| 26 (cycle 1, fait) | `BILAN.md` : chiffres recalculés par un script unique haché, théorie relue (Lemme 1, filet), reproductibilité (SHA, 4 rejeux exacts), abstract v2.5, 3 papiers |
| 26 (cycles suivants) | consolider le fragile : rejouer une graine en échec par campagne et une graine de C0 ; reporter R1–R3/R7–R9 dans le papier v0.5 ; corriger F2 |
| après le 26 | exécution : v0.5, exploratoire « réserve constante », puis Prop. 2 (`nurel` local) prouvée et testée en MC apparié si Aug veut viser JGCD |

Si une nuit tombe : sacrifier le relief, jamais le déficit de poussée. Pas de MPC + RL (`DECISION.md` §6). Convention : Clopper-Pearson unilatérale à 90 %.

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
| $r_c$ | centre d'Encelade dans le repère du site (condition de périapse du ciblage) | 2026-11-17 |
| $\bar a_k$ | accélération de poussée maximale au nœud $k$, $T_{\max}e^{-\bar z_k}$ (remplace $\rho_k$ du lemme : collision avec $\rho$ du SCvx) | 2026-11-17 |
| $T_j$ | horizon restant $t_N - t_j$ dans le lemme (écrit $T$ dans `lemme_P25_v2.md` — **collision** avec la poussée $T$) | 2026-11-17 |
| $\gamma_T$ (redéfini) | $e^{2\chi_T}-1$, constante de Grönwall du lemme v2 | 2026-11-17 |
| $\omega_G$, $\chi_T$ | borne du gradient de gravité ($\omega_G^2 = 2Gm/R^3 + 3n^2$, $m$ = masse d'Encelade ; corrigé le 26 nov., on avait écrit $GM$) ; $\chi_T = \omega_G^2T_j^2 + 2nT_j$ | 2026-11-17 |
| $\delta x_j$ (proposé) | saut d'estimé à la replanification $j$ (écrit $\delta$ dans le lemme v2 — **collision** avec le déficit de poussée $\delta$ du 12) | 2026-11-17 |
| $D_k$, $\delta^{\text{eff}}$ | défaut de la référence au nœud $k$ (H2 violée) ; saut effectif $\delta x_j^{\text{eff}}=\delta x_j - \sum_k\Phi(t_j,t_{k+1})D_k$ (signe corrigé le 26 nov. ; le signe compte) | 2026-11-17 |
| $m_j(\delta)$, $g_j(\delta)$ | certificat exact de faisabilité (programme convexe) ; borne fermée correspondante | 2026-11-17 |
| $\tilde w_v$ | demi-largeur effective de la boîte en vitesse | 2026-11-17 |
| $\Phi_j$, $L_j$, $\xi$, $\alpha_i$, $\tilde y_i$, $K_i$, $S_i$, $\Sigma_j$ | locaux au lemme v2 (STM et opérateur de correction réduits, état et accélérations réduits, innovations EKF, gains, covariances d'innovation, covariance du saut) ; $S_i$ distinct de $S_x$ | 2026-11-17 |
| $\mathcal E_j$, $\mathcal C_j$ | sous-problème $\mathcal P_j$ du code résolu avec $\nu \equiv 0$ (indicateur de faisabilité) ; certificat de faisabilité | 2026-11-17 |
| $\tau_k$ | $t_N - t_{k+1}$, temps restant après l'intervalle $k$ (Prop. 6 ; **collision** avec les $\tau$ des journaux des 11–14) | 2026-11-17 |
| $\lambda$ (aimmap, proposé) | poids du biais estimé dans le point visé $\hat r + \lambda\hat b_c = 0$ — **collision** avec $\lambda$ du virtual control : à renommer $\lambda_b$ | 2026-11-17 |
| $d$ | marge d'arrêt vertical du filet, $v_z^2/(2(a_{\max}-g))$ | 2026-11-17 |
| $F_g(\tau)$ | sensibilité corrigée de la gravité pour le poids de $\nu$ : $w_g((S_{x,v}/S_{x,r})\sinh(\omega_G\tau)/\omega_G+\cosh(\omega_G\tau))$ | 2026-11-17 |
| $c$, $\lambda_k$ | facteur de sécurité et poids de $\nu$ par intervalle, $\lambda_k=\lambda\max(1,c\,w_g(\tau_kS_{x,v}/S_{x,r}+1))$ (`nuc`) — **collision** : $c$ désigne aussi la vitesse d'éjection chez Mahajan & Condon | 2026-11-17 |
| $\eta$ | demande de poussée de la loi de Klumpp en fraction de $(1-\beta)T_{\max}$ ; seuil d'allumage $\eta \ge 0{,}88$ (distinct de $\bar\eta$ du 12) | 2026-11-18 |
| $\eta_{\text{sat}}$, $\eta_f$, $\theta_f$ | seuil de saturation de la manette (code : `p63thr` = 0,78), fraction de poussée cible au terminus, inclinaison de la poussée cible | 2026-11-18 |
| $n_{\text{eff}}$ | T/W effectif $(1-\beta)T_{\max}/(mg)$ (≈ 1,43–1,53) | 2026-11-18 |
| $t_{\text{rec}}$ | avance de la reprise de la manette sur la porte | 2026-11-18 |
| $J_{\text{cvx}}(t_f;\beta)$, $J^\star_{\text{cvx}}(\beta)$, $J_K$ | ergols convexes minimaux pour une arrivée à $t_f$, leur minimum sur $t_f$, ergols de la loi de Klumpp — **collision** avec $J$ (impulsion, 12 nov.) : à renommer $m_{\text{p}}$ dans le papier | 2026-11-18 |
| $\delta t_{\text{ign}}$ | décalage d'allumage le long de l'arc balistique (`s` dans les scripts) | 2026-11-18 |
| $d$ | écart apparié d'ergols K − A — **collision** avec la marge d'arrêt $d$ du 17 : local au journal du 18 | 2026-11-18 |
| $\mathcal K$ | ensemble des états d'allumage d'où le freinage convexe à $t_f$ libre reste faisable (ergols ≤ budget) | 2026-11-18 |
| $\chi$ | fraction de poussée minimale $T_{\min}/T_{\max}$ (code `tmin`) — **collision** possible avec $\chi_T$ du lemme (17 nov.) | 2026-11-18 |
| $\underline a_k$ | borne basse d'accélération de poussée au nœud $k$ | 2026-11-18 |
| $\varsigma_k$ | écart de relaxation $(\sigma_k - \lVert u_k\rVert)/(T_{\max}e^{-z_k})$ (code `relax_gap`, écrit $\epsilon_k$ par l'Ingénieur) | 2026-11-18 |
| $y_k$, $\pi_k$ | multiplicateur de la contrainte de dynamique $k$ ; primer discret normalisé (> 1 pleine poussée, < 1 borne basse) | 2026-11-18 |
| $\dot m_{\max}$, $M_0^\star(t_f)$, $t_f^{\rm deg}$ | débit à pleine poussée ; ergols optimaux à $T_{\min}$ = 0 ; premier horizon où le sous-problème dégénère | 2026-11-18 |
| $\rho_1$, $\rho_2$ | bornes de poussée d'Açıkmeşe & Ploen, en citation seulement — **collision** avec $\rho$ du SCvx et $\rho_E$ | 2026-11-18 |
| $\delta_T$ | déficit relatif de poussée non modélisé (option `dthr`), même objet que $\delta$ du 12 nov. ; distinct du saut $\delta x_j$ de P25 | 2026-11-19 |
| $\hat\delta$ | estimé du déficit de poussée par l'accéléromètre | 2026-11-19 |
| $\delta_{\max}$ (19 nov.) | déficit tolérable sans compensation, $(\beta_\ell-\bar\beta_\ell)/(1-\bar\beta_\ell)$ ($\ell$ : dernier nœud non saturé, $\bar\beta_\ell$ : moyenne pondérée par $\bar a$) — **collision** avec $\delta_{\max}(\tau)$ du 12 nov. | 2026-11-19 |
| $b_a$, $\eta_a$ | biais fixe et facteur d'échelle de l'altimètre (vrais, non modélisés par l'EKF) | 2026-11-19 |
| $\mathcal K_G$ | ensemble des allumages faisables avec la porte haute de Klumpp dans la référence convexe | 2026-11-19 |
| $\bar s$ | majorant local du bord de $\mathcal K_G$ par certificat de Phase I | 2026-11-19 |
| $m_{\text{term}}$ | ergols de la phase terminale sous la porte (4,34 kg au nominal) | 2026-11-19 |
| $\delta_R(t)$, $\varepsilon_{\text{sat}}$ | marge de manette et probabilité de saturation de Ridderhof (leurs $\delta$ et $\beta$), en citation seulement | 2026-11-19 |
| A′, A″ | configurations avec $\hat\delta$ : borne $(1-\beta_j)(1-\hat\delta)T_{\max}$ ; borne $\min(1-\beta_j, 1-\hat\delta)T_{\max}$, avec commande compensée $u/(1-\hat\delta)$ | 2026-11-19 |
| $e_u$ | biais vrai d'accéléromètre le long de la poussée réelle, en µg (option `eu_ug`) | 2026-11-20 |
| $s_b$ | écart-type a priori du biais d'accéléromètre dans l'EKF (et du biais vrai tiré par graine) ; 3e-4 m/s² ≈ 31 µg par défaut (option `sbf_ug` pour le filtre seul) | 2026-11-20 |
| $e_\parallel$, $\hat e_\parallel$ | composante du biais d'accéléromètre le long de la poussée, son estimé par l'EKF | 2026-11-20 |
| $c'$, $c''$ | autorité planifiée sous A′ et A″ (proposition M) — **collision** avec $c$ (contrainte de chance, 14 nov. ; facteur de sécurité, 17 nov.) : locaux | 2026-11-20 |
| $\mu_T$, $\eta_c$ | marge relative de durée de vol ; sensibilité de la durée minimale à l'autorité (écrit $\eta$ par le Théoricien — **collision** avec $\eta$ de Klumpp, renommé) | 2026-11-20 |
| $T^\star(c)$ | durée de vol minimale à autorité $c$ — **collision** avec la poussée $T$ : local au journal du 20 | 2026-11-20 |
| `dmf`, `dtab`, `dumpcert`, `hsub=2`, `gbt`, `dhs`, `dhat=4` | débit ∝ poussée réelle ; $\delta$ par graine lu dans un CSV ; export des données du certificat ; plancher aux sous-nœuds même sous la surface ; seuil du repli (b) ; seuil de saut de $\hat\delta$ qui déclenche le SCvx ; C2 | 2026-11-20 |
| $\sigma_b^{\text{post}}$, $\sigma_\parallel$, $k$ | écart-type a posteriori du biais dans l'EKF ; sa composante le long de la poussée ; multiplicateur de la borne de consistance (lemme 0′ v2) — **collision** de $k$ avec le facteur de marée et la pente du blow-down | 2026-11-20 |
| (H8), (H9), (H10) | hypothèses du lemme 0′ v2 : prior couvrant le biais ; transitoire $e_\parallel\tau\lesssim w_v$ ; biais représentable dans le modèle d'état | 2026-11-20 |
| $\tau$ (20 nov.) | constante de temps d'apprentissage du biais par l'EKF (≈ 280 s, supposé) — **collision** avec les autres $\tau$ : local | 2026-11-20 |
| $R_B$, $\hat b_T$ | repère de la poussée commandée (option `bframe`) ; biais estimé exprimé dans ce repère | 2026-11-20 |
| $\theta(t)$, $b_a^\perp$, $\pi_{\text{rep}}$ | rotation de l'axe de poussée depuis le nœud 8 ; part du biais vrai non représentable par l'EKF ; projection du biais vrai sur le modèle — **collision** de $\theta$ avec l'angle de la note et $\theta_t$ : local | 2026-11-20 |
| NEES6 | test de cohérence sur position-vitesse seulement (le NEES9 du code est faux sous $e_u$) | 2026-11-20 |
| $\beta_{\text{eff}}$, $\tilde r_j$ | réserve effective $\max(\beta_j,\hat\delta_j)$ ; libération effective certifiée par P25 | 2026-11-19 |
| $\hat\delta_0$, $\hat\delta^{\text{pl}}_j$, $\Delta\hat\delta_j$, $\delta_{\text{prior}}$ | initialisation de l'estimé ; valeur gelée dans le plan $j$ ; saut de l'estimé entre deux plans ; borne a priori (proposition C) | 2026-11-19 |
| $\sigma_\varepsilon$, $e_u$, $g_k$ | écart-type de $\delta-\hat\delta$ ; biais d'accéléromètre résiduel projeté sur la poussée ; gain du filtre de $\hat\delta$ | 2026-11-19 |
| `dhat=3`, `dhf=rls`, `gb`, `hsub` | options de code : A″ ; filtre de $\hat\delta$ aux moindres carrés récursifs ; repli (b) conditionné ; plancher d'altitude en sous-nœuds | 2026-11-19 |
| $w_k$ | poids du filtre RLS, $(\lVert u_k\rVert/u_{\max})^2$ | 2026-11-19 |
| C1, C2 | proposition C : réallocation de $\beta^\star$ à budget accru ; réserve « actionneur » $\delta_{\text{prior}}$ ajoutée à la réserve de navigation | 2026-11-19 |
| $k_f$, $\underline p_{90}$ | nombre d'échecs du critère principal ; borne CP unilatérale à 90 % (amendement v2c) | 2026-11-21 |
| $b_s$, $b_v$, $b_{v,\parallel}$ | biais d'accéléromètre fixe dans le site ; fixe dans le repère de la poussée ; sa composante axiale (lemme 0″) | 2026-11-21 |
| $R_B(t)$, $\varepsilon_a(t)$ | rotation de la poussée ; erreur d'accélération totale vue par la navigation, $b_s+R_Bb_v$ | 2026-11-21 |
| $s_{az}$ | facteur d'échelle de l'accéléromètre sur l'axe de poussée (colinéaire à $\delta$ dans le canal poussée) | 2026-11-21 |
| $\sigma_{\hat\delta}(j)$ | incertitude de $\hat\delta$ au nœud $j$, $\approx\sigma(b_\parallel)/\lVert u\rVert$ (option `ksig`) | 2026-11-21 |
| $U_j$, $\sigma_{\delta,0}$, $N_r$ | borne supérieure de confiance courante de $\delta$ (A‴) ; prior moteur sur $\delta$ ; nombre de replanifications (k de Bonferroni) — $\varepsilon$ ici est le risque de A‴, distinct de $\varepsilon$ de la note | 2026-11-21 |
| $s_r(k)$ | réserve laissée au nœud $k$ par le plan de recouvrement déclenché au nœud $j_r$ (condition (C) de `nurel`) | 2026-11-21 |
| `nurel` | libère la réserve $\beta_j$ pour la replanification en cours si $\nu>$ seuil | 2026-11-21 |
| `bframe=2`, `bframe=4`, `sbv_ug`, `qbv`, `diag`, `ksig` | filtres à 6 et 4 états de biais ; prior et marche aléatoire de $b_v$ ; instrumentation ; réserve sur $\hat\delta$ | 2026-11-21 |
| $f_j(k)$, $f^{\text{A″}}_j$ | fraction de $T_{\max}$ autorisée au nœud $k$ par le plan $j$ ; borne A″ $\min(1-\beta_j,1-\hat\delta_j)$ | 2026-11-22 |
| $\mathcal R$, $j^+$, $W_r$, $\Delta t_r$ | nœuds de replanification, replanification suivante, fenêtre $[j_r,j_r^+)$ de `nurel` local, intervalle entre replanifications (180 s) | 2026-11-22 |
| $\bar\nu$ | seuil de `nurel` ($10^{-3}$) | 2026-11-22 |
| $k_\varepsilon$ | quantile de la borne produit d'A‴ (remplace $k$, collision avec le facteur de marée) | 2026-11-22 |
| $\tilde\beta_j$, $w_s$, (Hδ⁺) | réserve rendue par la règle de retour de NG ; poids de la pénalité de NS ; hypothèse de la prop. N | 2026-11-22 |
| NG, NL, NS | `nurel` global (code actuel), local, local doux | 2026-11-22 |
| $h_{\text{TRN}}$, $\sigma_{\text{TRN}}(h)$ | altitude de début de TRN (`htrn`) ; bruit de TRN $\max(20\text{ m},0{,}005\,h)$ | 2026-11-22 |
| $L$ | latence de calcul d'une replanification | 2026-11-22 |
| (Hλ′), $\Xi_j$, $y_j^\star$ | hypothèse de pénalité exacte révisée ; domaine borné où elle porte ; multiplicateur optimal du sous-problème sans $\nu$ (distinct de l'innovation $\tilde y_i$) | 2026-11-22 |
| BP | variante « borne produit » (ancien « A‴ » de `LEMME_A3P.md` ; A‴ désigne désormais A″ + `nurel`) | 2026-11-22 |
| $k_f$, $\underline p_{90}$ | nombre d'échecs ; borne de Clopper-Pearson unilatérale à 90 % (déjà dans le journal du 21) | 2026-11-22 |
| $a_{zc}$ | plafond de la décélération verticale nette du filet (0,04 m/s², `mc_final_vert2.py` l. 223) | 2026-11-23 |
| $a_{\text{net}}$ | décélération verticale disponible dans le filet, $\min(a_{zc},(1-\delta)T_{\max}/m-g)$ (avec $\delta$ depuis le 26 nov., comme dans le papier) | 2026-11-23 |
| $v_{\text{td}}$, $v^\star(h)$ | vitesse verticale de contact admissible (1,5 m/s) ; vitesse verticale maximale rattrapable par le filet depuis $h$ | 2026-11-23 |
| $v_{dz}(h)$, $k_v$ | consigne de descente et gain de vitesse du filet (0,3 s⁻¹) | 2026-11-23 |
| $a_{\text{req}}$, `fbv`, `fbvk`, `fbv0`, `fbvh` | décélération requise pour s'arrêter avant $h_s$ ; filet « arrêt vertical d'abord » (plafond $\max(a_{zc},k\,a_{\text{req}})$) et ses paramètres ($k$ = 1,5, $v_0$ = 1 m/s, $h_s$ = 20 m) | 2026-11-23 |
| $\beta_{\text{nav}}$, $\beta_\delta$ | parts de la réserve pour une erreur d'altitude ($\propto1/N_0$) et pour un déficit de poussée ($=\delta$) | 2026-11-23 |
| `tmax`, `tb`, `tlead` | options du patch T/W : poussée max (N), durée de freinage $t_b$, avance d'allumage $t_{\text{lead}}$ (s) | 2026-11-23 |
| $a_p$, $h_{38}$, $v_{38}$, $h_g$ | décélération nette planifiée sur l'arc final ; altitude et vitesse verticale au nœud 38 ; altitude de la porte (50 m) | 2026-11-23 |
| $w$, $h_{\text{fb}}$, $k_{\text{fb}}$, $v_{\text{fb}}$ | vitesse de descente $-v_z$ ; altitude visée par `fbv` (20 m, option `fbvh`), facteur (1,5, `fbvk`), vitesse visée (1 m/s, `fbv0`) — remplacent $h_s$, $k$, $v_0$ de la ligne `fbv` ci-dessus | 2026-11-23 |
| $a_{\text{phys}}$, $\bar a$ | décélération verticale nette physiquement disponible ($(1-\delta)T_{\max}/m-g$) ; $\bar a$ du filet à noter $\bar a^{\text{fb}}$ (collision avec $\bar a_k$ du §6) ; décélération nette maximale d'une loi | 2026-11-23 |
| $h_s$ (cycle 3) | altitude d'arrêt complet à plafond fixe, $h_0-w_0^2/(2a_{\text{net}})$ — **collision** avec $h_s$ = 20 m : à noter $h_{\text{stop}}$ dans le papier | 2026-11-23 |
| $a_h$, $k_{\text{pos}}$, $\hat r_h$, $h_{\text{hov}}$, $e_{v_z}$, $\delta^+$ | autorité horizontale restante $\sqrt{u_{\max}^2-(g+a)^2}$ ; gain de reciblage du filet (0,01 s⁻¹) ; distance estimée au site ; altitude du stationnaire ; erreur d'estime de $v_z$ ; $\max(\delta,0)$ | 2026-11-23 |
| H3, $b$, $c$ | hypothèse du pilote du filet ; paires discordantes « `fbv` seul » et « A″ seul » (McNemar) | 2026-11-23 |
| $f_j$ | fraction de $T_{\max}$ utilisée par le plan de la replanification $j$ : $\min(1-\beta_j,1-\hat\delta_j)$ sous A″ (§6, papier v0.4) | 2026-11-24 |
| $\eta_j$ | marge d'accélération de poussée gagnée par la replanification $j$ sur sa référence (Prop. 1) — **collision** avec $\bar\eta$ (fraction moyenne de poussée, 12 nov.) ; le papier n'utilise que $\eta_j$ | 2026-11-24 |
| $\varphi$, $\varphi_r$ | fraction de l'autorité utilisée par la référence sur les nœuds restants (hypothèse (H3) généralisée) ; après libération | 2026-11-24 |
| $j'$, $j^+$ | replanification précédente, suivante | 2026-11-24 |
| $w_{\text{td}}$ | vitesse de descente au contact ($w=-v_z$) dans la borne d'arrêt $w_{\text{td}}^2=w_0^2-2a\,h_0$ | 2026-11-24 |
| $\bar\nu$ | seuil de libération sur le virtual control ($10^{-3}$) ; zone muette $10^{-6}\le\lVert\nu\rVert_\infty\le\bar\nu$ | 2026-11-24 |
| (L1)–(L6) (proposé) | hypothèses du Lemme 1 de P25, ex-(H1)–(H6), renommées pour ne pas se confondre avec les hypothèses de campagne H1–H3 | 2026-11-26 |
| $g_\oplus$ | gravité standard dans $c_e=I_{sp}g_\oplus$ ; $g_E=Gm/R^2$ pour Encelade ($g_0$ nu à éviter) | 2026-11-26 |
