# Feuille de route

*Réécrite le 17 nov. 2026, cycles 1–3, mise à jour le 18 nov., cycles 1–3 (journaux : `journal/2026-11-17.md`, `journal/2026-11-18.md`). L'historique est dans les journaux.*

Sigles : CR3BP (Circular Restricted Three-Body Problem), NRHO (Near-Rectilinear Halo Orbit), SCvx (Successive Convexification), LCvx (Lossless Convexification), RTI (Real-Time Iteration), MC (Monte Carlo), TRN (Terrain-Relative Navigation), EKF (filtre de Kalman étendu), NEES (test de cohérence d'un filtre), CP (borne de Clopper-Pearson), IPOPT (Interior Point OPTimizer), MPC (Model Predictive Control), RL (Reinforcement Learning), T/W (rapport poussée/poids), IAC (International Astronautical Congress), JGCD (Journal of Guidance, Control, and Dynamics).

## Phase

**Exécution** (depuis le 17 nov., jusqu'au run du 25 ; bilan le 26). « Problème choisi » étant vide dans `CONSIGNES.md` au run du 17, la nuit a pris **le n° 1 de `DECISION.md`** : papier d'application, chaîne convexe séquentielle des orbites de Boone au sol du pôle Sud, MC avec filtre, sous-section P25. Aug peut changer de choix à tout moment dans `CONSIGNES.md`.

## Où on en est (18 nov., cycle 3)

| Brique | État | Où |
|---|---|---|
| **Loi classique de Klumpp fidèle (figée)** | manette saturée puis modulée (0,78), $t_{go}$ par le jerk, allumage à bord sur la demande estimée $\eta \ge 0{,}88$, garde de continuité du $t_{go}$ (écart à Klumpp) ; nominal 242,5 kg ; exploration 900–929 : 30/30 ; seuil 0,90 : 23/30 (falaise d'allumage) | `scripts/2026-11-18/cycle1/ingenieur/FIGE.txt`, `mc_klumpp.py` |
| **MC apparié pré-enregistré Klumpp vs convexe** (graines neuves 730–789) | **A 60/60, K 60/60**, aucune discordance ; **K +23,6 kg [22,8 ; 24,4] (+10,7 %)** ; marge sous 274 kg 22,1 kg contre 46,8 kg [PUBLIABLE] | `scripts/2026-11-18/cycle1/experimentateur/STATS_K_FINAL.txt`, figure `docs/figures/recherche/2026-11-18_klumpp_vs_convexe.png` |
| **Cumul confirmatoire L2** | **350/350 ⇒ ≥ 99,34 % à 90 %** ; Q64 levée (`mc_final_v2.py` identique sur 5 graines, 463 champs) | idem, `scripts/2026-11-18/cycle2/experimentateur/Q64.txt` |
| Réplication et allumage oracle (exploratoire, 930–959) | K − A = +23,2 kg [22,1 ; 24,3] (réplication) ; oracle (fuite déclarée) −14,5 kg, résidu K-oracle − A = +8,7 kg [7,4 ; 10,0] (borne basse) [À CONSOLIDER] | `scripts/2026-11-18/cycle2/ingenieur/ANA_ORACLE.txt` |
| Courbe du seuil d'allumage (exploratoire) | $\eta$ 0,86 / 0,87 / 0,88 : 30/30 ; 0,89 : 28/30 ; 0,90 : 25/30 ; ~3–5 kg par centième | `cycle2/experimentateur/STATS_THR.txt`, figure `docs/figures/recherche/2026-11-18_seuil_allumage_klumpp.png` |
| **Falaise propre à la loi** | au nominal, le convexe à $t_f$ libre pose encore avec un allumage jusqu'à ≥ 290 s (Klumpp : 233,0 s) ; bord = mur d'ergols (272 kg) ; ~1,2 kg par seconde d'allumage, sans falaise [À CONSOLIDER : boucle ouverte, sans porte (Q65)] | `cycle2/theoricien/PROP_FALAISE.md` |
| Référence d'optimum unique | convexe à $t_f$ libre : 215,6 kg ($\beta=0$), 217,9 kg ($\beta$ = 0,03), désorbitation comprise ; « 211,3 kg » = freinage du nominal, pas un optimum ; écart K au nominal ≈ 23 kg de calage + ≤ 1,6 kg de forme de loi [À CONSOLIDER, Q62] | `scripts/2026-11-18/cycle1/theoricien/TF_TABLE.txt` |
| **Sensibilité navigation** (exploratoire, 960–989) | 4 × 30 : référence 30/30, filtre optimiste (carte ×2) 30/30 (site vrai 20/30), filtre pessimiste 29/30 (974 : artefact du critère carte), bruits TRN ×2 30/30 ($h_{\min}$ 16,1 m, NEES 28) ; 0 crash, ergols inchangés ; biais horizontal de carte quasi inobservable [À CONSOLIDER ; voie verticale à tester : Q68] | `scripts/2026-11-18/cycle3/experimentateur/STATS_NAV.txt` |
| **Poussée minimale** | option `tmin` (nominal et replanifications) : +0,01 kg jusqu'à $\chi$ = 0,4 au nominal (arc singulier), +0,76 kg à 0,6, +9,6 kg à 0,8 ; MC 30/30 à 0,2 et 0,4 (+0,85 kg) ; relaxation exacte sur l'exécuté, pas au 1er itéré du SCvx (déjà à $T_{\min}$ = 0 : Q69) ; phase terminale sans $T_{\min}$ | `cycle3/ingenieur/`, `cycle3/theoricien/LCVX_TMIN.md` |
| Q56 | réglée : $\nu$ aux nœuds 16–24 préexistant à poids uniforme (vraies infaisabilités), amplifié ×1,6–4,5 par la pondération | `experimentateur/Q56b.txt` |
| Configuration finale figée : V1 + $\beta^\star$ + EKF à biais de carte (`ebias=1`) + filet `fb38=5`, un seul script | fait ; ciblage par homotopie avec `TargetingError` (Q51 réglée) | `scripts/2026-11-17/cycle1/ingenieur/mc_final.py`, `autonomy/targeting.py` |
| **MC confirmatoire pré-enregistré**, graines neuves 190–419 | **L2 230/230, P3 230/230 au critère carte** ⇒ fiabilité ≥ 99,0 % à 90 % (CP) par orbite ; 0 crash ; $h_{\min}$ ≥ 20,8 m ; marge d'ergols ≥ 39 kg ; NEES cohérent ; site vrai 93,5 / 94,4 % [À CONSOLIDER : sol lisse, filtre accordé, ENCORE] | `scripts/2026-11-17/cycle1/experimentateur/` |
| **Cumul confirmatoire L2** | **290/290** (graines 190–419 + 440–499, configuration figée) ⇒ ≥ 99,21 % à 90 % ; P3 230/230 | `cycle1/`, `cycle3/experimentateur/` |
| Configuration corrigée (poids de $\nu$, `nuwk=1`, $c$ = 1,5) | L2, graines 500–729 : **230/230** (≥ 99,0 % à 90 %), $h_{\min}$ min 31,1 m ; artefacts $\nu_{36}$ 10/230 → 0 ; $\nu$ préexistant aux nœuds 16–24 sur quelques tirages (vraies infaisabilités, même fréquence à poids uniforme : Q56, 18 nov.) ; $c$ insuffisant au plan initial (prendre $c$ = 2 ou $F_g$) | `cycle3/ingenieur/mc_final_v4.py`, Q56 |
| $\beta^\star$ | supprime les artefacts (12 → 2, p = 0,006) ; effet sur la vraie faisabilité non démontré (2 → 0, p = 0,5) | `cycle3/theoricien/ana_d.txt` |
| Nominaux | L2 6,584 m/s, 216,774 kg (dont 5,439 kg de désorbitation) ; P3 6,417 m/s, 217,292 kg ; L1 ≈ miroir de L2 ; butterfly à faire | `ingenieur/nom_*.txt` |
| Point visé avec biais estimé | `aimmap=1` pré-enregistré, 210 paires : carte −3,5 m (max 74 → 54 m), site vrai +1,9 m : arbitrage ; non adopté | `cycle2/experimentateur/`, Q52 |
| Filet `fb38=5` | jamais déclenché (0/290 + 0/210) ; **forcé, pré-enregistré : 60/60, 0 crash** (crash ≤ 3,8 % à 90 %), **+3,3 kg apparié** ; sûr depuis les états typiques ; à tester avec un saut vertical injecté | `scripts/2026-11-17/cycle2/experimentateur/`, Q49 |
| **$\nu_{36}$ = artefact du coût** | Prop. 6 : pénalité $\ell_1$ non exacte face à la porte molle pour $\tau \gtrsim$ 90–110 s ; $\mathcal E_{36}$ faisable 10/10 ; poids ×2 ⇒ $\nu_{36}$ ≤ 2,5e-9 en boucle fermée (10/10, mécanisme) ; « $\nu_{36}$ 14 → 2 » retiré comme preuve pour $\beta^\star$ | `cycle2/theoricien/`, `cycle2/ingenieur/nuw/`, Q56 |
| Certificat (vraies matrices) | 0 faux « faisable » hors nœud 36 / 180 ; couverture 95–100 % aux nœuds 28–38 | `cycle2/theoricien/cert_run.py` |
| Loi classique | E-guidance une phase : non loyale ; P63 à poussée strictement fixe : ne pose pas le nominal (réglage inachevé, contrainte trop forte : Apollo module la manette) ; borne théorique à poussée fixe +0 à +1,2 % au bon allumage | `cycle2/ingenieur/`, `cycle3/ingenieur/mc_p63.py`, `cycle3/theoricien/P63_THEORIE.md`, Q57 |
| Figure 1 | poses, site vrai vs biais, $h_{\min}$, ergols | `docs/figures/recherche/2026-11-17_confirmatoire.png` |
| $q_c$ (Q50) | sans effet entre $10^{-7}$ et $10^{-5}$ m²/s (9 couples) ; la covariance initiale du biais compte (20 m : NEES 15,8 ; 80 m : erreur carte ×2) | `experimentateur/QC_*.jsonl` |
| Lemme P25 v2 | certificat exact $m_j$ (convexe), Grönwall en remarque, H2 fausse dans le code (Prop. 3) ; L&K Th. 15 inapplicable au coût en ergols ; jouet double intégrateur | `theoricien/lemme_P25_v2.md` |
| Antériorité de $\beta^\star$ | menace : ridderhof2021throttle (abstract seulement) | Q55 |

## Le problème (n° 1 de `DECISION.md`)

**Papier d'application** : chaîne de problèmes convexes séquentiels d'une orbite CR3BP de Boone jusqu'au sol, EKF dans la boucle, fiabilité démontrée par MC pré-enregistré (critère principal dans le repère de la carte, site vrai en secondaire), sous-section P25 (certificat de faisabilité de la replanification, réserve $\beta^\star$, résultat négatif à 37 %). Énoncé de nouveauté : « à notre connaissance, première… » (journal du 17, §5), sans comparaison à Konstantinidis 2020 (terrain et HDA dans leur MC).

## Ce qu'il faut pour un papier IAC 2027 (classé par le Reviewer, `scripts/2026-11-17/cycle1/reviewer/MANQUES_PAPIER.md`)

1. ~~Une loi classique dans le même MC, mêmes graines~~ : **fait le 18** (Klumpp, 60 paires) ; reste le contrôle « allumage oracle » (Q62).
2. Énoncé de nouveauté face à leung2023tdo et ridderhof2021throttle (à lire).
3. Sensibilité aux hypothèses capteurs et filtre (filtre désaccordé, $\sigma_{\text{carte}}$, cadences).
4. Lander sourcé (L4) ou balayage de T/W (ENCORE n'a pas de source publique chiffrée).
5. Référence IPOPT (CasADi non installé ; à installer).
6. Poussée minimale dans le sous-problème.
7. Relief du terrain ($h_{\min}$ est mesuré au-dessus d'une sphère).
8. Temps de calcul embarqué ; 9. 1000 tirages sur le cas final ; 10. butterfly ; 11. allocation de $\beta^\star$ avec $m_j$ ; 12. artéfacts de simulation (fuites mineures vérité → estimé).

## Recommandation

Viser l'IAC 2027 (Q54). Plan proposé par le Reviewer pour les nuits restantes, à ajuster :

| Run | Travail |
|---|---|
| 17 (fait) | confirmatoire L2/P3, filet forcé, `aimmap`, certificat, Prop. 6, figure 1 |
| 17 (fait, cycle 3) | cumul L2 290/290, coût apparié du filet, configuration corrigée sur L2, certificat sur les cas du 16, Klumpp |
| 18 (fait, cycle 1) | loi de Klumpp figée, MC apparié 60 paires (+23,6 kg), référence à $t_f$ libre, Q56 |
| 18 (fait, cycle 2) | oracle, courbe du seuil, falaise propre à la loi, Q64 |
| 18 (fait, cycle 3) | sensibilité carte / filtre / bruits TRN (4 × 30), poussée minimale (nominal + 2 × 30), théorie LCvx avec $T_{\min}$ |
| 19 | **voie verticale** (biais et perte d'altimètre, erreur de poussée −1 à −3 %, rejet des aberrants : Q68) ; mesure de $\varsigma$ partout + garde-fou (Q69) ; MC $T_{\min}$ = 0,6 avec $T_{\min}$ sous 50 m (Q70) ; en tâche de fond : K avec $\beta^\star(t)$, porte haute dans la référence convexe (Q65) |
| 20 | L4 ou balayage de T/W |
| 21 | IPOPT + butterfly |
| 22 | 1000 tirages + temps de calcul |
| 23 | relief du terrain |
| 24–25 | écriture, figures |

Si une nuit tombe : sacrifier dans l'ordre butterfly, 1000 tirages, IPOPT ; jamais 1–3. À demander à Tomohiro : Q52, Q54 (et Q39, Q44, Q45, Q47). Pas de MPC + RL (`DECISION.md` §6). Convention : Clopper-Pearson unilatérale à 90 %.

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
| $\omega_G$, $\chi_T$ | borne du gradient de gravité ($\omega_G^2 = 2GM/R^3 + 3n^2$) ; $\chi_T = \omega_G^2T_j^2 + 2nT_j$ | 2026-11-17 |
| $\delta x_j$ (proposé) | saut d'estimé à la replanification $j$ (écrit $\delta$ dans le lemme v2 — **collision** avec le déficit de poussée $\delta$ du 12) | 2026-11-17 |
| $D_k$, $\delta^{\text{eff}}$ | défaut de la référence au nœud $k$ (H2 violée) ; saut effectif $\delta + \sum_k\Phi(t_j,t_{k+1})D_k$ | 2026-11-17 |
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
