# Scénarios de navigation à l'allumage du freinage — preuves de terrain (Terrain, cycle 5) — VERSION PROVISOIRE 04:45

Valeurs à reprendre telles quelles dans le MC du Reviewer ; version finale plus bas dans ce fichier dès qu'elle est prête.

| Scénario | $\sigma$ position (1σ) | $\sigma$ vitesse (1σ) | Source | Nature |
|---|---|---|---|---|
| A (vision, OD optique par limbe en halo L1 P3 d'Encelade) | ~100 m (3σ ~300 m, régime établi) | ~1–2 cm/s (3σ « several cm/s ») | Orbilander, NTRS 20205008712, App. C.1.1, Exhibits C-7/C-8 | simulation EKF basse–moyenne fidélité, 1 réalisation |
| A conservateur (limbe 2 px, accél. non modélisée 1e-8 km/s²) | 200–300 m (×2–3) | ~5–8 cm/s (×4) | Orbilander, Exhibits C-9/C-11 | idem |
| Mesures coupées à < 100 km de la surface (pas de mesure près du périapse) | → l'erreur à l'allumage = erreur à la dernière mesure propagée | | Orbilander C.1.1 (masque de 100 km) | hypothèse de l'étude |
| TRN pendant la descente (substitut lunaire) | < 25 m (norme 3D) à 5 km d'altitude, TRN dès ~30 km | — | Orbilander C.2.1, Exhibit C-13 | simulation APLNav sur cartes lunaires |
| B-sol (DSN seul, référence lunaire, 1–2 orbites) | 3σ : 3,0 / 5,0 / 1,0 km (x/y/z) → 1σ ~1–1,7 km | 3σ : 0,1 / 0,2 / 0,05 m/s → 1σ ~0,03–0,07 m/s | Dwyer Cianciolo et al., SciTech 2020, NTRS 20200002415, §V | LinCov, hypothèse d'entrée |

Recommandation provisoire : A : $\sigma_r$ = 100 m, $\sigma_v$ = 2 cm/s par axe à l'apoapse/DOI ; B : $\sigma_r$ = 1,5 km (cohérent avec la valeur ESA), $\sigma_v$ = 5 cm/s par axe ; propagés sur les 6 h de vol balistique (pas de mesure pendant le vol pour A si on suit le masque d'Orbilander).

## MISE À JOUR 05:03 — résultat jouet important (`rf_cov.py`, NRHO L2, CR3BP du repo, [VÉRIFIÉ : sortie du script])

Lander : apoapse NRHO L2 + DOI de 4,15 m/s (Newton 3-D vers 2 km à la verticale du site à $t_p$ = 6,01 h), allumage $t_c = t_p - 990$ s = 5,73 h. Orbiteur resté sur la NRHO (distance orbiteur–lander 0–63 km : les deux passent ensemble au périapse).

| Cas (1σ par axe, repère du site) | σ position à l'allumage [m] x / y / z | σ vitesse [m/s] |
|---|---|---|
| B appliqué **à l'apoapse** (1,5 km ; 5 cm/s), aucune mesure | 1607 / **8224** / 2131 | 1,08 / **2,82** / 2,08 |
| A appliqué à l'apoapse (100 m ; 2 cm/s), aucune mesure | 235 / 1233 / 343 | 0,15 / 0,43 / 0,30 |
| B + RF 1 m / 1 mm/s (orbiteur supposé parfaitement connu) | 5 / 1 / 5 | 0,002 |
| B + RF 10 m / 1 cm/s | 51 / 13 / 49 | 0,017 |
| B + RF 100 m / 10 cm/s | 276 / 115 / 266 | 0,12 |

**À retenir pour le MC** : une dispersion « à l'apoapse » est amplifiée d'un facteur ~5 en position et ~50 en vitesse par les 6 h de vol balistique (passage au périapse). « 1,5 km à l'apoapse » et « 1,5 km à l'allumage » ne sont PAS le même scénario : le premier donne ~8 km / ~3 m/s à l'allumage. Le lien RF vers l'orbiteur, s'il est disponible pendant le vol, ramène l'erreur RELATIVE à quelques m–dizaines de m ; l'erreur ABSOLUE est alors limitée par l'éphéméride de l'orbiteur (voir version finale).

