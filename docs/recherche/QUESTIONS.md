# Questions ouvertes

Questions à trancher avec Aug. Chaque nuit ajoute les siennes, avec l'avis de Claude et ses sources ; une question tranchée passe en bas avec la décision et la date.

Sigles : LCvx (Lossless Convexification), SCvx (Successive Convexification), PMP (principe du minimum de Pontryagin), ISRU (In-Situ Resource Utilization), CR3BP (Circular Restricted Three-Body Problem).

## Ouvertes

### Q1. Borne basse de poussée : $T_{\min} = 150$ N ou $0$ ? (largement tranchée au cycle 4 du 11 nov., voir en fin de question)
- `simulation/descent.py:38` fixe $T_{\min} = 150$ N (30 % de $T_{\max}$), marqué comme hypothèse ; Tomohiro propose $[0, T_{\max}]$ pour l'instant (réunion du 9 nov.).
- À noter : avec $T_{\min} = 0$, la borne basse non convexe (la couronne) disparaît. La variable d'écart $\sigma$ relâche toujours l'égalité $\lVert u\rVert = \sigma$ qui pilote le débit de masse (Açıkmeşe & Ploen 2007), donc le LCvx garde un rôle, mais son argument principal devient trivial.
- **Mise à jour 10 nov.** : le SCvx de la nuit tourne avec $T_{\min} = 0$ (`Lander(T_min=0.0)` passé au modèle, valeur par défaut du code inchangée). La structure obtenue est max–0–max, avec un arc nul de 3 min au milieu du freinage : impossible avec $T_{\min} = 150$ N sans variable binaire ou LCvx semi-continu (Malyuta & Açıkmeşe, arXiv:1911.09013, abstract seulement). Le lossless avec $T_{\min} = 0$ est déjà démontré en temps continu (Wang, arXiv:2607.02750, thm 6.2) : ce n'est pas une contribution. **Avis** : garder $T_{\min} = 0$ pour le papier, et faire une étude de sensibilité à $T_{\min} > 0$ plus tard ; la vraie question est matérielle (le moteur H2/O2 d'ENCORE se rallume-t-il ? se module-t-il ?).

