# Carte des problèmes

Les problèmes ouverts trouvés dans les papiers récents, les retours de missions, les feuilles de route et les forums. Ils sont classés par pertinence pour notre cas : guidage convexe d'atterrissage au pôle Sud d'Encelade, depuis les orbites de Boone, avec le lander ENCORE.

Chaque nuit complète cette carte : elle ajoute des problèmes, ajoute des preuves aux problèmes existants, et en déclasse. Un problème n'entre ici qu'avec au moins une source.

## Format d'une entrée

### P<n>. Titre court
- **Énoncé** : le problème en 2 ou 3 phrases.
- **Qui y travaille** : papiers récents (lien, année), groupes.
- **Pourquoi c'est dur** : obstacle mathématique, numérique, matériel ou opérationnel.
- **Pourquoi les méthodes actuelles n'y arrivent pas** : limite observée, avec la source.
- **Preuves** : sources, chacune taguée par nature : papier (texte intégral ou abstract seulement), retour de mission, feuille de route, forum ou actu (preuve faible).
- **Pertinence pour Encelade** : 1 à 5, avec la justification.
- **Angle possible** : piste, sans solution détaillée à ce stade.
- **Statut** : `piste sérieuse` / `à creuser` / `déjà résolu` / `hors sujet`.
- **Vu le** : dates des journaux.

## Classement

Sigles de cette page : RL (Reinforcement Learning), BO (optimisation bayésienne), CBF (Control Barrier Function), FTP (Fixed Throttle Position, Apollo), LTV (Linear Time-Varying), SCvx (Successive Convexification), CS (covariance steering), TCM (Trajectory Correction Maneuver), OD (Orbit Determination), SDP (Semidefinite Programming), SOCP (Second-Order Cone Program), MC (Monte Carlo), CR3BP (Circular Restricted Three-Body Problem), RCS (Reaction Control System), MPC (Model Predictive Control), LCvx (Lossless Convexification), PIPG (Proportional-Integral Projected Gradient), HPSC (High Performance Spaceflight Computing), T/W (rapport poussée/poids), LMI (Linear Matrix Inequality), KKT (conditions de Karush-Kuhn-Tucker), CVaR (Conditional Value at Risk), WCET (Worst-Case Execution Time), EKF (Extended Kalman Filter), HDL (Hazard Detection Lidar), DPP (Disciplined Parametrized Programming, CVXPY), DQG (Dual Quaternion Guidance), STM (State Transition Matrix).

| Rang | Problème | Pertinence | Statut | Dernière mise à jour |
|---|---|---|---|---|
| 1 | **P14. Poussée maximale qui décroît de façon prévisible pendant le freinage (blow-down depuis les tampons d'ENCORE), éventuellement freinage en plusieurs tirs à impulsion bornée** | 4 | à creuser (nouveauté faible ; conditionnel à l'architecture d'ENCORE) | 2026-11-12 (cycle 2) |
| — | P11. Réserve de poussée sous panne à instant inconnu | 3 | **section** (cycle 2 : réserve uniforme suffisante par monotonie, +0,62 kg pour 2 % ; arbre de contingence déjà publié et sans gain) | 2026-11-12 (cycle 2) |
| 2 | P12. Site hors pôle (tiger stripes) : $C_{22}$, libration, cible mobile | 2–3 | à creuser (plutôt section) | 2026-11-12 (cycle 1) |
| 3 | P13. Force de panache près d'un évent actif | 2 (3 si sourcé) | à creuser (ordre de grandeur non sourcé) | 2026-11-12 (cycle 1) |
| — | P15. Guidage adaptatif à l'incertitude de gravité (GM, $J_2$, $C_{22}$) | 1 | hors sujet (gravité connue à ~1 %, estimation trop lente) | 2026-11-12 (cycle 1) |
| — | P16. MPC dont les poids sont réglés par RL / BO sur MC | 1–2 | déjà résolu sous forme générique (Guzman 2022, Sportelli 2026) ; un seul paramètre monotone chez nous | 2026-11-12 (cycle 1) |
| 5 | C1. Réserve d'ergols et instant d'arrivée $t_f(\hat x)$ par sensibilité duale du SCvx à temps final libre | 2 | **section du papier** (cycle 5 : déjà couvert par la commande optimale voisine à temps libre ; test de Taylor échoué au critère de 10 % dans le mode horaire) | 2026-11-11 (cycle 5) |
| 6 | C1′. Sensibilité non lisse du SCvx à temps libre au mur de durée minimale, avec réduction de phase en CR3BP | 2–3 | à creuser (nouveauté à vérifier en veille) | 2026-11-11 (cycle 5) |
| — | P1′ réduit. Ensemble absorbable du freinage avec $t_f$ libre | 2 | à creuser → **fermé en pratique au cycle 4** (pessimiste : +6,3 kg au pire à 3σ, coût linéaire à 0,8 kg près) | 2026-11-11 (cycle 4) |
| — | P10. $T_{\min} > 0$ ou fenêtre d'arrivée imposée | 1–2 | **fermé au cycle 4** (semi-continu = relaxation de Malyuta = notre $T_{\min}=0$ ; 150 N continu sans perte, ≤ 0,4 kg avec $t_f$ libre ; fenêtres d'arrivée en heures) | 2026-11-11 (cycle 4) |
| 7 | P1(c). Calendrier d'OD optique et TCM du vol balistique (visibilité, biais de carte, éclipses de Saturne ~2052–2057) | 2–3 | à creuser (affaibli) | 2026-11-11 (cycle 4) |
| — | P1(b). $t_c$, $t_b$ et TCM choisis ensemble | 2 | absorbé ($t_f$ libre suffit) | 2026-11-11 (cycle 3) |
| 8 | P5. Guidage qui crée de l'observabilité | 2–3 | à creuser | 2026-11-11 |
| — | P3. Budget de calcul par phase | 4 | résultat de section | 2026-11-11 (cycle 2) |
| — | P4. Critère d'arrêt du SCvx | 3 | réglé en pratique (cycle 3 : critère du Théoricien, écarts ≤ 0,02 kg) ; à intégrer au code | 2026-11-11 (cycle 3) |
| — | Falaise du freinage (+25 kg à +20 km) | — | **résultat de section** : erreur d'horaire absorbée par $t_f$ libre | 2026-11-11 (cycle 3) |
| — | P1 d'origine (ergols ≤ 274 kg en probabilité) | 2 | hors sujet (inactive ; à $t_b$ = 1800 s le freinage consomme au plus 248 kg) | 2026-11-11 (cycle 3) |
| — | P2 générique (tube robuste du freinage) | 2 | déjà résolu (Kamath et al. 2025) | 2026-11-11 (cycle 2) |
| — | P6. Solveur conique rapide / GPU / FPGA | 2 | déjà résolu | 2026-11-11 |
| — | P7. Warm start appris | 1 | déjà résolu | 2026-11-11 |
| — | P8. Divert terminal avec atteignabilité | 2 | déjà résolu | 2026-11-11 (cycle 2) |
| — | P9. Simple précision impossible sur l'arc | — | hors sujet (réfuté) | 2026-11-11 |

