# Terrain : nuit du 16 nov. 2026, cycle 1

Sigles : P25 = infaisabilité du guidage en fin de descente après une correction de navigation tardive, poussée saturée ; LRF = télémètre laser (*laser rangefinder*) ; NDL = lidar Doppler de navigation ; TRN = navigation relative au terrain ; HDA = détection et évitement des dangers ; PGNS = système primaire de guidage et de navigation d'Apollo ; DPS = moteur de descente du LM ; PDI = début de la descente propulsée ; SPLICE = charge de GNC de précision de la NASA (*Safe and Precise Landing – Integrated Capabilities Evolution*) ; CLPS = programme NASA de landers commerciaux.

## 1. Résumé (5 lignes)

1. **La preuve de terrain la plus directe pour P25 est ispace M2 Resilience (juin 2025)** : le LRF n'a donné sa première altitude valide que sous ~900 m (au lieu de ~3 km prévus), à 66 m/s de descente (44 m/s prévus), et le lander n'a « pas pu décélérer » avant l'impact. Guidage et propulsion mis hors de cause.
2. **Le contre-exemple utile est HAKUTO-R M1 (2023)** : une mesure juste et tardive (franchissement d'un rebord de cratère) a été **rejetée** par la porte d'innovation du filtre ; le lander s'est cru au sol à ~5 km d'altitude et a épuisé ses ergols. Le danger symétrique de P25 est donc de rejeter la correction. Il faut en parler dans le papier.
3. **Apollo est l'antériorité des remèdes.** Le freinage se fait à poussée maximale, avec ~2 min de reprise de manette pour absorber les dispersions (Klumpp R-695). Sur Apollo 11, le radar d'atterrissage a corrigé vitesse et altitude 6 à 8 min après la PDI, mais pas l'erreur de portée d'environ 6 km : l'équipage a atterri là où il était. Le coût d'une redésignation tardive en ergols croît fortement en fin de descente : 3000 ft (≈ 910 m) de déport au high gate contre moins de 600 ft (≈ 180 m) près du sol, pour les mêmes 120 lb (≈ 54 kg).
4. **Les retours de vol IM-1 et IM-2 vont plutôt contre P25** (Crain et al., AAS 26-173, lu par extraits). La correction n'est jamais arrivée : aucune donnée laser exploitable, environ 400 m d'erreur d'altitude en fin de descente, et pas de divert. Le mode d'échec dominant reste « pas de correction », plus que « correction tardive » ou « poussée saturée ».
5. **Actus** : communiqué officiel de la NASA sur SPLICE (4 nov. 2026, retrouvé ; hier seulement de seconde main), avec un essai à l'échelle 1 « later this month » et un logiciel au catalogue NASA « cet automne ». Rien sur L4 ni sur Chang'e-7 dans la fenêtre.

## 2. Affirmations numérotées

1. [VÉRIFIÉ : seradata.com, lu via WebFetch ; preuve faible] Le LRF de Resilience n'a donné sa première altitude qu'à moins de 900 m, alors que la vitesse de descente était de 66 m/s pour 44 m/s prévus. Crash le 5 juin 2025 à 19 h 15 GMT. https://www.seradata.com/hakuto-r-m2-resilience-crashes-on-moon-after-laser-rangefinder-fault
2. [VÉRIFIÉ : AFP via solardaily.com, 24 juin 2025 ; preuve faible] Première mesure sous ~0,8 km (« under half a mile ») alors qu'elle était attendue vers ~3,2 km (« about 2 miles »). https://www.solardaily.com/reports/Japans_ispace_blames_hard_landing_on_moon_on_Laser_Range_Finder_999.html
3. [VÉRIFIÉ : communiqué ispace du 24 juin 2025 (PDF), lu via WebFetch] Cause technique : « an anomaly in the LRF hardware ». Le logiciel de guidage et de contrôle, la propulsion et l'alimentation sont **exclus**. Le lander était « unable to decelerate to the necessary speed for a lunar landing ». Remèdes annoncés : capteurs resélectionnés et essais étendus, rien sur le guidage. Le communiqué ne contient aucun chiffre d'altitude ni de vitesse. https://2022.ispace-inc.com/wp-content/uploads/2025/06/20250624-M2-Tech-Cause-Analysis-Press_Release.pdf
4. [SUPPOSÉ : calcul du Terrain] Pour arrêter 66 m/s sur 900 m, il faut une décélération nette de 2,4 m/s², soit environ 4,0 m/s² de poussée par unité de masse sur la Lune. La masse et la poussée de Resilience ne sont pas publiées : impossible de dire si l'arrêt était physiquement faisable à la première mesure. C'est la question à poser pour en faire un vrai cas P25.
5. [VÉRIFIÉ : ispace, 26 mai 2023] HAKUTO-R M1 : estimation d'altitude nulle à ~5 km d'altitude réelle. Au passage d'un rebord d'environ 3 km, le filtre a rejeté la mesure, conçu pour « reject an altitude measurement having a large gap from the lander's estimation ». Descente lente jusqu'à épuisement des ergols, puis chute libre. Facteur contributif : un changement de site après la CDR (revue critique de conception) de fév. 2021, non simulé. https://ispace-inc.com/news-en/?p=4691
6. [VÉRIFIÉ : Crain, Fischer, Martin, Atwell (Intuitive Machines), « Getting Back Up: Flight Experiences of the IM-1 and IM-2 Lunar Landing Missions & Improvements for IM-3 », AAS 26-173, lu par extraits via WebFetch] IM-1 : les LRF n'ont jamais tiré (erreur de câblage) et les paquets NDL étaient en « big endian » alors que le filtre attendait du little endian, donc jamais utilisés. Odysseus s'est posé à moins de 2,5 km du site avec seulement OD, IMU et odométrie visuelle, avec une vitesse latérale hors limites. IM-2 : LRF bruités, aucune altitude exploitable, environ 400 m d'erreur d'altitude près du sol, vol horizontal à « 10-20 m above the surface », pas de divert ni de vol stationnaire. La base de cratères ne couvrait pas les orbites après LDO-3. Pour IM-3, 12 révolutions sont prévues pour tester les LRF avant de s'engager. https://s3.amazonaws.com/amz.xcdsystem.com/A464D031-C624-C138-7D0E208E29BC4EDD_abstract_File26130/DraftPaper_122_0201113426.pdf (**ce papier était dans `PAPIERS_A_TROUVER.md` comme « non trouvé »**).
7. [VÉRIFIÉ : spacepolicyonline.com, 13 mai 2025 ; preuve faible] IM-2 : le PDG d'IM cite trois causes : altimètre perturbé, ombres longues et Soleil rasant, et images LRO prises à 100 km inadaptées aux basses altitudes. Remèdes pour IM-3 : altimètres redondants et dissemblables, capteur de vitesse indépendant de l'éclairage, base de cratères étendue. https://spacepolicyonline.com/news/im-2s-imperfect-landing-due-to-altimeter-interference-south-pole-lighting-conditions/
8. [VÉRIFIÉ : Kraft, Parker, deVezin, Schiesser, « Development of guidance-monitoring techniques and guidance-monitoring experience during the Apollo 11 lunar descent », NASA MSC, 1970, NTRS 19700023940, PDF lu (sections descente et précision)]
   - Le freinage « uses maximum thrust from the DPS for most of the phase; however, the DPS is throttled during the final 2 minutes for guidance control ».
   - Le radar d'atterrissage a corrigé la vitesse verticale (erreur de 19 à 20 ft/s) entre 6 et 8 min après la PDI. Il ne corrigeait pas la portée, et le point d'atterrissage estimé restait à environ 20 000 ft (≈ 6 km) de l'erreur.
   - La redésignation tardive coûte cher : 120 lb d'ergols budgétés donnent ~3000 ft de déport au début de l'approche (7000 ft d'altitude), mais moins de 600 ft à 550 ft d'altitude. Apollo 11 en a dépensé 450 lb en extension manuelle.
   - https://ntrs.nasa.gov/api/citations/19700023940/downloads/19700023940.pdf
9. [VÉRIFIÉ : Klumpp, *Apollo Lunar-Descent Guidance*, MIT/CSDL R-695, 1971, lu en partie via WebFetch (les 100 000 premiers caractères)] La manette donne « maximum thrust until the GTC falls below 57% », avec une bande d'hystérésis de 57 à 65 %. Le DPS bute vers 93 % ; la saturation donne la poussée minimale ou maximale. La durée de manette, d'environ 2 min, « absorbs dispersions in DPS performance and errors in lunar terrain modeling », avec des variations typiques de 2 s. Aucun pourcentage de marge n'est donné. https://www.nasa.gov/wp-content/uploads/static/history/alsj/ApolloDescentGuidnce.pdf (déjà cité le 11 nov., lu en partie.)
10. [VÉRIFIÉ : Everett & Iyer (NASA MSFC), « Path-Adaptive Guidance Algorithm Trades for a Two-Stage Lunar Descent Vehicle », 2020, NTRS 20230009339, PDF lu en extraits] La plage de manette du cas d'étude est « 20% min, 80% max » sur 60 kN. Les auteurs écrivent : « generate optimized trajectories with a lower throttle limit on the vehicle, and then allow the simulated vehicle to advance to its full throttle ». C'est le remède « réserve libérée » de P25, pratiqué comme une évidence à la NASA, sans analyse de faisabilité. La saturation haute s'allonge avec la durée de croisière. https://ntrs.nasa.gov/api/citations/20230009339/downloads/M20-7880_Paper.pdf
11. [VÉRIFIÉ : The Hindu via sciencechronicle.in, 9 sept. 2023 (republié en 2026) ; preuve faible, entretiens avec K. Sivan] Chandrayaan-3 a été conçu à partir de l'échec de Chandrayaan-2 :
    - zone d'atterrissage élargie de 500 m × 500 m à 4 km × 2,4 km ;
    - dispersion de poussée de Chandrayaan-2 corrigée ;
    - limite de vitesse de correction d'attitude supprimée ;
    - ergols en plus pour rejoindre un site de repli.
    C'est la « porte molle » et la réserve de P25 appliquées au niveau de la conception de mission. https://sciencechronicle.in/2025/05/03/what-helped-vikram-lander-to-soft-land-on-the-moon/
12. [VÉRIFIÉ : The Week, 16 nov. 2019 ; preuve faible] Chandrayaan-2 : « last-minute software glitch » ; freinage fin sur un seul moteur à environ 146 m/s ; perte de contrôle vers 500 m d'altitude ; impact à environ 750 m du site. https://www.theweek.in/news/sci-tech/2019/11/16/how-did-chandrayaan-2-fail-isro-answer.html
13. [VÉRIFIÉ : MERL TR2026-014, lu via WebFetch] Tomita, Elango, Vinod, Di Cairano, Weiss, « Powered Descent Decision Making: A Reachability-Steering Approach », SciTech 2026. Quand le sous-problème est infaisable, la région cible est rétrécie (facteur < 1) puis le calcul est relancé, ce qui ressemble à une porte molle. La faisabilité récursive est garantie par un ensemble contrôlable « visibility-safe » (cône de descente resserré). Poussée bornée entre 2100 et 8400 N. **Aucun filtre de navigation** : les mises à jour portent sur la carte de sécurité. Ce n'est donc pas P25, mais c'est l'antériorité la plus proche sur la forme de la garantie. https://www.merl.com/publications/docs/TR2026-014.pdf (**`PAPIERS_A_TROUVER.md` le note « merl.com : 403 » : lisible via WebFetch.**)
14. [VÉRIFIÉ : nasa.gov (Armstrong), 4 nov. 2026, mis à jour le 9 nov.] SPLICE a volé sur un drone Alta-X en juin et juillet 2026 ; descente lunaire simulée le 27 août à Rogers Dry Lake, avec divert vers un site sûr. Aucun chiffre de précision n'est donné. Un essai à l'échelle 1 chez Voyager à Mojave est prévu « later this month », et le guidage SPLICE doit entrer au catalogue logiciel NASA « this fall ». https://nasa.gov/centers-and-facilities/armstrong/nasa-navigation-experiment-shows-promise-for-planetary-landings
15. [VÉRIFIÉ : politis.com.cy, 21 août 2026 ; preuve faible] Chang'e-7 devait être lancé fin août 2026, avec un atterrissage « around November » selon des observateurs. Aucune date officielle. Je n'ai trouvé **aucune confirmation** du lancement ni de l'atterrissage. https://en.politis.com.cy/life/tech/1027437/china-launches-complex-moon-mission-to-search-for-water-ice
16. [VÉRIFIÉ : pulse.bot, 12 mai 2026 ; preuve faible] Il existerait une édition 2026 des « Civil Space Technology Shortfalls » de la NASA (atterrissage autonome cité, sans rang). Document source non trouvé. https://www.pulse.bot/spacetech/news/nasas-civil-space-technology-shortfalls-2026-27adf800-9859-4abc-947a-b909df5b9368/

## 3. Preuves pour ou contre P25 et le candidat n°1

| Cas | Mécanisme | Pour/contre P25 | Pertinence Encelade (1–5) |
|---|---|---|---|
| ispace M2 Resilience (2025) | altitude valide tardive (< 900 m), descente trop rapide, décélération impossible | **Pour** (cas d'école : correction tardive, marge de décélération insuffisante) ; chiffres de seconde main | 4 (la portée de l'altimètre fixe la date de la correction, comme dans nos MC) |
| HAKUTO-R M1 (2023) | correction juste rejetée par une porte d'innovation, épuisement des ergols | **Nuance** : le remède « accepter la correction » doit être défendu face au rejet ; une porte de filtre dure est mortelle | 4 (relief du pôle Sud d'Encelade, carte biaisée) |
| Apollo 11 (1969) | freinage saturé, radar intégré à 6–8 min, portée non corrigée, atterrissage là où l'on est | **Pour la pertinence, contre la nouveauté des remèdes** : reprise de manette d'environ 2 min et « atterrir où l'on est » sont des pratiques de 1969 ; le coût d'une correction tardive est chiffré | 3 |
| IM-1 / IM-2 (2024–2025) | correction absente (LRF, NDL), environ 400 m d'erreur d'altitude, vitesse latérale | **Contre** (pas de correction tardive) ; pour le candidat n°1 au sens large (robustesse à la navigation) | 3 |
| Chandrayaan-2 / -3 | dispersion de poussée et limites de contrôle ; zone ×38 et ergols de repli | **Pour les remèdes** (porte molle et réserve au niveau mission) ; source journalistique | 2 |
| Everett & Iyer 2020 (MSFC) | manette 20–80 %, « lower throttle limit then full throttle » | **Contre la nouveauté** de la réserve libérée ; **pour** l'intérêt d'un dimensionnement de $\beta(t)$ (personne ne le fait) | 2 |
| Tomita et al. 2026 (MERL) | rétrécissement de la cible si infaisable, faisabilité récursive par ensemble contrôlable | Antériorité de forme ; pas de filtre, donc pas P25 | 3 |

**Lecture du Terrain** : P25 est **réel** (Resilience). Les remèdes sont des **pratiques anciennes** (Apollo, Chandrayaan-3, MSFC) qui n'ont jamais été formalisées en convexe. L'apport défendable reste le lemme, plus le dimensionnement de $\beta(t)$ en fonction de la portée de l'altimètre. Le papier doit citer Resilience comme motivation, et HAKUTO-R M1 comme raison de ne pas rejeter la correction. Pour Encelade : avec 500 N pour environ 3 t, T/W ≈ 1,47 (0,167 contre 0,113 m/s²), une marge serrée comparable à celle de landers lunaires au plus juste. P25 y mord donc pleinement [calcul du Terrain].

## 4. Ce qui n'a pas marché

- Les scans arXiv « new » du jour (math.OC, eess.SY, cs.RO, astro-ph.EP) ne donnent rien de directement pertinent. L'API arXiv a répondu « Rate exceeded ».
- La recherche plein texte de NTRS sur « throttle margin » ou « powered descent guidance thrust margin » donne zéro résultat ou du hors sujet.
- Je n'ai trouvé aucun chiffre officiel d'ispace (altitude, vitesse) pour M2 : il n'existe qu'en seconde main.
- Chang'e-7 : aucune source datée sur le lancement ni l'atterrissage.
- SpaceNews est bloqué (robots) : les articles « 2028 crunch » et « Voyager… ahead of Griffin-1 launch » n'ont pas été lus.
- Rien sur le programme SciTech 2027 ni AAS GN&C 2027 (non publié ou non indexé).
- Je n'ai pas consulté de forums faute de temps (Space Stack Exchange : une seule recherche, sans résultat).

## 5. Livrables

- `/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle1/terrain/RAPPORT.md` (ce fichier)
- `.../terrain/dl_ap11/a.txt` (Apollo 11, NTRS 19700023940, texte intégral)
- `.../terrain/dl_pag/p.txt` (Everett & Iyer 2020, texte intégral)

## 6. Documents inaccessibles

- Proxy 403 sur curl, mais lisibles via WebFetch (texte partiel) : AAS 26-173 sur s3.amazonaws.com/xcdsystem, communiqués ispace (2022.ispace-inc.com, jpx.co.jp), nasa.gov/alsj (Klumpp), merl.com, isas.jaxa.jp (dossier de presse SLIM du 26 déc. 2024, non lu).
- Sans PDF sur NTRS : MSL « Powered Flight Design and Reconstructed Performance Summary » (20150007839 / 20150007794) ; Mars 2020 « Reconstructed Flight Performance of the Powered Descent G&C » (20230005636), qui donnerait la marge de manette réelle ; « Navigation for the Apollo 12 lunar landing » (19700054340).
- SpaceNews (robots).

## 7. Questions pour Aug

1. La poussée de L4 (500 N pour environ 3 t, soit T/W ≈ 1,47 sur Encelade) est-elle figée ? Si elle peut monter, P25 doit être présenté comme une protection pour une conception au plus juste.
2. Veux-tu Resilience comme exemple de motivation dans l'introduction (chiffres de seconde main), ou seulement des sources primaires (Apollo 11, ispace sans chiffres) ?
3. Faut-il traiter le pendant « rejet de la correction » (HAKUTO-R M1) dans la sous-section P25, au moins en remarque ?

## 8. Actus

- **SPLICE : communiqué officiel de la NASA** (essai sur drone, essai à l'échelle 1 « later this month », logiciel au catalogue NASA cet automne). NASA Armstrong, 4 nov. 2026 (maj. 9 nov.). https://nasa.gov/centers-and-facilities/armstrong/nasa-navigation-experiment-shows-promise-for-planetary-landings. Pourquoi ça compte : source primaire de l'actu d'hier, et un guidage NASA bientôt public pourrait servir de référence de comparaison.
- **Plan d'accélération d'Artemis** (Artemis III : essai en orbite terrestre en 2027 ; Artemis IV : premier atterrissage en 2028). Briefing NASA du 23 oct. 2026, republié par ScienceDaily le 9 nov. https://sciencedaily.com/releases/2026/11/261108233054.htm. Pourquoi ça compte : peu pour nous, mais l'aperçu mentionne plus de 20 atterrissages robotiques « Moon Base » d'ici 2029, donc beaucoup de retours de vol TRN et NDL à venir (preuve faible).
- **Préprint « Crater Scaling Relationships for Gas Impingement on Planetary Regolith »** (arXiv:2611.16040, astro-ph.EP, liste « new » du 16 nov. 2026 ; titre seulement). https://arxiv.org/abs/2611.16040. Pourquoi ça compte : interaction panache-surface, liée aux contraintes de contamination et d'érosion du site d'Encelade (non lu).
- **Chang'e-7 : statut inconnu.** Atterrissage annoncé « around November » par des observateurs (politis.com.cy, 21 août 2026). Pourquoi ça compte : premier atterrissage au pôle Sud avec HDA chinoise. À vérifier à la prochaine nuit (preuve faible).