- **Cycle 4 du 11 nov.** : pour un moteur rallumable, $\{0\}\cup[T_{\min},T_{\max}]$ se relâche exactement en $[0,T_{\max}]$ (Malyuta & Açıkmeşe, un seul moteur) : garder $T_{\min}=0$, compter les rallumages, vérifier a posteriori. Moteur non coupable à 150 N : sans perte, ≤ 0,4 kg avec $t_f$ libre. Les moteurs réels de ~500 N sont plutôt à poussée fixe modulée par impulsions (SLIM, HiPAT d'Orbilander ; Terrain) : $\sigma$ = poussée moyenne. **Avis** : $T_{\min}=0$ dans le papier, 150 N continu en sensibilité.
- **18 nov., cycle 3** : la sensibilité est faite. À $t_b$ fixe, la borne continue $[T_{\min},T_{\max}]$ remplace l'arc nul par un arc à $T_{\min}$ (arc singulier, primer = 1) : +0,006 kg à 150 N au nominal, +0,85 kg en MC à 0,4, relaxation exacte sur l'exécuté (journal du 18, cycle 3 ; Q70). L'« impossible sans binaire » du 10 nov. ne vaut que pour un moteur coupé.

### Q2. Collisions de notation
- $r_1$, $r_2$ désignent à la fois les distances CR3BP à Saturne et à Encelade (`docs/maree-saturne-modele-dynamique.md:30`) et les composantes de la position dans le repère du site (même fichier, ligne 42).
- $k$ désigne le coefficient de marée (ligne 33) et l'indice de pas dans `autonomy/steps.py`.
- **Ajouts 10 nov. (Théoricien)** : $s$ (composante $\hat D\cdot\vec r$ dans la note, et dilatation du temps à venir) ; $\mu$ (paramètre de masse) / $\mu_1, \mu_2$ (bornes de Taylor) ; $g_0$ (gravité de surface d'Encelade dans la note) / `G0` = 9,80665 m/s² dans `descent.py` pour l'Isp ; $z$ (coordonnée CR3BP) / $\ln m$ ; $m$ (masse d'Encelade) / masse du lander.
- **Ajouts 11 nov.** : $\sigma_1,\dots,\sigma_4$ (erreurs de Gates) contre $\sigma_k$ (variable d'écart au nœud $k$) ; $\rho$ (rapport du SCvx) contre $\rho_E$ ; $\Phi$ (STM) contre $\Phi_{\mathcal N}^{-1}$ (quantile normal). Proposition : Gates en $\gamma_1,\dots,\gamma_4$ dans le papier.
- **Proposition** : position dans le repère du site $\vec q = (q_1, q_2, q_3)$ ; coefficient de marée $\kappa$ ; bornes de Taylor $\beta_1, \beta_2$ ; $g_\oplus$ pour l'Isp ($\alpha = 1/(I_{sp} g_\oplus)$) ; dilatation du temps $\varsigma$ ; masse d'Encelade $m_E$. À valider avant d'écrire le papier.

### Q3. Les 274 kg sont-ils le budget de toute la descente ?
- Code : `m_dry = m0 − 274 kg`, « réservoirs tampons H2 39 kg + O2 235 kg » (`simulation/descent.py:34`).
- Page du projet ENCORE (https://omarelsherbinyyy.github.io/enceladus.html) : ergols produits par électrolyse de la glace, stockés dans des tampons ; « The tank capacity caps each burn ». O/F = 235/39 = 6,0, cohérent avec un moteur qui brûle en excès d'hydrogène.
- **Avis** (Veille + Reviewer, après critique croisée) : 274 kg est un plafond par manœuvre ; sans eau disponible en orbite, toute la descente, désorbitation comprise, doit tenir dans un plein, soit $\Delta V \le 347$ m/s. Le critère « ≤ 274 kg » est donc légitime **si** les tampons arrivent pleins en orbite et s'il n'y a pas d'étage de descente séparé. À confirmer par les papiers ENCORE (`PAPIERS_A_TROUVER.md`).
- Marge actuelle : 31–53 kg selon l'orbite, avant glide slope.

### Q4. Combien d'ergols gagne-t-on en libérant $t_c$ et $t_b$ ? (désaccord du 10 nov.)
- Théoricien : 224,5 kg correspondent à 1629 s de pleine poussée dans une fenêtre fixée à 1800 s ; l'arc nul de 3 min « remplit » la fenêtre, donc 20–40 kg à gagner (bornes : 204 kg en freinage horizontal, 184 kg en impulsionnel).
- Ingénieur : allonger la fenêtre coûte plus cher (2100 s → 227,3 kg), les autres grilles ne convergent pas ; l'écart vient surtout des pertes par gravité à T/W 1,5 ; 10–25 m/s au mieux.
- **Avis** : les deux sont compatibles : l'arc nul peut être optimal *pour un $t_c$ donné*, et le gain viendrait de $t_c$ (début du freinage), pas de $t_b$. Seule une dilatation par phase tranchera (roadmap, étape 1).

### Q5. Départ « au périapse » : comment le définir pour une comparaison juste ?
- Avec 500 N, un départ au périapse ne peut pas atterrir au pôle (distance d'arrêt ≈ 136 km, pôle à 15 km).
- **Avis** : comparer « désorbitation à l'apoapse » à « départ sur l'orbite à $t_p - t_{\text{lead}}$ sans désorbitation », et présenter le résultat comme « coût quasi indépendant du point de départ, fixé par la constante de Jacobi » (≈ 227 m/s au sol pour les NRHO et le halo, 208 m/s pour le butterfly ; `simulation/scripts/jacobi_ground_speed.py`). Le Reviewer recommande d'en faire un balayage le long de l'orbite.

### Q6. Faut-il corriger la trajectoire pendant les ~6 h de vol balistique ?
- Sensibilité : 1 cm/s d'erreur à l'apoapse → 528 m au début du freinage ; 0,1 m/s sur la désorbitation → ~1,7 km de périapse (Ingénieur, Théoricien).
- **Avis** : oui, c'est inévitable, et c'est le meilleur terrain pour le covariance steering (SDP, `steps.W`) ou un MPC robuste, ce qui rejoint les pistes d'Aug.

### Q7. Le site est-il exactement le pôle Sud ?
- Le Reviewer et la thèse de Konstantinidis (2019 : fond d'une tiger stripe) posent la question. Le site change la géométrie d'approche et l'intérêt du ciblage depuis l'apoapse. À trancher avec Tomohiro.

### Q8. Quelle navigation pendant les ~6 h de vol balistique ? (11 nov., cycle 1)
- Tout P1 (`PROBLEMES.md`) en dépend : $\sigma$ en position et vitesse à l'apoapse, fréquence d'OD (Orbit Determination), navigation optique autonome ou suivi depuis la Terre (67–92 min de délai lumière aller).
- Mesure de la nuit (Théoricien, 2000 tirages en CR3BP exact) : la dispersion reste gaussienne à ~3 % près jusqu'à $\sigma_{\delta v} = 1$ m/s, plus du tout à 3 m/s. 1 cm/s → ~606 m (1σ) au début du freinage.
- **Avis (cycle 1)** : prendre une hypothèse de travail type Philae/OSIRIS-REx et la faire varier en paramètre.
- **Mise à jour cycle 2 : c'est LA question qui décide si P1′ a un enjeu.** Niveaux sourcés par le Terrain : nominal $\sigma_{\delta r}$ = 1 km, $\sigma_{\delta v}$ = 1 cm/s (Newman et al. AAS 21-345 ; Woffinden & Barton AAS 23-364 ; Gateway en NRHO, suivi DSN) ; Cassini a manqué des survols de Titan de 0,14 à 2,4 km (Boone et al., ISSFD 2017) ; erreurs d'exécution de Gates 0,5 % / 0,5°, part fixe 0,5 mm/s (moteur principal de Cassini) à 3,5 mm/s (RCS de Cassini). Avec le nominal, la dispersion à $t_c$ sans TCM fait 17 km (3σ), dans la zone non linéaire du freinage ; avec 50–500 m elle reste dans la zone linéaire et le problème devient trivial (Théoricien, cycle 2). Ces valeurs viennent de la Lune et de Cassini avec le DSN ; pour une OD **à bord** près d'Encelade, rien n'est sourcé.
- **Avis (cycle 2)** : garder trois niveaux (0,1 / 1 / 3 km ; 1 mm/s / 1 cm/s / 3 cm/s) et demander à Tomohiro s'il existe une hypothèse ESA pour L4.
- **Mise à jour cycle 3** : l'ESA vise un atterrissage à partir de mi-2054, site éclairé (≥ 50 % de soleil), après ~2,7 ans de reconnaissance depuis l'orbiteur (rapport du comité d'experts L4, §4.2, §4.3.2.2) : une carte d'amers existera et une navigation optique à bord est plausible. Borne de Fisher sur notre arc (Veille B) : 50–300 m (1σ) à $t_c$, plancher fixé par le biais de carte (réseau Cassini à ~50–70 m, Bland et al. 2018, abstract). Cas dégradé sans navigation optique (DSN puis vol inertiel) : ~1,5 km (Lugo et al. 2022). **Avis** : cas de base 300 m, sensibilités 100 m et 1,5 km. À ce niveau, l'erreur dominante est un décalage horaire, absorbé par $t_f$ libre (journal 2026-11-11, cycle 3).

### Q9. Faut-il des propulseurs RCS (Reaction Control System) pour les corrections ?
- Une correction de 1 cm/s sur 3 t = 30 N·s = 0,06 s à 500 N (Théoricien). Le moteur principal H2/O2 d'ENCORE ne fera pas de telles impulsions (rallumage, impulsion minimale inconnues ; voir Q1, Q3).
- **Avis** : supposer un RCS séparé pour les TCM (Trajectory Correction Maneuvers), et le dire dans le papier.

### Q10. Le SCvx tourne-t-il une fois à bord (pendant le vol balistique) ou en boucle pendant le freinage ?
- Mesure : ~1 s par itération en Python dont 1 % de solveur ; extrapolé à 1,3–15 min par SCvx complet sur RAD750 en code compilé [SUPPOSÉ : facteurs ×25–170 estimés depuis les fiches BAE et Microchip].
- **Avis** : une fois pendant le vol balistique (des heures de marge), puis une re-résolution courte (1–3 itérations à chaud, ou LCvx terminal à $d \lesssim$ 5–7 km) pendant le freinage. Quel processeur de référence pour le papier : RAD750, HPSC (PIC64-HPSC, pas encore volé), LEON ?

### Q11. Correctif du SCvx (linéarisation exacte à poussée tenue) : à valider par Aug
- Le correctif de la nuit (`zoh_holdT`, `EXACT_T=1` par défaut dans `autonomy/apoapsis_scvx.py`) change les chiffres du 10 nov. (NRHO L2 : 224,5 → ~219,6 kg). Il pilote le débit de masse par $\Psi_k = m_k\sigma_k$ dans le modèle et les défauts, mais le rejeu final reste le vrai `hold='T'`.
- **Avis** : le garder (il rétablit l'hypothèse du lemme 3 de Mao et al. 2016) ; `EXACT_T=0` redonne l'ancien comportement pour comparer.

### Q12. Intégrer au repo la version compilée (Numba) du SCvx ? (cycle 2)
- Mesuré par le Reviewer (scratch, non commité) : discrétisation ×75 (10,9 ms contre 814 ms, écart ≤ 1e-9), SCvx complet ×12 (11,1 s contre 131 s, NRHO L2), solveur ≈ 58 % du temps une fois le reste compilé. Ajoute la dépendance `numba` (déjà utilisée par `autonomy/ryugu/ellipsoid_gravity.py`).
- **Avis** : oui, comme chemin optionnel validé contre `zoh_holdT` par un test ; c'est ce qui rend possibles les centaines de rejeux nécessaires pour calculer l'ensemble absorbable de P1′. Pas fait cette nuit (phase d'exploration : code seulement s'il vérifie un problème).

### Q13. Fusionner P1 et P2 ? Où est la vraie frontière de l'ensemble absorbable ? (cycle 2, désaccord)
- Reviewer, Veille A, Veille B : fusionner en P1′ (calculer l'ensemble d'entrée du freinage, puis y amener l'état).
- Désaccord : le Théoricien parle d'un ensemble absorbable d'environ 10 km ; Veille B objecte que c'est le domaine de **linéarité** (≲ 5 km), pas l'ensemble absorbable : à +20 km le freinage atterrit encore avec 219,6 + 25,1 ≈ 245 kg < 274 kg. La vraie frontière (saturation ou ergols > 274 kg) n'a pas été mesurée, et la falaise peut être un artefact de $t_c$, $t_b$ fixés.
- **Avis** : Veille B a raison sur la définition ; la prochaine expérience est la carte de la falaise (fonctions support SCvx sur ±25 km, avec $t_c$ décalé de ±300 s).
- **Cycle 3 (largement tranché)** : la falaise est un artefact de l'instant d'**arrivée** $t_f$ fixé (Reviewer, recoupé par le Théoricien) ; avec $t_f$ libre, +0,8 kg à +20 km et pas de falaise transverse jusqu'à ±20 km. Reste ouvert : directions de vitesse indépendantes, cas pessimiste avec une grille fine sur $t_f$, $T_{\min} > 0$.

### Q14. Quel lander pour le papier : ENCORE (≈ 3 t, 500 N) ou le lander L4 de l'étude CDF de l'ESA (≈ 800 kg) ? (cycle 3)
- Le rapport du comité d'experts L4 et Bayon et al. (IAC-25, abstract) décrivent un lander d'environ 800 kg largué depuis la NRHO, phase finale en chute libre, propulseurs « optionnels » (Terrain, lu via WebFetch). Avec un moteur du même ordre, le T/W serait ~4× plus grand, et toute la difficulté « T/W 1,47 » (saturation, ensemble absorbable étroit) disparaîtrait.
- **Avis** : c'est la première décision à prendre avec Tomohiro, avant le dossier du 14 nov. Garder ENCORE rend le problème plus intéressant, mais il faut le justifier (et sourcer $T_{\max}$, consigne encore ouverte).

### Q15. Y a-t-il une contrainte sur l'heure d'arrivée au site ? Et $T_{\min}$ = 0 ou 150 N ? (cycle 3)
- Si l'heure d'arrivée est libre à quelques minutes près, la falaise disparaît et la dispersion du vol balistique coûte < 7 kg ; le rapport L4 n'impose qu'une descente de jour, un relais pendant l'atterrissage et un site à quelques km d'une tiger stripe (§4.3.1.1, §4.3.2.2, §5.1.2), rien à la minute.
- Si $T_{\min}$ > 0 (150 N par défaut dans `simulation/descent.py:38`), l'arc nul qui absorbe l'avance disparaît : l'allumage redevient une vraie décision (P10). Lien avec Q1.
- **Avis** : $t_f$ libre (avec une fenêtre large) dans le papier ; tester $T_{\min}$ = 150 N comme sensibilité.

### Q16. D'où viennent 3 t, 500 N, 370 s et 274 kg ? (cycle 4)
- Veille B : aucune source publique ne les donne (page projet ENCORE, page « Papers » d'O. Elsherbiny, rapport L4) ; ils n'apparaissent que dans `simulation/descent.py:31-35` (commit du 29 oct.). Le PDF du papier SSEA a une URL directe (voir `PAPIERS_A_TROUVER.md`), bloquée par une page anti-robot pour la session.
- C'est décisif : toute la difficulté trouvée cette nuit vient du T/W de 1,47 ; à T/W ≈ 2,9 la falaise disparaît (Reviewer, non convergé).
- **Avis** : balayer T/W ∈ {1,47 ; 2,9 ; 5,5} dans le papier (5,5 ≈ lander L4 de 800 kg avec 500 N), en refaisant un nominal par cas.
- **Cycle 5** : nominaux NRHO L2 réoptimisés (Théoricien) : T/W 1,47 → 217,3 kg, $\Delta v$ 273 m/s, freinage ~2050 s, mur ~1950 s ; T/W 2,95 (1000 N, 3 t) → 193,7 kg, 242 m/s, 700–900 s, mur 650–700 s ; T/W 5,53 (500 N, 800 kg) → 51,9 kg, 243 m/s. Borne impulsionnelle ~230 m/s : l'excès passe de 19 % à 5–6 %, le gain sature vers T/W ≈ 3. Landers publiés : 1,8–3,3 au début de la descente (Apollo 1,8 ; Chang'e 3 1,9 ; MSL ~2,9 ; Viking 3,3) ; **Orbilander (≈ 3 t, Encelade) 2,6** avec 2 HiPAT de 445 N (rapport PMCS, NTRS 20205008712 ; Terrain). 1,47 est le plus bas de tous. **Avis** : demander aux encadrants si 500 N est une contrainte réelle ; sinon traiter le T/W comme paramètre de conception, 1,47 comme cas de stress.
- **Mise au point du 24 nov.** [VÉRIFIÉ : `scripts/2026-11-24/cycle1/ingenieur/NOMINAL_L2_sortie.txt`, `mc_term_TR.py` l. 40 et 54–67] : le nominal de **tous les MC du papier** est 216,8 kg (211,3 kg de freinage + 5,44 kg de désorbitation, $t_b$ = 1800 s, $t_{\text{lead}}$ = 960 s, faisable). Les 217,3 kg / ≈ 2050 s ci-dessus viennent d'une grille du 11 nov. faite avec un autre code (70 itérations, bruit de 2–4 kg, avant l'homotopie de désorbitation du 16) ; le « mur » vers 1950 s ne s'applique pas à la chaîne du papier. Le papier v0.4 n'écrit plus que 216,8 kg.

### Q17. Corriger $J_2$ dans le code ? (12 nov., cycle 1)
- `simulation/descent.py:28` met `J2_BOONE = 0.0025`, copié de la Table I de Boone et al. (arXiv:2510.12421, avec $R_E$ = 252,1 km), et l'utilise dans la formule non normalisée (`descent.py:114`, comme les éq. 4–9 de Boone). Or le $J_2$ non normalisé de Cassini vaut $5564{,}4\cdot10^{-6}$ à 251,99 km (Park et al. 2024, via Bagheri et al., arXiv:2505.14743, Table 1), soit **$5{,}56\cdot10^{-3}$ à 252,1 km** ; Iess et al. 2014 donne $5435{,}2\cdot10^{-6}$ à 254,2 km, soit $5{,}53\cdot10^{-3}$ à 252,1 km. Le 0,0025 ressemble à un coefficient normalisé $\bar C_{20} = J_2/\sqrt5 \approx 2{,}43$–$2{,}49\cdot10^{-3}$ [SUPPOSÉ : origine exacte inconnue].
- Effet mesuré (journal 2026-11-12) : ~1,1 km et 1,6 m/s de raté en boucle ouverte sur le freinage, 1,6 km depuis l'apoapse ; re-résolution avec la bonne valeur : −0,4 kg. Le catalogue de Boone est en CR3BP pur (§II.E) : nos orbites initiales ne changent pas.
- **Avis** : passer à $J_2 = 5{,}56\cdot10^{-3}$ (et $C_{22} = 1{,}54\cdot10^{-3}$ si on quitte le pôle exact), dans une branche d'Aug ; je ne l'ai pas changé moi-même car c'est un paramètre de son modèle. Peut-être prévenir Boone et S. Lizy-Destrez de l'ambiguïté de leur Table I.

### Q18. Quelle borne pour le déficit de poussée absorbable $\delta_{\max}(\tau)$ ? (12 nov., cycle 1, désaccord)
- Théoricien : $\delta_{\max}\approx\delta_{\text{imp}}(\tau)(1-W/T)$, avec $\delta_{\text{imp}}$ la condition nécessaire par impulsion (journal, §2). Reviewer : d'après `bound.log`, la mesure (6–10 % à $t_c$, 3–6 % à 225 s, 1–3 % à 450 s, < 1 % dès 540 s) est **au-dessus** de cette formule au départ et sous $\delta_{\text{imp}}$ partout : $\delta_{\text{imp}}$ est une borne nécessaire lâche d'un facteur 2 à 4, et $(1-W/T)$ n'est qu'une heuristique.
- **Avis** : pour le papier, remplacer l'heuristique par la valeur mesurée par bissection (une dizaine de SCvx par instant), et chercher une borne suffisante (pas seulement nécessaire) par la distance d'arrêt sur l'arc saturé.

### Q19. P11 : section d'ingénierie ou contribution ? (12 nov., cycle 1, désaccord ; **largement tranchée au cycle 2 : section**)
- Terrain : Apollo (biais de trajectoire, coût ≥ 14 m/s, NTRS 19700026566) et Chang'e-3 (estimation en vol de la poussée) ont réglé la marge à la main ; c'est une **section**. Reviewer et Veille A : c'est une contribution **si** un arbre de contingence convexe (branches de panne aux instants $\tau_k$, commandes communes avant) garantit la faisabilité récursive pour nettement moins cher qu'une marge uniforme (ex. < 50 % du coût).
- Ce qui manque pour trancher : le scénario de défaut d'ENCORE (un moteur ou plusieurs ? modulable ou pulsé ? alimentation régulée ou blow-down ?) et la mesure du cycle 2.
- **Avis** : à poser à Tomohiro ; si ENCORE n'a qu'un moteur sans panne partielle crédible, P11 reste une section.
- **Cycle 2** : section. La réserve uniforme suffit par monotonie (+0,62 kg pour 2 %), l'arbre de contingence ne gagne que 0,12 kg sans garantie entre ses branches et il est déjà publié (Padmanabhan et al. 2025). Tous les agents d'accord.

### Q20. Architecture propulsive d'ENCORE : combien de moteurs, quelle alimentation, quelle capacité de tampon ? (12 nov., cycle 2)
- Décisif pour P11 et P14. Aucune source ouverte (page d'O. Elsherbiny : tampons haute pression remplis avant chaque tir, « The tank capacity caps each burn » ; résumés IAC-26 C4.9.4 et A3.5.7 vides ; mediaTUM bloqué).
- Mesures (journal 2026-11-12) : si $T_{\max}$ baisse de 20 % pendant le freinage (blow-down), notre $t_b$ = 1800 s devient infaisable et il faut +150 s et +11,3 kg ; à 40 %, infaisable à +150 s. Avec deux moteurs et une panne façon SLIM, T/W tombe à 0,73 : aucune réserve ne sauve l'atterrissage.
- Désaccord : le Terrain envisage un freinage en plusieurs tirs séparés par des recharges ; le Reviewer exclut la recharge pendant la descente (électrolyser 274 kg en ~6 h demanderait ~290 kW). **Avis** : recharge en descente exclue ; plusieurs tampons pré-remplis restent possibles (freinage en plusieurs tirs à impulsion bornée, sans recharge).
- **À demander à la TUM via Tomohiro** : nombre de moteurs du lander, modulation ou tir pulsé, régulation de pression ou blow-down, volume et pression des tampons, et la thèse d'O. Elsherbiny (disponible sur demande selon sa page).

### Q21. Quel lander pour le papier : ENCORE (3 t, propulsé jusqu'au sol) ou le lander L4 de l'ESA (~800 kg, chute libre finale) ? (12 nov., cycle 3 ; prolonge Q14)
- Rapport du comité d'experts ESA L4 (relu par le Terrain) : « permits a lander on Enceladus of ~800 kg » (§5.1.2) et « final landing phase should be in free fall » (§4.3.2.1, contamination et échauffement) ; propulsion du lander non précisée. Aucune agence ne donne l'électrolyse au lander (Orbilander : bi-ergols + hydrazine, MacKenzie et al. 2021).
- Conséquences mesurées cette nuit : à T/W ~5,5 (800 kg, 500 N), la réserve de poussée et le mur de durée minimale deviennent presque gratuits ; la coupure + chute libre se traite par une contrainte conique et c'est l'altimétrie qui décide ($\sigma_h \lesssim$ 1 m pour 1 m/s à l'impact).
- **Avis** : papier sur **deux landers** (ENCORE comme cas de stress à T/W faible, L4 comme cas d'agence avec coupure), ce qui rend le papier plus utile pour l'ESA et plus honnête sur l'origine des paramètres. À décider avec Tomohiro.

### Q22. Faut-il abandonner le volet MPC + RL ? (12 nov., cycle 3)
- En trois cycles, chaque réglage trouvé (instant d'arrivée, réserve de poussée, instant de commutation, hauteur de coupure) est **scalaire et monotone ou unimodal** : une bissection ou une recherche dorée suffit, et un relecteur demanderait « pourquoi du RL ? ». Antériorités du réglage de MPC par apprentissage : Guzman 2022, Sportelli 2026, Zarrouki 2026 (lus).
- Seule variante défendable, faible : régler un MPC sous **calcul de vol tronqué** (une résolution convexe par intervalle de 45 s sur RAD750, SCvx non itéré), où poids, pas de replanification et règle d'extension de $t_f$ interagissent.
- **Avis** : ne pas le forcer pour l'IAC 2027 ; si Aug y tient, le garder comme perspective ou comme sujet distinct. Je préfère le lui dire franchement plutôt que de construire un contexte artificiel.

### Q23. Quel capteur pour la détection de dangers du lander, et est-il lié au corps ? (13 nov., cycle 1)
- Tout le caractère non scalaire de P19 dépend du modèle de capteur : si le bruit ne dépend que de l'altitude, la décision se sépare en une bissection et une énumération (Théoricien, `hedge_robust.py` : gain nul) ; s'il dépend de la portée oblique et de l'angle de visée, le paysage est multimodal (Reviewer, gain jusqu'à 64 %) ; avec un plancher de 0,3 m, 2–9 %.
- Faits : le JPL passe au lidar pour les lunes glacées (johnson2024europa ; atrn2025 §I : la TRN passive échoue quand l'éclairage diffère de l'imagerie orbitale) ; lidar TSL de Langley : HDA à 1,3 km sous 45° (NTRS 20260001799) ; Konstantinidis 2020 suppose des capteurs sur cardan (§III) ; NDL d'IM-1 à faisceaux fixes ; le lander L4 a une « descent camera » (EPSC2026-499).
- **Avis** : demander à Tomohiro (ou à l'ESA à l'atelier L4 de décembre) le capteur envisagé ; à défaut, prendre le lidar TSL comme modèle sourcé. Si le capteur est sur cardan, P19 perd son couplage pointage–poussée et redevient une question de calendrier de relevés.
- **Cycle 2 (largement tranchée)** : avec un lidar sourcé, la question ne change plus la conclusion : la carte est saturée dès 0,5–1,5 km et un relevé au nadir résout tous les sites ($\Phi_{\text{cov}} \approx 0{,}03$–$0{,}4$). Seule une loi de détection sous ombre rasante (caméra passive) pourrait rouvrir P19, et aucune n'est publiée (johnson2008hda, à trouver).

### Q24. Un problème de décision non convexe (relevé–engagement) au lieu de MPC + RL : acceptable pour toi ? (13 nov., cycle 1)
- P19 se résout honnêtement par énumération (~2000 SOCP, ~10 s sur PC) et LCvx en boucle ouverte ; le RL ou la BO n'entrent que pour une **politique en boucle fermée sur la croyance** (plusieurs relevés séquentiels), où Patel et al. 2026 (Fig. 3) montrent un réglage qui dépend du régime (Reviewer, Théoricien).
- **Avis** : c'est le premier contexte trouvé en trois nuits où le RL a une justification non artificielle ; mais il ne faut pas le vendre en boucle ouverte.
- **Cycle 2 : la question tombe.** P19 est trivial dans le régime sourcé (gain ≤ 0,9 point, deux bancs) et la méthode générique est publiée (AS-DDTO, L-CSS 2026). Avec deux sites, une inspection suffit ($p_h^n(1-p_h)$) : rien à apprendre. **Avis franc** : aucun candidat trouvé en trois nuits ne justifie MPC + RL pour ce papier ; à garder comme perspective ou sujet distinct (Q22).

### Q25. Exigence de succès de l'atterrissage : contrainte de chance ou pénalité ? (13 nov., cycle 1)
- Dans les jouets, le prix d'un échec (pénalité $\lambda_{\text{risk}}$, en kg équivalents ; distincte du poids $\lambda$ du virtual control) domine tout, et il est arbitraire (Reviewer). Konstantinidis 2020 (§VI) demande ≥ 99 % de succès ; Orbilander prend 0,66 comme probabilité historique (MacKenzie 2021, §3.4).
- **Avis** : écrire $P(\text{danger}) \le \varepsilon$ comme contrainte de chance avec $\varepsilon$ donné par l'exigence de mission, et balayer $\varepsilon$.

### Q26. La détection de pannes d'altimètre (P20) est-elle dans le périmètre ? (13 nov., cycle 1)
- Les échecs récents viennent de pannes franches (IM-1, IM-2, ispace M1 et M2), pas de bruit gaussien ; côté guidage convexe, c'est une enveloppe de vitesse scalaire ; la partie non monotone est dans les seuils de la FDIR (ispace M1 : seuil trop serré ; IM-2 : trop lâche).
- **Avis** : hors du cœur du sujet d'Aug (estimation, pas guidage) ; une section courte « coupure robuste à une panne d'altimètre » au plus.

### Q27. Quelle densité de dangers au pôle Sud, et quelle exigence de succès ? (13 nov., cycle 2)
- Ce qui fixe le succès de l'atterrissage n'est pas l'ordonnancement de la HDA mais la **densité de dangers** et l'erreur relative au site $\sigma_{\text{rel}}$ : 92–96 % à la densité de Konstantinidis 2020 (§IV, ~6·10⁴ obstacles par km², taille uniforme, « pessimiste ») quelle que soit la politique ; ≥ 99,7 % à densité ÷4 ; avec une marge de 4σ à pleine densité, presque aucun site n'est certifiable (banc du Théoricien, cycle 2).
- Aucune statistique publiée de blocs métriques au pôle Sud (Martens et al. 2015 : blocs de la classe 10 m, abstract) ; l'ESA ne publie ni taille de danger ni probabilité de succès pour L4 (rapport du comité, relu par le Terrain).
- **Avis** : pour le papier, traiter la densité et $\varepsilon_{\text{risk}}$ comme paramètres de scénario balayés, et le dire ; demander à l'ESA (atelier de décembre) la taille de danger tolérée par le lander L4.

### Q28. Descendre directement depuis l'apoapse, ou passer par une orbite de navigation ? (13 nov., cycle 3)
- La référence NASA (HLS, Craig et al. 2020, p. 4 et 17–18) ne descend pas directement de la NRHO : elle passe par une orbite basse de 100 km et fait 3 révolutions de poursuite DSN pour obtenir 100 m (1σ) au début de la descente ; avec 1 révolution, la dispersion de Δv passe de 4,5 à 12,2 m/s. Notre chaîne part de l'apoapse et vole ~6 h en balistique (P1′, Q8).
- **Avis** : justifier la descente directe dans le papier, avec le cas de navigation dégradé (1,5 km) et les TCM déjà chiffrées (P1′) ; reprendre si possible les deux scénarios de navigation de l'appel d'offres ESA 1-13230 (vision ; inertiel + lien RF avec l'orbiteur).

### Q29. Lander principal L4, et l'appel d'offres ESA 1-13230 (13 nov., cycle 3)
- L'ESA retient la NRHO pour le largage (Bayon et al., IAC-25) et a lancé en 2026 « Guidance and Control Design for Enceladus Lander » (1-13230, séparation → contact, divert, PIL, précision 1 km TBC ; agrégateurs, preuve faible). Le lander L4 (~600 kg alloués, EPSC2026-499) est celui que l'ESA regarde ; ENCORE n'a aucune source publique (Q16).
- **Avis** : L4 (600–800 kg, T/W balayé) comme lander principal, ENCORE comme cas de stress à T/W faible ; demander à Tomohiro et S. Lizy-Destrez si l'ISAE est en lien avec un soumissionnaire de 1-13230 (hypothèses, scénarios de navigation), ce qui changerait le positionnement.

### Q30. Le SCvx unique désorbitation + freinage apporte-t-il quelque chose ? (13 nov., cycle 3, objection O9 du Reviewer)
- Le vol balistique de ~6 h n'a pas de commande ; une chaîne séquentielle (ciblage du point d'allumage, puis LCvx du freinage) pourrait donner le même résultat.
- **Avis** : c'est la première expérience à faire en faisabilité (1 nuit) ; si le gain est ~0, le papier vend une « chaîne vérifiable de bout en bout », pas un « optimum joint ».
- **Cycle 5 (tranchée)** : joint initialisé par le séquentiel, même allumage et même arrivée : −0,235 kg (L2), −0,417 kg (L1). Le couplage vaut 0,1–0,2 %.
- **Cycle 4 (largement tranchée)** : à instant d'allumage égal, le joint gagne 0,3–0,4 kg ; un réglage 1-D de l'allumage dans une chaîne séquentielle donne 215,4 kg contre 219,6 kg pour le joint du repo (P22). **Avis** : chaîne séquentielle comme méthode du papier, joint convergé comme vérification ; refaire la comparaison avec les deux chaînes convergées au même allumage et $t_f$ libre.

### Q31. Miceli, Fossà, Beauregard & Lizy-Destrez (GLEX 2020) : comment s'y situer ? (13 nov., cycle 4)
- Chaîne sol ↔ NRHO en CR3BP par programmation non linéaire (Dymos/IPOPT), code LaTOM, **co-écrite par l'encadrante d'Aug** (abstract seulement). C'est l'antériorité la plus proche de l'architecture du candidat n° 1 (avec Ivanyukhin 2020 et Mahajan & Condon 2022), en non convexe.
- Cycle 5 : le titre réel est « Optimal Control of Trajectory of a Reusable Launcher in OpenMDAO/Dymos » (projet étudiant, 2-D, surtout ascension ; la partie NRHO est une simulation préliminaire, et LaTOM ne contient aucune descente depuis la NRHO) : menace faible, mais à citer.
- **Avis** : en parler à S. Lizy-Destrez avant toute phrase de nouveauté ; une comparaison convexe contre NLP (LaTOM) sur la même chaîne serait une figure naturelle du papier et répondrait à l'objection O4 (« référence IPOPT »).

### Q32. Fixer l'instant d'arrivée plutôt que l'allumage ; et quel critère de succès pour le MC ? (13 nov., cycle 5)
- Le coût de la chaîne séquentielle ne dépend de l'horaire que par l'**instant d'arrivée** $t_f$ (V raide : ~150 g/s si l'on arrive trop tôt, ~50 g/s trop tard) ; à arrivée constante, une erreur d'allumage de ±60 s coûte < 5 g (Théoricien).
- Premier MC (Reviewer, NRHO L2, ENCORE, 73–100 tirages, réserve de poussée de 3 %) : 85 % de succès en scénario vision (A), 43 % en inertiel + RF (B) ; tous les échecs de A viennent d'une arrivée tangente à la surface (la trajectoire passe 10–32 m sous la sphère) ; B échoue par la connaissance d'état, pas par la dispersion (dispersion B + connaissance A : 86 %). Le budget de 274 kg n'est jamais limitant (max 228,6 kg). Sans réserve de poussée, la chaîne échoue même en A.
- Calibrage de la navigation (Terrain) : Orbilander (rapport NTRS 20205008712, annexe C.1.1) donne ~300 m 3σ et quelques cm/s par navigation optique par le limbe en halo ; une erreur prise à l'apoapse est amplifiée ~×5 en position et ~×50 en vitesse par le vol balistique (jouet `rf_cov.py`) : **les dispersions doivent être posées à l'allumage**, ou le lien RF doit être actif pendant le vol.
- **Avis** : fixer l'horaire d'arrivée comme variable de conception (recherche 1-D) ; ajouter une porte terminale verticale (cône d'approche) avant tout MC du papier ; critère de succès : à décider avec Tomohiro (100 m / 1 m/s au contact, ou la précision de 1 km TBC de l'ESA plus la coupure P17).

### Q33. Quels capteurs de navigation pour la descente, et à quelle altitude la TRN converge-t-elle ? (14 nov., cycle 1)

- **Question** : le lander (L4 ou ENCORE) aura-t-il une caméra de navigation pendant le vol balistique, un lien RF de distance et de vitesse radiale avec l'orbiteur jusqu'à l'allumage, une TRN (lidar ou caméra, de jour au pôle Sud) et un vélocimètre (NDL, Navigation Doppler Lidar) ? À quelle altitude la TRN converge-t-elle ?
- **Pourquoi** : c'est ce qui fixe le taux de succès de notre chaîne, par seuil (MC du Reviewer, `scripts/2026-11-14/cycle1/reviewer/` : TRN à 5 km → 90 / 75 / 15 % pour 50 / 300 / 1150 m à l'allumage ; TRN à 10 km → 90 %).
- **Mon avis** : borner par $h_{\text{TRN}} \in [5, 30]$ km (Orbilander, annexe C.2.1 : TRN dès ~30 km, < 25 m à 5 km ; amzajerdian2026 : TRN lidar 18–5 km) et comparer B, B + NDL (karlgaard2025 : NDL d'IM-1 actif dès ~8 km, 0,36 m/s) et B + altimètre. À demander à Tomohiro.

### Q34. L'orbiteur relais peut-il se déphaser du lander après le largage ? (14 nov., cycle 1)

- **Question** : dans le concept L4, le lander est-il largué par l'orbiteur relais (déphasage $\tau = 0$ imposé), ou l'orbiteur peut-il manœuvrer pour se déphaser de 1–3 h sur la NRHO avant la descente ?
- **Pourquoi** : la connaissance à l'allumage varie d'un facteur 6 à 7 avec $\tau$ quand le lien RF est coupé avant l'allumage (Terrain, Veille A, Théoricien), et $\tau = 0$ est le cas le moins informatif. Le rapport L4 prévoit l'orbiteur en relais pendant l'atterrissage (§4.3.1.1, via le Terrain au cycle 4 du 13), mais aucune source ne parle d'un phasage.
- **Mon avis** : si $\tau = 0$ est imposé, il suffit de garder le lien RF jusqu'à l'allumage (149–317 m, sous le seuil) ; P24 se réduit alors à une exigence « lien RF continu ». À demander à Tomohiro.

### Q35. Désaccord non résolu : le seuil de connaissance vient-il de la navigation ou de notre RTI ? (14 nov., cycle 1)

- **Débat** : le Reviewer mesure un seuil 75 % → 15 % entre 300 m et 1150 m à l'allumage (TRN à 5 km), mais une RTI à trust region large et 6 résolutions fait remonter le pire cas à 45 % (raté en position de 4,6 km à 10 m ; reste un raté en vitesse de 1,2 m/s). Le Théoricien attribue le reste à l'autorité (T/W 1,47, ~10 min de freinage restant).
- **Mon avis** : les deux contribuent ; il faut refaire le seuil avec une RTI réglée selon la règle $\Delta \gtrsim \lVert\delta x_0/S_x\rVert_\infty$ (journal du 13) et sur L4 (T/W ~4× plus grand), où le seuil devrait reculer.

- **Cycle 2** : avec la porte terminale et une trust region large ($\Delta$ = 5, ≤ 6 résolutions), le pire cas RF (1,27 km par axe) passe de 0/12 à 5/10 (TRN à 5 km) et de 1/12 à 9/10 (TRN à 20 km) (Reviewer). Le Théoricien, à RTI étroite et sans porte, voyait une marche en $\tau$ indépendante de $h_{\text{TRN}}$. **Mon avis** : la lecture du Reviewer est la plus complète (porte + RTI réglée) ; la part « navigation » qui reste est une marche en $h_{\text{TRN}}$. Encore 10–12 tirages par cas : à refaire avec ≥ 40 tirages et un vrai filtre.

- **15 nov., cycle 1 — tranché pour $h_{\text{TRN}} \in [5, 20]$ km** : avec un vrai filtre, la porte et la règle de trust region, 100 % dans les 3 cases ($\tau \in \{0, +2\text{ h}\}$, 40–42 tirages par case ; Théoricien, `scripts/2026-11-15/cycle1/theoricien/stats_kf.txt`) ; ni marche en $h_{\text{TRN}}$ ni en $\tau$. Ce qui reste est une affaire de **capteurs** (cadence, altitude d'activation de l'altimètre : 50–79 % avec des mesures à 45 s) et de **faisabilité en fin d'horizon** (P25). Une marche sous 3 km reste probable (orphee2023glass, Fig. 21), non testée.

### Q36. TRN optique (avec contrainte d'heure locale) ou TRN lidar ? (14 nov., cycle 2)

- **Question** : en 2054 (date visée par L4, équinoxe), le Soleil est à 0–3° au pôle Sud et 10–17° vers 75–80°S (calcul du Terrain, `scripts/2026-11-14/cycle2/terrain/saison.txt`). Orbilander suppose une imagerie de référence prise à la même heure locale que la descente (NTRS 20205008712, App. C.2.1). Faut-il une TRN lidar, indépendante de l'éclairage ?
- **Mon avis** : la contrainte d'heure locale se règle en attendant quelques révolutions de la NRHO (l'heure locale d'arrivée revient à ±0,4 h en ~11 révolutions, ~5,5 jours ; estimation du Théoricien) : elle ne change pas le guidage. Mais la performance d'une TRN optique sous un Soleil à moins de 5° n'est chiffrée nulle part : je pencherais pour une TRN lidar (atrn2025, amzajerdian2026) dans le papier, à confirmer avec Tomohiro.

### Q37. Phase verticale pilotée jusqu'au sol, ou coupure + chute libre comme L4 ? (14 nov., cycle 2)

- **Question** : le MC du cycle 2 pilote la phase verticale jusqu'au contact ; le concept L4 impose une chute libre finale (rapport du comité, §4.3.2.1), avec coupure à $h \le v^2/(2g)$ : ~10 m pour 1,5 m/s, ~18 m pour 2 m/s. Et les missions placent la porte de décision plus haut (Orbilander 250 m avec divert de 25 m ; Chandrayaan-3 stationnaires à 800 m et 150 m).
- **Mon avis** : faire les deux variantes dans le papier (L4 : coupure à 10–18 m, P17 déjà chiffré ; ENCORE : phase pilotée), et une porte à 250 m avec divert et stationnaire de 30 s (coût estimé 15–25 kg par la Veille B, à mesurer).

### Q38. Quels seuils de contact pour L4 et ENCORE ? (14 nov., cycle 3)

- **Question** : quelle vitesse d'impact les jambes admettent-elles (verticale, horizontale, inclinaison) ? Le MC utilise le critère d'Orbilander (< 2 m/s vertical, < 0,5 m/s horizontal, NTRS 20205008712, Exh. 3-10).
- **Pourquoi** : pour L4 (coupure + chute libre), la hauteur de coupure est fixée par $h_c \le (v_{\max}^2 - v_c^2)/(2g)$ : 10 m donne ≤ 1,54 m/s (39/40), 18 m donne 2,02 m/s (0/40 à 2 m/s, 40/40 à 2,5 m/s) (Reviewer, `scripts/2026-11-14/cycle3/reviewer/`). IM-1 a cassé une jambe à ~2,7 m/s (preuve faible, presse).
- **Mon avis** : prendre 2 m/s avec $h_c$ ≈ 10 m comme nominal, et montrer la courbe succès($h_c$) ; ajouter le cas « altimètre perdu » (P20), où la coupure à 10 m devient délicate. À demander à Tomohiro.

### Q39. Quel σ TRN nominal pour Encelade ? (15 nov., cycle 1)

- **Question** : capteur seul (< 1 m à 10 km, amzajerdian2026tsl §II ; le Théoricien prend max(5 m ; 0,5 % h)), système complet (~13 m à 1σ au contact chez GLASS, orphee2023glass Tab. 9 ; le Reviewer prend ≥ 20 m), ou dominé par l'erreur de la carte Cassini (50–300 m, [SUPPOSÉ], bland2018 non lu) ?
- **Pourquoi** : le succès du guidage dépend surtout de la cadence et de l'altimètre, mais la **précision par rapport au site** dépend du biais de carte, qu'une cadence élevée ne moyenne pas. Avec 50 m à 1σ par axe, la porte de 50 m serait manquée dans ~61 % des cas (Veille B, biais gaussien supposé), alors que le critère ESA de 1 km TBC resterait tenu.
- **Cycles 2–3** : le biais passe en entier dans la position vraie, le guidage reste intact (Théoricien) ; réseau Cassini 37 / 36 / 57 m à 1σ (bland2020shape, lu partiellement), rattachement au repère IAU ~10² m au pôle Sud ; Mars 2020 visait un site défini sur la carte (restrepo2022lunamaps).
- **Mon avis** : $\sigma_{\text{carte}}$ nominal 40 m, balayage {0, 40, 100, 300} m ; critère principal dans le repère de la carte, critère secondaire de 1 km au site (IAU). À demander à Tomohiro : quelle carte de référence suppose l'ESA pour L4 ?

### Q40. Porte terminale molle et repli : réglage d'implémentation ou contribution ? (15 nov., cycle 1)

- **Question** : le mode d'échec dominant avec des capteurs dégradés est l'infaisabilité des dernières replanifications (P25). Les remèdes standard (ensemble terminal, pénalité exacte, repli sur le plan précédent : buerger2025etube Alg. 1) relèvent-ils d'une sous-section d'implémentation, ou d'un résultat (faisabilité récursive avec horizon décroissant) ?
- **Avis des agents** : Terrain : règle d'implémentation tant qu'il n'y a pas de garantie ; Veille A : explication structurelle compatible avec les données, non prouvée ; Reviewer : condition de survie du candidat 1.
- **Cycle 2** : testée : 37/40 contre 33/40 (p = 0,125), 0 passage sous la surface ; le repli est nuisible ; un lemme de faisabilité vérifié explique l'effet et prédit (confirmé) qu'une réserve constante nuit. Les 3 échecs restants viennent de la loi verticale.
- **Mon avis** : la tester d'abord (40 tirages appariés avec les capteurs dégradés). Si elle remonte 50–79 % vers 100 %, une preuve de faisabilité récursive serait la partie « théorie » du papier qui manque à Aug ; c'est aussi la réponse côté guidage aux appels ESA 1-13392 et 1-13409 (preuves faibles).

### Q42. Faut-il dimensionner le profil de réserve de poussée par une contrainte de chance sur la faisabilité ? (15 nov., cycle 2)

- **Question** : le lemme du cycle 2 donne $P(\text{faisable au nœud } j) \ge P\big(4\lVert\delta r\rVert/T^2+3\lVert\delta v\rVert/T\le\mu_j/\sqrt3\big)$, calculable avec la covariance d'innovation du filtre. Choisir le profil $\beta(t)$ du plan nominal sous cette contrainte (coût en ergols contre probabilité de faisabilité) est un problème de conception convexe.
- **Pourquoi** : c'est le premier endroit depuis le 11 où l'incertitude (CC) entre naturellement dans le guidage, avec une variable non scalaire (le profil $\beta(t)$). Il contredirait en partie la « carte de trivialité » (`DECISION.md` §5).
- **Mon avis** : à tester au début de l'exécution (profil « β = 3 % jusqu'au nœud 32 puis 0 » d'abord) ; si un profil optimisé bat nettement les profils simples, c'est la contribution théorique du papier. Avis à discuter avec Tomohiro.

### Q43. Peut-on assumer « atterrir où l'on est » sous la porte ? (15 nov., cycle 3)

- **Question** : avec $k_p$ = 0 sous la porte, le cas dégradé passe à 40/40, mais l'écart horizontal au contact atteint 46 m (p95 38 m). Accepte-t-on ce posé (règle de la porte de décision des missions), ou faut-il un divert LCvx à la porte pour viser < 20 m ?
- **Mon avis** : l'assumer comme nominal et publier la distribution de l'écart ; garder le divert LCvx comme variante si Tomohiro veut un critère de précision plus strict.

### Q41. Quelle taille de MC viser pour le papier ? (15 nov., cycle 1)

- **Question** : afficher une borne de Wilson (≥ 300 tirages sans échec pour une borne basse de ~99 %) ou suivre la règle NASA « 99,73 % avec 10 % de risque consommateur » (2000 tirages ; orphee2023glass, d'après Hanson & Beard 2012) ?
- **Contrainte** : 13–30 s par tirage sur cette machine à 2 cœurs, soit ~10 h pour 2000 tirages.
- **Mon avis** : 300 tirages par variante pendant l'exécution, 2000 sur le cas final, lancés sur une nuit entière ou sur la machine d'Aug.
- **16 nov.** : Hanson & Beard lu en version ouverte (hanson2010mctp, §4.1 Tab. 2) : démontrer 95 % avec 10 % de risque consommateur demande 45 tirages sans échec (77 avec un échec), 99 % en demande 230 (388), 99,73 % en demande 852 (1440). Avis inchangé, avec une précision : viser **99 % dans le repère de la carte** (≥ 230 tirages sans échec) ; au site vrai, publier le calcul analytique (Veille B, `scripts/2026-11-16/cycle1/veilleB/CRITIQUE.md`).

### Q44. Quel critère de précision principal : site vrai ou repère de la carte ? (16 nov., cycle 1)

- **Constat** : avec $\sigma_{\text{carte}}$ = 40 m par axe horizontal, « < 100 m du site vrai » plafonne à 95,6 % par le biais seul et ~93 % avec l'erreur de guidage (91,2 % mesuré, 73/80) ; dans le repère de la carte, 80/80 (Reviewer, `scripts/2026-11-16/cycle1/reviewer/stats_V1map_L2.txt`).
- **Mon avis** : critère principal dans le repère de la carte (c'est là que les dangers sont cartographiés ; Mars 2020 vise sa carte, restrepo2022lunamaps §III.C), critère secondaire au site vrai avec $\sigma_{\text{carte}}$ affiché, et le « 1 km TBC » de l'ESA (1-13230, preuve faible) en troisième. Biais tiré par graine pour la statistique principale, plus deux lots figés à 98 et 121 m dans des directions défavorables (Hanson §2.1–2.2, Veille B). À valider avec Tomohiro (Q39).

### Q45. Ajouter une marge de hauteur au critère de succès ? (16 nov., cycle 1)

- **Constat** : $h_{\min}$ pendant le freinage descend à 0,87 m (avec biais) et 3,25 m (sans), toujours quand $\nu > 10^{-3}$ aux nœuds 36/38 ; le critère actuel ($h_{\min} > 0$) ne le voit pas ; avec $h_{\min} > 10$ m, V1 perdrait 4 tirages de plus sur 80 (Reviewer).
- **Mon avis** : oui, $h_{\min} > \max(10\ \text{m}, 3\sigma_z)$, pré-enregistré avant le prochain MC ; c'est le critère sous lequel $\beta^\star$ peut gagner. Aucune exigence chiffrée publiée trouvée (Terrain). Le plancher en contrainte de chance sur l'estimé n'est **pas** le bon remède : il agit là où l'on est déjà ~80 m au-dessus (Théoricien) ; mieux vaut imposer le plancher sur la trajectoire continue jusqu'à la porte et supprimer la cause ($\nu$ aux nœuds 36/38).

### Q46. Supprimer la replanification du nœud 38 ? (16 nov., cycle 1)

- **Constat** : le saut d'estimé au nœud 38 est endogène (8 graines sur 8 où $\nu_{36} > 10^{-3}$, aucune autre au-delà de 0,1 m/s ; Théoricien A3) ; le garantir demanderait $\Delta\beta \approx$ 9,6 % (Reviewer).
- **Mon avis** : oui, à tester : figer le plan au nœud 36 et passer à une loi terminale (comme le P66 d'Apollo, Terrain). Cela rend aussi la contrainte de chance nœud par nœud bien posée (sauts exogènes).
- **Tranché au cycle 2 (16 nov.) : non.** Sans replanification au nœud 38, 3 crashs sur 80 (graines 40, 95, 98), tous parmi les cas où $\nu_{36} > 10^{-3}$ : la dernière replanification rattrape un plan infaisable (Reviewer, `scripts/2026-11-16/cycle2/reviewer/stats_N38.txt`, recalculé par le critique). Apollo figeait bien le guidage vers 46–150 m (Kraft et al. 1970), mais après une phase d'approche qui gardait de l'autorité. On garde le nœud 38 et on réduit $\nu_{36}$ par $\beta^\star$.

### Q47. Quelle masse de référence pour T/W ? (16 nov., cycle 1)

- **Constat** : 500 N / 3000 kg / $g_E$ = 0,1135 m/s² donne T/W = 1,47 à l'allumage ; le Théoricien utilise $\rho$ = 0,178 m/s², soit 1,57 (masse en fin de freinage, ~2810 kg [SUPPOSÉ]). La borne 1-D $\beta(h) = (1-1/N_0)\Delta h/h$ a un coefficient de 0,32 ou 0,36 selon le choix.
- **Mon avis** : écrire T/W à l'allumage dans le papier (1,47) et utiliser la masse instantanée dans le lemme ; le dire explicitement.

### Q48. Quel critère de sûreté pré-enregistrer pour le grand MC ? (16 nov., cycle 2)

- **Constat** : le critère binaire $h_{\min} > 10$ m n'a pas de puissance à n = 80 (4 cas sous le seuil : p ≥ 0,125 même si tout est gagné) ; le Wilcoxon sur $h_{\min}$ est un mauvais test de sûreté (la variante qui percute le sol 3 fois le « gagne », p = 0,014) ; les gains de $\beta^\star$ dépendent du seuil (3/0 à 10 m, 13/0 à 30 m) (critique du cycle 2, `scripts/2026-11-16/cycle2/CRITIQUE.md`).
- **Mon avis** : pré-enregistrer, avant le run de 388 tirages sur graines neuves : (i) le critère binaire (succès ET $h_{\min}$ > 10 m) ; (ii) une borne supérieure de Clopper-Pearson sur $P(h_{\min} < 10\ \text{m})$ et le quantile 1 % de $h_{\min}$ avec bootstrap apparié ; (iii) le test apparié sur $\nu_{36}$. Plus de seuil choisi après coup.

### Q49. Quelle règle quand les deux dernières replanifications sont infaisables ? (16 nov., cycle 3)

- **Constat** : les 2 crashs de V1 sur 70 graines neuves ont $\nu_{36}$ et $\nu_{38}$ > 1e-3 à la fois (les deux plus grands $\nu_{36}$ de la série) ; les 12 autres cas à $\nu_{36}$ élevé ont $\nu_{38} \le 2\cdot10^{-9}$ et se posent (critique du cycle 3). Apollo refusait une correction d'altitude trop forte et abandonnait si la poussée commandée divergeait (Bennett 1970, NTRS 19700024568, Terrain) ; Chandrayaan-3 et SLIM refont leur ciblage en stationnaire à 150/60 m et 50 m (Terrain).
- **Mon avis** : garder $\beta^\star$ (qui supprime presque tous les $\nu_{36}$ élevés) et ajouter une règle de repli testable : si $\nu_{38} > 10^{-3}$, passer à une loi de vitesse verticale type P66 ou à un court stationnaire ; rejouer 158 et 161 avec cette règle avant de l'adopter. Ne pas refuser la correction de navigation (HAKUTO-R M1).
- **Cycle 4 (16 nov.)** : la loi P66 pré-enregistrée **échoue** (5 contacts durs sur 5 déclenchements : à 200–240 m le véhicule file encore à 9–11 m/s, une loi pensée pour une faible vitesse horizontale ne suffit pas à T/W 1,5) ; une variante post hoc (`fb38=5` : reciblage en descente, palier à 40 m) pose 5/5 et 20/20 en déclenchement forcé, +1,5 à +21 kg. **Avis mis à jour** : $\beta^\star$ d'abord (la règle ne s'y déclenche jamais), `fb38=5` en filet, à pré-enregistrer tel quel et confirmer sur graines neuves avec un test forcé sur ≥ 50 graines (Reviewer, `scripts/2026-11-16/cycle4/reviewer/`).

### Q50. Estimer le biais de carte dans l'EKF ? (16 nov., cycle 3)

- **Constat** : graine 109 : l'EKF, qui ne modélise pas le biais TRN, est incohérent (NEES 135–194 pour 6) et convertit la bascule TRN → altimètre en erreur de vitesse verticale (+0,21 m/s), d'où $h_{\min}$ ≈ 5,3–5,9 m, que la réserve ne corrige pas (Théoricien, `scripts/2026-11-16/cycle3/theoricien/t2.txt`).
- **Mon avis** : oui, ajouter 3 états de biais TRN (marche aléatoire très lente) à l'EKF ; tester d'abord le contrefactuel `smapz=0` sur la graine 109. Mécanisme [SUPPOSÉ] tant que ce n'est pas fait.
- **Cycle 4 (16 nov.)** : contrefactuel fait ($h_{\min}$ 5,9 → 37,1 m sans biais vertical : mécanisme confirmé) ; EKF à biais (`ebias=1`) cohérent (NEES6 6,9 contre 142,7 sur 20 graines), $h_{\min}$ min 31,8 contre 19,7 m, +0,3 kg ; cas favorable (covariance initiale du biais = vraie), $q_c$ non balayé. **Avis** : `ebias=1` par défaut au run du 17, avec un balayage de $q_c$ et de la covariance initiale (Théoricien, `scripts/2026-11-16/cycle4/theoricien/`).

### Q51. Corriger `seq.target` dans les scripts ? (16 nov., cycle 3)

- **Constat** : `seq.target` (`scripts/2026-11-13/cycle4/theoricien/seq.py`) s'arrête à 59 itérations sans signaler la non-convergence (erreur au périapse 1,6 km renvoyée sans alerte) ; c'est ce qui a faussé les ergols de P3 au cycle 2. Code de recherche, pas du projet.
- **Mon avis** : au run du 17, faire de l'homotopie (`target_homot` dans `scripts/2026-11-16/cycle3/theoricien/mc_term_TR.py`) la valeur par défaut et ajouter un test de convergence qui lève une erreur.

- **Réglée le 17 nov. (cycle 1)** : homotopie par défaut et `TargetingError` au-delà de 1 m d'erreur au périapse (`autonomy/targeting.py`, `tests/test_targeting.py`, `scripts/2026-11-17/cycle1/ingenieur/`). Le nominal L2 des MC est 216,774 kg (et non 215,37 kg).

### Q52. Où le site d'atterrissage est-il défini : sur la carte ou en éphémérides ? (17 nov., cycle 1)

- **Constat** : avec le biais de carte estimé dans l'EKF (`ebias=1`), le guidage vise le site en repère éphémérides ; l'erreur au site de la carte vaut alors ~$\lVert\hat b_{c,h}\rVert$ (corrélation 0,90, Reviewer). Viser $\hat r_h + \hat b_{c,h} = 0$ (`aimmap=1`) réduit l'erreur carte de 6,4 m en moyenne (p = 0,005, 20 graines, exploratoire), sans changer le site vrai, les ergols ni $h_{\min}$ (Ingénieur, `scripts/2026-11-17/cycle1/ingenieur/aim_stats.txt`).
- **Mon avis** : si les dangers sont cartographiés sur la carte de référence (Q44), le site est défini sur la carte et `aimmap=1` est le bon réglage ; à pré-enregistrer et confirmer sur graines neuves. À valider avec Tomohiro.

### Q53. Re-propager la référence avant chaque replanification ? (17 nov., cycle 1)

- **Constat** : la RTI prend comme référence l'état de la solution convexe, qui contient la commande virtuelle : l'hypothèse H2 du lemme est fausse dès que $\nu \ne 0$, et le défaut devient un saut endogène (Prop. 3 du lemme v2, Théoricien). Re-propager depuis $\hat x_j$ coûte ~10 lignes et +10–15 % de calcul ; mais `sub` saute le plancher si la référence passe sous la surface (Ingénieur).
- **Mon avis** : oui, comme option `reprop=1`, après avoir corrigé le saut silencieux du plancher ; test apparié sur les graines à $\nu_{36} > 10^{-3}$ du confirmatoire.

### Q54. Quelle ambition pour le papier : IAC 2027 seul, ou IAC puis JGCD ? (17 nov., cycle 1)

- **Constat** : le Reviewer juge le n° 1 suffisant pour l'IAC 2027 comme étude de faisabilité si le confirmatoire tient (il tient : 230/230 × 2), insuffisant pour un JGCD sans loi classique dans le même MC, sensibilité capteurs, lander sourcé (L4 ou balayage de T/W), IPOPT et poussée minimale (`scripts/2026-11-17/cycle1/reviewer/MANQUES_PAPIER.md`).
- **Mon avis** : viser l'IAC 2027, et garder les nuits 18–23 pour les manques 1–6 du Reviewer, qui rendraient plausible une Engineering Note JGCD. À trancher avec Tomohiro.

### Q55. Ridderhof & Tsiotras 2021 couvre-t-il $\beta^\star$ ? (17 nov., cycle 1)

- **Constat** : titre et abstract seulement (« stochastically derived throttle margins », JGCD 44(3), 2021) ; aucune version ouverte légale (Veille, Théoricien).
- **Mon avis** : ne plus écrire que la réserve stochastique est nouvelle avant de l'avoir lu ; ce qui nous resterait probablement : marge libérée entre replanifications, certificat $m_j$, sauts d'innovation EKF, validation CR3BP. PDF demandé à Aug (`PAPIERS_A_TROUVER.md`). Cycle 2 : la thèse de Ridderhof (Georgia Tech, 2021) est ouverte mais le proxy refuse le dépôt ; d'après résumé et poster [SUPPOSÉ], sa marge protège la saturation d'une rétroaction affine, pas la faisabilité d'une replanification.
- **Réglée le 19 nov. (cycle 1)** : ch. 2 de la thèse et SciTech 2019 lus en entier (PDF déposés par Aug). La marge stochastique variable dans le temps est **déjà publiée** (lemme 2.3.4, th. 2.3.5, tab. 2.2) : ne plus la revendiquer. Elle protège la saturation d'une rétroaction affine (état connu, bruit brownien, pas de replanification) ; reste à nous la faisabilité de la replanification sous sauts d'EKF, la réserve libérée et l'allocation log-concave, à situer aussi face à leung2023tdo et à Açıkmeşe, Carson & Bayard 2011 (Q72). Nouvel énoncé : `scripts/2026-11-19/cycle1/reviewer/NOUVEAUTE_v2.md`.

### Q56. Comment définir l'infaisabilité dans le papier, et corriger le poids de $\nu$ ? (17 nov., cycle 2)

- **Constat** : les $\nu_{36} > 10^{-3}$ du confirmatoire sont faisables sans $\nu$ ($\mathcal E_{36}$ 10/10) : la pénalité $\ell_1$ n'est pas exacte face à la porte molle quand $\tau_k \gtrsim$ 90–110 s (Prop. 6, Théoricien) ; poids ×2 ⇒ $\nu_{36}$ ≤ 2,5e-9 en boucle fermée sur 10/10 (Ingénieur), mais le ×2 ne suffit pas pour $\tau \gtrsim$ 190 s.
- **Complément du 18 nov.** : à poids uniforme, les $\mathcal E_j$ des nœuds 16–24 sont déjà infaisables (4 graines certifiées ; 9/230 contre 10/230 tirages) : la pondération amplifie $\nu$ sans créer d'infaisabilité (journal du 18, §4).
- **Mon avis** : définir l'infaisabilité par $\mathcal E_j$ (un SOCP de plus), pas par un seuil sur $\nu$ ; adopter un poids par intervalle $\lambda_k$ conforme à la Prop. 6 par un amendement pré-enregistré sur ≥ 230 graines neuves ; garder le confirmatoire actuel comme résultat principal.

### Q57. Quelle loi classique comme référence ? (17 nov., cycle 2)

- **Constat** : une E-guidance à une phase s'écrase ou pose avec +88 kg et manque la porte ; les agents la jugent non loyale (règle de $t_{go}$, marge de poussée différente) ; Han, Jo & Ho 2024 donnent +4 à +11 % pour les lois classiques terminales et une règle de loyauté (§V.B).
- **Mon avis** : loi à poussée fixe $(1-\beta)\bar a$, direction seule commandée, type Apollo P63 (avec cible intermédiaire haute et allumage choisi à bord), même réserve que le convexe, réglage pré-déclaré sur graines d'exploration ; en complément, comparaison terminale à la Han depuis un état commun. Lire Klumpp 1974 (Apollo) avant d'écrire.

### Q58. Garder le filet `fb38=5` dans la configuration du papier ? (17 nov., cycle 2)

- **Constat** : jamais déclenché sur 230 + 210 tirages ; forcé : 60/60, 0 crash, ~+2,8 kg (non apparié) ; hors de portée du lemme ; un déclenchement à 200 m n'a plus de marge d'arrêt dès $\lvert v_z\rvert \ge$ 4,6 m/s (Théoricien).
- **Mon avis** : le garder (il ne coûte rien quand il ne se déclenche pas) et le présenter avec ses bornes ; test supplémentaire avec un saut vertical de 0,5–1 m/s injecté au nœud 38.

### Q59. Quelle configuration pour le papier : figée (cycle 1) ou corrigée (poids de $\nu$) ? (17 nov., cycle 3)

- **Constat** : la configuration figée a 290/290 en L2 et 230/230 en P3 ; la corrigée supprime les artefacts de l'indicateur $\nu_{36}$ et remonte $h_{\min}$ minimal (31 m contre 23,8 m) en L2, mais déplace $\nu$ vers les nœuds 16–24 sur quelques tirages et n'a pas de confirmatoire P3 ; la règle « le cycle 1 reste principal » a été décidée pendant le run (journal, cycle 3).
- **Mon avis** : garder la figée comme résultat principal du papier IAC ; présenter la corrigée comme confirmatoire secondaire ; ne basculer qu'après un confirmatoire P3 neuf avec $c$ = 2 (ou $F_g$), règle écrite avant le premier tirage.

### Q60. La loi classique doit-elle être à poussée fixe ? (17 nov., cycle 3)

- **Constat** : Apollo module la manette sous 57 % (Klumpp 1971, lecture partielle) ; à poussée strictement fixe, notre P63 ne pose pas le nominal (fenêtre d'allumage ~3 s) ; la borne théorique à poussée fixe est à +0–1,2 % de l'optimum au bon allumage, au bord d'une falaise de faisabilité (Théoricien).
- **Mon avis** : non : loi de Klumpp fidèle (saturation puis manette, seuil ≥ 75 % car 57 % donnerait T/W < 1 sur Encelade), même réserve que le convexe ; la variante à poussée fixe seulement comme borne.

### Q61. Quelle phrase sur l'écart loi classique / convexe dans le papier ? (18 nov., cycle 1)

- **Constat** : MC apparié pré-enregistré, graines neuves 730–789 : chaîne convexe 60/60, loi de Klumpp figée 60/60, +23,6 kg [22,8 ; 24,4] (+10,7 %) ; au nominal, ≈ 23 kg viennent du calage (allumage avec ~7 s de marge sur une falaise de faisabilité, arrivée ~320 s plus tard que l'optimum) et ≤ 1,6 kg de la forme de la loi (Théoricien, boucle ouverte). Johnson et al. 2020 trouvent −11,5 % pour FP2DG face à un Apollo réglable, surtout grâce à l'allumage (§II.A).
- **Mon avis** : écrire « la loi classique figée pose aussi (aucune différence de succès détectée) et consomme +23,6 kg ; l'écart vient du calage, que le convexe choisit lui-même sans falaise » ; ne pas écrire « les lois classiques coûtent 10 % », ni « aussi fiable », ni « minorant ».

### Q62. Faire un contrôle « allumage oracle » pour séparer calage et forme de loi en boucle fermée ? (18 nov., cycle 1)

- **Constat** : l'attribution « calage ≈ 23 kg / forme ≈ 1,6 kg » repose sur des références convexes en boucle ouverte (SCvx, optimum local, cible au site sans porte) ; le Reviewer propose une branche K avec l'allumage optimal connu (fuite volontaire et déclarée), exploratoire, ~30 tirages ; et une variante K avec le profil $\beta^\star(t)$ pour fermer l'asymétrie de réserve (effet ≤ 2,3 kg).
- **Mon avis** : oui, à la prochaine nuit, sur 30 graines d'exploration, en déclarant la fuite ; c'est ce qui rend l'attribution [PUBLIABLE].
- **Fait au cycle 2 du 18** (exploratoire, 930–959) : l'oracle récupère 14,5 kg [13,1 ; 15,9], résidu +8,7 kg [7,4 ; 10,0] (borne basse) ; pas de contradiction avec la boucle ouverte (Reviewer). Reste : K avec $\beta^\star(t)$, et une confirmation sur graines neuves si l'on veut citer la décomposition.

### Q63. Garder le seuil d'allumage 0,88 ou tester 0,89 ? (18 nov., cycle 1)

- **Constat** : 0,88 : 30/30 en exploration, 60/60 en MC ; 0,90 : 23/30 (7 chutes de la falaise) pour −9,0 kg ; 0,89 non testé.
- **Mon avis** : garder 0,88 (gelé, confirmé) ; 0,89 en exploration au plus, pour tracer la courbe « coût de la marge / taux de succès », qui est en soi un résultat sur la loi classique (la falaise).

### Q64. Le cumul 350/350 peut-il être présenté comme une seule campagne ? (18 nov., cycle 1)

- **Constat** : les graines 440–499 (17 nov.) ont tourné avec `mc_final_v2.py` (option `aimmap`=0 par défaut, gestion des exceptions, copie locale du ciblage), les 290 autres avec `mc_final.py` ; comportement supposé équivalent, non démontré.
- **Mon avis** : rejouer 5 graines de 440–499 avec `mc_final.py` et comparer champ par champ (≈ 2 min) ; sinon, une note de bas de page et des bornes par campagne.
- **Réglée au cycle 2 du 18** : 5 graines identiques sur 463 champs ; « deux révisions de script, comportement identique ».

### Q65. Mettre la porte haute et le cône de descente dans la référence convexe `brake` ? (18 nov., cycle 2)

- **Constat** : la référence convexe en boucle ouverte vise le site à vitesse nulle, sans porte haute ni cône ; Klumpp vise la porte de 50 m puis la phase terminale. La marge d'allumage du convexe (≥ 56 s au-delà de la falaise de Klumpp) et la part « forme de loi » (≤ 1,6 kg) en dépendent.
- **Mon avis** : oui, avant d'écrire ces deux chiffres dans le papier ; et un certificat d'infaisabilité (Phase I sur $\lVert\nu\rVert$) pour borner le bord de $\mathcal K$ par en haut.

### Q66. Comment présenter la loi de Klumpp dans le papier : seuil figé seul, oracle, ou courbe ? (18 nov., cycle 2)

- **Constat** : seuil figé 0,88 : 60/60 et 30/30, +23,2 à +23,6 kg ; oracle : borne de ce que vaudrait Klumpp au mieux de son calage (+8,7 kg, impossible en vol) ; courbe du seuil : la falaise entre 0,88 et 0,89, ~3–5 kg par centième.
- **Mon avis** : seuil figé comme résultat principal (pré-enregistré) ; oracle et courbe dans le corps, étiquetés exploratoires ; le message : la loi classique paie sa falaise, le convexe n'en a pas (≥ 56 s de marge au nominal).

### Q67. Garder le critère principal « < 100 m du site de la carte » ? (18 nov., cycle 3)

- **Constat** : le biais horizontal de carte est quasi inobservable (erreur relative médiane 0,93) ; le critère carte ne voit pas un filtre optimiste (site vrai 20/30, critère carte 30/30) et pénalise un filtre prudent (graine 974 : contact sain à 71 m du site vrai, 114,5 m du site de la carte).
- **Mon avis** : ne pas changer le critère des campagnes déjà pré-enregistrées (ce serait guidé par les résultats) ; dans les prochains pré-enregistrements, rapporter carte ET site vrai en co-principaux ; et dire dans le papier que la précision au site vrai est fixée par la carte, pas par le guidage.

### Q68. Tester la voie verticale avant d'écrire « robuste à la navigation » ? (18 nov., cycle 3)

- **Constat** : les cas (i)–(iii) testent surtout la carte horizontale ; ni biais ou perte d'altimètre, ni erreur de poussée (−1 à −3 %), ni rejet des aberrants (le filtre n'en a pas, alors que SPLICE en a un : fritz2022splicenav §II-B) ; bruits TRN ×2 : $h_{\min}$ 16,1 m, NEES 28.
- **Mon avis** : oui, c'est la prochaine étape (une nuit) ; d'ici là, « aucune métrique de sécurité ne bouge pour un désaccord ×2 de la carte ou du bruit TRN » est la seule phrase défendable.

### Q69. Mesurer l'exactitude de la relaxation partout et ajouter un garde-fou ? (18 nov., cycle 3)

- **Constat** : le premier itéré du SCvx à l'allumage n'est pas exact ($\varsigma$ 0,6–0,95, nœuds 1–8) quand $\nu$ domine, y compris à $T_{\min}$ = 0 ; jamais exécuté ; le simulateur brûlerait $m_k\sigma_k$ en ne poussant que $m_k u_k$.
- **Mon avis** : mesurer $\varsigma$ à chaque sous-problème dans tous les MC (y compris $T_{\min}$ = 0) et refuser d'exécuter un plan avec $\max_k\varsigma_k > 10^{-4}$ ; c'est un point à écrire honnêtement dans le papier.

### Q70. Quelle poussée minimale pour ENCORE ? (18 nov., cycle 3)

- **Constat** : aucune source publique sur la modulation ni le rallumage du moteur H2/O2 d'ENCORE (Q1, Q20) ; jusqu'à $T_{\min}/T_{\max}$ = 0,4, le guidage ne coûte rien au nominal (arc singulier) et +0,85 kg en MC ; 0,6 : +0,76 kg au nominal ; 0,8 : +9,6 kg et risque d'horizon dégénéré ; la phase terminale ne respecte pas encore $T_{\min}$.
- **Mon avis** : demander la valeur à la TUM via Tomohiro ; en attendant, présenter le balayage du nominal et un MC à 0,6, avec $T_{\min}$ imposé aussi sous 50 m.

### Q71. Le déficit de poussée non modélisé : quel remède, et quel seuil ? (19 nov., cycle 1)

- **Constat** : un déficit persistant $\delta$ = 2 % (poussée réelle $(1-\delta)$ × commandée), invisible pour le guidage, fait échouer **30/30** tirages exploratoires (filet au nœud 38 vers 300 m, contact à −4,4 m/s, 1,3–2,2 km du site) ; 3 % : 25/25. Le freinage nominal est à poussée maximale sur 30 nœuds sur 40 et $\beta^\star$ n'est libérée qu'en fin de vol ; borne en budget de $\Delta v$ du Théoricien : $\delta_{\max}\approx$ 0,6 % sans compensation. Contrôles sur 5 graines : Isp inchangé → toujours 0/5 (pas la cause) ; $\delta$ compensé idéalement → 4/5 ; $\hat\delta$ estimé par l'accéléromètre et commande $u/(1-\hat\delta)$ → 5/5 (+2 à +4 kg, une graine +20,7 kg avec filet).
- **Mon avis** : remède = estimation $\hat\delta$ par l'accéléromètre **injectée dans la borne de planification** $(1-\beta_j)(1-\hat\delta)T_{\max}$ (exacte au sens de P25 d'après le Théoricien ; la commande compensée seule ne l'est que tant que $\beta_j \ge \hat\delta$). À faire : balayage $\delta \in$ {0,5 ; 1 ; 1,5 ; 2 ; 3 %} avec et sans remède, MC apparié 30 graines à 2 %. **Question pour Aug / Tomohiro / TUM** : quelle dispersion de poussée attendre pour le moteur d'ENCORE (kumar2025thrdyn : ~0,25 % en régime établi, ~2,5 % en transitoire) ?

### Q72. Açıkmeşe, Carson & Bayard 2011 couvre-t-il le lemme P25 ? (19 nov., cycle 1)

- **Constat** : cité par la thèse de Ridderhof (§1.1.1, réf. [34]) pour des marges de commande garantissant la re-résolution d'un MPC robuste ; Wiley, bloqué par le proxy.
- **Mon avis** : à lire avant toute phrase sur P25 ; PDF demandé à Aug (`PAPIERS_A_TROUVER.md`, priorité n° 1). En attendant, P25 est présenté comme une adaptation (leung2023tdo) et non comme une contribution.

### Q73. Le garde-fou sur la relaxation : rejouer le cumul confirmatoire ? (19 nov., cycle 1)

- **Constat** : $\varsigma$ mesuré sur 1288 sous-problèmes ; 2 plans sur 660 auraient été exécutés inexacts, dont 1 à $T_{\min}$ = 0 (graine 1072, $\varsigma$ = 0,27, $\nu \approx 10^{-11}$ : sous-problème faisable) ; sans garde-fou, 3,9 kg brûlés sans poussée, contact identique. « Relaxation exacte sur toutes les commandes exécutées » (18 nov.) est faux en général.
- **Réglée le 19 nov. (cycle 3)** : rejeu sans garde-fou des 60 graines 730–789 : critère identique 60/60, 2 plans exécutés inexacts sur 660 (≤ 1,9 kg), note dans P25.
- **Mon avis** (consensus des 5 agents) : garde-fou actif dans la configuration finale ; ne pas rejouer les 580 tirages (le succès n'est pas en jeu) mais rejouer sans garde-fou 60 graines confirmatoires (730–789) en mesurant $\varsigma$ pour déclarer fréquence et coût.

### Q74. L'altimètre : état d'échelle, démarrage plus bas, marge sur $h_{\min}$ ? (19 nov., cycle 1)

- **Constat** : biais (1 % + 5 m) : $e_z$ +4,3 m, $h_{\min}$ −3,4 m, NEES 53, et +20 m d'erreur au site vrai (la mesure suit la radiale locale, inclinée jusqu'à ~31° sur la verticale du site à l'acquisition ; le biais horizontal de carte, quasi inobservable, absorbe la composante horizontale) ; perte sous 2 km : 30/30 mais $h_{\min}$ minimal 15,7 m ($\sigma_z$ 15,8 m à la porte).
- **Mon avis** : ajouter à l'EKF un état de facteur d'échelle d'altimètre (observable, contrairement au biais fixe, inobservable avec $b_{c,z}$) et tester un démarrage de l'altimètre plus bas ; écrire « 6 m de marge restante » et non « robuste ».

### Q75. Adopter la porte haute dans la référence convexe du papier ? (19 nov., cycle 1)

- **Constat** : à armes égales avec Klumpp (même porte à 50 m, même phase terminale), l'optimum à $t_f$ libre vaut 220,78 kg (au lieu de 217,85 kg) ; K − convexe = 21,8 kg, dont 23,5 kg de calage ; la part « forme de loi » (−1,7 kg) n'est pas mesurable (optimum local du SCvx) ; marge d'allumage ≥ 54 s (bord dans [287,5 ; 290) s, majorant local 295 s par Phase I). Le cône d'approche à 45° n'a pas convergé à $t_f$ libre.
- **Mon avis** : oui, adopter la porte ; retirer « ≤ 1,6 kg de forme de loi » ; tous les chiffres portent la mention « sans cône » tant que l'homotopie sur l'angle du cône n'est pas faite.

### Q76. Poussée minimale : la limite physique d'ENCORE ? (19 nov., cycle 1)

- **Constat** : le poids en fin de descente vaut 0,62–0,63 $T_{\max}$ : au-delà de $\chi \approx$ 0,62, plus de descente à vitesse constante possible sans coupure. À $\chi$ = 0,6 (imposé jusqu'au contact, phase terminale et filet compris) : 30/30, mais **+4,0 kg** apparié [3,2 ; 4,7] (5 fois le coût du nominal : les dispersions se corrigent par des arcs quasi balistiques que $T_{\min}$ interdit).
- **Mon avis** : complète Q70 : demander à la TUM la plage de manette et la capacité de rallumage ; présenter le balayage $\chi$ ∈ {0,4 ; 0,5 ; 0,6}.

### Q77. Quel remède au déficit de poussée pour le papier : `dhat=1`, A′, A″ ? (19 nov., cycle 2)

- **Constat** : à $\delta$ = 2 % (graines 1000–1029) : commande compensée (`dhat=1`) 30/30, +4,0 kg, $h_{\min}$ min 10,2 m, non couverte par P25 quand $\beta_j < \hat\delta$ ; borne $(1-\beta_j)(1-\hat\delta)T_{\max}$ (A′) 25/30 avec 17 filets (latence de l'estimé, corollaire B) ; oracle calibré (R4′) 29/30 mais trajectoire qui plonge.
- **Mon avis** (consensus des 5 agents) : **A″ = borne $\min(1-\beta_j, 1-\hat\delta)T_{\max}$ + commande compensée**, démontrable avec $\beta_{\text{eff}} = \max(\beta_j, \hat\delta)$ ; à tester le 20 à $\delta$ ∈ {−1 ; 0 ; 0,8 ; 2 %} avec un estimateur aux moindres carrés pondérés par $\lVert u\rVert^2$. Reste à trancher : redimensionner $\beta^\star$ pour couvrir aussi le déficit (≥ +9 kg) ou écrire que, sous déficit, les sauts de navigation tardifs ne sont plus certifiés.

### Q78. Le repli (b) du garde-fou ? (19 nov., cycle 2)

- **Constat** : reprendre le plan précédent décalé a fait passer la graine 1021 (R4′) sous la surface ; sans garde-fou elle réussit.
- **Mon avis** : conditionner (b) à $\nu_{j'} \approx 0$ et $\lvert\Delta\hat\delta\rvert < 10^{-3}$, sinon (a) prolongé puis (c) ; test avant/après sur 1015, 1021, 1072.

### Q79. Plancher d'altitude entre les nœuds ? (19 nov., cycle 2)

- **Constat** : `hfloor` n'est imposé qu'aux nœuds (45 s) ; sous autorité réduite (R4′) la trajectoire descend à 28 m et −19 m aux nœuds 12–28 (médiane 1197 m contre 2620 m).
- **Mon avis** : contrainte sur des sous-nœuds ou cône de pente avant tout confirmatoire ; vérifier $h$ dense sur le cumul A (non en cause a priori : ~2,6 km).

### Q80. Nouvelle plage de graines exploratoires ? (19 nov., cycle 2)

- **Constat** : 0–1089 utilisées ; il reste 1090–1099 en exploration ; 1100+ réservées aux confirmatoires.
- **Mon avis** : à partir du 20, **2000–2999 pour l'exploration**, 1100–1999 pour les confirmatoires ; Aug peut changer ce choix dans `CONSIGNES.md`.

### Q81. Le plan du confirmatoire du 21 (19 nov., cycle 3)

- **Constat** : A″ (`dhat=3 dhf=rls gb=1`) fait 30/30 à $\delta$ = 2 % et 0,8 %, −0,01 kg sans déficit (exploratoire, 2000–2029) ; jamais testé à $\delta$ < 0 ni avec un biais d'accéléromètre plus fort.
- **Mon avis** : le 20, tester A″ à $\delta$ = −1 et −2 %, balayer $e_u$ (100, 300 µg), ablation de la borne (`dhat=1 dhf=rls`), MC de C2, corriger `hsub` ; puis plan du 21 haché : ≥ 230 (idéalement 350) graines dans 1100–1999, $\delta$ tiré dans [−2 ; +2] % avec une strate de déficit [0,5 ; 2] %, critère principal inchangé, $h_{\min}$ ≥ 20 m et taux de filet rapportés (seuils à fixer avant), site vrai en co-principal, bras A apparié sur ~100 graines. **À valider par Aug.**

### Q82. Comment écrire l'écart de poussée dans le papier ? (19 nov., cycle 3)

- **Constat** : Apollo 14 : +0,8 % en vol (sur-poussée, bénigne) ; SLIM : $\sigma(\Delta A) \approx$ 1,67 % en conception ; sans remède, −1 % → 30/30, +0,8 % → 9/30.
- **Mon avis** : « deviation » pour Apollo 14, « design dispersion » pour SLIM ; « the planned braking tolerates ≈ 0.6–0.7 % of unmodelled thrust deficit, whereas a 1 % over-thrust is benign » ; aucun vol lu ne chiffre un déficit (Goto et al. 2025 à me trouver).

### Q83. Adopter la proposition C2 (réserve « actionneur ») ? (19 nov., cycle 3)

- **Constat** : C2 avec $\delta_{\text{prior}}$ = 0,8 % rétablit 97,5 % de couverture du certificat pour +0,9 kg au nominal (majorant) ; sans C2, A″ couvre 94,5 % à 0,8 % et 72,7 % à 2 % ; rien avant le nœud 28 dans tous les cas.
- **Mon avis** : MC le 20 (30 graines, $\delta$ ∈ {0 ; 0,8 ; 2 %}) ; adopter si coût ≤ 1 kg sans déficit et $h_{\min}$ non dégradé ; écrire de toute façon « no replan before node 28 is certified ».
- **Mise à jour (20 nov., cycle 1)** : MC fait (14 et 13 paires) : +2,55 kg [+1,70 ; +3,40] à 0,8 %, règle de `PROP_C.md` fautive ($\hat\delta^{\text{pl}}$ négatif). **Abandonné** pour le confirmatoire (unanime).

### Q84. Quel prior de biais d'accéléromètre $s_b$ pour le confirmatoire de A″ ? (20 nov., cycle 1)

- **Constat** : l'IMU seule ne sépare pas $\delta$ d'un biais le long de la poussée ; avec un biais vrai de 100 µg non couvert par le prior de l'EKF ($s_b$ ≈ 31 µg), A″ tombe à 19/30 (300 µg : 0/30) ; avec un prior cohérent de 100 µg, 10/10 ($h_{\min}$ min 12,9 m) (`journal/2026-11-20.md`, cycle 1, §3). Répétabilité constructeur d'un LN-200 : 300 µg avant calibration (preuve faible).
- **Mon avis** : un $s_b$ explicite et sourcé, identique dans la vérité et dans le filtre (Reviewer) ; tester 100 µg cohérent sur 30 graines au cycle 2 ; si ≥ 29/30, tirer le confirmatoire à 100 µg, sinon rester à 31 µg et déclarer la limite. **Question à Tomohiro / TUM : la classe d'IMU d'ENCORE (biais résiduel après calibration en croisière, en µg, 1σ) ?** Cela touche aussi le 350/350 de la configuration A.
- **Mise à jour (20 nov., cycle 2)** : IMU 100 µg cohérente : A et A″ 30/30 à $\delta$ = 0 ; biais 100 µg lié à la poussée : A″ 29/30 ; Apollo 11 : 10–41 µg après calibration. Plan v2 haché avec $s_b$ = 100 µg (reste à confirmer par la classe d'IMU réelle d'ENCORE).

### Q85. Règle du confirmatoire : « 0 échec sur 230–350 » ou « au plus 1 échec sur 390 » ? (20 nov., cycle 1)

- **Constat** : les deux donnent ≥ 99,0 % (CP unilatérale 90 %) ; probabilité de réussir le test si le vrai taux vaut 99,8 % : 0,58 (0 sur 270) contre 0,82 (≤ 1 sur 388) (Théoricien, vérifié par Reviewer et Ingénieur avec scipy).
- **Mon avis** : « au plus 1 échec sur 390 » sur L2, 0 sur 230 sur P3, futilité à ≥ 3 échecs sur les 100 premières graines. Loi de $\delta$ et modèle de débit encore à trancher (uniforme stratifié [−2 ; +2] % et `dmf=1` pour l'instant).

### Q86. Le garde-fou doit-il surveiller $\nu$ ? (20 nov., cycle 1)

- **Constat** : sous biais d'accéléromètre, $\nu$ atteint 3e-3 dès le nœud 16 sans aucun refus de plan : le garde-fou ne contrôle que l'écart de relaxation $\varsigma$ ; seul le filet du nœud 38 rattrape (Expérimentateur).
- **Mon avis** : utile comme détecteur de mode de panne (refus ou replanification si $\nu$ > 1e-3 avant le nœud 38), mais pas avant le confirmatoire du 21 : à tester ensuite, hors configuration figée.

### Q87. Comment écrire la contribution face à Carson & Açıkmeşe, Arenas-Uribe et Nakka ? (20 nov., cycle 1)

- **Constat** : Carson & Açıkmeşe (2006–2011) donnent une re-résolvabilité **déterministe** pour une incertitude bornée (Tech Brief NPO-42754) ; Arenas-Uribe 2026 met un estimé et une borne d'erreur dans une CBF (gravité, additif, faisabilité par variable d'écart) ; Nakka 2026 rapporte une couverture conforme **marginale**.
- **Mon avis** : ni « guarantee » ni « first » ; écrire « a multiplicative engine-efficiency estimate inside the thrust-authority bound of a re-solved convex guidance problem, with re-solvability measured (marginal coverage) on a pre-registered closed-loop MC with the EKF in the loop ». Lire la thèse de Carson 2008 (lien ouvert, à télécharger depuis le Mac) avant d'écrire P25.

### Q88. Un état de biais d'accéléromètre lié au véhicule dans l'EKF : avant ou après le confirmatoire ? (20 nov., cycle 2)

- **Constat** : l'EKF modélise le biais comme un vecteur fixe dans le repère du site ; la poussée tourne de 50–60° pendant le freinage ; avec un biais de 300 µg lié à la poussée, la composante le long de la poussée sort de 6–10σ aux nœuds 36–38 et A″ fait 4/20 même avec un prior cohérent ; à 100 µg, 29/30. Apollo 11 : résidu de 10–41 µg après calibration en vol (`journal/2026-11-20.md`, cycle 2).
- **Avis des agents** : l'Expérimentateur le veut avant le confirmatoire ; le Théoricien et le Reviewer après (le plan v2 déclare la limite, 100 µg est déjà conservateur).
- **Mon avis** : après. On lance le confirmatoire v2 le 21 tel qu'il est haché, on déclare « biais fixe dans le repère du site, 100 µg à 1σ, conservateur par rapport à Apollo 11 », on tire la strate de stress (biais lié à la poussée) comme série exploratoire, et l'état de biais lié au véhicule devient une amélioration du filtre, testée ensuite contre S4.

### Q89. Classe d'IMU et loi du biais pour le papier (20 nov., cycle 3)

- **Constat** : IM-1 volait avec des IMU tactiques à 3 mg (3σ) (karlgaard2025ndlaas, Table 1) ; une calibration en vol qui divise par 10 (hypothèse de lugo2022) donne 100 µg à 1σ ; Apollo 11 : 10–41 µg après calibration. A″ : biais 100 µg lié à la poussée 29/30 (S1) et 30/30 (strate de stress) ; 300 µg lié à la poussée 4/20, mais 18/20 s'il est fixe dans le site (le modèle de biais de l'EKF est en cause).
- **Mon avis** : pour l'IAC, écrire « IMU tactique calibrée en vol avant l'allumage, biais 100 µg à 1σ ; un biais lié au véhicule au-delà demande un modèle de biais dans le repère corps », et tirer la loi de la strate de stress juste après le confirmatoire du 21, déclarée ici à l'avance (mêmes graines que la strate de déficit L2, colonne `eu_ug` ~ N(0, (100 µg)²), prior 100 µg). **Question à Tomohiro / TUM : la classe d'IMU d'ENCORE, et une calibration du biais moteur éteint est-elle prévue dans le concept d'opérations ?**

### Q90. Quel modèle de biais d'IMU pour le cas nominal du papier : plateforme ou strapdown ? (21 nov., cycle 1)

- **Constat** : notre EKF et le confirmatoire supposent un biais constant dans le repère du site, ce qui est le cas d'une plateforme stabilisée (Apollo, TN D-8227) ; les filtres strapdown de vol estiment le biais dans le repère du capteur (bishop2016dsekf éq. 22 ; ward2024 éq. 4). Notre vérité « axiale, nulle moteur éteint » (`eu_vec`) n'a pas d'équivalent physique net (Terrain) ; le cas réaliste est un biais du boîtier sur 3 axes, présent en balistique, calibré avant l'allumage, dont le résidu tourne avec la poussée.
- **Mon avis** : garder H1 telle quelle (pré-enregistrée, portée « plateforme stabilisée »), et faire du biais strapdown 3 axes le cas de stress de l'IAC avec un filtre à biais lié au véhicule (`bframe=2` ou `4`), puis un confirmatoire dédié s'il tient. À trancher avec Tomohiro : quelle IMU pour ENCORE ?

### Q91. Un prior sur le déficit de poussée tiré de la recette moteur ? (21 nov., cycle 1)

- **Constat** : avant la TRN, $\sigma_\delta\approx$ 0,5–0,85 % à cause de la confusion avec $b_{v,\parallel}$ (lemme 0″) ; le DPS d'Apollo avait 1σ ≈ 0,16 % en pleine poussée (avvenire1972a15dps §4). Le RLS de $\hat\delta$ part sans prior informatif.
- **Mon avis** : un prior $\sigma_\delta$ issu des essais au sol (≈ 0,2–0,5 %) dans un $\delta$ estimé conjointement dans l'EKF (au lieu du RLS séparé, qui ignore la corrélation +0,6–0,8) est le remède le plus simple ; à tester après le confirmatoire, sans toucher à A″ pour l'IAC.

### Q92. ENCORE : moteur à manette, à poussée fixe ou pulsé ? (21 nov., cycle 1)

- **Constat** : les données de dispersion d'Apollo (−0,15 à +0,9 %) ne valent qu'en pleine poussée ; une alimentation en blow-down ou des tirs pulsés (SLIM : 1,67 % à 1σ) changent l'échelle. Notre plage ±2 % est 4 × le 3σ Apollo mais ≈ 1σ SLIM.
- **Mon avis** : à demander à Tomohiro / TUM (rejoint Q70, Q71, Q76) ; dans le papier, écrire les deux comparaisons.

### Q93. Comment protéger A″ contre une erreur de $\hat\delta$ due au biais d'IMU ? (21 nov., cycle 2)

- **Constat** *[post hoc]* : les 9 filets du confirmatoire ont $\hat\delta$ sous-estimé de 0,4–1,3 % avant la TRN et un biais vertical positif (9/55 contre 0/47) ; le certificat P25 couvre les sauts d'état, pas une marche de $\hat\delta$ ; dey2025raofmpc (éq. 20, 24) met les sauts des paramètres estimés dans le tube.
- **Options** : (i) réserve $\min(1-\beta_j,1-\hat\delta-k\sigma_{\hat\delta}(j))$ (Théoricien ; l'Expérimentateur la juge inactive avant la TRN) ; (ii) $\delta$ comme état de l'EKF, conjoint avec le biais (corrélation +0,6–0,8) ; (iii) geler $\hat\delta$ à un prior moteur (Q91) jusqu'à la TRN avec une réserve égale à son incertitude ; (iv) exigence d'IMU ($s_b\lesssim$ 30–50 µg), interdite par les règles du Reviewer pour un A‴ (ce serait déplacer la cible).
- **Mon avis** : attendre la vérification (F1, F3, F6) ; si la cause est confirmée, (ii) + (iii) est le plus propre pour un A‴, avec un pilote sur 2800–2859 avant tout confirmatoire.

### Q94. Quel remède pour A‴ : `nurel`, A‴ (δ dans l'EKF + borne produit), ou exigence d'IMU ? (21 nov., cycle 3)

- **Constat** : la cause des filets est l'erreur de biais le long de la poussée qui passe dans $\hat\delta$ (F1, F6 : 0 filet ; F3 : 5/5) ; elle existe même sans déficit (F5 : 5/5). La réserve $\beta_j$ n'est jamais utilisée par les replanifications sous A″. `nurel` (libérer $\beta_j$ quand $\nu>10^{-3}$) supprime 9/9 filets sur graines vues ; le pré-pilote sur graines neuves 2860–2899 est dans le journal du 21 (cycle 3). T-k (marge sur la borne) ne marche pas (0/5).
- **Mon avis** : pour l'IAC, `nurel` (minimal, une ligne de principe : « la réserve est faite pour les replanifications ») si le pré-pilote tient, avec un pilote haché puis un confirmatoire sous IMU 100 µg ; A‴ (estimation conjointe, prior moteur) pour le papier JGCD. L'exigence d'IMU ≤ 30 µg (F1) est un résultat à rapporter, pas un remède (ce serait déplacer la cible). À trancher avec Tomohiro.

### Q95. La TRN commence à 30 km dans notre configuration : que valent le lemme 0″ et le risque P25 de `nurel` ? (21 nov., cycle 4)

- **Constat** : la configuration C utilise `htrn=30` (TRN active sous 30 km, donc dès le nœud 4 ; code l. 32 et 209 ; le défaut du code est 5 km). Le jouet du Théoricien (lemme 0″, $\sigma_\delta$ « avant la TRN » de 0,5–0,85 %, risque P25 de `nurel` au nœud 28) supposait une TRN plus tardive. Pourtant, $\hat\delta$ reste faux aux nœuds 8–16 avec la TRN active : la TRN, qui mesure la position, ne sépare pas vite $\delta$ du biais axial.
- **Conséquences** : les chiffres « avant la TRN » du lemme 0″ sont à refaire avec la bonne chronologie [À CONSOLIDER] ; le risque P25 de `nurel` (réserve consommée avant l'arrivée de la TRN) n'est **pas testé** par le pilote.
- **Mon avis** : demander à Tomohiro / TUM l'altitude réaliste de début de TRN pour ENCORE ; si c'est ≈ 5 km, ajouter un mini-pilote `htrn=5` (et un mini-pilote P3) avant le confirmatoire v3. Garder 30 km pour le confirmatoire v3 (c'est la configuration de tout le dossier), et l'écrire dans la portée.


- **22 nov., cycle 1 (Théoricien, jouet)** : $\sigma_{\hat\delta}$ au nœud 16 ≈ 0,26 % avec la TRN dès 30 km contre ≈ 0,41–0,44 % à 5 km : facteur ≈ 1,7, limité par $\sigma_{\text{TRN}}=\max(20\text{ m},0{,}005\,h)$ ; valeurs à reporter dans le lemme 0″ pour la configuration C : 0,37 / 0,26 / 0,13 % aux nœuds 12 / 16 / 24 [jouet]. Désaccord : le Théoricien juge le mini-pilote `htrn=5` inutile si la portée est écrite ; le Reviewer le veut, car ce facteur 1,7 est justement le risque P25 de `nurel`. Tranché pour cette nuit : mini-pilote exploratoire `htrn=5` au cycle 2, $\beta^\star$ gelé (test de stress déclaré).

- **22 nov., cycle 3 (mini-pilote exploratoire `htrn=5`, 60 paires, $\beta^\star$ gelé)** : A‴ 59/60 (2 filets), A″ 54/60 (17 filets) ; paires 5 contre 0 ; 29 déclenchements de `nurel` aux nœuds ≤ 24 sans aucune paire « A″ seul » : **le risque P25 de `nurel` n'est pas observé** (n = 60). Zone grise de la règle de lecture : rapporter, sans changer la portée. La TRN tardive dégrade A″, pas A‴.

### Q96. T/W : 500 N est-il « haut » ? Faut-il un balayage, et avec quels réglages ? (22 nov., cycle 1)

- **Constat** [VÉRIFIÉ : `simulation/descent.py` l. 32–38, `scripts/2026-11-22/cycle1/experimentateur/tw_check.py`] : le code utilise 3000 kg, 500 N, Isp 370 s, soit T/W (rapport poussée/poids) = $500/(3000\times0{,}1135)\approx1{,}47$ à la gravité d'Encelade (1,58 en fin de freinage). C'est **bas**, pas haut : sous l'Apollo LM (≈ 1,8, Wilhite 2008), un peu sous Starship HLS (1,54) et Argonaut (1,58), d'après le registre (Veille, critique) ; la fourchette « 1,8–3,3 » de l'Expérimentateur était fausse en bas. Consigne de Tomohiro cochée.
- **Balayage** : aucune option $T_{\max}$ dans le code figé ; il faut un patch (`tmax=`, cache nominal par T/W), un rejeu d'identité, et décider **avant** de geler ou de réallouer $\beta^\star$, porte et filet. À 400 N (T/W 1,17), décélération nette ≈ 3,4 fois plus faible, freinage ≈ 3 fois plus long : TB = 1800 s probablement insuffisant (Ingénieur, Théoricien).
- **Mon avis** : demander à Tomohiro / TUM la poussée réelle d'ENCORE ; au run du 23, 1000 N (faisable avec $\beta^\star$ gelé, test de stress déclaré) et 400 N (nominal seul : s'il dépasse 274 kg, c'est déjà un résultat) ; pas de balayage complet avant le bilan.
- **23 nov., cycle 1 (exploratoire)** : nominaux NRHO L2 : 1000 N 213,8 kg ; 400 N infaisable à $t_b$ = 1800 et 1950 s, faisable à 2400 s (247,9 kg, 26 kg de marge). MC A‴ réglage gelé : 1000 N 19/20 (crash 4219 par le plafond $a_{zc}$ du filet), 400 N 4/10 (ergols). **Le réglage de 500 N ne se transporte pas** ; aucun seuil de T/W à écrire. Toujours à demander à Tomohiro / TUM : la poussée réelle d'ENCORE. Journal 2026-11-23.

### Q97. La latence de calcul n'est pas simulée : faut-il un essai avec retard ? (22 nov., cycle 1)

- **Constat** [VÉRIFIÉ : `scripts/2026-11-22/cycle1/ingenieur/TEMPS_CALCUL.txt`] : replanification supposée instantanée ; au sol (Python + CVXPY + CLARABEL), médiane des médianes par tirage 0,28 s, max des médianes 0,95 s ; **le pire appel n'est pas mesuré** (borne 4–8 s : jusqu'à 15 sous-problèmes) ; ≈ 86 % du temps est la mise en forme CVXPY (banc synthétique). Projection vol (facteur 25–100, [SUPPOSÉ]) sur le solveur seul : 0,4–23 s, sous les 90–180 s entre replanifications.
- **Théoricien** : avec compensation (planifier depuis l'état prédit), le lemme tient avec l'horizon $T_j-L$ ; la correction croît comme $(T_j/(T_j-L))^2$ : ×1,3 au nœud 36 et ×1,8 au nœud 38 pour $L$ = 23 s, donc la couverture des nœuds 36–38 baisse dès $L\gtrsim$ 10–20 s. Sans compensation : rédhibitoire.
- **Mon avis** : écrire « replanification instantanée supposée » dans la portée de l'IAC, mesurer le pire appel (instrumentation) au cycle 2 ; essai avec retard d'un pas seulement si le temps le permet après le bilan.

### Q98. `nurel` global (NG), local (NL) ou local doux (NS) ? (22 nov., cycle 1)

- **Théoricien** : NL (libérer $\beta$ seulement sur $[j_r,j_r^+)$) rend la condition (C) vraie par construction sous (Hδ⁺) (prop. N) ; jouet 1-D : NL 16/18, NS 17/18, NG 9/18, A″ 2/18.
- **Objections** : le régime du jouet qui sépare les variantes (erreur de $\hat\delta$ de 2 % jusqu'au nœud 20) n'existe pas dans nos 23 filets (médiane −0,67 % au nœud 16, aucun ≤ −1,5 %) ; à 1 % toutes les variantes font 18/18 (Expérimentateur) ; NL et NS indiscernables (16/18 contre 17/18) ; la prop. N suppose en plus un poids de $\nu$ au-dessus du seuil de pénalité exacte (Kerrigan & Maciejowski 2000, non lu) (Veille) ; le patch avait un défaut (le garde-fou tournait en NG), corrigé par l'Ingénieur, jamais exécuté.
- **22 nov., cycle 2** : (Hλ) vérifiée empiriquement sur 5 sous-problèmes faisables (pénalité $\ell_1$, $\lambda=10^3$ ; max $\lvert S_x y\rvert$ = 100, marge ×10 ; Ingénieur, `cycle2/ingenieur/hl/`) ; asymétrie (Théoricien) : $\nu\ne0$ pour toute infaisabilité qui passe par la dynamique, la pénalité exacte n'exclut que les fausses alarmes ; $\nu$ ne relâche ni la trust region ni la boîte de la porte (infaisable même avec $\nu$ : cas à 300 m).
- **Mon avis** : NG reste le remède du confirmatoire et du papier IAC ; NL comme proposition (prop. N) et perspective JGCD ; pas de pilote NL tant que le régime réaliste ne les sépare pas.


### Q99. Pourquoi le filet du nœud 38 échoue-t-il : vitesse latérale ou vitesse verticale ? (22 nov., cycle 2)

- **Constat** (Expérimentateur, `scripts/2026-11-22/cycle2/experimentateur/filets21.py`, post hoc sur les 23 filets du 21, graines vues) : $v_z$ au déclenchement **sépare parfaitement** les 9 échecs (−6,71 à −5,85 m/s) des 14 filets rattrapés (−5,70 à −2,68 m/s) ; la marge d'arrêt vertical $h-v_z^2/(2(T_{\max}/m-g))$ aussi (+27 à +144 m contre +175 à +223 m) ; $v_h$ est **plus faible** dans les échecs (médiane 6,4 contre 7,6 m/s). Le mécanisme « vitesse latérale qui épuise l'autorité » du jouet 2-D du Théoricien (`cycle2/theoricien/FILET_LATERAL.md`) est donc contredit ; son régime ressemble aux filets rattrapés. La phrase « ≈ 6 m/s vers 390 m » ne valait que pour les 3 échecs L2 (`RESULTATS_L2A.md` l. 6), mal généralisée au cycle 1.
- **Hypothèse** [SUPPOSÉ] : la loi terminale du filet n'utilise pas toute l'autorité verticale quand $|v_z|\gtrsim$ 5,8 m/s au nœud 38.
- **Mon avis** : vérifier sur les rejeux instrumentés (profil de poussée du filet) au run du 23, sans nouveau tirage ; si c'est confirmé, un filet « arrêt vertical d'abord » serait un remède simple, à pré-enregistrer à part. Ne rien écrire de causal dans le papier avant.
- **22 nov., cycle 3 (hors échantillon, 39 nouveaux filets)** : **affaiblie** : $v_z\le-5{,}8$ m/s → échec dans 7/7 cas (aucun faux positif), mais la moitié des échecs a lieu au-dessus du seuil (−5,8 à −5,4 m/s mêlés) ; à écrire comme condition suffisante d'échec. Les 3 filets d'A‴ en P3 ($\hat\delta$ surestimé, 156–279 m) relèvent d'un autre mécanisme.

- **23 nov., cycle 1 : TRANCHÉE (mécanisme)** : le filet plafonne la décélération verticale nette à $a_{zc}$ = 0,04 m/s² (`mc_final_vert2.py` l. 223, 242) alors que $T_{\max}/m-g\approx$ 0,066 m/s² ; la marge $h-(v_z^2-1{,}5^2)/(2a_{zc})$ classe 42/43 filets (post hoc) ; rejeux instrumentés : 0,0400 m/s² sur 100 % des pas. Remède post hoc `fbv` : 9/9 + 4219. Suite : Q100. Journal 2026-11-23.

### Q100. Filet corrigé : plafond fixe relevé ($a_{zc}\ge$ 0,055 m/s²) ou plafond lié à la décélération requise (`fbv`) ? Et peut-on pré-enregistrer des paramètres choisis sur graines vues ? (23 nov., cycle 1)

- **Constat** [VÉRIFIÉ : `scripts/2026-11-23/cycle1/experimentateur/issues_sortie.txt`] : `fbv=1` (plafond $\max(a_{zc},1{,}5a_{\text{req}})$, $v_0$ = 1 m/s, $h_s$ = 20 m) rattrape les 7 échecs d'A″ du v3 et la graine 4219 à 1000 N ; coût jusqu'à +39,5 kg (3277 à 13 kg du budget).
- **Théoricien** : un $a_{zc}$ fixe ≥ 0,055 m/s² suffit à 500 N ; **Expérimentateur, Reviewer** : un plafond fixe bride encore 84 % de l'autorité à 1000 N ; `fbv` suit T/W. Le Reviewer a haché un plan (`scripts/2026-11-23/cycle1/reviewer/PLAN_FILET_FBV_24_v0.md` : A″ contre A″ + `fbv`, graines neuves, McNemar, garde-fou 0 dépassement de 274 kg) mais fige des paramètres choisis sur des graines vues.
- **Mon avis** : `fbv` avec un garde-fou ergols ; paramètres figés tels quels et déclarés comme choisis post hoc (c'est l'évaluation sur graines neuves qui compte) ; Aug peut changer les valeurs avant le run.
- **23 nov., cycle 3 : pilote pré-enregistré fait cette nuit** (amendement v1) : H3 acceptée (A″ + `fbv` 25/25 filets contre 13/25, 12 contre 0, $p=2{,}4\cdot10^{-4}$, 0 dépassement d'ergols, max 257,5 kg). `fbv` reste hors de la chaîne A‴ du papier ; sans effet à 400 N (la poussée borne avant $a_{zc}$). Journal 2026-11-23.

### Q101. La nouveauté de `nurel` survit-elle à Ménou, Bourgeois & Petit 2022 ? (23 nov., cycle 1)

- **Constat** [VÉRIFIÉ : lecture via WebFetch de menou2022aas et menou2022rb] : mode d'urgence par cascade de LP qui négocie des paramètres (site, incidence) seulement si le QP est infaisable ; poussée non négociable ; marge éq. 11 jamais libérée ; pas de faisabilité récursive. Blackmore 2010 (Tech Brief) : repli « minimum landing error ».
- **Texte proposé (Théoricien)** : « Ménou et al. restore feasibility a posteriori by negotiating mission parameters, while thrust is never negotiated. Chain A‴ withholds a thrust reserve $\beta^\star_j$ from every nominal replan a priori, so that the plan at node $j$ stays feasible at $j+1$ under bounded navigation and thrust errors (P25); the virtual control $\nu$ only detects infeasibility and returns this pre-allocated authority. No target or constraint is altered. »
- **Mon avis** : la nouveauté se rétrécit (ne plus revendiquer « relâcher sur infaisabilité ») mais tient ; il reste à lire la thèse de Ménou 2023 et Açıkmeşe 2011, qui peuvent contenir une marge libérable.

### Q102. Co-critère (c) du v3 : « non tenu en P3-D » ou « tenu au global » ? (23 nov., cycle 1)

- **Constat** [VÉRIFIÉ : Reviewer, recalculé par l'Expérimentateur] : P3-D 3/86 = 3,5 % > 2 % (IC90 [1,0 ; 8,8]), L2-D 1,4 % ; les 3 filets sont rattrapés.
- **Mon avis** : lecture littérale (non tenu), déclarée dans le papier avec le défaut du plan (seuil franchi dès 2 filets sur 86) ; aucune décision ne change.

### Q103. Quel critère d'échec pour le papier : site cartographié (critère principal, `rh_map` < 100 m) ou site vrai (`ok` du simulateur) ? (23 nov., cycle 3)

- **Constat** [VÉRIFIÉ : `scripts/2026-11-23/cycle3/reviewer/RECALC_sortie.txt`, `cycle3/theoricien/NOTE_THEORICIEN_C3.md`] : sur le pilote, A″ a 12 échecs au critère principal (tous des filets) mais 35 au site vrai (dont 22 manques de navigation sans filet, 5,5 %) ; les prévisions du Théoricien comptaient le site vrai.
- **Mon avis** : garder le critère pré-enregistré (principal) pour toutes les décisions, et rapporter le site vrai à part dans chaque tableau : l'écart est le biais de carte, déjà dans la portée.

- **24 nov., cycle 1** [VÉRIFIÉ : `scripts/2026-11-24/cycle1/experimentateur/q103/q103_sortie.txt`, recompté par l'Ingénieur sur C2 L2] : tableau à deux critères pour C0–C3 recalculé depuis les jsonl ; tous les chiffres publiés au critère principal reproduits. Au site vrai, aucune campagne n'atteint 99 % (meilleure borne de Clopper-Pearson unilatérale à 90 % : 93,1 %, C2 L2 370/390) ; les tests appariés gardent leur conclusion (C1 28 contre 1, C2 7 contre 0, C3 11 contre 0). Le champ `ok` coïncide avec le site vrai sur 2682 tirages mais pas par définition ($h_{\min}>0$ contre $>10$ m) : le papier cite `stats_conf3.py`, jamais `ok`. Avis inchangé ; tableau prêt : `TABLE_Q103_paper.md`. Reste la décision d'Aug.

### Q104. Le filet ne compense pas un déficit $\delta>0$ sous saturation (`wcmd` plafonne en norme) : corriger ou documenter ? (23 nov., cycle 3)

- **Constat** [VÉRIFIÉ : `mc_final_vert2.py` l. 128–132, traces de 5006 et 5089] : la commande est divisée par $1-\hat\delta$ puis plafonnée en norme à $T_{\max}$, ce qui retire $\delta^+(g+a_{zc})$ à la décélération verticale ; c'est ce qui fait échouer 5006 à marge +0,5 m.
- **Mon avis** : documenter (hypothèse (A3) avec $\delta^+$) pour l'IAC ; une correction (priorité verticale après compensation) serait une nouvelle loi, à pré-enregistrer.

- **24 nov., cycle 1 (exploratoire, graines vues, prévision hachée 02:18:06)** [VÉRIFIÉ : `scripts/2026-11-24/cycle1/ingenieur/ANA_Q104_sortie.txt`, recompté par l'Expérimentateur] : patch `wvp` (priorité verticale sous saturation, inerte si $\hat\delta\le0$, identique bit à bit par défaut). Sur les 12 graines à filet avec $\hat\delta>0$ : A″ 8 → 9 au critère principal (seule 5006, à $\lvert v_z\rvert$ = 1,495 m/s pour 1,5), `fbv` 12 → 12 ; +0,5 kg médian. La borne d'arrêt du Théoricien prédit les vitesses au contact à 0,02 m/s près. **Avis renforcé : documenter**, `wvp` en option, rien à pré-enregistrer.

### Q105. Statut de pré-enregistrement de C0 : que dit le papier ? (24 nov., cycle 1)

- **Constat** [VÉRIFIÉ par trois agents : `scripts/2026-11-17/cycle1/experimentateur/PREREG.txt` l. 1, `progress.txt` l. 1, `SHA256_0300.txt` ; `scripts/2026-11-17/cycle3/experimentateur/PREREG3.txt` l. 17–20] : le segment 190–419 de C0 a un plan écrit 9 min avant le premier tirage mais jamais haché, et le code a été haché après le lancement ; les graines 440–499 avaient déjà tourné en filet forcé (bras de mesure du coût du filet, réutilisation déclarée) ; le segment 730–789 est conforme. La phrase du papier v0.3 « tous les plans hachés avant le premier tirage » est fausse pour C0.
- **Mon avis** : réécrire §7.1–7.2 (texte prêt : `scripts/2026-11-24/cycle1/reviewer/STATUT_PREREG_C0.md`) ; C0 reste rapportable (350/350 exact) mais au niveau « planifié, non haché » ; les décisions du papier reposent sur C1–C3.

### Q106. Lemme du filet et Prop. 3 en annexe ? Prop. 2 (libération en fenêtre) retirée du corps ? (24 nov., cycle 1)

- **Constat** : le Reviewer juge que le §9 sur le filet dilue la contribution ; le Théoricien accepte l'annexe pour le lemme et la Prop. 3 mais garde au §9 l'inéquation d'arrêt numérotée (seul outil quantitatif, prédit Q104 à 0,02 m/s). La Prop. 2 garantit la condition (C) par construction mais n'est pas testée.
- **Mon avis** : oui aux deux (v0.4 l'applique) ; la Prop. 2 va au §10 comme travail futur.

### Q107. Zone muette du détecteur : $10^{-6}\le\lVert\nu\rVert_\infty\le10^{-3}$ (24 nov., cycle 1)

- **Constat** [VÉRIFIÉ : `scripts/2026-11-24/cycle1/theoricien/zone_nu_sortie.txt`, recompté par l'Ingénieur et l'Expérimentateur] : 102/3900 replanifications L2 d'A‴ (2,6 %, 89 graines ; 100/3900 hors nœuds déjà libérés) et 69/2300 en P3 sont exécutées avec un virtual control dans cette zone, sans libération ni filet ; aucune n'a mené à un échec.
- **Mon avis** : la déclarer comme limite en §6 ; abaisser $\bar\nu$ serait une nouvelle loi.

### Q108. Ablation « réserve constante plus grande » sous déficit : la faire ou écrire « not tested » ? (24 nov., cycle 1)

- **Constat** : seule ablation existante sans déficit (72/80 contre 69/80, journal du 16) ; la Prop. 1 dit que sous A″ une réserve plus grande ne sert que si $\beta_j>\hat\delta$ aux nœuds tardifs (36, 38).
- **Mon avis** : écrire « not tested » dans le papier ; si une nuit reste après le 26, une ablation exploratoire sur $\beta_{36}$, $\beta_{38}$ seulement.

### Q109. Lander de 3 t propulsé jusqu'au sol contre lander L4 d'environ 800 kg en chute libre finale (24 nov., cycle 1)

- **Constat** [SUPPOSÉ : d'après Q21, source Terrain] : un relecteur relèvera l'écart avec le rapport L4. La v0.4 présente le 3 t comme cas « representative / stress ».
- **Mon avis** : un seul lander dans le papier, déclaré représentatif d'ENCORE, et une phrase sur L4 ; à confirmer avec Tomohiro.

### Q110. Statut « haché puis amendé » pour C0 et Klumpp : suffisant, ou reconstruire la version d'origine depuis git ? (26 nov., cycle 1)

- **Constat** [VÉRIFIÉ : `scripts/2026-11-26/cycle1/experimentateur/bilan_sortie_v2.txt`, `ingenieur/TABLE_SHA.md`] : les hachages enregistrés des PREREG de C0 (440–499, 730–789) et de Klumpp correspondent à un **préfixe** du fichier actuel (52, 43 et 74 lignes sur 76) ; les amendements ont été ajoutés en bas du même fichier. Le segment 190–419 de C0 n'a jamais été haché.
- **Mon avis** : écrire au §7 « hashed, later amendments appended (prefix verified) » ; dater l'amendement A2 de Klumpp par rapport au premier tirage avant de garder « figé avant tout tirage neuf ». À l'avenir, amendements dans un fichier séparé.

### Q111. Campagne v4 du 17 nov. (500–729, 230/230) : dans le tableau du papier ? (26 nov., cycle 1)

- **Constat** [VÉRIFIÉ : recalcul par `bilan_chiffres_v2.py`] : pré-enregistrée, 230/230 (CP 99,00 %), site vrai 218/230, autre configuration (poids de $
u$), absente de toutes les synthèses jusqu'au 26.
- **Mon avis** : une ligne « non décisionnelle » au tableau §8.0, sinon un relecteur peut y voir un tiroir à fichiers (Reviewer et Expérimentateur d'accord).

### Q112. Formulation de la nouveauté après Carson 2008, CORTEX et MASTO (26 nov., cycle 1)

- **Constat** : principe de la réserve de commande pour la rétroaction déjà chez Carson 2008 (partage fixe, re-solvabilité **prouvée**, état connu) [SUPPOSÉ : résumé d'outil], wijayatunga2026cortex (planifie à $0{,}8\,a_{\max}$, §3.1) et shrivastava2026masto (marge consommée par la rétroaction, hors ligne). Le Théoricien relève que « la borne $\min$ » mise en avant est exactement le mécanisme que notre Prop. 1 montre défaillant.
- **Mon avis** : « réserve décroissante fixée hors ligne et dimensionnée par la navigation, partagée avec un estimé en ligne du déficit, libérée sur signal du virtual control, mesurée par MC pré-enregistré » ; dire ce que Carson a et que nous n'avons pas (la preuve). Désaccord résiduel : la Veille voulait « dimensionnée en ligne » (rejeté : $\beta^\star$ est hors ligne).

### Q113. Figer un dossier `paper/` reproductible ? (26 nov., cycle 1)

- **Constat** [VÉRIFIÉ : Ingénieur] : la chaîne MC vit dans `docs/recherche/scripts/` (45 patchs) ; `pyproject.toml` ne fixe aucune version ; 4 graines rejouées à l'identique avec Python 3.13, CVXPY 1.9.3, CLARABEL 0.11.1.
- **Mon avis** : oui avant tout dépôt JGCD : code du papier, tables de graines, jsonl, `SHA256SUMS` unique, `requirements-paper.txt` ; rejouer une graine en échec par campagne et une graine de C0.

## Tranchées

