# Paramètres sourcés pour le filtre et le MC (Veille B, cycle 1, 15 nov.)

Tous lus dans le texte complet (PDF NTRS / arXiv, pdftotext ; figures lues sur rendu PNG quand indiqué). [V] = lu dans la source ; [L] = lecture graphique ; [S] = transposition à Encelade, SUPPOSÉ.

## Capteurs de navigation (Q33, Q36)

| Paramètre | Valeur | Source (section / tableau) | Statut |
|---|---|---|---|
| Altimètre lidar, portée | 60 km → 2 m | amzajerdian2026tsl, Tab. 1 et §I | [V] spécification « projected », brassboard pas encore volé |
| Altimètre lidar, σ (1σ) | $0{,}08 + 2\cdot10^{-5}R$ m (R = portée) → 1,28 m à 60 km ; 0,48 m à 20 km ; 0,28 m à 10 km ; 0,18 m à 5 km | amzajerdian2026tsl, Tab. 1 | [V] terrain plat ; ajouter relief sous l'empreinte (dizaines de m) et gigue de pointage (§II, après Tab. 1) |
| Altimètre lidar, cadence | 20 Hz | amzajerdian2026tsl, Tab. 1 | [V] |
| TRN lidar, plage d'altitude | 20 → 5 km | amzajerdian2026tsl, Tab. 1, §I | [V] |
| TRN lidar, précision de position | « better than 1 m » à 10 km (simulation), proportionnelle à l'altitude via la GSD (6,8 m à 10 km) | amzajerdian2026tsl, §II (après Fig. 2) | [V] simulation capteur seule, sans erreur de carte |
| TRN lidar, cadence | 1 MNT par seconde (20 trames assemblées) | amzajerdian2026tsl, §II | [V] |
| Navigation relative (HRN) lidar, < 1,4 km | position 15 cm, vitesse 20 cm/s, attitude 0,05°, 20 Hz | amzajerdian2026tsl, Tab. 1 | [V] |
| TRN optique (HLS, GLASS), plage | 16,0 → 1,5 km d'altitude, 1 Hz | orphee2023glass, Tab. 5 | [V] |
| TRN optique (GLASS), modèle | 100 amers observables, biais d'amer 1,1 × résolution de carte, carte ≥ 1 m/pixel, pointage caméra 0,5° 3σ, échec d'appariement 6,6 %, champ 90°, 1024 px, focale 6 mm ; EKF itératif type Mourikis 2009 | orphee2023glass, Tab. 5 et §« Terrain-Relative Navigation » | [V] |
| NDL (vol IM-1), bruit | portée < 0,8 m 1σ ; vitesse < 1 cm/s 1σ | gragossian2025ndl, planche 10 | [V] retour de vol (planches) |
| NDL (vol IM-1), disponibilité | 100 % de mesures valides de 5 km au contact (1 point rejeté sur > 33 000) ; fiable sur les ~8 derniers km ; portée mesurée au-delà de 20 km | gragossian2025ndl, planches 9 et 14 | [V] |
| NDL, limite de vitesse de visée | ±218 m/s par faisceau (dépassée au-dessus de 10 km, vitesse > 1000 m/s) | gragossian2025ndl, planche 11 | [V] : l'acquisition du NDL est bornée par la vitesse, pas seulement par l'altitude |
| NDL (GLASS, conception HLS), plage | 30 → 3000 m d'altitude, 20 Hz | orphee2023glass, Tab. 5 | [V] |
| IMU (GLASS, après calibration en orbite) | biais accéléromètre 8,4 µg 3σ ; facteur d'échelle 45 ppm 3σ ; VRW 18 mm/s/√h 3σ ; biais gyro 0,0036 °/h 3σ ; ARW 0,015 °/√h 3σ | orphee2023glass, Tab. 7 (biais et facteurs × 0,1) | [V] |
| Connaissance sol avant DOI (DSN, Lune) | position 250 / 500 / 100 m 3σ ; vitesse 0,025 / 0,05 / 0,005 m/s 3σ (u-v-w) | orphee2023glass, Tab. 7 | [V] |
| OD sol en orbite 12,6 × 100 km (Lune) | 1σ RIC : 7,5 / 160 / 35 m ; 15 / 0,6 / 7,8 cm/s | vatsal2019teamindus, §VIII.B | [V] (hors quota) |
| Télémètre longue portée (TeamIndus) | ±1 m, portée 16 km, 1 Hz ; télémètres courts ±0,2 m | vatsal2019teamindus, §IV.C, §VII.A | [V] (hors quota) |

