# Veille ciblée (e) : nuit du 18 nov. 2026, cycle 3

## (1) Résumé
- J'ai lu 2 papiers nouveaux en entier (absents de LITTERATURE.md et de A_TELECHARGER.md, vérifié par grep de l'identifiant, du titre et de l'auteur) : **kiami2025pwl** (thème 2, poussée minimale, LCvx avec commande affine par morceaux) et **fritz2022splicenav** (thème 1, EKF + TRN + guidage SCvx en vol réel sur New Shepard).
- Kiami : en discrétisation à commande affine par morceaux (FOH), la borne de $n_x-1$ nœuds lâches de luo2025dlcvx devient au plus $n_x+1$ sommets et $2n_x+2$ arêtes violés. Il faut pour cela une borne basse relevée $\tilde\rho_{\min}$ et une contrainte de taux $\lVert u_{i+1}-u_i\rVert\le 2\sqrt{\tilde\rho_{\min}^2-\rho_{\min}^2}$. Notre chaîne est en ZOH (seq.py:61), donc ce papier ne s'applique pas tel quel. Il sert de garde-fou si on passe en FOH.
- Fritz : le seul vol réel 100 km → sol d'un EKF à TRN couplé à un SCvx, en boucle ouverte. La précision TRN se dégrade avec l'altitude parce que la carte est moins résolue. Les coordonnées des amers de carte sont dans l'état sans être estimées. $T_{\min}$ est traité par linéarisation de Taylor, pas par LCvx. Il n'y a ni dispersion ni test de désaccord du filtre : c'est un manque que nos cas (i)–(iii) comblent.
- Pertinence Encelade : Kiami 2/5, Fritz 2/5. Aucun des deux ne remet en cause la configuration A ni le plan de l'Expérimentateur et de l'Ingénieur.
- Je n'ai trouvé aucun papier 2024–2026 ouvert qui fasse une analyse de dispersion avec un biais de carte TRN et un filtre volontairement optimiste ou pessimiste. Les candidats NTRS récents sont déjà au registre ou hors sujet (voir §4).

## (2) Affirmations

