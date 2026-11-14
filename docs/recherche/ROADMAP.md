# Feuille de route

*Réécrite le 14 nov. 2026, cycles 1–4 (journal : `journal/2026-11-14.md`). L'historique est dans les journaux.*

Sigles : CR3BP (Circular Restricted Three-Body Problem), NRHO (Near-Rectilinear Halo Orbit), SCvx (Successive Convexification), LCvx (Lossless Convexification), RTI (Real-Time Iteration), MC (Monte Carlo), TRN (Terrain-Relative Navigation), RF (lien radio lander–orbiteur : distance et vitesse radiale), DOI (désorbitation), CS (covariance steering), CC (contrainte de chance), KKT (Karush-Kuhn-Tucker), IPOPT (Interior Point OPTimizer), MPC (Model Predictive Control), RL (Reinforcement Learning), NDL (Navigation Doppler Lidar), T/W (rapport poussée/poids).

## Phase

**Exploration terminée** (11–14 nov.). `DECISION.md` est écrit. Faisabilité les 15 et 16 nov., décision d'Aug vers le 16 dans `CONSIGNES.md` (sinon, le n° 1 au run du 17), exécution jusqu'au 25, bilan le 26.

## Où on en est

| Brique | État | Où |
|---|---|---|
| Chaîne séquentielle (ciblage du périapse, freinage SCvx, $t_f$ libre par recherche 1-D) | [À CONSOLIDER] ; 215,37 kg (L2) ; ergols plats en $t_{\text{lead}}$ = 750–2500 s à arrivée fixe | `scripts/2026-11-13/cycle5/theoricien/`, `scripts/2026-11-14/cycle1/theoricien/` |
| MC de la chaîne (NRHO L2, ENCORE) | A 85 %, B 43 % ; causes séparées le 14 : seuil en connaissance à l'allumage si la TRN est tardive ; aucun levier de guidage ne corrige B ; arrivée tangente (phase terminale à ajouter) | `scripts/2026-11-14/cycle1/reviewer/` |
| Navigation pendant le vol balistique | jouets de Fisher (optique, RF, orbiteur estimé) ; information de rang 1 en $t_{\text{lead}}$ ; ×6–7 selon le déphasage orbiteur–lander | `scripts/2026-11-14/cycle1/{theoricien,terrain,veilleA}/` |
| Phase terminale (porte à 50 m, plancher de 40 m, phase verticale) | 98/100 en B + TRN 5 km avec la règle de trust region (Wilson ≥ 93 %), ~3 kg ; porte à 250 m + divert + stationnaire : 40/40, +12,6 kg ; L4 coupure à 10 m : 39/40 [À CONSOLIDER] | `scripts/2026-11-14/cycle2/reviewer/mc_term.py` |
| Trust region de la RTI adaptée à l'innovation | $\Delta_j = \max(\Delta_0, \kappa\lVert S_x^{-1}(\hat x_j-\bar x_j)\rVert_\infty)$ : pire cas RF 1/12 → 19/20 (TRN 20 km) [À CONSOLIDER] | `scripts/2026-11-14/cycle3/theoricien/regle_TR.md` |
| $J_2$ | 0,0025 ~2,2× trop petit (Q17) ; Cassini : −1,17 kg | `simulation/descent.py` |

## Les 3 candidats (`DECISION.md`)

1. **Papier d'application** : chaîne convexe séquentielle vérifiable des orbites de Boone au pôle Sud, L4 principal, ENCORE en stress, MC honnête, carte de trivialité, P18 en remarque citée. [PISTE SÉRIEUSE], **recommandé**.
2. **Budget de navigation de bout en bout (P24)** : géométrie orbiteur–lander, coupure RF, altitude de la TRN → connaissance à l'allumage → succès, sous CC. [À CREUSER] ; probablement la section « navigation et incertitude » du n° 1. Conception de mission, pas guidage.
3. **P18 en temps discret** : [À CREUSER] comme théorie pour plus tard ; à écarter pour l'IAC 2027 (pas de contre-exemple propre à $\rho'<0$, cycle 2).

## Ce qu'il faut pour un papier IAC 2027

- Phase terminale verticale et critère de surface continu (tous les échecs de A sont des passages sous la surface).
- Navigation filtrée (RF pendant le vol, TRN à $h_{\text{TRN}}$, NDL) au lieu du Gauss–Markov prescrit.
- MC non linéaire ≥ 1000 tirages, deux landers ; référence IPOPT ; $J_2$ corrigé ; critère d'arrêt KKT.

## Recommandation

**Candidat 1 avec le candidat 2 réduit en section.** Les trois tests de faisabilité ont été faits dès le 14 (cycle 2, `DECISION.md` §0bis). Faisabilité 15–16 nov., si Aug n'a pas choisi : (1) un vrai filtre (RF puis TRN) à la place de l'erreur prescrite, puis ≥ 300 tirages ; diagnostiquer les 2 échecs de fin de RTI ; frontière du saut de navigation entre 8 et 2,7 km et règle FDIR de reciblage ; dynamique de L4 ; (2) un vrai filtre RF + TRN dans le MC, ≥ 40 tirages par case de la grille $\tau \times h_{\text{TRN}}$ (Q35) ; (3) P18 discret : banc propre ($u \ge 0$, cas exacts faisables) seulement s'il reste du temps. À demander à Tomohiro : Q24, Q29, Q33 (capteurs, altitude de la TRN), Q34 (déphasage de l'orbiteur), Q36 (TRN optique ou lidar), Q37 (chute libre L4), Q38 (seuils de contact). Pas de MPC + RL : aucun contexte ne le justifie (`DECISION.md` §6).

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
