# Rapport Terrain — 15 nov. 2026, cycle 1 (FAISABILITÉ)

Fenêtre : 02:17-02:35 (Paris). Aucun calcul lourd (un jouet sinusoïdal de 6 lignes). **0 papier lu en entier** (quota ≤ 1 non utilisé). Un document d'agence non-papier lu en partie : *ESA Science Programme Technology Development Plan*, juin 2025 (24 % du texte, dont le §4.1 sur L4). Tout ce qui vient d'agrégateurs d'appels d'offres, de la presse ou de pages d'agence est une **preuve faible**. Notes brutes : `NOTES_terrain_c1.md`.

Sigles : FES (Functional Engineering Simulator), PIL (Processor-In-the-Loop), FMCW (Frequency-Modulated Continuous Wave, radar à onde continue modulée), HDA (Hazard Detection and Avoidance), NDL (Navigation Doppler Lidar), NMPC (Nonlinear MPC), FDIR (Fault Detection, Isolation and Recovery), MNT (modèle numérique de terrain), TBC (To Be Confirmed), V&V (vérification et validation). Les autres sigles suivent DECISION.md.

## (1) Résumé en 5 lignes

1. **Fait nouveau** : les deux appels d'offres ESA sur l'altimètre du lander L4 (1-13318 RF FMCW, 1-13355 optique/lidar) visent une **altitude maximale de 20 à 100 km TBC**. L'ESA prévoit donc de mesurer l'altitude bien au-dessus de notre $h_{\text{TRN}}$ = 5 km. Notre scénario B (inertiel + RF, TRN à 5 km) est plus pessimiste que l'ESA sur l'axe vertical.
2. **1-13392** (réinitialisation du filtre) suppose des modèles de navigation par l'image ou relative au terrain dans les scénarios d'Encelade, mais ne parle que de navigation. **1-13409** (convexification/NMPC, Mars) demande des **replis si le problème devient infaisable**. La règle FDIR de reciblage après un saut d'estimé tombe exactement **entre ces deux appels** : c'est un créneau, pas une redite.
3. 1-13230 confirme le cadre du candidat 1 : séparation → contact, divert, scénarios A et B, 1 km TBC, FES, PIL. Il ne demande ni certificat de convergence ni MC chiffré. Notre porte à 50 m est 20 fois plus stricte que l'exigence ESA ; il faut publier les deux critères.
4. Capteurs (Q33, Q36) : à la NASA (SBIR COMNAV.1.S26B, JPL), chez Argonaut (lidar LEIA) et dans le concept Europa Lander, la TRN ou la HDA par **lidar** est vendue comme insensible à l'éclairage, et la TRN par vision par faible éclairage est un manque déclaré. **Mais la date d'atterrissage de L4 n'est pas fixée** : 2052, mi-2054 ou « seconde moitié des années 2050 » selon les sources. Selon la date, le Soleil au pôle Sud va de la nuit polaire à environ 17°. L'hypothèse « Soleil à 0–3° » de DECISION.md n'est donc qu'un cas parmi d'autres.
5. Actus de moins de 30 jours : Griffin-1 repoussé à « pas avant janvier » 2027 (SpaceQ, 5 nov.), donc **aucun atterrissage lunaire américain en 2026** (Chang'e-7 a lui aussi manqué sa fenêtre d'août, peut-être jusqu'en 2027 : space.com, 23 août 2026) et pas de nouvelles données de vol avant le 26 nov. ; atelier ESA « Enceladus surface model » (14–16 oct.). La fenêtre est maigre : rien sur L4 ni sur une anomalie de navigation.

## (2) Affirmations numérotées

A1. 1-13230 « Guidance and Control Design for Enceladus Lander » : ouvert le 21/05/2026, clos le 03/07/2026, 500 k€. Il couvre la séparation de l'orbiteur jusqu'au contact, la conception et l'optimisation de trajectoire, le guidage avec divert, le dimensionnement des propulseurs et le contrôle. La navigation se limite à des **modèles de performance simplifiés** (les algorithmes de navigation complexes sont exclus). Il demande un FES (environnement, G&C, navigation, propulsion, panache et contamination), une V&V par FES et un PIL sur calculateur spatial. Les deux scénarios de navigation sont « vision » et « inertiel + RF avec l'orbiteur ». Précision demandée : 1 km TBC. [VÉRIFIÉ : WebFetch de tenderdetail.com GTR 113528873, agrégateur ; preuve faible] Cela confirme la note du 14 et ajoute le FES avec modèle de panache.

A2. 1-13392 « Robust Navigation System for Planetary Landers » (EXPRO+) : publié le 26/03/2026, clos le 25/09/2026, **en phase d'attribution**. Objectif : logiques de réinitialisation de la navigation pour se remettre d’une divergence du filtre en descente (paraphrase). Tâches : (1) navigation de précision pour des scénarios d'atterrissage sur Encelade, avec des **modèles de performance par l'image ou relatifs au terrain** ; (2) injecteur de pannes stochastique fondé sur les capteurs, les pseudo-capteurs et les **enquêtes d'accidents historiques** ; (3) logique de réinitialisation et conditions de déclenchement ; (4) campagnes de performance et de robustesse ; (5) PIL avec le logiciel de vol. **Aucun capteur ni précision chiffrés**, et **rien sur le guidage**. [VÉRIFIÉ : WebFetch de bidfix.ai et biddetail.com 116237556 ; preuve faible]

A3. 1-13355 (optique/lidar, clos le 28/08/2026) et 1-13318 (RF FMCW, clos le 19/05/2026), tous deux pour le « L4 Enceladus Lander ». Tâche primaire : un **altimètre d'altitude maximale 20–100 km TBC**, plus l'analyse de la neige à 10–100 m TBC pour choisir un site mécaniquement stable. Tâche secondaire : la topologie (pente, crevasses, blocs). Le radar a en option une « intégration dans l'architecture de communication lander–orbiteur ». Aucune précision chiffrée. [VÉRIFIÉ : WebFetch de tenderdetail.com GTR 113842565 et 111372875 ; preuve faible] **Nouveau** : le repo ne citait que « altimètre sur neige » (journal du 13, l. 243).

A4. 1-13314 « L4 Enceladus Icy Surface Model Development » (clos le 24/07/2026) : modèle de surface qui intègre le dépôt du panache et le frittage, la **résistance de la neige en fonction de la latitude et de la longitude** autour du pôle, et un MC sur les paramètres. Il sert « le lander design, landing approach, sample collection ». [VÉRIFIÉ : WebFetch de tenderdetail.com GTR 113842566 ; preuve faible]

A5. 1-13409 « Real-Time Optimal Powered Descent G&C for Mars Precision Landers » (publié le 02/04/2026, clos le 21/09/2026) : « nonlinear model predictive control and/or convexification », temps réel, **options de repli en cas d'infaisabilité**, évitement de dangers, plan puis campagne de V&V, profilage sur processeur spatial. La page ne mentionne ni MC ni robustesse aux erreurs de navigation. [VÉRIFIÉ : WebFetch de bidfix.ai ; preuve faible]

A6. ESA, *Science Programme Technology Development Plan* (juin 2025), §4.1 (p. 9/14) : les technologies critiques de L4 incluent « In-Orbit Rendezvous and Autonomous Landing Technologies », et l'étude est « à un stade très précoce ». Aucune activité lidar, caméra, HDA ou calcul embarqué n'est identifiée pour L4. La seule activité de navigation d'atterrissage est « **Augmented inertial navigation solutions for medium-accuracy landing** » (T205-130SA, 350 k€, 2024, multi-missions). [VÉRIFIÉ : WebFetch de sci.esa.int, caractères 0–200 000 sur 811 000 ; descriptions des annexes non lues ; curl bloqué par le proxy (403)] C'est un document d'agence, pas un papier.

A7. Date d'atterrissage de L4 : 2052 (Wikipédia ; Universe Magazine, 1er juil. 2026), mi-2054 (rapport du comité, 2024, §4.2, note Terrain du 14), « **second half of the 2050s** » (page de l'atelier L4 de l'ESTEC, 8–10 déc. 2026). [VÉRIFIÉ : WebFetch des trois pages] D'après `scripts/2026-11-14/cycle2/terrain/saison.txt`, **2052 correspond à la nuit polaire au sud de 75°S** : une descente de jour au pôle Sud est alors impossible, donc la date de 2052 est fausse ou désigne l'arrivée [SUPPOSÉ]. Mon jouet sinusoïdal donne en 2056 un Soleil à ~9° au pôle (~19° à 80°S), et en 2058 (saison.txt : latitude subsolaire −16,9°) ~17° au pôle (~27° à 80°S). [SUPPOSÉ : élévation ≈ −(latitude subsolaire) au pôle, relief ignoré]

A8. NASA SBIR/STTR 2026 **COMNAV.1.S26B** (21/04 → 21/05/2026) demande : un logiciel d'atterrissage de précision sur petits corps, planètes et **lunes** ; « terrain relative navigation algorithms that leverage active lidar-based imaging » ; une navigation par vision « in low and variable lighting » sans longue phase de relevé ; et des démonstrations de calcul spatial avec SLAM, TRN et « **in-flight convex optimization** ». [VÉRIFIÉ : WebFetch de highergov.com] **LAND.1.S26B** traite de la stabilité du régolithe en temps réel, de « several km to final approach », pour des environnements lunaires, martiens et de **lunes glacées**, avec fusion des caméras TRN, des lidars HDA et du lidar Doppler. [VÉRIFIÉ : idem]

A9. JPL, poster R20104 FY21 (Setterfield, Hewitt, Chen, Trawny, Katake, Marcus ; IEEE Aero 2021) : navigation lidar–inertielle avec localisation sur MNT ; le lidar « is invariant to lighting conditions », alors que le LVS de Mars 2020 exigeait un éclairage proche de celui de la carte. Europa figure parmi les cibles. Essais : ALHAT FT3 (~2–8 km), FT6 (250 m → 0), TDS de Mars 2020 (10 km → 0). [VÉRIFIÉ : WebFetch du PDF jpl.nasa.gov ; document de labo, pas lu comme papier]

A10. Concept Europa Lander (IAC-18 A7.2.4, résumé) : caméra + altimètre lidar contre une carte de bord issue de Clipper, approche propulsée jusqu'à « a few hundred meters », puis relevé lidar pour la HDA. [VÉRIFIÉ : résumé iafastro ; SUPPOSÉ pour le reste]

A11. Argonaut (ESA) : lidar 3D **LEIA** (MDA Space UK) au cœur de la HDA, 40° de champ en 5 s, cartographie « regardless of lighting conditions » ; GNC par OHB (MDA, 21 juil. 2026 ; SpaceQ, même date). Précision d'Argonaut : 250 m (Aerospace America, 20 nov. 2025). [VÉRIFIÉ : WebFetch ; presse, preuve faible]

A12. IM-2 Athena a touché à ~10–13 m/s **alors que son logiciel se croyait à ~400 m** ; le détecteur du télémètre laser est suspecté. IM-3 emporte des télémètres redondants de **deux fournisseurs**, pour la phase haute (15 → 5 km) et la phase basse, et passe 12 orbites en calibration (Aerospace America, 22 juil. 2025). IM veut un capteur qui mesure l'altitude dès **10 km** et qui **signale ses propres pannes** (LUNA sur IM-4 : 1 télémètre + 3 faisceaux Doppler, < 4 kg ; Aerospace America, 19 mai 2026). [VÉRIFIÉ : WebFetch ; presse, preuve faible]

A13. EPSC2026-885 (Gundlach et al., résumé) : enfoncement d'un lander dans la surface d'Encelade en mm–cm (0,4 cm analytique, 1,9 cm numérique). [VÉRIFIÉ : WebFetch du résumé ; SUPPOSÉ : abstract seulement] Pour Q38 : la neige n'amortit presque rien, le critère de vitesse au contact reste porté par les jambes.

## (3) Résultats : preuves de terrain pour et contre les 3 candidats

| Preuve | Candidat 1 (chaîne convexe vérifiable + MC) | Candidat 2 (budget de navigation) | Règle FDIR de reciblage | Pertinence Encelade |
|---|---|---|---|---|
| 1-13230 : séparation → contact, divert, A/B, FES, PIL, 1 km TBC (A1) | **Pour** : même périmètre, mêmes scénarios. **Contre** : ni certificat ni MC exigé ; un industriel livrera la chaîne | B = « inertiel + RF orbiteur » : c'est bien notre scénario | — | 5 |
| Altimètres 1-13318 / 1-13355 : altitude max 20–100 km TBC (A3) | Le MC du cas principal doit inclure un **altimètre dès 20 km** (scénario B′) | **Infirme en partie** : notre marche en $h_{\text{TRN}}$ (5 km → 20 km) mélange le vertical, que l'ESA mesure tôt, et l'horizontal, qui reste aveugle sans TRN. Le budget utile est donc **horizontal** | Deux altimètres dissemblables (RF + lidar) : P20 garde son sens | 5 |
| Option radar « intégration dans les communications lander–orbiteur » (A3) | — | **Pour** (faible) : une liaison lander–orbiteur pendant la descente est envisagée, ce qui va dans le sens du lien RF jusqu'à l'allumage (Q34) | — | 4 |
| T205-130SA « augmented inertial navigation, medium-accuracy landing » (A6) | — | **Pour** : l'ESA finance une navigation inertielle augmentée à précision moyenne (~km), qui est le scénario B | — | 3 |
| 1-13392 : réinitialisation du filtre, scénarios Encelade, TRN/image, PIL, rien sur le guidage (A2) | Le saut d'estimé est un mode d'échec reconnu par l'agence | Sous-entend une TRN dans les scénarios d'Encelade (pas seulement « inertiel + RF ») | **Pour, fortement** : la conséquence côté guidage (replanifier vers l'ensemble atteignable après une réinitialisation) n'est pas demandée. C'est notre résultat SLIM (absorbé à 8 km, fatal à 2,7 km) | 5 |
| 1-13409 : convexification/NMPC + **repli en cas d'infaisabilité** (A5) | **Pour** : l'ESA achète du convexe embarqué, avec profilage sur processeur spatial | — | **Pour** : le « repli » est ce que la règle de reciblage doit spécifier (quand on ne peut plus atteindre la porte, viser où ?) | 4 (Mars) |
| NASA COMNAV.1.S26B : « in-flight convex optimization », TRN lidar, vision par éclairage faible (A8) | **Pour** (faible) : le convexe en vol est demandé | — | — | 3 |
| Athena : logiciel à ~400 m au contact ; IM-3 : télémètres de deux fournisseurs, phase haute dès 15 km (A12) | — | — | **Pour** : les vraies pannes sont franches et tardives, et un saut d'estimé en altitude près du sol est fatal, comme notre cas à 2,7 km | 4 |

**Capteurs (Q33, Q36)** :
- Lidar contre optique : toutes les sources récentes qui comparent (A8, A9, A11) donnent l'avantage au lidar sous un éclairage faible ou variable. Aucune ne chiffre une TRN optique sous un Soleil inférieur à 5°. [VÉRIFIÉ : pages citées]
- La date d'atterrissage de L4 n'est pas fixée (A7). Si l'ESA vise la « seconde moitié des années 2050 », le Soleil au pôle est à ~9–17°, et la contrainte d'éclairage de Q36 s'affaiblit.
- **Proposition** : traiter l'élévation solaire comme un **paramètre du papier** (2054 contre 2057) plutôt que comme un fait.
- Chiffres d'altitude disponibles pour Q33 : altimètre ESA 20–100 km TBC (A3) ; télémètres d'IM-3 dès 15 km (A12) ; objectif IM dès 10 km (A12) ; NDL d'IM-1 dès ~8 km (note du 14). Je propose $h_{\text{alt}}$ = 20 km pour l'altimètre et de laisser $h_{\text{TRN}}$ ∈ [5, 20] km pour l'horizontal (nouveau symbole $h_{\text{alt}}$ : altitude d'acquisition de l'altimètre).

**Q29 (chiffres publics de L4)** : rien de neuf sur la masse, la poussée ou les capteurs. Il n'y a toujours que les ~600 kg alloués (EPSC2026-499, déjà cité). EPSC2026-264 confirme que la charge utile n'est pas choisie. Le plan technologique de l'ESA ne liste aucune activité de propulsion propre au lander.

## (4) Ce qui n'a pas marché

- **curl vers sci.esa.int** : 403 du proxy (hôte non autorisé). Le plan technologique a été lu par WebFetch à 24 % ; les descriptions d'annexe de T205-130SA et C205-0109FT n'ont pas été trouvées dans cette partie.
- **indico.esa.int/event/666** (atelier « Enceladus surface model ») : permission non accordée à temps. J'ai seulement les dates et le titre, tirés de l'extrait de recherche.
- **developmentaid.org** (1-13409) : erreur client ; contourné par bidfix.ai. **Wikipédia Chang'e 7** : URL introuvable.
- Textes officiels ESA-STAR/EMITS non consultés (compte requis) : tous les chiffres d'appels d'offres viennent d'agrégateurs.
- Forums (Space Stack Exchange, Reddit) : aucune discussion pertinente trouvée dans le temps imparti.
- Actus de moins de 30 jours sur L4, sur une anomalie de navigation ou sur le calcul embarqué : **aucune trouvée**.

## (5) Livrables (`$SCRATCH/cycle1/terrain/`)

- `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle1/terrain/RAPPORT.md` (ce fichier)
- `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle1/terrain/NOTES_terrain_c1.md` (notes brutes, URL, dates)

## (6) Papiers et documents inaccessibles

- *ESA Science Programme Technology Development Plan*, juin 2025, https://sci.esa.int/documents/34490/36224/Science_Programme_Technology_Development_Plan_Web_June2025.pdf : curl bloqué (403 proxy), lu à 24 % par WebFetch. Il compte pour les descriptions de T205-130SA (navigation inertielle augmentée) et C205-0109FT (terrain d'Encelade).
- Textes officiels ESA-STAR de 1-13230, 1-13318, 1-13355, 1-13392, 1-13409 : compte requis. Ils comptent pour les précisions et les capteurs exacts.
- Atelier ESA « Enceladus surface model », 14–16 oct. 2026, https://indico.esa.int/event/666/ : permission refusée par délai. Il compte pour le modèle de surface et la rugosité (HDA, Q38).

## (7) Questions pour Aug

1. **Altimètre** : l'ESA vise un altimètre jusqu'à 20–100 km. Le MC du cas principal doit-il passer à un scénario B′ (inertiel + RF + altimètre dès $h_{\text{alt}}$ = 20 km, TRN horizontale à $h_{\text{TRN}}$) ? Je pense que oui : c'est plus proche de l'ESA et cela isole le vrai budget, qui est horizontal. À voir avec le Reviewer et le Théoricien.
2. **Date d'atterrissage** de L4 (2054 ou fin des années 2050) : Tomohiro ou S. Lizy-Destrez savent-ils ce que l'ESA retient ? Cela décide de Q36 (optique ou lidar).
3. **Positionnement** : faut-il présenter la règle de reciblage après saut d'estimé comme la réponse « côté guidage » à 1-13392 (qui ne traite que la navigation) et au « repli en cas d'infaisabilité » de 1-13409 ? C'est le seul point où les appels d'offres laissent un vide que nos chiffres comblent.
4. **Critère de succès** : publier les deux critères, l'ESA (1 km TBC) et le nôtre (porte à 50 m, Orbilander) ?

## (8) Terrain : actus (source, date)

| Date | Actu | Source | Nature | Pour nous |
|---|---|---|---|---|
| 5 nov. 2026 | Griffin-1 (Voyager/Astrobotic, pôle Sud lunaire, NDL et caméra ESA LandCam-X à bord) « due to launch no earlier than January » ; Voyager reporte au-delà du 3 déc. sa journée investisseurs pour concentrer l'équipe sur Griffin. Conflit de dates : NASA « late 2026 » (20 oct.) contre diapos NASA du 14 oct. « NET janvier 2027 » (via The Space Review, relevé par spacenexus.us le 12 nov.) | https://spaceq.ca/voyager-technologies-q3-2026-results/ ; https://spacenexus.us/moon/missions/griffin-1 | presse et suivi (faible) | Corrige le journal du 13 (« au plus tôt en novembre ») : **aucun atterrissage lunaire américain en 2026**, donc pas de données de vol nouvelles (NDL dans la boucle, images LandCam-X) avant le 26 nov. |
| 14–16 oct. 2026 | Atelier ESA « Enceladus surface model » (modèle de surface glacée ; lien avec l'appel 1-13314 [SUPPOSÉ]) | https://indico.esa.int/event/666/ (dates et titre d'après l'extrait de recherche ; page non ouverte) | page d'agence (faible) | Le modèle de surface (résistance de la neige, frittage) alimentera la HDA et le critère de contact (Q38) ; rien à citer avant publication |
| (rappel, > 30 j) 21 juil. 2026 | Lidar 3D LEIA pour la HDA d'Argonaut, « regardless of lighting conditions » | https://mda.space/article/mda-space-uk-selected-by-ohb-to-provide-advanced-lunar-landing-sensors-for-european-space-agencys-argonaut-mission | communiqué industriel | Q36 : en Europe, la HDA se fait déjà au lidar |

Aucune actu propre à L4 ni à une anomalie de navigation entre le 15 oct. et le 15 nov. Les actus CLPS 2, Hera, SPLICE, EraDrive et LandCam-X sont déjà dans les journaux du 11 au 14 et ne sont pas reprises ici.

## (9) Critique croisée (Terrain, 03:27)

Lus : les rapports du Reviewer et du Théoricien, en tête seulement (§1–2). Ceux des Veilles A et B n'ont pas été lus, faute de temps.

**Conflit EKF Reviewer (50–79 %) contre KF Théoricien (100 %).** Les deux codes tournent [VÉRIFIÉ par leurs fichiers, d'après leurs rapports]. L'écart vient surtout des hypothèses de mesure, et aucune n'est sourcée.

- **TRN σ = max(5 m ; 0,5 % h) à 0,2 Hz (Théoricien)** : **plausible mais optimiste**. Orbilander annonce < 25 m à 5 km (App. C.2.1) ; Mars 2020 a obtenu 5 m de la cible. 5 m à 1 km est un résultat de vol martien, sur une carte HiRISE et en plein jour. Pour Encelade, la carte Cassini fait au mieux ~200 m/px (MNT global de Schenk) sans reconnaissance orbitale nouvelle (1-13314 et C205-0109FT sont en cours). Utilité 3.
- **σ ≥ 20 m et mesures toutes les 45 s (Reviewer)** : plus prudent et plus proche d'Orbilander. Mais une cadence de 45 s n'est pas réaliste : une TRN tourne à ~1 Hz (le LVS fournit une solution en ~10 s ; ALHAT FT6 tournait à 20 Hz, poster JPL). C'est un **biais pessimiste** sur le nombre de mesures. Utilité 4.
- **Diagnostic du Reviewer** : son point le plus solide est que les échecs viennent de la **fin d'horizon du guidage** (commande virtuelle aux nœuds 36–38) et non de la navigation (≈ 15 m à la porte). [Plausible-vérifié selon sa trace.] Cela vaut aussi pour la grille du Théoricien. Son 100 % vient donc peut-être d'une arrivée plus « douce », pas seulement d'un meilleur filtre. Il faut croiser sur les mêmes graines, avec le même $\sigma_{\text{TRN}}$ et à 1 Hz.
- **Altimètre** : le Reviewer l'active sous 20 km (σ = 1 m + 1 % h) et le Théoricien dès l'allumage (0,2 %). Les appels ESA 1-13318/1-13355 visent une portée de **20–100 km TBC** (A3). La couverture du Théoricien est donc cohérente avec l'ESA ; la précision de 0,2 % est optimiste (inconnue, et la neige pose problème, ce qui justifie précisément ces deux appels). Les deux ignorent le relief : sur des tiger stripes de ~100 m de profondeur, un altimètre mesure la hauteur au-dessus du terrain, pas au-dessus de la sphère (biais de terrain : ESA ELL 2012, §4.3).

**Hypothèse de navigation la plus réaliste pour L4, au vu des appels ESA** :
- inertiel + RF jusqu'à l'allumage (scénario B de 1-13230), avec τ = 0 probable (largage par l'orbiteur) ;
- altimètre dès ~20 km (σ ≈ 1 % h, plus un biais de terrain) ;
- TRN : 1-13230 ne la suppose pas dans le scénario B, mais 1-13392 suppose des modèles « image ou relatifs au terrain » pour Encelade.

Ma recommandation est donc de présenter **deux bornes** : (i) **B pur**, sans TRN horizontale, l'altimètre seul jusqu'au sol (le cas ESA « inertiel + RF » littéral : l'erreur horizontale reste ~0,5–2 km, à comparer à la précision de 1 km TBC, avec une porte de 50 m impossible à tenir, donc une porte élargie) ; (ii) **B + TRN** à $h_{\text{TRN}}$ ∈ [5, 30] km, avec σ = 20–25 m à 1 Hz.

**Un relecteur ESA accepterait-il une TRN horizontale à 5 km ?** Oui comme cas pessimiste, non comme nominal sans justification. Ce qu'on peut opposer :
- Orbilander l'acquiert dès ~30 km ; IM-3 a ses télémètres dès 15 km ; ALHAT FT3 tournait entre 2 et 8 km.
- Le vrai doute ESA porte sur **la carte** (la résolution Cassini près du pôle Sud) et sur l'éclairage. Il faut justifier $h_{\text{TRN}}$ par la résolution de la carte, par exemple ~200 m/px utilisable à ~20 km [SUPPOSÉ], plutôt que par un choix arbitraire.

**La règle FDIR de reciblage reste-t-elle un créneau ?** Oui, et elle se renforce.
- Le Reviewer montre que le mode dominant est la fin d'horizon infaisable après un recalage tardif. C'est exactement le « repli en cas d'infaisabilité » demandé par 1-13409, et la conséquence côté guidage d'une réinitialisation (1-13392), que personne ne demande. Utilité 5 pour le n° 1.
- **Objection** : à ce stade, c'est une règle d'implémentation (porte molle, viser le point atteignable), pas une contribution, sauf si elle est formulée en ensemble atteignable avec une garantie.

**Verdicts rapides** :
- Reviewer, 79 % [70–86] avec un vrai filtre : **plausible**, le chiffre le plus honnête à ce jour, mais pessimiste par la cadence de 45 s.
- Théoricien, 100 % (n ≈ 40 par case) : **plausible mais optimiste** (σ de 5 m, 0,2 Hz, altimètre à 0,2 %).
- « Q35 tranché » : **non**, tant que les deux bancs n'ont pas les mêmes σ et la même cadence.
- Candidat 2 séparable, comptable en kg : **plausible**. Il reste une section du n° 1, ce qui est cohérent avec les appels ESA (aucun ne demande de budget en probabilité).