1. [VÉRIFIÉ : grep dans docs/ de 2411.18004, « Kiami », « piecewise linear »] arXiv:2411.18004 n'apparaît qu'en [SUPPOSÉ : abstract seulement] dans scripts/2026-11-15/cycle1/veilleA/RAPPORT.md:82. Il n'est ni dans LITTERATURE.md ni dans A_TELECHARGER.md.
2. [VÉRIFIÉ : grep de 20210023718, « Fritz », « NAVDQG », « suborbital »] Fritz et al. 2022 est absent du dépôt. « Fritzinger » dans orphee2023glass est un autre auteur.
3. [VÉRIFIÉ : lu en entier, kiami.txt, Problème 3 et §I] Kiami utilise une commande affine entre sommets, $u(t)$ interpolée entre $u_i$ et $u_{i+1}$, d'où $x_{i+1}=Ax_i+B_0u_i+B_1u_{i+1}$. La relaxation est $\lVert u_i\rVert\le\sigma_i$, $\rho_{\min}\le\sigma_i\le\rho_{\max}$, sur un système LTI avec $t_f$ fixé (« assume it is fixed »).
4. [VÉRIFIÉ : §II, Prop. 1] Au sommet intérieur $i$, la LCvx tient si $(B_0+AB_1)^\top\eta_i^*\ne 0$. Aux extrémités, il faut $B_0^\top\eta_1^*\ne0$ et $B_1^\top\eta_N^*\ne0$.
5. [VÉRIFIÉ : §II, Th. 1] Si $A$ est perturbé aléatoirement (Déf. 5) et $\eta_N^*\ne0$, au plus $n_x+1$ sommets violent la LCvx avec probabilité 1. C'est le $n_x-1$ du Th. 18 de Luo, plus les 2 extrémités non couvertes. L'auteur précise que la perturbation n'est presque jamais nécessaire en pratique (§II, après Th. 1).
6. [VÉRIFIÉ : §II, Lemme 4 et Prop. 3] $\eta_N^*=0$ force $\sigma_i=\rho_{\min}$ partout. La garantie demande donc $\rho_{\min}$ assez petit, ou $t_f$ assez court (remarque reprise de Luo).
7. [VÉRIFIÉ : §III, Problème 5, Lemme 5, App. B] Des sommets admissibles ne suffisent pas, car la corde entre deux sommets peut couper la boule intérieure (Fig. 2). Le remède est une borne basse relevée $\tilde\rho_{\min}$ plus la contrainte de taux $\lVert u_{i+1}-u_i\rVert\le\delta(\tilde\rho_{\min})$, avec $\delta=2\sqrt{\tilde\rho_{\min}^2-\rho_{\min}^2}$. Elles garantissent $\rho_{\min}\le\lVert u(t)\rVert\le\rho_{\max}$ sur toute l'arête.
8. [VÉRIFIÉ : §III, Prop. 4, Th. 2, Alg. 1] Il existe un intervalle $(\rho^-_{\min},\rho^+_{\min})$ où au plus $2n_x+2$ arêtes sont violées. Une recherche ternaire sur $\tilde\rho_{\min}$ le trouve en $O(\log(\Delta\rho/\varepsilon))$ résolutions.
9. [VÉRIFIÉ : §IV, Fig. 3–5] L'exemple est un double intégrateur 3D, $4\le\lVert u\rVert\le6$, $t_f=4$, $N=16$, $\varepsilon=10^{-3}$. On lit $\rho^-_{\min}\approx4{,}026$ et $\rho^+_{\min}\approx5{,}105$, et l'algorithme converge vers $\tilde\rho_{\min}\approx4{,}098$. Il n'y a ni masse variable, ni gravité, ni contrainte d'état.
10. [VÉRIFIÉ : lecture du texte] Le papier contient des coquilles. §IV écrit « $\tilde\rho_{\max}=4{,}5$ » là où il s'agit de $\tilde\rho_{\min}$. La preuve du Th. 2 initialise $\rho_{low}=\rho_{\max}$. Il faut le citer avec prudence. C'est un préprint d'un étudiant de Berkeley fait à l'ACL de l'UW (Açıkmeşe), §VI.
11. [VÉRIFIÉ : seq.py:61, `A.zoh_holdT`] Notre sous-problème convexe est discrétisé en ZOH (commande constante par morceaux), donc la borne de luo2025dlcvx s'applique, pas celle de Kiami. [SUPPOSÉ] Elle ne s'appliquerait que si l'Ingénieur passait en FOH, ou si la simulation interpolait la poussée entre les nœuds de 45 s.
12. [VÉRIFIÉ : lu en entier, fritz.txt, §II éq. II-1 à II-6] L'EKF SPLICE est inertiel, factorisé UDU. Il a 41 états (10 dynamiques, 31 paramètres), dont les coordonnées ECEF de 4 amers TRN $r_{f_k}$. Le vecteur d'erreur a 40 composantes, et les 12 composantes des amers y sont nulles ($0_{12\times1}$, éq. II-5). [SUPPOSÉ : mon interprétation] Les positions d'amers sont donc portées dans l'état mais pas estimées : une erreur de carte n'y est ni estimée ni « considérée ».
13. [VÉRIFIÉ : §II-B] L'EKF fait de l'édition de résidus, de la détection de défaut sur les mesures NDL et TRN, et du sous-pondération des mesures (méthode de Lear, réf. [14]). Propagation à 50 Hz, mises à jour à 5 Hz.
14. [VÉRIFIÉ : §VI-A, Fig. 6–7] Selon les auteurs, l'écart-type de position croît pendant la montée parce que la précision TRN baisse avec l'altitude (« resolution of the onboard maps »). C'est la justification empirique d'un $\sigma_{TRN}$ croissant avec $h$, notre option `ptrn` (mc_final.py:32).
15. [VÉRIFIÉ : §VI-A, Fig. 9] En fin de vol, les résidus TRN augmentent : phase très dynamique et débris sur l'objectif. Près du sol, le TRN ne tourne plus et la télémétrie répète la dernière mesure.
16. [VÉRIFIÉ : §V, §VI] Le NDL était en panne le jour du vol. Le vol n'avait que l'IMU et la caméra TRN, et le NDL a été simulé après coup (portée max 4,5 km). Le guidage était en boucle ouverte (le lanceur ignorait les commandes), et la vérité est la navigation GPS lissée du lanceur.
17. [VÉRIFIÉ : §III-B éq. III-15, III-16 ; §VI-B, Fig. 13] Le DQG impose $\lVert u_k\rVert\le u_{\max}$, et la borne basse est convexifiée par Taylor autour de la référence : $u_{\min}-\bar u_k^\top u_k/\lVert\bar u_k\rVert\le0$. Les deux bornes ont été atteintes en vol sans violation. Ce n'est pas une LCvx.
18. [VÉRIFIÉ : §III-B éq. III-31, III-32] La tolérance de position finale est convexifiée en libérant la position initiale dans un disque Est-Nord ($\lVert\delta_{EN}\rVert\le\Delta r$, $\delta_U=0$), avec un décalage appliqué après la résolution.
19. [VÉRIFIÉ : §VI-B] DQG : 10 nœuds, commande FOH, propagation RK, cycle de 5 s (0,2 Hz), solution en moins de 3 s. Seulement 3 cycles ont tourné en vol, 6 en rejeu (cycles 0–3 au-dessus du pad, 4–5 sur le pad).
20. [VÉRIFIÉ : §VII] Les auteurs bloquent sur le coût de calcul (objectif 0,5 Hz), sur une boucle externe à haute fréquence pour voler en boucle fermée, et sur la fusion d'autres capteurs. Ils ne font aucune analyse de dispersion et aucun test de cohérence de la covariance (NEES).
21. [SUPPOSÉ] DOI de Fritz et al. : non vérifié (Crossref injoignable depuis le proxy). Probablement 10.2514/6.2022-xxxx (AIAA SciTech 2022).

