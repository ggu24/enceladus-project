# Paramètres sourcés pour le banc P19 (Veille B, cycle 2, 13 nov. 2026)

Légende : [V] = VÉRIFIÉ (source lue, section citée) ; [D] = DÉRIVÉ par calcul de [V] (formule donnée) ; [S] = SUPPOSÉ (à justifier ou à balayer).
Sources lues en entier : **amzajerdian2022** (NTRS 20210024986, 8 p., source principale du modèle de capteur), strahan2010 (NTRS 20100026556, 21 p.), arora2017 (NTRS 20170011648, 11 p.) ce cycle ; tsl2026 (NTRS 20260001799, planches), sherif2025, konstantinidis2020, mackenzie2021 (Orbilander), johnson2024europa (résumé 2 p.) au cycle 1. roback2016 (NTRS 20160005928) : seul l'abstract contient des chiffres (le corps est un plan de 6 p. sans résultats).

**Constat principal : aucune source ouverte trouvée ne publie une loi $P_d(\rho,\gamma)$ ou $\sigma(\rho,\gamma)$ mesurée.** Les données publiées sont des points de fonctionnement (portée, angle, taille minimale de danger, bruit). Le modèle ci-dessous est donc un modèle géométrique **ancré** sur ces points ; le seul critère mesuré est celui d'amzajerdian2022 (danger détecté s'il couvre ≥ 2 pixels sur une image seule, 0,5 pixel après super-résolution, §V.A, Fig. 8) ; il est cohérent avec les ancrages TSL, ALHAT et Altair (vérifié en §1.3).

## 1. Capteur HDA (lidar flash lié à une nacelle ou au corps)