**Bilan du 12 nov. (cycle 2)** : P11 tombe en section (panne en échelon détectée : réserve uniforme $\beta \approx \bar\delta$ suffit par monotonie, +0,62 kg pour 2 % ; l'arbre de contingence ne gagne que 0,12 kg, perd la garantie entre branches et existe déjà, Padmanabhan et al. 2025). P14 monte en tête : une baisse prévisible de 20 % de $T_{\max}$ sur le freinage le rend infaisable à $t_b$ = 1800 s et coûte +11,3 kg avec +150 s.

**Bilan du 12 nov. (cycle 1, angle « incertitude de modèle »)** : la gravité ne pose pas de problème (P15) ; un déficit de poussée **découvert en cours de freinage** en pose un, car le profil optimal finit par 21 min à poussée maximale : −1 % découvert à mi-freinage coûte +28 kg avec 300 s de plus, −3 % est irrattrapable quel que soit $t_f$ (journal 2026-11-12). Le $J_2$ du code (0,0025, Table I de Boone) est ~2,2 fois trop petit (Cassini : $5{,}56\cdot10^{-3}$) : correction de modèle, `QUESTIONS.md` Q17.

**Bilan de la nuit (cycle 4)** : aucun problème « piste sérieuse ». Les tests ont dissous successivement P1 (contrainte inactive), P1′ (falaise = horaire imposé) et P10 ($T_{\min}$). La difficulté de notre cas vient surtout du T/W de 1,47, dont les paramètres (3 t, 500 N, 370 s, 274 kg) n'ont **aucune source publique** (Veille B : seulement `simulation/descent.py:31-35`). Cycle 5 : à T/W 2,95 (nominal réoptimisé), 193,7 kg et $\Delta v$ 242 m/s contre 217,3 kg et 273 m/s à 1,47 ; le gain sature vers T/W ≈ 3 ; la falaise à $t_f$ fixé **s'aggrave** (l'optimum colle au mur de durée minimale), seul $t_f$ libre la supprime à tout T/W. 1,47 est plus bas que tous les landers publiés (1,8–3,3 ; Orbilander 2,6 pour ~3 t).

**Préalable à tout classement (cycle 3)** : trois choix de cadre changent l'enjeu : la masse du lander (ENCORE ≈ 3 t, 500 N, T/W 1,47 ; ou lander L4 de l'étude CDF de l'ESA ≈ 800 kg, T/W ~4× plus grand), $T_{\min}$ (0 ou 150 N, `simulation/descent.py:38`), et une éventuelle fenêtre imposée sur l'heure d'arrivée. Voir `QUESTIONS.md` Q14, Q15.

## Problèmes

### P11. Réserve de poussée et faisabilité récursive du freinage à T/W faible sous dégradation de poussée (12 nov., cycle 1)
- **Énoncé** : à T/W 1,47, le freinage optimal en ergols finit par un arc saturé (28 intervalles de 45 s à 500 N jusqu'à $t_f$ sur la NRHO L2) ; une baisse de poussée qui apparaît pendant cet arc est irrattrapable, même connue exactement et avec $t_f$ libre. Choisir la réserve de poussée $\beta(t)$ (contrainte $\lVert T\rVert \le (1-\beta(t))T_{\max}$ dans le nominal) ou un arbre de contingence convexe (branches de panne aux instants $\tau_k$, commandes communes avant $\tau_k$) qui garantit la faisabilité récursive pour une dégradation $\delta \le \bar\delta$ à instant inconnu, au moindre coût en ergols.
- **Qui y travaille** : en ingénierie, Apollo (marge par biais de trajectoire avant le high gate : Moore & McSwain 1967, NTRS 19700026566, lu en entier ; NASA TN D-6846, via WebFetch) et Chang'e-3 (estimation en vol de poussée et Isp par moindres carrés récursifs, Zhang et al. 2014, §3.1, via WebFetch). En méthode, antériorités partielles : Tao et al. 2026 (arXiv:2603.00283, lu en entier : MPC adaptatif qui suppose une autorité suffisante, Hyp. 3) ; Quartullo et al. 2026 (arXiv:2510.26712, lu en entier : MPC robuste à incertitude multiplicative, LTI, bornes en boîte, désalignement seulement, cible élargie) ; Iskender & Ling 2026 (arXiv:2608.27659, lu en entier : terme de masse multiplicatif désactivé, §2) ; Leeman et al. 2025 (arXiv:2509.18760, lu en entier : garanties abandonnées dans l'exemple fusée, §VI-B). Menace non lue : Donovan & McMahon, AAS-26-165 (DRO de Wasserstein pour la descente propulsée).
- **Pourquoi c'est dur** : conflit direct entre optimalité en ergols (marge nulle sur l'arc final) et faisabilité récursive (marge positive sur tout l'horizon) ; l'incertitude multiplicative rend la paramétrisation par retour de perturbation bilinéaire ; un tube isotrope est trop prudent (erreur de rang 1 alignée avec la poussée).
- **Mesures** (journal 2026-11-12, scripts du Théoricien) : déficit connu à $t_c$ : −3 % pour +0,2 kg (le coast sert de marge, limite entre 6 et 10 %) ; à $t_c$ + 450 s : −3 % rattrapé avec $\Delta t_f$ = +60 s (+3,2 kg) ; à $t_c$ + 900 s : −1 % rattrapé seulement avec +300 s (+27,9 kg), −3 % jamais (3,7 km à +300 s). Réserve uniforme $\beta$ = 4 % : +2,43 kg, protège contre −2 % à 450 s mais seulement −1 % à 900 s.
- **Preuves** : mesures sur notre code ; retour de mission SLIM (communiqué JAXA du 25 janv. 2024 : perte de poussée d'un moteur, descente poursuivie, renversement) ; doc d'agence Apollo (lu en entier) ; dispersions du DPS d'Apollo +1/−2 % (même note) ; papiers ci-dessus.
- **Pertinence pour Encelade** : 4. C'est un objet propre au T/W faible ; le moteur H2/O2 d'ENCORE n'a pas d'héritage de vol [SUPPOSÉ] ; un panache (P13) serait un déficit tardif d'origine externe.
- **Angle possible** : comparer, pour une même tolérance $\bar\delta(\tau)$, marge uniforme / profil $\beta(t)$ / arbre de contingence LCvx à 2–3 branches ; vérifier que chaque branche reste sans perte avec un préfixe imposé. Le RL n'a sa place que si le réglage devient multidimensionnel et non monotone.
- **Objections** : Apollo et Chang'e-3 ont réglé la marge à la main sans difficulté rapportée (Terrain) ; si la dispersion réelle est ≤ 3 % et sans panne en vol, la marge implicite du nominal suffit. Il faut un scénario de défaut d'ENCORE (nombre de moteurs, modulation, alimentation).
- **Statut** : `à creuser`. **Vu le** : 2026-11-12 (cycle 1).
- **Cycle 2 (déclassé en section)** : (i) panne en échelon à $\tau$, détectée aussitôt : par monotonie, un plan à $(1-\bar\delta)T_{\max}$ reste exécutable à tout $\tau$ ; mesuré en CR3BP (freinage seul, référence 218,83 kg) : $\beta$ = 2,2 % protège $\bar\delta$ = 2 % à tous les $\tau$ de la grille pour +0,62 kg ; coûts +0,55 / +0,95 / +1,80 kg à 2 / 3 / 4 % ; (ii) arbre à 9 branches : +0,50 kg, ratés de 8 à 218 m entre les branches ; profil $\beta(t)$ retardé : aucun gain ; (iii) l'arbre à préfixe partagé est déjà publié (Padmanabhan, Aspeel, Ozay, Ornik, IEEE L-CSS 2025, arXiv:2505.13105, lu en entier), sans bornes de commande ; (iv) le « −1 % à mi-freinage » du cycle 1 était un biais non détecté depuis $t_c$ (détection, pas marge) ; (v) les pannes réelles sont tout-ou-rien (SLIM −50 %, Beresheet −100 %), irrattrapables à T/W 1,47. **Statut** : section ; ne rouvre que pour la perte d'un moteur sur $N$.

### P12. Site hors pôle : $C_{22}$, libration et cible mobile (12 nov., cycle 1)
- **Énoncé** : notre site au pôle Sud exact (`simulation/descent.py:50`) annule par construction l'accélération de $C_{22}$ au site et le déplacement dû à la libration ; un site scientifique dans les tiger stripes, à 5–20° du pôle, les fait revenir : $10^{-4}$ à $3\cdot10^{-4}$ m/s² de $C_{22}$, cible qui bouge de 35 à 140 m sur 32,9 h (libration $0{,}091 \pm 0{,}009$°, Bagheri et al., arXiv:2505.14743, Table 1).
- **Preuves** : Bagheri et al. (lu en entier) ; calculs de la Veille B [SUPPOSÉ : analytiques] ; $C_{22}$ seul donne 566 m en boucle ouverte même au pôle, car l'approche part de 199 km (Théoricien).
- **Objection** : rattrapé par re-résolution (Reviewer) ; la libration est déterministe. **Pertinence** : 2–3. **Statut** : `à creuser`, plutôt section. **Vu le** : 2026-11-12.

### P13. Force de panache près d'un évent actif (12 nov., cycle 1)
- **Énoncé** : si l'exigence est d'atterrir à 5–50 m d'un évent (Konstantinidis & Förstner, JGCD 2020, doi:10.2514/1.G004760, §I, lu à ~94 % via WebFetch), la pression dynamique du jet pourrait valoir ~1–10 % de $T_{\max}$ à 30–100 m [SUPPOSÉ : débit par jet et vitesse non sourcés].
- **Pourquoi ça compte** : ce serait un déficit d'impulsion tardif, le pire cas de P11. **Pertinence** : 2 (3 si sourcé). **Statut** : `à creuser`. **Vu le** : 2026-11-12.

### P14. Poussée maximale décroissante prévisible : moteur en blow-down, tampons d'ENCORE (12 nov., cycles 1–2)
- **Énoncé** : si H2/O2 sont alimentés sans régulation de pression, $T_{\max}$ baisse pendant le freinage ; avec $T_{\max} = c(m-m_{\text{dry}})$, la borne $\sigma \le c(1-m_{\text{dry}}e^{-z})$ est convexe en $z = \ln m$ sans approximation de Taylor (Reviewer, vérifié). Reste à savoir si la relaxation LCvx reste sans perte avec une borne dépendant de l'état (Carson, Açıkmeşe, Blackmore, ACC 2011 : bornes constantes).
- **Objection** : dans un vrai blow-down, la pression suit la détente du gaz d'ullage, pas la masse restante (Veille B) ; tout dépend du design ENCORE (riegelsberger2026iacC4). **Pertinence** : 2. **Statut** : `à creuser`. **Vu le** : 2026-11-12.
- **Cycle 2 (monte en tête)** : (i) preuves : ENCORE remplit des « high-pressure buffer tanks » avant chaque tir et « The tank capacity caps each burn » (page d'O. Elsherbiny, preuve faible) ; cause racine de SLIM rapportée comme une baisse de pression d'alimentation en fin de descente (briefing JAXA du 26 déc. 2024 via mynavi, preuve faible, document source à trouver) ; architecture d'électrolyse typique en blow-down (EUCASS2023-645, §3.1). (ii) Mesures (Théoricien, CR3BP, freinage seul, $T_{\max}(m) = 500(1-k(m_0-m)/274)$) : $k$ = 0,2 → infaisable à $t_b$ = 1800 s (raté 1,14 km), 230,17 kg (+11,3 kg) à $t_b$ = 1950 s, saturé 90 % ; $k$ = 0,4 → infaisable à 1950 s ; relaxation sans perte à $5\cdot10^{-4}$ près ; jouet du Reviewer : 17 % de baisse → +11,9 kg, +180 s. (iii) Convexité exacte en $z$ si et seulement si $T_{\max}$ extrapolé à $m = 0$ est négatif (baisse ≥ ~11 %) ; sinon Taylor habituelle ; preuve sans perte pour une borne dépendant de la masse non trouvée dans la littérature. (iv) Variante (b) du Terrain : freinage en plusieurs tirs à impulsion bornée (stocker 217 kg de gaz demande ~8 m³ à 50 bar) ; la recharge pendant la descente est exclue par l'énergie (~290 kW, Reviewer). **Pertinence** : 4. **Statut** : `à creuser`, conditionnel à l'architecture d'ENCORE (`QUESTIONS.md` Q20). **Angle** : planifier la baisse prévisible, protéger la dispersion autour d'elle par une réserve $\beta$ (P11) ; si plusieurs tampons, guidage multi-tirs à impulsion bornée en CR3BP.

### P15. Guidage adaptatif à l'incertitude de gravité — `hors sujet`
- GM connu à $1{,}2\cdot10^{-5}$ (SAT441) ; $J_2$, $C_{22}$ à ~0,7–1 % (Park 2024 via Bagheri, Table 1) ; résidu ~$10^{-5}$ m/s² au pôle, ~20 m sur le freinage ; estimation en ligne en heures (Sanchez et al., JGCD 2022, Table 12). Arenas-Uribe et al. (ACC 2026, arXiv:2510.05895, lu en entier : CBF + observateur, T/W très grand) ne s'applique pas. Vu le 2026-11-12.

### P16. MPC réglé par RL / BO — `déjà résolu` (générique)
- Guzman et al. 2022 (arXiv:2203.00551, lu en entier : BO règle le MPC et la loi des paramètres), Sportelli et al. 2026 (arXiv:2607.16630 : CEM sur 1000 MC, rendez-vous), Zarrouki et al. 2026 (arXiv:2609.01061, lu en entier : PPO guidé par gradients, sans garantie). Chez nous, le seul réglage qui compte est une marge monotone (~0,6 kg par % mesuré) : une bissection suffit. Ne revient que si le réglage devient multidimensionnel et non monotone (profil $\beta(t)$, règle d'extension de $t_f$, calcul tronqué). Vu le 2026-11-12.

### C1. Réserve d'ergols et instant d'arrivée choisis à bord par sensibilité duale (cycle 4)
- **Énoncé** : à partir du SCvx de freinage à temps final libre, tirer de la sensibilité (multiplicateurs, costate $\lambda(t_c)$, dérivées en $t_f$) une loi $t_f(\hat x)$ et une réserve d'ergols $J^* + z_{1-\varepsilon}\sqrt{g^\top P g}$ certifiée, y compris là où la structure de la solution change (mur de $t_f$, arc nul ↔ arc à $T_{\min}$) ; balayer T/W.
- **Preuves** : gradient dual = pente mesurée à 1 % près à l'optimum en $t_f$ (0,4545 contre 0,4502 kg/km), mais facteur 10 à $t_f$ fixé et courbure forte (Théoricien, cycle 4) ; coût quasi linéaire en la dispersion avec $t_f$ libre (Reviewer, 71 rejeux) ; le meilleur $\Delta t_f$ varie de −125 à +50 s selon la dispersion, le choisir à bord vaut 2–4 kg.
- **Pourquoi ce n'est pas encore une piste sérieuse** : la sensibilité au premier ordre est classique (commande optimale voisine à temps final libre, Bryson & Ho ; sensibilités par instants de commutation [SUPPOSÉ : de mémoire]) ; Apollo P63 recalculait déjà l'allumage à bord (Klumpp, lu en partie) ; avec ~50 kg de marge contre +6 kg à 3σ pessimiste, la réserve n'est jamais active à T/W 1,47. Ne reste ouvert que la certification du terme d'ordre deux dans le cas non lisse.
- **Pertinence** : 3. **Statut** : `à creuser`. **Vu le** : 2026-11-11 (cycle 4).
- **Cycle 5 (déclassé en section)** : (i) antériorités : commande optimale voisine à temps libre (Pontani & Celani, Acta Astronautica 2020, lu via WebFetch), rétroaction sur les instants de commutation (Chen 2016, arXiv:1511.07086, abstract ; Chen & Tang, AST 2018, abstract), homotopie d'ensemble actif en temps discret à partir des multiplicateurs KKT (Vahidi-Moghaddam et al. 2023, arXiv:2306.04830, lu en entier), désensibilisation de la descente propulsée à $t_f$ libre avec réserve par MC (Robbiani et al., JGCD 2025, lu via WebFetch) ; (ii) test du Reviewer (22 SCvx avec duaux) : Taylor d'ordre 2 sur l'enveloppe en $t_f$ prédit le surcoût à ≤ 2,1 kg près dans le plan orthogonal au flot, mais ≤ 10 % seulement dans 3 cas sur 12 ; le 1er ordre se trompe de 94 % sur une erreur de vitesse ; **dans le mode horaire (direction du pire cas 3σ, 97 % le long du flot, 241 s de retard), l'ordre 2 est faux de signe** ($\delta t_f^* \approx \pm 250$ s hors du domaine quadratique ; mur raide d'un côté, plateau de l'autre). Pire cas 3σ pessimiste mesuré : +6,86 kg à $\Delta t_f$ = +250 s (1er ordre : 8,59 kg) ; à $t_f$ fixé, 1,5σ horaire coûte déjà +50 kg et 3σ vide les 274 kg. Le livrable opérationnel est la loi $t_f(\hat x)$, pas la réserve.
- **Statut (cycle 5)** : section du papier. Le créneau restant (C1′, sensibilité non lisse au mur avec réduction de phase) est à vérifier en veille.

### P1′. Ensemble d'entrée absorbable par le freinage, et corrections du vol balistique qui y amènent l'état (cycle 2)
- **Énoncé** : (i) calculer l'ensemble $\mathcal A$ des états à $t_c$ depuis lesquels le freinage à T/W 1,47 (CR3BP, ~30 min) atteint le site avec ergols ≤ 274 kg, éventuellement en boucle fermée sous erreur de navigation ($\mathcal A_\lambda$) ; (ii) concevoir les TCM et le calendrier d'OD du vol balistique pour que $P(x(t_c)\in\mathcal A) \ge 1-\varepsilon$, sur l'état estimé. La nouveauté est le **couplage** ; ni « optimiser les TCM » ni « tube robuste du freinage » ne sont nouveaux seuls.
- **Qui y travaille** :
  - CS vers une cible de covariance **donnée** : Oguri & Lantoine 2026 (arXiv:2602.18416, lu en entier ; $\mathrm{Cov}[x_N]\preceq P_f$ éq. 14b/33b, $P_f$ fixé éq. 60 ; pas de masse §2, pas d'ergols en probabilité §4.3, temps fixe §4.1) ; Kong et al. 2026 (arXiv:2607.21086, lu en entier ; képlérien plan, le CS seul sous-estime la violation d'un facteur ~2, §IV).
  - Placement des TCM : Woffinden & Barton (AAS 23-364, NTRS 20220019162, lu en partie ; LinCov + algorithme génétique, seuils 3σ scalaires, NRHO, sans phase aval).
  - Calcul d'ensembles d'entrée : Kamath, Vinod, Elango, Di Cairano, Weiss 2025 (arXiv:2512.07043, lu en entier ; tube par zonotopes contraints, lunaire, T/W ≈ 2,7, 20 pas) ; Chung, Echigo, Açıkmeşe 2025 (arXiv:2503.11862, abstract : points d'allumage atteignables par SCP répétée) ; Tomita 2026 (abstract).
  - Analyse (pas conception) NRHO → sol lunaire : Woffinden 2022 (NTRS 20210026438, lu en entier) : **aucune TCM, aucun DSN, aucun star tracker** sur les 56 min entre désorbitation et allumage (Table 1).
- **Pourquoi c'est dur** : la sensibilité du freinage est **non linéaire et asymétrique** au-delà de ~5 km (rejeu SCvx sur l'axe principal : ±0,2 kg à ±1 km, −0,7/+1,0 kg à ±5 km, +25,1 / +5,2 kg à ±20 km ; gradient dual 0,43 kg/km et 0,75 kg/(m/s) valable jusqu'à ~5 km) ; $\mathcal A$ n'est pas un ellipsoïde ; covariance pleine mal conditionnée (forme Cholesky : $\mathrm{cond}(L)=\sqrt{\mathrm{cond}(P)}$).
- **Mesures de la nuit** (Théoricien, arc NRHO L2 corrigé, $N_s=16$, MC linéaire de 20 000 tirages) :

| Navigation (1σ/axe) et exécution | Sans TCM : 3σ à $t_c$ | 3 TCM (0,39 / 2,9 / 5,4 h), OD bruitée : 3σ, $\Delta V_{99}$ | 1 TCM tardive : 3σ, $\Delta V_{99}$ |
|---|---|---|---|
| optimiste : 50 m, 1 cm/s, $\sigma_1$ = 1 mm/s | 2,0 km | ~0,2 km, 0,46 m/s | — |
| **nominal** (Terrain) : 1 km, 1 cm/s ; Gates 0,5 %, 0,5°, $\sigma_1$ = 3,5 mm/s ; OD 1 km → 200 m | **17,3 km** | 0,75 km, 3,2 m/s | 3,8 km, 11,5 m/s |
| pessimiste : 3 km, 3 cm/s, $\sigma_1$ = 2,7 cm/s ; OD → 600 m | **52 km** | 2,2 km, 9,7 m/s | 11,4 km, 34,5 m/s |

  Sans TCM, la dispersion entre dans la zone non linéaire dès le nominal ; avec un mauvais calendrier (1 TCM tardive, pessimiste), ~30 kg de TCM plus un freinage hors zone linéaire. Le plancher de dispersion est fixé par l'OD juste avant $t_c$.
- **Preuves** : papiers lus en entier (Oguri & Lantoine, Kamath, Woffinden 2022, Kong) ; mesures de la nuit ; Philae (Muñoz et al., ISSFD 2015), Deep Impact (3 TCM autonomes à E−90/−35/−12,5 min, planches JPL 2005) ; niveaux de navigation : Newman et al. AAS 21-345 (NTRS 20220000182), Woffinden & Barton, Cassini (Boone et al., ISSFD 2017).
- **Pertinence pour Encelade** : 5. **Condition** : l'hypothèse de navigation. Si l'OD réelle est ≤ 500 m, l'état reste dans la zone linéaire et le couplage n'a presque pas d'enjeu (`QUESTIONS.md` Q8).
- **Angle possible** : $\mathcal A$ par fonctions support non linéaires (SCvx de freinage avec $x_c$ libre, maximiser $\eta^\top x_c$ sous ergols ≤ 274 kg ; analogue CR3BP d'Eren, Dueri & Açıkmeşe 2015 et de Chung 2025), représenté en polytope $\{a_i^\top x \le b_i\}$ ; contrainte de chance par face, $a_i^\top\bar\mu_c + \Phi_{\mathcal N}^{-1}(1-\varepsilon_i)\lVert a_i^\top P_c^{1/2}\rVert_2 \le b_i$ (cône du second ordre en Cholesky, Oguri Remarque 1), sur l'état estimé ; tube LTV à la Kamath seulement dans la zone linéaire. Diagnostiquer d'abord la falaise (est-ce un artefact de $t_c$, $t_b$ fixés ?).
- **Statut (cycle 2)** : `piste sérieuse` sous condition ; menaces de nouveauté encore en abstract : Tomita 2026, Martinelli 2026, Chung 2025.
- **Cycle 3 (mise à jour décisive)** :
  - **La falaise est un artefact de l'instant d'arrivée $t_f$ fixé** (Reviewer, 61 rejeux SCvx de freinage, même critère d'arrêt ; recoupé par le Théoricien). L'axe principal de la dispersion à $t_c$ est à 97,7 % le long de la trajectoire ($\cos = -0{,}977$, $\lvert v_c\rvert$ = 208 m/s) : « +20 km » est surtout un retard de ~94 s. À +20 km : 241,47 kg avec $t_f$ fixé, **216,87 kg** avec $t_f$ retardé de 94 s, contre 216,10 kg au nominal (+0,8 kg). À $t_f$ fixé, la cause immédiate est la saturation (arc nul qui disparaît, poussée saturée 95–100 %, approche rasante ; Théoricien, 33 rejeux, carte 2-D, aucun minimum local).
  - **Pas de falaise transverse** avec $t_f$ libre (Théoricien, 55 rejeux, deux directions orthogonales au flot, ±20 km) : surcoût ≤ +6,5 kg, courbe lisse, arc nul toujours présent.
  - **À $t_b$ = 1800 s, le freinage consomme au plus $T_{\max} t_b/(g_\oplus I_{sp})$ = 248,0 kg** : le budget de 274 kg ne contraint jamais $\mathcal A$, dont la frontière est une frontière de faisabilité (durée minimale de freinage).
  - **Navigation** : l'ESA vise un atterrissage à partir de mi-2054, site éclairé, après ~2,7 ans de reconnaissance (rapport du comité d'experts L4, §4.2, §4.3.2.2, lu via WebFetch) ; navigation optique à bord par amers : ~50–300 m (1σ) à $t_c$ (borne de Fisher de Veille B sur notre arc, plancher fixé par le biais de carte ; OSIRIS-REx : 2,1 m / 2,9 mm/s en 3σ au Checkpoint, Berry et al. 2020, Tab. 3). Cas de base proposé : 300 m ; dégradé : 1,5 km (DSN + vol inertiel, Lugo et al. 2022 : 4,2 km au 99e centile à l'allumage, 80,2 % de succès).
  - **Antériorités** : un ensemble commandable à temps final libre a déjà volé (Kumar et al. 2026, Chandrayaan-3, arXiv:2605.29412, lu en entier : échantillonnage + frontière par SVM, bissection sur le temps restant) ; Chung 2025 (lu en entier) calcule une enveloppe de points d'allumage entre deux états fixés, sans garantie (§III) ; Babapour & Taheri 2026 (lu en entier) : CS avec masse, cible de covariance donnée.
  - **Conséquence** : sur l'axe dominant, P1′(i) se réduit à « temps final libre » (classique) ; la section transverse est presque linéaire, donc la contrainte de chance est linéaire et déjà couverte (Oguri & Lantoine, Remarque 1). Ce qui peut survivre : une politique $t_f(\hat x)$ intégrée au CS, ne corriger que la section transverse (gain de $\Delta V_{99}$ à mesurer), et les cas $T_{\min} > 0$ ou fenêtre d'arrivée imposée (P10).
- **Statut (cycle 3)** : `à creuser`, conditionnel ; n'est plus une piste sérieuse sous sa forme du cycle 2.
- **Cycle 4 (fermé en pratique)** : cas pessimiste (3 km, 3 cm/s) avec grille fine sur $t_f$ (pas de 25 s ; Reviewer, 71 rejeux, tous faisables) : surcoût maximal à 3σ +6,3 kg (transverse ±14 km), +4,4 kg pour une erreur de vitesse seule de 20 m/s ; partie paire (non linéaire) ≤ 0,8–2,5 kg. Meilleur nominal corrigé : 214,73 kg à $\Delta t_f$ = −50 s (et non 216,10 kg). Gradient dual du SOCP de freinage = pente mesurée à 1 % près **à l'optimum en $t_f$** (0,4545 contre 0,4502 kg/km), mais il varie d'un facteur 10 à $t_f$ fixé (Théoricien). Marge d'environ 50 kg sur le budget. → reste C1 (classement).
- **Vu le** : 2026-11-11 (cycles 1 et 2).

### P10. Freinage avec $T_{\min} > 0$ ou fenêtre d'arrivée imposée (cycle 3)
- **Énoncé** : avec $T_{\min}$ = 0, l'arc nul (~10 % des nœuds) absorbe l'avance et avancer l'allumage est gratuit ; avec $T_{\min}$ = 150 N (valeur par défaut de `simulation/descent.py:38`) ou une fenêtre d'arrivée imposée (éclairage, relais, passage dans les panaches, `QUESTIONS.md` Q15), le choix de l'instant d'allumage et l'ensemble absorbable redeviennent non triviaux.
- **Preuves** : profil bang – arc nul – bang du nominal ; rejeux du Reviewer (à $t_f$ constant, la fraction d'arc nul passe de 3 % à 23 % quand on avance l'allumage de 450 s) ; LCvx à commandes semi-continues (Malyuta & Açıkmeşe, arXiv:1911.09013, abstract).
- **Pertinence** : 3. **Risque** : LCvx avec poussée minimale et allumage libre est classique [SUPPOSÉ : de mémoire].
- **Première expérience** : relancer les rejeux de freinage avec $T_{\min}$ = 150 N (~30 runs).
- **Cycle 4 (fermé)** : (i) pour un moteur rallumable, l'ensemble $\{0\}\cup[T_{\min},T_{\max}]$ a pour relaxation de Malyuta & Açıkmeşe (arXiv:1911.09013, lu en entier ; un seul moteur, $M=K=1$) exactement $0\le\sigma\le T_{\max}$ : nos runs à $T_{\min}=0$ sont déjà ce problème, sans perte a posteriori sauf 2 nœuds de bord (76 et 87 N) ; (ii) moteur non coupable à 150 N (Théoricien, 61 rejeux) : faisable, sans perte nœud par nœud ($\max(\sigma-\lVert u\rVert)/\sigma \le 10^{-4}$), l'arc nul devient un arc à 150 N, surcoût ≤ 0,4 kg avec $t_f$ libre (jusqu'à 4,6 kg à $t_f$ fixé et allumage au plus tôt), l'allumage ne pèse que ≤ 2 kg ; l'échec de Choi & Kim (arXiv:2310.00397, lu en entier, $t_f < t_f^*$) n'est pas reproduit ; (iii) fenêtres d'arrivée réelles en heures, pas en minutes (Apollo, Chang'e 3, Orbilander ; Terrain). Effet secondaire trouvé : la fonction de mérite du SCvx doit inclure la violation de $T_{\min}$, sinon il se bloque au démarrage.
- **Statut** : `déjà résolu` / sans enjeu. **Vu le** : 2026-11-11 (cycles 3 et 4).

### P1. (version du cycle 1, remplacée par P1′)
- **Énoncé** : entre la désorbitation à l'apoapse et le début du freinage, ~5,7 h de vol balistique en CR3BP amplifient toute erreur (1 cm/s → ~606 m au début du freinage). Placer 1 à 3 TCM à bord, sous navigation (OD), pour que la dispersion à l'entrée du freinage reste dans ce que le freinage à T/W 1,47 peut absorber, avec les ergols totaux ≤ 274 kg tenus en probabilité.
- **Qui y travaille** : Oguri & Lantoine (arXiv:2602.18416, 2026 ; OD + commande en boucle fermée, métrique $\Delta V_{99}$, forme par blocs de Cholesky, transfert interplanétaire) ; Martinelli et al. (JGCD 2026, DOI 10.2514/1.G009049, LUMIO, résumé seulement) ; Ridderhof & Tsiotras (CS en descente propulsée martienne, résumé seulement) ; Kumagai & Oguri 2025 (NRHO → halo). Ensemble atteignable de points d'allumage : Chung, Echigo, Açıkmeşe (arXiv:2503.11862, abstract).
- **Pourquoi c'est dur** : $\mathrm{cond}(\Phi) = 3{,}67\cdot10^9$ sur l'arc, donc $\mathrm{cond}(\Phi P_0 \Phi^\top)$ jusqu'à ~$10^{19}$ : une LMI sur la covariance pleine est singulière même en double précision ; il faut $N_s \ge 8$ segments (cond par segment ≤ $1{,}1\cdot10^7$) ou la forme Cholesky. Un SDP coûte ~30× le SOCP nominal.
- **Pourquoi les méthodes actuelles n'y arrivent pas** : appliquées aux transferts (poussée faible, nœuds espacés de jours) ; aucune ne couple la dispersion d'entrée à la faisabilité d'un freinage jusqu'au sol (recherche non exhaustive).
- **Preuves** :
  - mesures de la nuit : gaussianité de la dispersion jusqu'à $\sigma_{\delta v} \approx 1$ m/s (écart de covariance 2,7–2,9 %, 2000 tirages CR3BP), cassée à 3 m/s (17,5 %) ; cond par segment ($N_s$ = 1, 2, 4, 8, 16 : $3{,}7\cdot10^9$ → $2{,}0\cdot10^6$) [scripts du Théoricien, journal 2026-11-11] ;
  - retour de mission : Philae (2014), 7 h de balistique sans correction, 118 m d'écart à la cible (Muñoz et al., ISSFD 2015) ; OSIRIS-REx TAG (2020), manœuvres Checkpoint/Matchpoint recalculées à bord (Berry et al., AAS 20-088, NTRS 20200000774, Table 6) ;
  - délai lumière Terre–Saturne 67–92 min aller (calcul) ;
  - papier, lu partiellement : Oguri & Lantoine 2026, §1.
- **Pertinence pour Encelade** : 5. C'est la phase propre au cas (aucun équivalent lunaire), et le terrain « incertitude » d'Aug.
- **Angle possible** : SDP segmenté autour du nominal SCvx ; cible terminale = ensemble de faisabilité du freinage ; contrainte d'ergols en probabilité. Attention : le nominal consomme déjà 278–306 m/s sur les 347 m/s d'un plein, il ne reste que ~41–70 m/s pour corrections et dispersion. Une TCM de 1 cm/s = 0,06 s à 500 N : RCS nécessaire.
- **Statut** : remplacé par P1′ au cycle 2. Le Théoricien a montré que la contrainte « ergols ≤ 274 kg en probabilité » n'est jamais active (TCM + dispersion ≈ 1–12 kg sur ~54 kg de marge) et qu'une TCM précoce par ciblage linéaire suffit aux niveaux optimistes ; le SDP de covariance (objectif en énergie) ne fait pas mieux.
- **Vu le** : 2026-11-11.

### P2. Boucle fermée pendant le freinage, marge de poussée faible
- **Énoncé** : suivre le nominal pendant ~30 min de freinage sous erreur de navigation, en tenant les contraintes terminales ; à T/W 1,47, resserrer les contraintes (tube, marges en probabilité) peut rendre le problème infaisable.
- **Qui y travaille** : SPLICE/NASA, Doll et al. 2024 (DQG, SCvx 6-DoF, NTRS 20230016186).
- **Pourquoi c'est dur** : marge de poussée faible ; bornes en probabilité conservatrices (Boole 2,1× trop prudent en probabilité, ellipsoïde 40× sur un cas jouet de 40 contraintes corrélées, mesure du Théoricien).
- **Pourquoi les méthodes actuelles n'y arrivent pas** : Doll 2024 §VI.C : 0 % de violation sur le plan, mais 25 % (vitesse verticale) et 48,2 % (tilt) sur l'état vrai, faute de suivi et de marges ; les auteurs recommandent de durcir les contraintes, sans méthode.
- **Preuves** : papier lu en entier (Doll 2024) ; navigation qui limite la précision terminale (Ward et al. 2024, §V–VI, lu en entier) ; échecs IM-2 et ispace M2 dus aux capteurs d'altitude (actus, preuve faible).
- **Pertinence pour Encelade** : 4.
- **Angle possible** : suivi LTV + resserrement calibré par MC sur notre rejeu CR3BP ; lien direct avec la covariance d'entrée de P1. Objection : chez Doll, les violations viennent d'un défaut d'architecture (pas de suivi), preuve d'ouverture faible.
- **Statut** : générique `déjà résolu` (Kamath et al. 2025, arXiv:2512.07043, lu en entier : tube robuste par zonotopes contraints, bornes de poussée resserrées éq. 64–68, 100/100 succès en MC ; lunaire, gravité uniforme, T/W ≈ 2,7, 20 pas ; aucun temps de calcul publié). Ce qui reste (T/W 1,47, LTV en CR3BP, ~120 pas, perte de l'invariance par translation de leur Hyp. 1) est absorbé dans P1′. **Vu le** : 2026-11-11 (cycles 1 et 2).

### P3. Budget de calcul par phase
- **Énoncé** : le SCvx apoapse → sol tient-il sur un processeur de vol ? Mesure de la nuit : le solveur conique ne pèse que ~1 % du temps ; la discrétisation (STM en Python) ~88 %, CVXPY ~11 %. Le vol balistique laisse des heures pour un SCvx complet ; le point dur est une re-résolution pendant le freinage (intervalles de 45 s).
- **Qui y travaille** : Li, Xu, Shen, Gong (arXiv:2607.25260 et 2608.10395, 2026 : 68 µs en convexe condensé, 374 µs en SCvx float32, sur PC) ; QOCO (Chari & Açıkmeşe, arXiv:2503.12658 : ~10× plus lent sur ARM que sur PC) ; SeCO sur l'ordinateur de vol SPLICE (actu UW, preuve faible).
- **Pourquoi c'est dur** : aucun chiffre publié sur processeur durci sauf Chen et al. (TAES 2023, ~0,6 s, cité de seconde main) ; facteurs RAD750/HPSC seulement estimés (×25–170 sous un Xeon).
- **Preuves** : NASA Civil Space Shortfall Ranking 2024 (doc d'agence) : « High Performance Onboard Computing » (ID 1554) rang 3, « Autonomous Guidance and Navigation for Deep Space Missions » (1531) rang 11, « Advanced Algorithms and Computing for Precision Landing » (1562) rang 26 ; mesures sur notre code (journal 2026-11-11).
- **Pertinence pour Encelade** : 4. Plutôt un **résultat de section** du papier qu'un problème ouvert.
- **Angle possible** : second membre compilé, CVXPY paramétré (DPP : canonicalisation 176 → ~2 ms), cache sur rejet (~25 % du temps), intervalles parallèles ; mesurer, ne plus extrapoler.
- **Cycle 2 (mesures)** : second membre, jacobienne et STM augmentée en Numba (RK4 à pas fixe, 32 s / 15 s) : discrétisation des 42 intervalles en 10,9 ms contre 814 ms en Python (×75, écart relatif ≤ 1e-9 contre DOP853 à rtol 1e-13) ; SCvx complet avec CVXPY en DPP : 176 itérations, 11,1 s, 63 ms/itération (×17 par itération), solveur ≈ 58 % du temps. Sur RAD750, avec le facteur ×230 mesuré par Dueri (G-FOLD, 403 variables : 0,7 s contre ~3 ms sur i7 ; thèse UW §2.6, lue en partie) : **~9–18 s par itération, ~20–50 min par SCvx** [SUPPOSÉ à un facteur 2 près]. Compatible avec le vol balistique (5,7 h), pas avec un SCvx itéré pendant le freinage (intervalles de 45 s) : une seule résolution convexe par intervalle.
- **Statut** : résultat de section du papier, plus un problème ouvert. **Vu le** : 2026-11-11 (cycles 1 et 2).

### P4. Critère d'arrêt et queue de convergence du SCvx
- **Énoncé** : les théorèmes (Mao et al. 2016, lu en entier ; GuSTO, SCvx* lus en partie) donnent une convergence vers un point stationnaire sans borne sur le nombre d'itérations. Notre code s'arrêtait sur effondrement de la trust region, ce qui ne certifie rien.
- **Preuves** : bug trouvé cette nuit (linéarisation incohérente, erreur de modèle en $O(\Delta)$ au lieu de $O(\Delta^2)$), corrigé : 224,97 → 219,62 kg sur la NRHO L2 ; il reste ~80 itérations à $\rho \approx 0{,}2$–$0{,}36$ pour 1,2 % (journal 2026-11-11).
- **Pertinence pour Encelade** : 3. Ingénierie (critère KKT) ; une borne d'itérations certifiée serait de la recherche mais hors de portée en 10 nuits.
- **Statut** : `à creuser`, priorité basse. **Vu le** : 2026-11-11.

### P5. Guidage qui crée de l'observabilité
- **Énoncé** : en 3-DoF à moteur fixe, viser un capteur lié au corps vers le site devient une contrainte conique sur la poussée ; l'imposer quand la navigation en a besoin.
- **Preuves** : Ward et al. 2024 §V–VI (l'incertitude de position ne converge plus après le scan, lu en entier) ; Doll 2024 §VI.D (ligne de visée relâchée) ; shortfalls 1571 (rang 24) et 1573 (rang 25).
- **Pertinence pour Encelade** : 2–3 (il faut un modèle de capteur d'ENCORE).
- **Statut** : `à creuser`, plus tard. **Vu le** : 2026-11-11.

### P6. Solveur rapide embarqué / GPU / FPGA — `déjà résolu`
- Descente propulsée sous la milliseconde (Li 2026 ×2) ; GPU plus rapide que le CPU seulement au-delà de ~$10^5$ non-zéros (Chari 2026, QOCO-GPU, §3.2, §4, lu en entier), notre SOCP en a 7096 ; chez nous le solveur pèse 1 %. Vu le 2026-11-11.

### P7. Warm start appris — `déjà résolu`
- Volé sur l'ISS (Banerjee et al. 2025, lu en entier) : −50 à −60 % d'itérations sur du non convexe, aucun gain sur du convexe, pire hors distribution (Tableau I) ; T-PDG, T-SCvx, TOAST (abstracts). Le solveur n'est pas notre goulot. Vu le 2026-11-11.

### P8. Divert terminal avec atteignabilité — `déjà résolu`
- Tomita, Elango, Vinod, Di Cairano, Weiss, AIAA SciTech 2026, DOI 10.2514/6.2026-0328 (MERL TR2026-014) : ensembles contrôlables précalculés par zonotopes et LCvx, faisabilité récursive ; reciblage par frontière de contrôlabilité sur Chandrayaan-3 (arXiv:2605.29412, abstract). Vu le 2026-11-11. Cycle 2 : confirmé en texte intégral par Kamath et al. 2025 (arXiv:2512.07043, §5 divert sous dynamique invariante par translation, Hyp. 1, Thm 2), même groupe MERL.

### P9. Simple précision impossible sur l'arc balistique — `hors sujet` (réfuté)
- Hypothèse du Reviewer ($\kappa\varepsilon \approx 440$) réfutée par mesure : $\Phi$ arrondie en float32 → erreur relative $1{,}9\cdot10^{-8}$ ; STM intégrée en float32 → $2\cdot10^{-6}$ (~1 mm sur 606 m) ; ciblage inverse ≤ $4\cdot10^{-6}$. Seule la covariance pleine pose problème (voir P1). Vu le 2026-11-11.