## (3) Résultats : fiches

### Papier 1 : kiami2025pwl (thème 2, poussée minimale)
- **Référence** : S. Kiami (UC Berkeley, travail fait à l'ACL de l'UW), « Lossless Convexification for Linear Systems with Piecewise Linear Controls », préprint arXiv:2411.18004v2 [math.OC], 18 sept. 2025 (v1 27 nov. 2024), 8 p. Éditeur : arXiv (pas de venue indiquée). DOI : 10.48550/arXiv.2411.18004. PDF : https://arxiv.org/pdf/2411.18004v2
- **Problème** : garder l'exactitude de la LCvx de l'anneau $\rho_{\min}\le\lVert u\rVert\le\rho_{\max}$ après discrétisation avec une commande affine par morceaux, sur les sommets et le long des arêtes.
- **Pourquoi** : selon l'auteur (§I), beaucoup de systèmes ne peuvent pas commuter instantanément leur commande, ce qui rend la PWC peu réaliste. Il n'y a pas de mission précise.
- **Méthode** : conditions KKT et multiplicateurs (Lemmes 2–4, Prop. 1), perturbation des valeurs propres de $A$ (Déf. 5), borne basse relevée et contrainte de taux (Problème 5, Lemme 5), recherche ternaire (Alg. 1).
- **Chiffres** : au plus $n_x+1$ sommets (Th. 1) et $2n_x+2$ arêtes violés (Prop. 4). $O(\log(\Delta\rho/\varepsilon))$ résolutions (Th. 2). Exemple : $\rho^\pm_{\min}\approx4{,}026/5{,}105$, convergence vers 4,098 (§IV, Fig. 5).
- **Ce qui bloque (selon l'auteur)** : LTI, $t_f$ fixé (§I) ; pas d'autres coûts, contraintes de chemin ou paramétrisations (§V, travaux futurs) ; l'Hyp. 2 (la contrainte de taux reste inactive pour $\tilde\rho_{\min}$ assez grand) doit être vérifiée au cas par cas. Ce que j'ajoute : pas de masse variable ni de borne $\rho(z)$, pas de contrainte d'état, et des coquilles (affirmation 10).
- **Ce que ça change pour T_min (tâche b)** :
  - Avec ZOH, on garde la borne de luo2025dlcvx. L'Ingénieur doit compter les nœuds où $\lVert T_k\rVert<\sigma_k$, ou bien $\sigma_k$ à la borne basse avec $\lVert T_k\rVert<\sigma_k$. C'est attendu sur au plus $n_x-1=6$ nœuds génériquement [SUPPOSÉ pour la borne $\rho(z)$, question ouverte Q-a de DECISION.md:270].
  - Si on passe en FOH, vérifier la norme le long des arêtes, pas seulement aux nœuds. La corde peut passer sous $T_{\min}$ même quand les deux nœuds sont admissibles (Fig. 2). Garde-fou peu coûteux : $\lVert T_{k+1}-T_k\rVert\le2\sqrt{\tilde T_{\min}^2-T_{\min}^2}$.
- **Pertinence Encelade** : 2/5. **Catégorie** : `01 LCvx - atterrissage propulse`. **Fichier** : `2025_Kiami_lcvx-piecewise-linear-controls.pdf`. **Lu en entier** : oui (8 p., pdftotext).

### Papier 2 : fritz2022splicenav (thème 1, navigation dans la boucle)
- **Référence** : M. P. Fritz, J. A. Doll, K. C. Ward (Draper), G. Mendeck, R. Sostaric, S. Pedrotty, B. Açıkmeşe (NASA JSC), C. Kuhl (NASA LaRC), S. Bieniawski, L. Strohl III, A. Berning Jr. (Blue Origin), « Post-Flight Performance Analysis of Navigation and Advanced Guidance Algorithms on a Terrestrial Suborbital Rocket Flight », AIAA SciTech Forum 2022 (NTRS 20210023718). Éditeur : AIAA. DOI : non vérifié [SUPPOSÉ]. PDF : https://ntrs.nasa.gov/api/citations/20210023718/downloads/AIAA_SciTech2022_TP2_NAVDQG.pdf
- **Problème** : tester sur un vol réel de New Shepard (apogée ~100 km, déplacement horizontal < 5 km, ~7 min) l'EKF SPLICE (IMU + TRN caméra + NDL) et le guidage DQG (SCvx 6-DoF en quaternions duaux), §I et §V.
- **Pourquoi** : la descente lunaire. Les tests précédents (ALHAT, Morpheus, COBALT, Xodiac) ne dépassaient pas 500 m d'altitude (§I).
- **Méthode** : EKF UDU à 41 états, édition de résidus, sous-pondération (§II). DQG en SOCP sur code généré (BSOCP), 10 nœuds FOH, 11 familles de contraintes (§III). Analyse a posteriori par rejeu des données de vol (§VI).
- **Chiffres** : 50 Hz / 5 Hz (§II-A,B) ; 4 amers par mise à jour, caméra 1440×1080 (§VI-A, Fig. 9) ; DQG à 0,2 Hz, < 3 s, 10 nœuds (§VI-B). Les courbes d'erreur restent dans le $3\sigma$ (Fig. 6–8), mais aucune valeur numérique n'est donnée dans le texte.
- **Ce qui bloque (selon les auteurs)** : temps de calcul, boucle fermée à faire, fusion d'autres capteurs, ajout d'une mise à jour d'état sol (§VII) ; panne du NDL (§V) ; vérité = navigation du lanceur, pas une trajectoire de meilleure estimation (§VI).
- **Ce que ça change pour nos tests de sensibilité (tâche a)** :
  - Le TRN de vol réel a une erreur qui croît avec $h$ (affirmation 14). Notre cas (ii) « bruits TRN ×2 » doit doubler à la fois `strn` et `ptrn`. [VÉRIFIÉ : run_mc.sh:6] La configuration A utilise `htrn=30 ptrn=0.005`, et mc_final.py:32 donne $\sigma_{TRN}=\max(20\ \mathrm{m}, 0{,}005\,h)$ : le terme en $h$ domine au-dessus de 4 km. Doubler `strn` seul ne testerait que les 4 derniers km.
  - Les positions d'amers ne sont pas estimées (affirmation 12). Notre EKF à 3 états de biais de carte (`ebias=1`) est plus riche que l'EKF de référence SPLICE de 2022. Le cas (i) « filtre optimiste » mesure ce qu'on perd si ce modèle sous-estime la vérité.
  - Le cas (i) peut être comparé aux mécanismes de protection de SPLICE : édition de résidus et sous-pondération. [SUPPOSÉ] Avec une vérité ×2, nos innovations TRN sortiraient plus souvent de la porte $3\sigma$. [VÉRIFIÉ : grep gate/chi2/reject dans mc_final.py] mc_final.py n'a pas d'édition de résidus sur les mesures : `innov` (l. 187) est l'écart de guidage. [SUPPOSÉ] Le module EKF importé n'a pas été relu. Si lui non plus n'en a pas, le cas (i) teste un filtre sans protection, et il faut l'écrire.
  - $T_{\min}$ en vol SPLICE est traité par linéarisation de Taylor (éq. III-16). C'est l'alternative à la LCvx σ que l'Ingénieur pourra citer si la relaxation n'est pas exacte.
- **Pertinence Encelade** : 2/5 (mécanismes utiles, aucun chiffre de robustesse). **Catégorie** : `07 GNC systeme - hardware, autonomie, missions`. **Fichier** : `2022_Fritz_splice-new-shepard-nav-dqg.pdf`. **Lu en entier** : oui (18 p., pdftotext ; les valeurs des figures ne sont pas lisibles dans le texte).

## (4) Ce qui n'a pas marché
- Je n'ai trouvé aucun papier 2024–2026 ouvert avec une analyse de dispersion de la navigation (biais de carte, filtre optimiste ou pessimiste) pour une descente propulsée. Recherches faites : API arXiv (« powered descent » + navigation / estimation / robust, « terrain relative navigation ») et API NTRS (≈ 15 requêtes).
- Candidats écartés :
  - déjà au registre : lugo2022 (20210024283), orphee2023glass, ward2024, doll2024, karlgaard2025, atrn2025, adams2025slant, upadhyay2026csip, luo2025dlcvx, arenasuribe2026, li2026a ;
  - ouverts mais hors sujet : Doll et al. SciTech 2025 (NTRS 20240014010, solveur et matériel dans la boucle, pas de navigation dans la boucle) ; Lugo, Dutta, Manwell SciTech 2025 (NTRS 20240014323, DQG pour une EDL humaine sur Mars, 3 mentions de la navigation) ; Margolis et Woffinden 2024 (NTRS 20240009432/9434, LinCov en rendez-vous NRHO, pas d'atterrissage).
- Crossref est injoignable par curl : DOI de Fritz non vérifié.

## (5) Livrables
- /tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle3/veille/RAPPORT.md
- PDF et textes : /tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle3/veille/dl/kiami.pdf (.txt), /tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle3/veille/dl/fritz.pdf (.txt). Aussi téléchargés et parcourus, mais non comptés comme lus : doll25.pdf et lugo.pdf dans le même dossier.
- Lignes de registre proposées : `kiami2025pwl` et `fritz2022splicenav`, aux catégories et noms de fichiers ci-dessus.

## (6) Papiers inaccessibles
- Notice MIT DSpace hdl:1721.1/165184 (titre inconnu ; la recherche web la renvoie pour « descent navigation terrain »). https://dspace.mit.edu/handle/1721.1/165184 répond par le code HTTP 000 (injoignable). Elle pourrait compter si c'est une thèse sur la navigation de descente. Non évaluée.
- MERL TR2024-174 (https://merl.com/publications/docs/TR2024-174.pdf) : merl.com est bloqué par le proxy (CONTEXTE). Sujet non vérifié.

## (7) Questions pour Aug
1. Pour le cas (ii), je recommande de doubler `strn=20→40` ET `ptrn=0.005→0.010`, puisque le terme en $h$ domine au-dessus de 4 km (run_mc.sh:6). D'accord ?
2. Notre EKF a-t-il une édition de résidus (porte $3\sigma$) sur le TRN ? Sinon, faut-il en ajouter une en option (défaut inchangé) avant le cas « filtre optimiste », comme le fait SPLICE (§II-B) ?
3. Si l'Ingénieur garde le ZOH pour $T_{\min}$, Kiami ne sert que de note. Veut-on une phrase dans le papier sur le choix ZOH contre FOH pour l'exactitude de la relaxation ?