### 1.1 Points de fonctionnement publiés
| Capteur | Portée oblique $\rho$ | Angle de visée $\gamma$ (au-dessus de l'horizon local) | Danger mini détecté | Bruit d'élévation (1σ) | Carte | Source |
|---|---|---|---|---|---|---|
| TSL (Langley), projeté | 1,3 km / 1,0 km | 45° | 25 cm de rayon | 3 cm | 160×110 m / 125×85 m, 1024×1024 px, 1 Hz, latence 35 ms | [V] tsl2026, planche 10 |
| TSL, hélicoptère 2023 | 250 m | 45° | 25 cm diam. × 35 cm haut., **100 % détection** | — | — | [V] tsl2026, planche 5 |
| TSL, ER-2 2026 | HDA 700–1200 m | — | — | — | « caractérisation limitée » (vitesse horizontale) | [V] tsl2026, planche 13 |
| Lidar flash ALHAT (Morpheus) | 1 km (spec) ; 450 m max en vol | ~30° (trajectoire Morpheus) [S] | 30 cm | 8 cm de précision en portée | — | [V] roback2016, abstract |
| ELSA (JPL) | 500 m (mode fin) ; 5 km (grossier) | — | — | 2,7 cm à 360 m | 100×100 m, pixels 5 cm (fin) ; pixels 5 m (grossier) | [V] johnson2024europa |
| Lidar flash + super-résolution (Langley/Blue Origin), portique | 44–60 m (portique) ; but : HDA dès ~1 km, site choisi **avant 500 m**, HRN jusqu'à ~20 m | nadir (portique) | 5 cm à 44 m (**0,5 pixel** avec SR ; ≥ 2 pixels sur une image seule) | 7 cm (image seule) → 3 cm (SR de 20 images) | FPA 128×128, FOV 15°, GSD 12,3 cm à 60 m ; DEM SR 1 Hz (20 images à 20 Hz), > 0,26 M px ; position relative 4 cm, attitude 0,03° | [V] amzajerdian2022 §I, §III, §V.A, Fig. 8 |
| SPLICE | 1 km → 350 m (5 cartes) | — | — | — | 100×100 m, GSD 0,1 m | [V] sherif2025, sect. « Planetary Landing Navigation System » |
| ALHAT/Altair | début d'approche à 1 km | 15° (Altair) ; **≥ 30° exigé par ALHAT** | 30 cm (exigence Altair), 50 cm envisagé | — | 180×180 m, acquisition 2–4 s (flash) contre ~91 s (lidar à balayage) ; 1 à 2 cartes complètes par approche | [V] strahan2010 §II, §IV, §V, §VI.E |

Effets dégradants relevés : air chauffé par le panache dans le champ de vue (bruit de portée accru), poussière (pré-déclenchement) [V] roback2016 abstract ; ombrage derrière les obstacles et étirement des images à faible $\gamma$ [V] strahan2010 §VI.E.

### 1.2 Modèle proposé (géométrique, ancré)
- IFOV par pixel : $\iota = 110/(1024\cdot 1300) = 8{,}3\cdot10^{-5}$ rad (champ total ≈ 4,8° pour 1024 px) [D] de tsl2026 pl. 10. Pour ELSA : $\iota = 0{,}05/500 = 1{,}0\cdot10^{-4}$ rad, champ ≈ 11° (100 m à 500 m) [D].
- Résolution au sol : transverse $g_\perp = \iota\rho$ ; dans l'axe $g_\parallel = \iota\rho/\sin\gamma$ [D] (vérif. : 110 m × 1/sin 45° = 156 m ≈ 160 m publié).
- Bruit d'élévation : $\sigma_z \approx$ 3 cm (TSL), 2,7 cm (ELSA), 8 cm (ALHAT 2014) **sans dépendance publiée à $\rho$** dans la plage opérationnelle [V]. Choix banc : $\sigma_z = 0{,}03$ m constant si $\rho \le \rho_{\max}$, sinon pas de mesure [S, à balayer jusqu'à 0,08 m].
- Condition de résolution : un obstacle de taille $d$ est détecté s'il couvre au moins $k$ pixels dans l'axe : $d\sin\gamma \ge k\,\iota\rho$, soit $\rho_{\max}(d,\gamma) = d\sin\gamma/(k\iota)$ [D]. Valeurs de $k$ sourcées : $k \ge 2$ pour une image seule, $k = 0{,}5$ après super-résolution (SR) de 20 images [V] amzajerdian2022 §V.A, Fig. 8 ; règle de conception « GSD ≈ moitié du rayon du danger » soit $k = 4$ en diamètre [V] amzajerdian2022 §I. Ancrage TSL : 0,5 m à 1,3 km sous 45° ⇔ $k = 3{,}3$ [D]. Choix banc : $k \in \{2;\ 3{,}3;\ 4\}$.
- **La SR dépend de la trajectoire** : elle combine des images « prises de positions et d'angles de visée différents » avec décalages sous-pixel [V] amzajerdian2022 §I, §IV ; bruit réduit de 7 à 3 cm (2,5× au lieu de 4,5× attendu : composante systématique) [V] §V.A. Le DEM TSL de 1024×1024 px est très probablement une SR 8× d'un FPA 128×128 [D : même équipe, §VI annonce « 8X and 1.0M pixels »]. Pour P19 : la qualité de carte dépend du nombre d'images $N$ accumulées sur le site (≈ 20 images/s) et de leur diversité de visée, pas seulement de $\rho$ [S sur la forme : $\sigma_z \approx \sigma_1/\sqrt{N}$ plafonnée à 3 cm].
- Ombrage : zone non observée derrière un obstacle de hauteur $H$ de longueur $H/\tan\gamma$ [D, géométrie] ; c'est la raison du $\gamma \ge 30°$ d'ALHAT [V] strahan2010 §VI.E.
- Probabilité de détection (seuil $\tau$ sur l'élévation, $n=k^2$ pixels sur l'obstacle) : $P_d = \Phi\big((H-\tau)\sqrt{n}/\sigma_z\big)$ si $\rho \le \rho_{\max}$, 0 sinon ; fausse alarme par cellule $P_{fa} = 1-\Phi(\tau\sqrt n/\sigma_z)$ [S, forme standard ; avec $\sigma_z$ = 3 cm et $H$ = 0,5 m, $P_d \approx 1$ : **la détection est limitée par la résolution et l'ombrage, pas par le bruit**].

### 1.3 Cohérence avec les ancrages ($\iota=8{,}3\cdot10^{-5}$ rad)
$\rho_{\max}$ (m) :
| $\gamma$ | $d$=0,5 m, $k$=2 | $d$=0,5 m, $k$=4 | $d$=0,3 m, $k$=2 | $d$=0,3 m, $k$=4 | ombre derrière $H$=0,5 m |
|---|---|---|---|---|---|
| 90° (nadir) | 3026 | 1513 | 1815 | 908 | 0 |
| 60° | 2620 | 1310 | 1572 | 786 | 0,29 m |
| 45° | 2139 | 1070 | 1284 | 642 | 0,50 m |
| 30° | 1513 | 756 | 908 | 454 | 0,87 m |
| 15° | 783 | 392 | 470 | 235 | 1,87 m |
TSL publie 0,5 m à 1,3 km sous 45° → $k$ = 3,3, entre les deux colonnes ✓. ALHAT 2014 : 30 cm à 1 km ✓ ($k$ = 2–3 selon l'angle). Amzajerdian : 20 cm de rayon avant 500 m sur 70×70 m ⇒ GSD 10 cm exigée [V §III]. Altair à 15° depuis 1 km : 0,5 m visible seulement sous ~400–780 m, d'où l'exigence ALHAT de 30° ✓ (qualitatif).
**Conséquence pour P19** : à $\rho$ fixé, l'information dépend de $\gamma$ (donc de l'inclinaison $\theta_t$ et du décalage $x_h$) par $\sin\gamma$ et par l'ombrage — c'est la dépendance « latérale » qui manquait au Théoricien. Mais le nadir maximise toujours $\rho_{\max}$ : une dépendance non monotone n'apparaît que si la visée oblique est **imposée** (capteur lié au corps + poussée inclinée, ou site décalé latéralement).

### 1.4 Erreur relative au site $\sigma_{\text{rel}}$
- Navigation relative aux dangers (HRN) avec le même lidar après la carte [V] strahan2010 §V ; GSD de la carte 2–10 cm à 250–1300 m [D] : l'erreur de pointé de carte est négligeable.
- Ce qui domine : dispersions de navigation et de commande entre désignation et contact : **+1 à 2 m sur le rayon d'empreinte** (Altair, empreinte 5 m de rayon) [V] strahan2010 §II. Konstantinidis : 10 m / 0,25 m/s à 3σ à la porte haute [V] konstantinidis2020 (cycle 1).
- Vitesse : NDL 0,2 cm/s et portée 17 cm jusqu'à 2200 m [V] roback2016 abstract ; NDL en portée $1{,}2\cdot10^{-4}\rho+0{,}16$ m (cycle 1).
- Précision relative lidar–terrain mesurée : 4 cm en position, 0,03° en attitude (SR, portique 60 m) [V] amzajerdian2022 §V.A.
- Choix banc : $\sigma_{\text{rel}} \in \{0{,}25;\ 0{,}5;\ 1;\ 2\}$ m (1σ, par axe), avec une loi optionnelle $\sigma_{\text{rel}}(h_d) = \sqrt{\sigma_f^2 + (c\,h_d)^2}$, $\sigma_f$ = 0,25 m, $c$ = $1{,}2\cdot10^{-4}$–$10^{-3}$ [S, à balayer ; l'ancrage 1–2 m pour une désignation à ~1 km correspond à $c \approx 10^{-3}$].

## 2. Géométrie de relevé
- Empreinte : 100×100 m (ELSA à 500 m ; SPLICE) ; 125×85 m à 1 km et 160×110 m à 1,3 km sous 45° (TSL) ; 180×180 m (ALHAT) [V].
- Concept opérationnel Langley : altimétrie dès ~20 km, TRN vers 10 km, HDA à partir de ~1 km, site choisi avant 500 m, HRN jusqu'à ~20 m (arrêt avant le nuage de poussière) [V] amzajerdian2022 §III, Fig. 2.
- Altitudes / portées de relevé : SPLICE 5 cartes de 1 km à 350 m puis décision à 350 m [V] ; Altair : approche de 1 km de portée oblique à 15°, 77 s, fin à 30 m, 1–2 cartes [V] strahan2010 §II, §V ; TSL : HDA démontrée à 250 m, prévue à 1,3 km [V] ; ELSA : 5 km (grossier) puis 500 m (fin) [V] ; Konstantinidis : porte haute ~1 km, porte basse ~100 m, porte terminale 20 m [V cycle 1].
- Un seul site observé à la fois (une empreinte ~ 100 m) [D] ; ALHAT propose aussi un relevé grossier tôt puis des relevés fins sur des zones plus petites [V] strahan2010 §VI.C (antériorité informelle de la séquence « grossier puis fin »).
- Temps de traitement : 1/3 à 1/2 des 77 s d'approche sur processeur durci en 2010 ; réduit fortement si le danger toléré passe de 30 à 50 cm [V] strahan2010 §VI.C. TSL 2026 : 1 Hz, latence 35 ms [V].
- Coût d'une approche plus raide : 30° contre 15° coûte < 5 m/s [V] strahan2010 §VI.E.

## 3. Dangers au pôle Sud d'Encelade
- **Aucune statistique métrique publiée.** Martens et al. 2015 (Icarus 245, 162, doi:10.1016/j.icarus.2014.09.035) : > 100 000 blocs de glace cartographiés sur images Cassini, concentrés dans le terrain du pôle Sud, pic près des tiger stripes et du pôle [SUPPOSÉ : abstract seulement, texte payant ; DLR elib 101675 sans texte intégral]. Les blocs vus sont de la classe 10 m (« 10 m class boulders scarce but not absent ») [V] mackenzie2021 §4.1.2 ; Cassini ne couvre pas tout le pôle Sud [V] idem.
- Critères Orbilander : pente < 10°, blocs métriques rares mais non nuls [V] mackenzie2021 §4.1.2.
- Densité de banc : Konstantinidis §IV : 1000 obstacles de 0,2–10 m (uniforme) sur 125×125 m ; dangers ≥ 0,5 m ⇒ ~975 obstacles, soit $\approx 0{,}062$ m$^{-2}$ [V cycle 1 + D]. Repère lunaire : abondance de roches 3–17 % de la surface (Apollo/Surveyor) ; ~0,1 cratère de 1 m par 100 m² [V] strahan2010 §III. Banc : balayer la couverture 3–17 % [S].
- Danger toléré : 0,5 m (Konstantinidis ; Altair envisagé) ; 0,3 m (Altair) [V] ; pente 15° (Konstantinidis), 12° (Altair), 10° (Orbilander) [V].
- Empreinte du lander : rayon 5 m (Altair) [V] ; L4/ENCORE non publié → 2 m [S, cycle 1].

## 4. Sites et autorité
- Demi-distance entre sites $D_s$ : 5–30 m (sites candidats à 10–60 m, cycle 1 [D de la fragmentation de cc_lander_scale.py]) ; Orbilander : translation finale ~25 m à 10–20 m d'altitude, $v_h$ < 0,5 m/s [V] mackenzie2021 §4.2 ; Chang'e-4 : déviations 77 m puis 244 m [V cycle 1, Terrain].
- Autorité latérale : L4 0,45–0,8 m/s² ; ENCORE ~0,12 m/s² [cycle 1, CONTEXTE2] ; Altair : approche à ~1,05 g lunaire de décélération moyenne, budget de re-désignation 5 m/s (Apollo 18,3 m/s) [V] strahan2010 §II, Table 1.
- Budget de risque : $\varepsilon_{\text{risk}}$ = 1 % (≥ 99 % de succès requis) [V] konstantinidis2020 §VI ; Orbilander $P_L$ = 0,66 [V].

## 5. Ce que dit Arora 2017 (perception active, lunes glacées)
Modèle de capteur **non physique** : $P(Z|F) = \alpha P_{\text{best}} + (1-\alpha)G$, $\alpha = 1 - a/R_{\max}$ (linéaire en altitude), $R_{\max}$ = 100 unités, champ 4°, précision max 80 %/95 % (§IV éq. 5, Table 2). Inutilisable comme modèle sourcé ; à citer comme antériorité (voir rapport).

## 6. Jeu par défaut proposé pour le banc commun (à copier)
| Grandeur | Défaut | Balayage | Source |
|---|---|---|---|
| IFOV $\iota$ | $8{,}3\cdot10^{-5}$ rad (TSL) | $10^{-4}$ (ELSA) | tsl2026 pl. 10 ; johnson2024europa [D] |
| Empreinte d'un relevé | 100 × 100 m (≈ champ 11° à 500 m) | 70 × 70 (Amzajerdian §III) – 160 × 110 m | [V] |
| Critère de résolution $k$ (pixels sur le danger, dans l'axe) | 3,3 | 2 (image seule) – 4 (règle GSD = r/2) ; 0,5 (SR) | amzajerdian2022 §I, §V.A ; TSL [D] |
| Bruit d'élévation $\sigma_z$ | 3 cm | 2,7–8 cm | TSL, ELSA, roback2016 [V] |
| Danger | $d$ = 0,5 m | 0,3 m | konstantinidis2020 ; strahan2010 §II [V] |
| Angle de visée mini | 30° | 15–90° | strahan2010 §VI.E [V] |
| Portée HDA max | $\rho_{\max} = d\sin\gamma/(k\iota)$ ≈ 1,3 km à 45° | — | [D] |
| Portées de relevé | 1 km → 350 m (5 relevés) ; décision avant 500 m | 250 m – 1,3 km | sherif2025 ; amzajerdian2022 §III ; tsl2026 [V] |
| Cadence de carte | 1 Hz | — | tsl2026 ; amzajerdian2022 [V] |
| $\sigma_{\text{rel}}$ (1σ, par axe) | 0,5 m | 0,25–2 m ; option $\sqrt{0{,}25^2+(10^{-3}h_d)^2}$ | strahan2010 §II (+1–2 m d'empreinte) [V] ; forme [S] |
| Densité de dangers ≥ 0,5 m | 0,062 m$^{-2}$ (Konstantinidis §IV) | couverture 3–17 % | konstantinidis2020 ; strahan2010 §III [V] |
| Rayon d'empreinte lander | 2 m | 2–5 m (Altair 5 m) | [S] ; strahan2010 §II [V] |
| $D_s$ | 20 m | 5–30 m | cycle 1 [D] ; Orbilander 25 m [V] |
| Autorité latérale | L4 0,45–0,8 m/s² ; ENCORE 0,12 m/s² | — | cycle 1 |
| $\varepsilon_{\text{risk}}$ | 1 % | 0,1–5 % | konstantinidis2020 §VI [V] |

**Message pour le Théoricien et le Reviewer** : avec ces valeurs, un danger de 0,5 m est résolu au nadir dès ~1,5–3 km et sous 45° dès ~1,1–2,1 km ; à 350–500 m la carte est donc **saturée** (GSD 3–6 cm, $P_d \approx 1$) partout dans l'empreinte, quel que soit $\gamma \ge 30°$. La contrainte de chance n'est active que (i) sur les sites **hors de l'empreinte** déjà relevée (un seul site observé à la fois), (ii) dans les **ombres** ($H/\tan\gamma$, 0,5–1,9 m derrière un bloc de 0,5 m à 45–15°), (iii) via $\sigma_{\text{rel}}$ (navigation, 0,25–2 m), qui n'est pas fixé par la carte. La variable de décision utile de P19 est donc **quel site couvrir et quand** (couverture, ombrage), pas la précision de la carte en fonction de $\rho$.
