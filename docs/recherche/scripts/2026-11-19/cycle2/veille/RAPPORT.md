# Rapport Veille ciblée — cycle 2, nuit du 19 nov. 2026

## (1) Résumé

1. Deux papiers neufs, lus en entier, sur NTRS. Le premier est **Green & Lindberg 2018** (AIAA SciTech/GNC) : l'efficacité de chaque moteur est estimée en vol à partir de l'IMU, puis réinjectée dans l'allocation du guidage et du contrôle. C'est l'antériorité pratique de notre $\hat\delta$ par l'accéléromètre. Le second est **Avvenire & Wood 1972** (DPS d'Apollo 14, reconstruction après vol) : seul retour de vol ouvert lu qui chiffre la poussée réelle contre la prédiction.
2. **Chiffres réalistes de dispersion.** Sur Apollo 14, la poussée à FTP en régime établi a été **+0,7 à +0,9 %** au-dessus de la prédiction, et l'Isp −0,06 % (Tab. 3, §2). En manette, la simulation donne −2,5 % puis −0,8 % (Tab. 4), valeurs peu fiables d'après le texte. Les transitoires durent 0,3 à 1 s par changement de manette (§9). Notre $\delta=2$ % est donc au bord pessimiste ; $\delta_{\max}\approx0{,}6$ % est sous l'écart réellement observé.
3. Sur Apollo 14, le guidage P63 à durée libre a absorbé l'excès de poussée en avançant la remise des gaz de **10 s** (§5). Notre chaîne, à $t_b$ fixe, n'a pas ce levier.
4. Point d'observabilité soulevé par Green (§IV) et par la lecture de notre code : avec un moteur unique saturé, $\hat\delta$ se confond avec l'erreur de masse et avec le biais résiduel de l'accéléromètre. Un biais de $10^{-3}$ m/s² vaut ≈ 0,6 % de $\delta$. **Notre simulateur suppose la masse parfaitement connue dans l'estimateur.**
5. Açıkmeşe, Carson & Bayard 2011 : **aucune version ouverte légale trouvée** (NTRS, arXiv, JPL TRS, Caltech, pages d'auteur). Comparaison à P25 sur l'abstract et sur le papier IFAC 2008 apparenté, vu en résumé seulement. Leur marge de commande est **fixe** et consommée par une rétroaction de tube ; celle de P25 est **libérée par paliers** à chaque replanification.

## (2) Affirmations

1. Green & Lindberg reconstruisent la force axiale depuis l'accéléromètre, $F_x=m(a_{\text{sensed},x}+\dots)$, et estiment une efficacité $\theta_i$ par moteur, plus un biais. [VÉRIFIÉ : `dl_acp/acp.txt`, §IV, éq. 10–17]
2. Avec 8 moteurs, les $\theta_i$ ne sont pas identifiables sans manœuvre d'excitation. La plus petite manœuvre suffisante dure 1,5 s, à 5 % de manette (multisinus orthogonaux). [VÉRIFIÉ : §IV.C, §V.A, Fig. 4–5, §VII]
3. Le guidage nominal de Green reste entre 20 et 80 % de la poussée max pour laisser de la marge au contrôle : c'est une réserve fixée à la main. [VÉRIFIÉ : §II]
4. Sans adaptation, une perte de 50 % d'un moteur sur 8 donne une vitesse de contact correcte mais une pente de −79,1° au lieu de −90°. Avec adaptation, la cible est atteinte. [VÉRIFIÉ : §VI, Fig. 6c]
5. MC de 2 000 tirages sur les erreurs d'IMU (LN-200, MIMU, HG9900) : le bruit d'accéléromètre domine l'erreur de modèle (corrélation 0,959). Avec la grande manœuvre, ce sont le biais et le facteur d'échelle de l'accéléromètre. [VÉRIFIÉ : Tab. 2–5]
6. Limites déclarées par Green : lissage au lieu d'un filtre de navigation, pas de logique de détection, dynamique moteur et interactions panache non prises en compte. [VÉRIFIÉ : §VII, dernier paragraphe]
7. Green ne donne aucun chiffre de dispersion réaliste ; il ne simule que des pannes (perte totale, 50 %, plein gaz). [VÉRIFIÉ : lecture complète]
8. Apollo 14, DPS en régime FTP : 9 861 lbf reconstruits contre 9 792 prédits à FS-1 + 43 s (+0,70 %) ; 9 990 contre 9 901 à FS-1 + 373 s (+0,90 %). [VÉRIFIÉ : Tab. 3, lu sur l'image de la page PDF 30]
9. Ramenées aux conditions d'entrée standard, la poussée vaut +0,8 % et l'Isp −0,06 % par rapport à l'essai de réception, dans la spécification. [VÉRIFIÉ : §2, §4]
10. En manette, la simulation donne 6 003 contre 6 159 lbf (−2,5 %) à FS-1 + 396 s et 3 697 contre 3 726 (−0,8 %) à FS-1 + 606 s. Ce n'est pas une reconstruction à variance minimale. La prédiction de comparaison a été refaite après coup, et il y a un trou de télémesure de 530 à 580 s. [VÉRIFIÉ : Tab. 4 (image p. 31), §4 Critique, §5] Mon jugement : −2,5 % n'est pas une mesure fiable. [SUPPOSÉ]
11. La remise des gaz a eu lieu 10 s plus tôt que prédit, à cause de la poussée élevée à FTP. [VÉRIFIÉ : §5, 1er paragraphe] En déduire que la durée libre du guidage a absorbé l'écart est mon interprétation. [SUPPOSÉ]
12. Transitoires du DPS : démarrage en 2,14 s jusqu'à 90 % ; de 14 % à FTP en ≈ 1 s ; de FTP à 59 % en ≈ 0,5 s ; en P66, ≈ 60 changements en 123 s, chacun en général < 0,30 s. [VÉRIFIÉ : §9]
13. Incertitude prédite à 3σ sur l'Isp effectif : ±5,91 s, soit ≈ ±2 %. [VÉRIFIÉ : §6, dernier paragraphe] Les figures 11–27 sont illisibles dans le scan : je n'en cite rien. [VÉRIFIÉ : rendu pdftoppm de la page 44]
14. Dans notre simulateur, l'estimateur de $\delta$ observe $a_{\text{mes}}=w_c\,(1-\delta)+C(b-\hat b)/L+$ bruit, avec $w_c$ en accélération commandée. La masse du modèle est donc la masse vraie : $\hat\delta$ ne voit **ni erreur de masse ni erreur de $T_{\max}$ autre que $\delta$**. [VÉRIFIÉ : `scratchpad/cycle1/ingenieur/dhat/mc_final_vert2.py:56-61`, `:64-65`]
15. Une erreur relative de masse $\epsilon_m$ passe à peu près une pour une dans $\hat\delta$. Un biais d'accéléromètre non estimé $b$ y passe en $b\,m/T_{\max}$ : 0,6 % pour $10^{-3}$ m/s² à 3 t et 500 N. [SUPPOSÉ : calcul de premier ordre, non simulé]
16. Açıkmeşe, Carson & Bayard 2011 n'a pas de version ouverte légale trouvable ce soir. [VÉRIFIÉ : API NTRS ×3, API arXiv, WebSearch ×3, Caltech bloqué en 403]
17. 2011 : la commande est la somme d'une anticipation (problème nominal en ligne) et d'une rétroaction hors ligne par LMI ; tubes invariants ; domaine d'attraction = faisabilité nominale. [SUPPOSÉ : abstract seulement, notice bib-bvb]
18. Carson et al., IFAC 2008 : partition fixe de la commande $U_o+U_f\subseteq U$ (éq. 5) ; re-résolvabilité au Lemme 1 (§3.3). [SUPPOSÉ : résumé WebFetch, non lu en entier]

## (3) Résultats

**Pertinence pour Encelade.** green2018acp **4/5** (antériorité de $\hat\delta$, observabilité) ; avvenire1972a14dps **4/5** (seul ordre de grandeur de vol) ; açıkmeşe2011rmpc **3/5** en l'état (abstract seulement).

**Ce que cela change pour l'angle du cycle.**
- **Dimensionnement du test.** Un $\delta$ réaliste de régime établi pour un moteur calibré sur banc est de l'ordre de 0,5 à 1 % (Apollo 14 +0,8 % ; moore1967apollo +1/−2 % ; kumar2025thrdyn 0,25 % établi, 2,5 % transitoire). Je propose d'écrire dans le papier : « δ = 2 % est un cas enveloppe ; l'écart observé en vol sur le DPS d'Apollo 14 était de 0,8 % [avvenire1972] ». Le seuil sans remède de l'Expérimentateur (angle b) est à comparer à **0,8 %**, pas seulement à 2 %.
- **Nouveauté.** Estimer l'efficacité moteur par l'IMU et la réinjecter dans le guidage n'est pas nouveau (Green 2018 ; aussi notre propre `dhat.diff`). Ce qui peut l'être : l'injecter dans la **borne** du sous-problème convexe, $(1-\beta_j)(1-\hat\delta)T_{\max}$, avec l'erreur $\varepsilon=\delta-\hat\delta$ couverte par P25 comme un saut. Phrase proposée : « Comme Green et Lindberg [2018], nous estimons en vol l'efficacité du moteur par l'accéléromètre ; contrairement à eux, l'estimé resserre la borne de poussée des replanifications convexes et son erreur est couverte par le certificat de faisabilité. »
- **Test proposé à l'Ingénieur** (≤ 5 graines, dans 1090–1099 si la réserve le permet) : ajouter à `dh_update` une erreur de masse $\epsilon_m\in\{0{,}5;1\}$ % et un biais d'accéléromètre non estimé de $10^{-3}$ m/s². Prévision [SUPPOSÉ] : $\hat\delta$ biaisé d'autant ; avec $\delta=2$ %, réussite inchangée si $|\varepsilon|\le\beta_j$.
- **P25 contre Açıkmeşe 2011.** Même famille (resserrement de la contrainte de commande pour la re-résolvabilité). Différences, sous réserve de lecture : leur marge est fixe et consommée en continu par une rétroaction de tube ; la nôtre est décroissante et libérée à chaque replanification. Leur incertitude est conique sur la dynamique ; la nôtre est un saut d'estimé. Il faut le texte pour conclure.

## (4) Ce qui n'a pas marché

- L'API arXiv (requêtes « abs: » combinées) ne renvoie presque rien sur « powered descent + thrust uncertainty / estimation ». Je n'ai pas trouvé de papier 2022–2026 ouvert qui traite un déficit de poussée en descente propulsée. Les deux papiers retenus viennent de NTRS. La date préférée (2022–2026) n'est donc **pas** respectée : 2018 et 1972.
- Rapports de vol récents (Chandrayaan-3, SLIM, IM-1/IM-2, Hakuto-R, Blue Ghost) : aucun rapport technique ouvert avec un chiffre de poussée en vol trouvé dans le temps imparti. Je n'ai pas cherché plus loin que NTRS et une recherche web.
- Figures du rapport d'Apollo 14 illisibles (scan) : Fig. 11 (bandes de dispersion 3σ prédites) non exploitée.
- Carson 2008 (thèse Caltech) et la thèse de Caltech en curl : 403 du proxy.
- DOI de Green & Lindberg 2018 non trouvé.

## (5) Livrables

- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/veille/NOTES_C2.md
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/veille/RAPPORT.md
- PDF et textes : `…/cycle2/veille/dl_acp/acp.pdf`, `acp.txt` ; `…/cycle2/veille/dl_a14/a14.pdf`, `a14c.txt`, `pg-30.png` (Tab. 3), `pg-31.png` (Tab. 4)

## (6) Papiers inaccessibles

- **acikmese2011rmpc** — Açıkmeşe, Carson & Bayard, IJRNC 21(5):563–590, doi:10.1002/rnc.1613 (Wiley, payant ; pas de version ouverte trouvée). [SUPPOSÉ : abstract seulement]
- carson2008ifac — Carson, Açıkmeşe, Murray & MacMynowski, IFAC World Congress 2008 (actes hébergés sur skoge.folk.ntnu.no, curl bloqué par le proxy). Vu par WebFetch seulement. [SUPPOSÉ : résumé]

## Lignes proposées pour LITTERATURE.md et A_TELECHARGER.md

**LITTERATURE.md (registre)**

| Clé | Papier (auteurs, titre, venue) | Année | Lien ou DOI | Catégorie | Problème attaqué | Ce qui bloque encore | Accès | PDF sur le Mac | Ajouté le |
|---|---|---|---|---|---|---|---|---|---|
| green2018acp | J. S. Green, R. E. Lindberg Jr. (NASA LaRC, UVA), « Adaptive Control Allocation for Powered Descent Vehicles », AIAA SciTech 2018 (GNC Conference), NTRS 20190000440 | 2018 | https://ntrs.nasa.gov/api/citations/20190000440/downloads/20190000440.pdf (DOI AIAA non trouvé) | `07 GNC systeme - hardware, autonomie, missions` | Estimer en vol l'efficacité de chaque moteur (8 × 100 kN, Mars humain) par l'IMU (moindres carrés fréquentiels, éq. 10–17) et réinjecter le modèle dans l'allocation ; manœuvre multisinus de 1,5 s à 5 % pour l'identifiabilité (§IV.C) | Lissage au lieu d'un filtre de navigation, pas de détection, dynamique moteur ignorée (§VII) ; pannes seulement, aucune dispersion réaliste ; antériorité de notre $\hat\delta$ | intégral (NTRS, pdftotext) | à télécharger | 2026-11-19 |
| avvenire1972a14dps | A. T. Avvenire, S. C. Wood (TRW pour NASA MSC), « Apollo 14 Mission Report, Supplement 5: Descent Propulsion System Final Flight Evaluation », MSC-04112 Suppl. 5, NASA-TM-X-69491 | 1972 | https://ntrs.nasa.gov/api/citations/19730021081/downloads/19730021081.pdf | `07 GNC systeme - hardware, autonomie, missions` | Reconstruction après vol de la poussée du DPS : +0,7 à +0,9 % à FTP contre la prédiction, Isp −0,06 % (Tab. 3, §2) ; remise des gaz avancée de 10 s (§5) ; transitoires 0,3–1 s (§9) | Régime manette non reconstruit (simulation, −2,5 % / −0,8 %, Tab. 4) ; capteurs de pression chambre et jauge défaillants ; figures illisibles dans le scan | intégral (texte OCR + tableaux sur image ; figures illisibles) | à télécharger | 2026-11-19 |

**A_TELECHARGER.md (en attente)**

| Clé | Papier | Catégorie (dossier exact) | Nom de fichier | Type | Lien | Ajouté le |
|---|---|---|---|---|---|---|
| green2018acp | Green & Lindberg 2018, allocation adaptative par estimation IMU de l'efficacité moteur en descente propulsée (AIAA SciTech, NTRS) | `07 GNC systeme - hardware, autonomie, missions` | `2018_Green_adaptive-control-allocation-PDV.pdf` | ouvert | https://ntrs.nasa.gov/api/citations/20190000440/downloads/20190000440.pdf | 2026-11-19 |
| avvenire1972a14dps | Avvenire & Wood 1972, évaluation en vol du DPS d'Apollo 14 (NASA TM-X-69491) | `07 GNC systeme - hardware, autonomie, missions` | `1972_Avvenire_apollo14-DPS-flight-evaluation.pdf` | ouvert | https://ntrs.nasa.gov/api/citations/19730021081/downloads/19730021081.pdf | 2026-11-19 |

La ligne `acikmese2011rmpc` existe déjà dans A_TELECHARGER.md, en payant via Gorgone. Il faut la garder ; aucune version ouverte n'existe.

## (7) Questions pour Aug

1. Peux-tu récupérer Açıkmeşe, Carson & Bayard 2011 via Gorgone (Wiley) ? C'est toujours la seule antériorité de P25 que je n'ai pas pu lire. La différence « marge fixe consommée » contre « marge libérée par palier » reste à confirmer sur le texte.
2. Acceptes-tu d'écrire $\delta$ = 2 % comme cas enveloppe, avec 0,8 % (Apollo 14) comme écart observé de référence ? Faut-il ajouter $\delta$ = 0,8 % aux niveaux testés ?
3. Le Théoricien et l'Ingénieur doivent-ils ajouter l'erreur de masse et le biais résiduel d'accéléromètre à l'erreur $\varepsilon=\delta-\hat\delta$ ? Aujourd'hui l'estimateur suppose la masse parfaite (`mc_final_vert2.py:56-61`).
4. As-tu une source sur la dispersion de poussée du moteur d'ENCORE (≈ 500 N), ou d'un moteur de cette classe ?
