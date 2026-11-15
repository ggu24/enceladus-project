# Rapport Veille B — nuit du 15 nov. 2026, cycle 1 (faisabilité)

Sigles : TRN (Terrain Relative Navigation), NDL (Navigation Doppler Lidar), HRN (Hazard Relative Navigation), TSL (Terrain Sensing Lidar, NASA LaRC), GLASS (GeneraLized Aerospace Simulation in Simulink, NASA MSFC), HLS (Human Landing System), DOI / PDI (Descent Orbit Insertion / Powered Descent Initiation), MNT (modèle numérique de terrain), GSD (Ground Sample Distance), EKF (filtre de Kalman étendu), DSN (Deep Space Network).

## 1. Résumé en 5 lignes

1. **Trois papiers nouveaux lus en entier** : orphee2023glass (AAS GN&C 2023, MC de bout en bout DOI → contact avec filtre EKF IMU + DSN + TRN + NDL, 2000 tirages), amzajerdian2026tsl (AIAA SciTech 2026, spécifications chiffrées altimètre / TRN / HRN d'un lidar), ali2026apollo (AAS-26-167, dynamique de contact et enveloppe « Doghouse » du LM, Q38). Deux compléments hors quota : planches NDL en vol sur IM-1 (gragossian2025ndl) et TeamIndus 2019.
2. **Résultat clé pour Q35 et le candidat 2** : avec un T/W lunaire de 1,54 au départ (proche d'ENCORE, 1,47), GLASS mesure un succès ≈ 100 % si la première mesure TRN arrive ≥ 30 km en amont (≈ 6,5 km d'altitude) et < 80 % à ≤ 10 km en amont (≈ 3 km). C'est le même effet de seuil en $h_{\text{TRN}}$ que notre MC (Fig. 20–21).
3. **Repère pour un relecteur** : 2000 tirages, règle « 99,73 % de succès avec 10 % de risque consommateur » (Hanson & Beard 2012), 1 échec sur 2000. Nos 98/100 [Wilson 93,0–99,4] en sont loin. Il faut ≥ 300 tirages sans échec pour une borne basse de 99 %.
4. **Paramètres de capteur sourcés** (table dans `params_filtre.md`) : altimètre lidar $\sigma = 0{,}08 + 2\cdot10^{-5}R$ m à 20 Hz de 60 km à 2 m ; TRN lidar de 20 à 5 km, < 1 m à 10 km (capteur seul) ; NDL en vol : bruit < 0,8 m et < 1 cm/s (1σ), valide de 5 km au sol, **plafonné à 218 m/s de vitesse de visée**.
5. **Non obtenus** : L4 (proxy 403 sur IAF et esa.int, aucun document lisible) ; `jpl2022europalidar` et `jpl2023velocimeter` (NTRS toujours sans PDF, dataverse JPL refusé par le proxy).

## 2. Affirmations numérotées

**orphee2023glass** (J. Orphee, N. Olson, K. Clements, M. Hawkins, A. Summers, W. Wu, M. Fritzinger, K. Miller, NASA MSFC, « Evaluation of Precision Landing Performance Using a Generalized Aerospace Simulation in Simulink Framework », 45th AAS GN&C Conf., fév. 2023, NTRS 20230000011)

1. Le scénario est la conception de référence du gouvernement pour le HLS : élément de descente de 30 392 kg (dont 26 324 kg d'ergols), élément d'ascension de 12 172 kg, 3 moteurs de 8000 lbf à 340 s (Tab. 1). [VÉRIFIÉ : Tab. 1] Le T/W lunaire vaut donc 1,54 au DOI et ~4,0 en fin d'ergols. [VÉRIFIÉ : calcul Veille B avec $g$ = 1,625 m/s²]
2. Le profil va d'une orbite de parking de 100 km au DOI (100 × 15,24 km), puis au freinage au périapse et à l'approche (guidage FP²DG de Lu 2020, réglé comme le guidage E d'Apollo), et enfin à une descente verticale dès 50 m, de 5 m/s à 1 m/s à 1 m par rampe linéaire (§« Deorbit Descent Landing », Tab. 2–3, éq. 1–3). [VÉRIFIÉ : texte]
3. Navigation : deux EKF en série, l'un d'attitude à 6 états, l'autre de translation à 12 états (position, vitesse, biais et facteur d'échelle des accéléromètres). Le DSN donne une remise à zéro d'état et de covariance au temps zéro. La TRN est active de la fin du vol balistique jusqu'à la fin du freinage, le NDL du milieu de l'approche jusqu'au début de la descente verticale (Tab. 4, §« Navigation Filter and Sensors »). [VÉRIFIÉ : texte et Tab. 4]
4. Modèle de TRN optique : 16,0–1,5 km d'altitude, 1 Hz, 100 amers, biais d'amer de 1,1 × la résolution de carte, carte ≥ 1 m/pixel, pointage à 0,5° 3σ, 6,6 % d'échecs d'appariement. Les erreurs incluent la liaison globale de carte et l'incertitude d'altitude. EKF itératif de Mourikis et al. 2009 (§« Terrain-Relative Navigation », Tab. 5). [VÉRIFIÉ : Tab. 5]
5. MC de 2000 tirages, du DOI − 300 s au contact. Dispersions initiales de position 1927 / 1368 / 2331 m 3σ (Tab. 6) ; DSN 250 / 500 / 100 m et 0,025 / 0,05 / 0,005 m/s 3σ (Tab. 7). [VÉRIFIÉ : Tab. 6–7]
6. Critères de succès : < 100 m, < 2 m/s vertical, < 1 m/s horizontal, < 5° d'inclinaison, < 0,5 °/s (Tab. 8). Acceptation : « 99,73 % de probabilité de succès avec 10 % de risque consommateur », soit la 1997,94ᵉ valeur sur 2000 (Hanson & Beard 2012). Un seul tirage échoue (après Tab. 9). [VÉRIFIÉ : texte] Wilson à 95 % pour 1999/2000 : [99,72 ; 99,99] %. [VÉRIFIÉ : calcul Veille B]
7. Au contact, à 99,73 % : position 38,7 m, dont 38,1 m d'erreur de navigation ; vitesse verticale 1,92 m/s ; horizontale 0,62 m/s, contre 0,02 m/s d'erreur de navigation (Tab. 9). Les auteurs concluent que **la position finale est entièrement fixée par la navigation et les vitesses par le guidage et le contrôle** (après Fig. 18). [VÉRIFIÉ : Tab. 9 et texte]
8. Étude de l'éclairage : instant de la première mesure TRN tiré uniformément entre 5 et 250 km en amont, sur 2000 tirages. Le succès est « very likely » si la TRN accroche ≥ 30 km en amont, et tombe sous 80 % à ≤ 10 km en amont environ (Fig. 20–21, texte de la p. 20). [VÉRIFIÉ : texte] Sur la Fig. 21 (moyenne glissante sur 50 voisins) : ≈ 25 % à 5 km, ≈ 60 % à 7,5 km, ≈ 87 % à 10 km, ≈ 95 % à 15–20 km, ≈ 100 % au-delà de 30 km. Sur la Fig. 20, 30 km en amont ≈ 6,5 km d'altitude, 10 km ≈ 3 km, 5 km ≈ 1,8 km. [VÉRIFIÉ : lecture graphique de Fig. 20–21 sur rendu PNG, ±1 km]
9. Limites citées par les auteurs : ce seuil de 30 km reste à confirmer par un MC dédié à TRN fixe (p. 20, « future detail work ») ; le modèle de TRN tire des appariements au hasard sans rendu d'images (§TRN) ; la gravité se limite à $J_2$ (Tab. 1). [VÉRIFIÉ : texte]

**amzajerdian2026tsl** (F. Amzajerdian, A. Gragossian, P. F. Brewster, J. M. Heppler, F. G. Wilson, M. J. Davis, G. D. Hines, D. K. Litton, A. Bulyshev, NASA LaRC, « Long-Distance Altimetry and Terrain Relative Navigation Capabilities of a Multi-Functional Imaging Lidar for Precision Safe Landing », AIAA SciTech 2026, manuscrit NTRS 20250011015)

10. Concept d'emploi : altimétrie dès ~60 km après la désorbitation (faisceau concentré sur quelques pixels), TRN dès ~20 km (bande de 120 m, MNT basse résolution comparés aux cartes), HDA de 1 km à 0,5 km sur ~1,4 km de visée oblique, altitude jusqu'à quelques mètres selon le panache de poussière (§I, Fig. 1). [VÉRIFIÉ : texte]
11. Spécifications projetées (Tab. 1) : altimétrie de 60 km à 2 m, $\sigma = 0{,}08 + 2\cdot10^{-5}R$ m, 20 Hz ; TRN de 20 à 5 km, GSD de 6,8 m à 10 km, précision d'élévation de 10 cm ; HRN < 1,4 km : 15 cm, 0,05°, 20 cm/s, 20 Hz. Brassboard de 7 kg et 43 W (§II). [VÉRIFIÉ : Tab. 1]
12. La TRN simulée donne une position « better than 1 m » à 10 km, avec une précision proportionnelle à l'altitude via la GSD (§II, après Tab. 1). La précision d'altimétrie suppose un terrain plat : le relief sous l'empreinte (dizaines de mètres) et la gigue de pointage s'y ajoutent (§II). [VÉRIFIÉ : texte]
13. Ce qui bloque encore : aucune donnée de vol en altimétrie longue portée ou en TRN ; campagne ER-2 jusqu'à 20 km prévue au printemps 2026 (§III). [VÉRIFIÉ : texte]
14. Les auteurs ne donnent aucun chiffre de TRN **avec** erreur de carte. Sur Encelade, la carte (réseau de contrôle Cassini) dominera probablement le σ de la TRN. [SUPPOSÉ : bland2018 reste à lire, cf. PAPIERS_A_TROUVER]

**ali2026apollo** (R. M. Ali, A. C. Slagle, A. Mordasiewicz, J. Orphee, P. J. McDonough, NASA MSFC / LaRC, « Apollo 11 Lunar Module Touchdown Dynamics Reconstruction Verification and Validation for Human Landing Systems », AAS-26-167, 48th AAS GN&C Conf., 2026, NTRS 20260001760)

15. Enveloppe « Doghouse » de certification du LM, sur une pente de 12° : murs à ±1,22 m/s horizontal, toit de ~2,1 m/s aux bords à ~3,0 m/s à vitesse horizontale nulle. Les frontières de basculement et de course des amortisseurs doivent rester à l'extérieur (§« Bounding Performance », Fig. 13). [VÉRIFIÉ : texte ; valeurs par lecture graphique de Fig. 13, ±0,1 m/s]
16. Contact réel d'Apollo 11 : vitesse axiale 0,57 m/s, latérale 0,61–0,65 m/s, pente de 4,2–4,5° (Tab. 5) ; enfoncement de 2 à 7,6 cm, glissement ≤ 7,6 cm (p. 17–18). [VÉRIFIÉ : Tab. 5]
17. Amortisseurs à nid d'abeille : course primaire de 0,812 m (20,0 kN puis 42,4 kN), secondaire de 0,305 m en compression (Tab. 3) ; centre de gravité à 3,62 m au-dessus des patins, empreinte de rayon 4,24 m (Tab. 1–2). [VÉRIFIÉ : tableaux]
18. Hors périmètre selon les auteurs : GNC dans la boucle, ballottement, MNT et dangers, interaction panache-sol, corps souples (§« Landing Dynamics ») ; le Doghouse n'est pas refait dans GLASS faute de terrain complexe (§« Bounding Performance »). [VÉRIFIÉ : texte]

**Compléments hors quota** (lus en entier, mais à ne pas compter : des planches, et un papier de 2019)

19. gragossian2025ndl (A. Gragossian, N. A. Dostart, F. G. Wilson, G. D. Hines, F. Amzajerdian, planches SPIE Photonics West, 29 janv. 2025, NTRS 20250000977) : en vol sur IM-1, 100 % de mesures valides de 5 km jusqu'au premier contact (1 point rejeté sur plus de 33 000, planche 9) ; bruit < 0,8 m en portée et < 1 cm/s en vitesse, 1σ (planche 10) ; vitesse de visée limitée à ±218 m/s, dépassée au-dessus de 10 km (planche 11) ; portée mesurée au-delà de 20 km (planche 14). [VÉRIFIÉ : texte des planches ; graphiques non lus]
20. vatsal2019teamindus (V. Vatsal et al., arXiv:1907.10955) : télémètre longue portée de ±1 m sur 16 km à 1 Hz pendant le freinage, plus modèle de terrain ; télémètres courts de ±0,2 m (§IV.C, §VII.A). OD sol en orbite 12,6 × 100 km : 7,5 / 160 / 35 m et 15 / 0,6 / 7,8 cm/s en 1σ RIC (§VIII.B). Coupure du moteur à 2 m, choisie d'après l'érosion par le panache (§XI.C). MC de 5000 tirages, **sans taux de succès publié** (§IX.F). [VÉRIFIÉ : texte]

## 3. Résultats et pertinence pour Encelade

| Résultat | Chiffres | Ce que ça change pour nous | Pertinence (1–5) |
|---|---|---|---|
| Seuil de TRN de GLASS (aff. 8) | ≈ 100 % si la TRN accroche ≥ 6,5 km d'altitude ; < 80 % sous ~3 km ; T/W 1,54 | **Antériorité directe du candidat 2** (« succès en fonction de l'instant d'accrochage de la TRN ») et calibrage de Q35 : notre seuil à $h_{\text{TRN}}$ ≈ 5 km est du même ordre, avec un T/W voisin. Le candidat 2 ne peut pas se vendre comme « première relation succès ↔ $h_{\text{TRN}}$ ». La nouveauté doit venir du déphasage de l'orbiteur $\tau$, de la phase balistique en CR3BP et du guidage convexe. Citer orphee2023glass comme référence de forme (Fig. 21 ↔ notre courbe). | 5 |
| Taille d'échantillon d'un MC d'agence (aff. 6) | 2000 tirages, 99,73 % avec 10 % de risque consommateur, 1 échec | Critère (1) de la nuit : 150–300 tirages donnent au mieux une borne de Wilson à 97,5 % (150/150) ou 97,1 % (297/300). Le papier doit afficher la borne, ou viser 2000 tirages à la fin (~5,5 h CPU à 10 s par tirage sur 1 cœur). | 5 |
| Navigation ≈ position, guidage ≈ vitesse (aff. 7) | 38,1 m sur 38,7 m de position viennent de la navigation ; vitesse de navigation de 0,02 m/s | Même ordre que notre hypothèse de 0,02 m/s. Notre diagnostic d'échec doit séparer position (navigation) et vitesse (guidage), comme la Tab. 9. | 4 |
| Paramètres d'altimètre et de TRN (aff. 11–12) | voir `params_filtre.md` | Remplace le « σ altimètre 0,5 m » non sourcé de la variante L4 par une loi en portée ; σ ≤ 3,7 m est largement tenu par un altimètre lidar (le seuil de coupure de L4 du cycle 4 du 14 est satisfait). | 4 |
| NDL plafonné à 218 m/s (aff. 19) | valide sous ~8–10 km sur IM-1 | Sur Encelade, l'acquisition du NDL dépend de la vitesse de visée, pas de l'altitude : avec un T/W de 1,47, elle n'arrivera qu'en fin de freinage. Le Reviewer devrait activer le NDL sur un critère de vitesse. | 4 |
| Doghouse du LM (aff. 15) | ~3,0 m/s vertical à $v_h$ = 0 ; ~2,1 m/s à $v_h$ = 1,22 m/s, pente de 12° | Q38 : le critère < 2 m/s / < 0,5 m/s d'Orbilander est **conservateur** par rapport au LM. Une enveloppe couplée $v_v$–$v_h$ est la forme standard à reprendre. Avec la gravité d'Encelade (~0,11 m/s²), la chute libre ne coûte presque rien en vitesse. [SUPPOSÉ : les jambes de L4 ne sont pas publiées] | 3 |

## 4. Ce qui n'a pas marché, et pourquoi

- **L4** (masse, poussée, T/W, Isp, capteurs) : aucun document lisible. Le proxy refuse iafastro.directory, dl.iafastro.directory et esa.int (403, `connect_rejected`) ; recherche arXiv « Enceladus lander » : rien de pertinent depuis 2024. SERENE (NASA, ASCEND 2026, NTRS 20260002589) reprend l'Orbilander tel quel (6610 kg, Isp 305–306 s) : rien sur L4, non compté.
- **`jpl2022europalidar` (NTRS 20220003783) et `jpl2023velocimeter` (20230005736, 20230005115)** : notices NTRS toujours sans fichier ; dataverse.jpl.nasa.gov refusé par le proxy (403). Auteurs désormais connus : Trawny, Setterfield, Hewitt (2022) ; Skulsky, San Martin, Katake, Kulkarni, Urdahl-Stevens (2023).
- **Hines et al., SciTech 2025** (papier NDL d'IM-1, NTRS 20240015297) : notice sans PDF ; seule la présentation .pptx existe (20240016238), non lue.
- candan2026 (arXiv:2606.14776) était déjà au registre et a été écarté ; arXiv:2607.02750 (SCP avec identification en ligne) relève de la Veille A ; l'abstract IPPW 2025 de SCP dans POST2 ne fait que 2 pages.
- Retours de vol de SLIM, Chandrayaan-3 et Blue Ghost M1 avec σ de navigation : rien de lisible trouvé (arXiv et NTRS).

## 5. Livrables (dans `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle1/veilleB/`)

- `RAPPORT.md` (ce fichier).
- `params_filtre.md` : table « paramètre → valeur → source » pour le filtre et le MC (capteurs, référence de MC, seuils de contact), avec une transposition à Encelade marquée [S].
- `dl/` : PDF et textes (glass2023, tsl2026, apollo, ndlspie, teamindus, plus les candidats écartés) et figures rendues (g_p-19.png, g_p-20.png, apollo_p-15.png).

Lignes proposées pour LITTERATURE.md (catégorie `07 GNC systeme - hardware, autonomie, missions` pour les trois) :

| Clé | Éditeur / DOI | PDF ouvert | Lu en entier |
|---|---|---|---|
| orphee2023glass | AAS GN&C 2023 (pas de DOI) | https://ntrs.nasa.gov/api/citations/20230000011/downloads/AAS_Feb_2023_EVALUATION%20OF%20PRECISION%20LANDING%20PERFORMANCE%20USING%20A%20GENERALIZED%20AEROSPACE%20SIMULATION%20IN%20SIMULINK%20FRAMEWORK.docx.pdf | oui (21 p., figures 20–21 lues sur rendu) |
| amzajerdian2026tsl | AIAA SciTech 2026 (DOI AIAA non relevé) | https://ntrs.nasa.gov/api/citations/20250011015/downloads/Scitech%202026_Manuscript_TSL_rev%20minor%20changes.pdf | oui (5 p.). **Attention** : même instrument que amzajerdian2026 (planches MSS 2026) ; c'est le manuscrit, avec la Tab. 1 chiffrée. L'orchestrateur décide s'il le compte comme nouveau. |
| ali2026apollo | AAS-26-167, AAS GN&C 2026 | https://ntrs.nasa.gov/api/citations/20260001760/downloads/Apollo%2011%20LM%20Touchdown%20Dynamics%20VnV%20HLS.pdf | oui (20 p., Fig. 13 lue sur rendu) |
| (hors quota) gragossian2025ndl | planches SPIE PW 2025 | https://ntrs.nasa.gov/api/citations/20250000977/downloads/PW2025_NDL_Gragossian_2.pdf | planches, texte seulement |
| (hors quota) vatsal2019teamindus | arXiv:1907.10955 | https://arxiv.org/pdf/1907.10955v1 | oui |

## 6. Papiers inaccessibles (à ajouter ou mettre à jour dans PAPIERS_A_TROUVER.md)

| Clé | Référence | Lien tenté | Blocage | Pourquoi il compte |
|---|---|---|---|---|
| hines2025ndl | G. Hines, F. Amzajerdian, A. Gragossian, C. Karlgaard, S. Angster, R. A. Lugo, D. Litton, « Demonstration of Navigation Doppler Lidar Capabilities Onboard the First Commercial Lunar Lander », AIAA SciTech 2025 | NTRS 20240015297 (notice sans PDF) ; 20240016238 (.pptx seulement) | pas de PDF | Version papier des chiffres NDL en vol (σ en fonction de l'altitude) |
| hanson2012mc | J. M. Hanson, B. B. Beard, « Applying Monte Carlo Simulation to Launch Vehicle Design and Requirements Analysis », J. Spacecraft and Rockets 49(1), 2012 | non tenté (AIAA) | payant a priori | Règle « 99,73 % / 10 % de risque consommateur » utilisée par la NASA : à citer pour justifier notre taille d'échantillon |
| jpl2022europalidar, jpl2023velocimeter | (lignes existantes) auteurs : Trawny, Setterfield, Hewitt ; Skulsky, San Martin, Katake, Kulkarni, Urdahl-Stevens | NTRS, dataverse.jpl.nasa.gov | NTRS sans PDF, dataverse 403 | inchangé |
| iac25_98173, bayon2025, wittig2026l4 | (lignes existantes) | iafastro.directory, dl.iafastro.directory | 403 du proxy | Paramètres de L4 : toujours aucune source lisible |

## 7. Questions pour Aug

1. **orphee2023glass est une antériorité directe du « succès en fonction de l'instant d'accrochage de la TRN »** (Fig. 21) : es-tu d'accord pour présenter le candidat 2 comme une extension (déphasage de l'orbiteur, CR3BP, guidage convexe), et non comme un résultat nouveau en soi ?
2. Critère d'acceptation du MC du papier : afficher la borne de Wilson (≥ 300 tirages), ou viser la règle NASA (2000 tirages, 99,73 % / 10 % de risque consommateur) ? À voir avec Tomohiro.
3. Peux-tu obtenir par l'ISAE (ou S. Lizy-Destrez via l'ESA) un document L4 avec masse, poussée et capteurs ? C'est le seul trou de Q29 que l'accès ouvert ne comble pas.
4. Q36 : la TRN lidar de LaRC (20–5 km) et la TRN optique de GLASS (16–1,5 km) donnent deux plages d'accrochage différentes. Laquelle prendre comme base pour Encelade ?

## 8. Terrain : actus

Aucune actu de moins de 30 jours trouvée dans mon périmètre (non cherché en priorité ; rôle du Terrain).

---

## Critique croisée (cycle 1) — ajoutée vers 03:28, heure de Paris

Rapports du Reviewer et du Théoricien lus en entier (avec la critique croisée C1 du Reviewer) ; Veille A et Terrain seulement survolés, faute de temps. Aucun nouveau papier.

### Paramètre par paramètre : qui est le mieux sourcé ?

| Paramètre | Reviewer | Théoricien | Source (params_filtre.md) | Le plus défendable |
|---|---|---|---|---|
| Cadence TRN | 45 s (un nœud) | 5 s | GLASS : 1 Hz (orphee2023glass, Tab. 5) ; lidar TSL : 1 MNT/s (amzajerdian2026tsl, §II) | **Théoricien**, et même 5 s reste prudent. 45 s n'a pas de source : c'est un artefact de discrétisation. **Faux** comme hypothèse de capteur. Utilité du résultat à 45 s : 3, seulement comme borne dégradée. |
| σ TRN | ≥ 20 m (plancher) | max(5 m ; 0,5 % h) | Capteur lidar : < 1 m à 10 km (TSL, §II). Système lunaire réel : erreur de navigation au contact de 38 m à 99,73 % (GLASS, Tab. 9), soit ~13 m en 1σ | **Plausible des deux côtés**, selon ce qu'on modélise : 5 m colle au capteur, 20 m à l'erreur système (carte comprise). Sur Encelade, la carte domine (voir plus bas), donc 20 m est plutôt **optimiste** pour la TRN seule avec une carte Cassini. |
| Plage d'accrochage | < 5 km ou < 30 km | 5 et 20 km | Lidar : 20 → 5 km ; optique GLASS : 16 → 1,5 km ; Orbilander : ~30 km | 20 km (lidar) et 16 km (optique) sont sourcés ; 30 km vient d'Orbilander (concept). 5 km est le bas de la plage lidar : défendable comme cas pessimiste. |
| Altimètre | < 20 km, 1 m + 1 % h | dès l'allumage, max(1 m ; 0,2 % h) | TSL : 60 km → 2 m, $0{,}08+2\cdot10^{-5}R$ (0,2 % à 60 km, 0,002 % à 5 km), sur terrain plat | **Théoricien** pour la plage (et le Terrain : altimètres L4 de 20 à 100 km TBC). Les deux modèles de σ sont prudents face à la spécification capteur, mais le relief sous la tache (5–20 m) n'est modélisé par personne. |
| Vitesse (NDL) | absent | absent | NDL : < 1 cm/s, valide sous ~5–8 km, plafonné à 218 m/s | Les deux manquent le NDL. L'ajouter rendrait la navigation de quelques mètres du Théoricien crédible en fin de descente. |

### Les affirmations des deux agents

- **Reviewer, 50 % (TRN < 5 km, 45 s) et 79 % (30 km, 45 s, n = 91)** : vérifié pour le code (NEES cohérent, McNemar apparié), mais **non représentatif du capteur** : une cadence de 45 s n'a aucune source. Utilité 3. Objection : sa propre critique C1 donne 20/20 dès que la cadence passe à 5 s, même avec σ = 20 m.
- **Théoricien, 100 % dans les 3 cases (n ≈ 40)** : plausible et reproduit par l'EKF du Reviewer. Utilité 4. Objections :
  1. la TRN est une mesure de position sans biais de carte corrélé, sans aberrations ni échecs d'appariement (GLASS : 6,6 % d'échecs) ;
  2. dans `mc_kf`, l'erreur est simulée hors de la dynamique vraie (critique C1 du Reviewer, point 1) ;
  3. la grille ne descend pas sous 5 km (son A7).
- **Le Théoricien conclut que Q35 est « tranché » (pas de marche)** : faux pour toute plage d'accrochage. **Plausible pour $h_{\text{TRN}}$ ∈ [5, 20] km** seulement.

### Le 100 % du Théoricien est-il compatible avec GLASS ?

**Oui.** GLASS donne ≈ 100 % quand la première mesure TRN arrive au-dessus de ~6,5 km et ≈ 87 % vers 3 km ; la chute (≈ 25 %) n'apparaît que vers 1,8 km (Fig. 20–21, lecture graphique). Les cases du Théoricien (5 et 20 km) tombent dans la zone haute ou à sa limite.

- Le seul point en tension est **5 km**, entre 3 et 6,5 km chez GLASS, où leur succès vaut environ 90–100 %. 100 % sur 40 tirages (borne de Wilson 91 %) n'est pas incompatible avec ce niveau.
- Le seuil de GLASS se situe à **2–3 km d'altitude, sous la grille du Théoricien**. C'est la même zone que le saut SLIM fatal à 2,7 km du 14.
- **Prédiction [SUPPOSÉ]** : notre marche existe, mais entre 1,5 et 4 km. C'est là qu'il faut poser une case (par exemple 2,5 km).
- **Réserve** : le T/W de GLASS (1,54 → 4,0) augmente bien plus que celui d'ENCORE en fin de descente, et sa gravité lunaire est ~15 fois plus forte. La transposition reste qualitative.

### L'erreur de carte (50–300 m) changerait-elle la conclusion ?

**Oui, probablement, et c'est le paramètre le plus mal couvert des deux rapports.**

- Une erreur de rattachement de carte est un **biais corrélé**, pas un bruit blanc : la cadence ne la moyenne pas.
- Elle se reporte directement sur la position au contact par rapport au site : GLASS montre que la position finale est fixée par la navigation (Tab. 9).
- **Avec 50 m** : la porte de 50 m serait manquée dans environ 61 % des cas, soit $P(r>50)=e^{-1/2}$ [SUPPOSÉ : biais gaussien de 50 m en 1σ sur chaque axe horizontal, rayon médian ~59 m], même avec une navigation relative parfaite. Le critère ESA de 1 km TBC, lui, serait tenu.
- **Avec 300 m** : la porte de 50 m n'est plus atteignable par rapport au site cartographié. Seule une navigation relative au terrain en fin de descente (HRN, < 1,4 km, 15 cm, TSL Tab. 1) ramènerait à quelques mètres, mais par rapport au terrain vu, pas aux coordonnées de la carte.
- **Conséquence** : la conclusion « 100 % de succès » tient pour le guidage. Elle ne tient pas pour la précision par rapport au site si la carte Cassini a une erreur de quelques dizaines de mètres ou plus.
- **Test à faire** (prochain cycle, cœur libre) : ajouter un biais constant $b\sim\mathcal N(0,\sigma_{\text{carte}}^2)$ à la mesure TRN, avec $\sigma_{\text{carte}}$ ∈ {0, 50, 300} m, et publier deux critères : porte de 50 m par rapport au terrain, et 1 km par rapport au site.
- Valeur de σ_carte : [SUPPOSÉ]. La précision du réseau de contrôle d'Encelade (bland2018) n'est toujours pas lue (PAPIERS_A_TROUVER).

### En une phrase pour l'orchestrateur

La cadence du Théoricien est la bonne (≤ 5 s, sourcée par le 1 Hz de GLASS et du TSL). Le σ de 20 m du Reviewer est le plus honnête pour une TRN sur carte Cassini. Le résultat publiable est donc « 100 % à 5 s avec σ de 5 à 20 m pour $h_{\text{TRN}}$ ≥ 5 km », avec deux trous : une case sous 3 km (où GLASS place le seuil) et un biais de carte de 50 à 300 m, qui décidera du critère de précision au site, pas du succès du guidage.