## VERSION FINALE 05:09 — tableau « scénario → σ à l'allumage »

Convention : 1σ par axe, repère du site, sauf mention. « Allumage » = début du freinage $t_c = t_p - 990$ s (S2 du cycle 4).

| Scénario | σ position | σ vitesse | Où (instant) | Source | Nature |
|---|---|---|---|---|---|
| **A** vision, OD optique par limbe (Encelade, halo L1 P3) | 100 m (3σ ≈ 300 m) | ≈ 1–2 cm/s (3σ « several cm/s ») | orbite, régime établi (≈ apoapse/DOI) | Orbilander, NTRS 20205008712, App. C.1.1, Exh. C-7, C-8 | simulation EKF, 1 réalisation, mesures coupées < 100 km d'altitude |
| A conservateur (limbe 2 px, accél. non modélisée 1e-8 km/s²) | 200–300 m | ≈ 5–8 cm/s | idem | Orbilander, Exh. C-9, C-11 (« ×2–3 » position, « ×4 » vitesse) | idem |
| A propagé à l'allumage (100 m / 2 cm/s à l'apoapse, aucune mesure) | 235 / **1233** / 343 m | 0,15 / 0,43 / 0,30 m/s | allumage | `rf_cov.py` (NRHO L2 ; L1 identique à 3 % près) | jouet linéarisé, CR3BP du repo |
| A + TRN dès ~30 km | < 25 m (norme 3D) à 5 km d'altitude | — | pendant le freinage | Orbilander C.2.1, Exh. C-13 (cartes lunaires de substitution) | simulation APLNav |
| **B** tel que l'ESA le chiffre (1,5 km) **appliqué à l'apoapse**, 5 cm/s, aucune mesure | 1607 / **8224** / 2131 m | 1,08 / **2,82** / 2,08 m/s | allumage | `rf_cov.py` | jouet |
| B + RF vers l'orbiteur (1 m / 1 mm/s, toutes les 60 s), orbiteur connu **parfaitement** | ≈ 5 m | ≈ 2 mm/s | allumage | `rf_cov.py` | jouet, borne optimiste |
| B + RF 1 m / 1 mm/s, **orbiteur estimé conjointement** (a priori 100 m / 2 cm/s) | 100 / 94 / 152 m | 0,05 / 0,01 / 0,06 m/s | allumage | `rf_cov.py` (`run_joint`) | jouet |
| B + RF 10 m / 1 cm/s, orbiteur a priori 300 m / 6 cm/s (≈ A conservateur) | 379 / 297 / 411 m | 0,16 / 0,07 / 0,16 m/s | allumage | `rf_cov.py` | jouet |
| B + RF 10 m / 1 cm/s, orbiteur a priori 1,5 km / 5 cm/s | 587 / 344 / 442 m | 0,28 / 0,09 / 0,24 m/s | allumage | `rf_cov.py` | jouet |
| Réf. lunaire DSN seul, 1–2 orbites | 3σ : 3,0 / 5,0 / 1,0 km | 3σ : 0,1 / 0,2 / 0,05 m/s | début de simulation (~1 h avant DOI) | Dwyer Cianciolo et al., SciTech 2020, NTRS 20200002415, §V | LinCov, hypothèse d'entrée |
| Réf. lunaire DSN 3 orbites (LLO 100 km) | [0,5 ; 1,0 ; 0,2] km (u, v, w) | [0,95 ; 0,50 ; 0,01] (unité « m/s » de la table) | mise à jour avant DOI | Anzalone & Woffinden 2022 (NTRS 20210026628), Table 1, d'après ALHAT | table de référence |
| Réf. vol SLIM (JAXA, 2024) | corrections par appariement d'images pendant le freinage : ≈ 1 km en altitude, 100–200 m horizontal ; < ~100 m horizontal à la fin du freinage | — | PDI à ~6,2 km… fin du freinage | dossier de presse JAXA du 25 janv. 2024, p. 5–7 | **donnée de vol** |
| Réf. lunaire LCNS (5 satellites ELFO) | 14,1 m (3σ, horizontal) au sol ; < 30 m 3σ en LLO | 0,26 m/s (3σ) | descente finale | Grenier et al., NAVIGATION 69(2), 2022, doi:10.33012/navi.513 | covariance |
| Réf. Gateway NRHO + station de référence (DBAN) | < 1 km pendant 10 h, ~8 km à 13 h | < 0,3 m/s puis ~1,5 m/s | LLO 100 km (pas de descente) | Jun, Cheung, Milton, Lightsey, Lee, IEEE 2020 (ssdl.gatech.edu) | 1 run, pas de MC |
| Chandrayaan-3, état guidé au début de la phase de reciblage (h = 6,8 km) | 3σ : ±0,9 km (altitude), ±0,75 km (portée) | 3σ : ±2,5 m/s (vert.), ±1,75 m/s (horiz.) | ~6,8 km d'altitude (pas la PDI à 30 km) | Kumar et al., arXiv:2605.29412, Table I | paramètres de conception ISRO |