**Transposition proposée [S]** pour le filtre de cette nuit (à valider par le Théoricien) : altimètre $\sigma_h(R) = 0{,}08 + 2\cdot10^{-5}R$ m à 20 Hz dès 60 km (ajouter un terme de relief de 5–20 m tant que l'empreinte est large) ; TRN à 1 Hz entre $h_{\text{TRN}}$ = 20 km et 5 km (lidar) ou 16–1,5 km (optique), avec σ de mesure **dominé par l'erreur de liaison de carte** sur Encelade (cartes Cassini) et non par le capteur : prendre 1 m (capteur) ⊕ une erreur de carte de 50–300 m comme paramètre balayé ; NDL : σ_v = 1 cm/s, σ_range = 0,8 m, actif seulement quand la vitesse de visée < 218 m/s (pour un T/W de 1,47, c'est la fin du freinage).

## Résultat de référence de MC de bout en bout (Q35, candidat 2)

| Paramètre | Valeur | Source |
|---|---|---|
| Taille d'échantillon | 2000 tirages, du DOI − 300 s au contact | orphee2023glass, §« Monte Carlo Analysis » |
| Règle d'acceptation | 99,73 % de succès avec 10 % de risque consommateur (Hanson & Beard 2012) → 1997,94ᵉ valeur sur 2000 | orphee2023glass, avant Tab. 8 |
| Succès | 1 échec sur 2000 (Wilson 95 % : [99,72 ; 99,99] %, calcul Veille B) | orphee2023glass, après Tab. 9 |
| Critères de contact | < 100 m de la cible ; vertical < 2 m/s ; horizontal < 1 m/s ; inclinaison < 5° ; vitesse angulaire < 0,5 °/s | orphee2023glass, Tab. 8 |
| Résultats à 99,73 % | position 38,7 m (dont 38,1 m de navigation) ; vertical 1,92 m/s ; horizontal 0,62 m/s (navigation 0,02 m/s) | orphee2023glass, Tab. 9 |
| Succès en fonction de la 1ʳᵉ mesure TRN | ≈ 25 % à 5 km en amont (≈ 1,8 km d'alt.) ; < 80 % à ≤ 10 km en amont (≈ 3 km d'alt.) ; ≈ 95 % à 15–20 km ; ≈ 100 % à ≥ 30 km en amont (≈ 6,5 km d'alt.) | orphee2023glass, §« Example Navigation Trade », Fig. 20–21 [L] |
| T/W du véhicule | 3 × 8000 lbf, 30 392 + 12 172 kg → T/W lunaire 1,54 au DOI, ~4,0 à vide | orphee2023glass, Tab. 1 (calcul Veille B) |

## Seuils de contact (Q38)

| Paramètre | Valeur | Source |
|---|---|---|
| Enveloppe « Doghouse » du LM (pente 12°) | vertical ≤ ~3,0 m/s à vitesse horizontale nulle ; ≤ ~2,1 m/s aux bords ; horizontal ≤ ~1,22 m/s | ali2026apollo, Fig. 13 [L] |
| Contact réel d'Apollo 11 | axial 0,57 m/s ; latéral 0,61–0,65 m/s ; pente 4,2–4,5° | ali2026apollo, Tab. 5 |
| Course des amortisseurs (nid d'abeille) | primaire 0,812 m (20,0 puis 42,4 kN) ; secondaire 0,305 m en compression | ali2026apollo, Tab. 3 |
| Critères HLS (référence gouvernement) | vertical < 2 m/s ; horizontal < 1 m/s ; inclinaison < 5° | orphee2023glass, Tab. 8 |
| Fin de descente HLS | vertical à 50 m, 5 m/s → rampe linéaire jusqu'à 1 m/s à 1 m (coupure) | orphee2023glass, §« Deorbit Descent Landing » |
| TeamIndus | coupure du moteur à ~2 m, RCS à ~1 m, chute libre ; contact ≤ 1 m/s vertical, ≤ 0,5 m/s latéral (MC) | vatsal2019teamindus, §VII.B, §IX.E (hors quota) |