### Recommandation pour le MC du Reviewer (1σ par axe, dans le repère du site)

1. **Appliquer les dispersions à l'allumage, pas à l'apoapse**, et le dire. Le vol balistique de 6 h amplifie ×5 (position) et ×50 (vitesse) une erreur d'apoapse ; tirer 1,5 km à l'apoapse revient à tirer ~8 km / ~3 m/s à l'allumage, ce qu'aucune architecture citée n'accepte (Orbilander et HLS recalent l'état juste avant la PDI).
2. **Scénario A (vision)** : à l'allumage, $\sigma_r$ = **300 m**, $\sigma_v$ = **0,1 m/s** par axe (OD optique d'Orbilander à 100–300 m, propagée sans mesure sous 100 km d'altitude, arrondi entre l'A nominal propagé, ~1,2 km dans l'axe y et 0,4 m/s, et l'hypothèse d'une mise à jour optique tardive). Variante pessimiste : l'A propagé brut (235 / 1233 / 343 m ; 0,15 / 0,43 / 0,30 m/s). Pendant le freinage : TRN, < 25 m dès 5 km.
3. **Scénario B (inertiel + RF orbiteur)** : à l'allumage, $\sigma_r$ = **1,5 km**, $\sigma_v$ = **0,3 m/s** par axe si l'on garde le chiffre ESA comme enveloppe (couvre le cas « orbiteur mal connu, 1,5 km / 5 cm/s » du jouet, 0,6 km / 0,28 m/s, avec une marge ×2,5 en position) ; valeur jouet « réaliste » 400 m / 0,16 m/s (orbiteur à 300 m / 6 cm/s, RF 10 m / 1 cm/s). Sans lien RF pendant le vol, B ne tient pas : ~8 km / ~3 m/s.
4. Corrélations : le jouet donne des covariances fortement anisotropes (axe y ≈ le long de la trace) ; si le Reviewer veut une seule valeur scalaire, prendre le max des axes.

### Limites du jouet [SUPPOSÉ]
Pas d'accélération non modélisée, gravité parfaite (ni $J_2$ ni harmoniques), pas de biais de mesure ni de délai, géométrie supposée la même pour les deux vecteurs (l'orbiteur reste sur la NRHO sans manœuvre et passe au périapse ~34 km du site en même temps que le lander : distance 0–63 km, donc lien très informatif et visibilité supposée continue) ; bruit RF de 1–10 m et 1–10 mm/s non sourcé (ordre de grandeur des liaisons de proximité). Le résultat « RF + dynamique rend l'état absolu observable » dépend de cette proximité au périapse et doit être vérifié avec du bruit de processus.

Sensibilité (sortie `L2.log`) : couper le RF quand le lander est à < 100 km du site ne change rien (l'allumage a lieu avant) ; à < 300 km : 423 / 312 / 413 m et 0,17 m/s (orbiteur à 300 m / 6 cm/s), soit +10 %. NRHO L1 : mêmes chiffres à 3 % près (`L1.log`).
