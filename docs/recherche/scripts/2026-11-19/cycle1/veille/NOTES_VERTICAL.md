# Voie verticale : capteurs d'altitude et de vitesse dans le MC d'atterrissage

Veille ciblée, nuit du 19 nov. 2026, cycle 1.

Sigles :
- NDL : Navigation Doppler Lidar ;
- SPLICE : Safe and Precise Landing Integrated Capabilities Evolution (NASA) ;
- MC : Monte-Carlo ;
- EKF : filtre de Kalman étendu ;
- MNT/DEM : modèle numérique de terrain ;
- PITFAL : *Probabilistic Inspection of Topographic Filter Altitude Likelihood* ;
- IMU : centrale inertielle ;
- AGL : hauteur au-dessus du sol.

## A. Papier principal (nouveau, lu en entier) : Lee et al. 2023

**Référence.** E. Lee, P. V. Tartabini, B. R. Starr, P. D. Friz, C. D. Karlgaard, J. Samareh (NASA Langley), « Navigation Sensor Technology Assessment Capability for Data-Driven Systems Analysis », AIAA ASCEND 2023, Las Vegas, 23–25 oct. 2023.

- NTRS 20230012838 : https://ntrs.nasa.gov/api/citations/20230012838/downloads/ASCEND-Paper-Final-Submit.pdf (13 p., ouvert).
- DOI AIAA non trouvé dans la notice NTRS [SUPPOSÉ : existe sous la forme 10.2514/6.2023-47xx, non vérifié].
- Absent de `LITTERATURE.md`, `A_TELECHARGER.md` et `PAPIERS_A_TROUVER.md` [VÉRIFIÉ : grep « ASCEND », « Tartabini », « Sensor Technology Assessment »].

**Catégorie** : `07 GNC systeme - hardware, autonomie, missions`.

**Problème et motivation** (§I).
- Quantifier l'effet de chaque paramètre d'erreur des capteurs de navigation sur le taux de réussite d'un atterrissage lunaire.
- Contexte : le programme Artemis et les atterrisseurs HLS, pour orienter les investissements technologiques des fournisseurs.

**Méthode** (§II).
- Simulation 6-DoF SPLICE d'un atterrisseur de référence gouvernemental (« mini-DAC », ergols stockables, Fig. 1). Le scénario va de l'orbite de parking à 100 km jusqu'au contact.
- Suite de capteurs (Fig. 2) : IMU, DSN, viseur stellaire, TRN au freinage, NDL en approche et en descente verticale.
- MC de **8 000 tirages** par configuration, avec **88 paramètres dispersés** : 34 pour le véhicule et l'état initial, 54 pour les capteurs (§III.A).
- Critère de succès conjoint (§II.D) : moins de 100 m de la cible, moins de 1 m/s de vitesse horizontale, moins de 3° d'inclinaison, moins de 0,5 °/s de vitesse angulaire.
- **Le logiciel de guidage n'est pas adapté aux erreurs de capteur** (§II.B) : seules les performances du matériel varient.
- §IV : le code NewSTEP en mode LinCov sert d'outil rapide de tri et de réglage de la cohérence du filtre (*Q-tuning* ; sous-pondération de Lear, avec un paramètre noté $\beta$ chez eux, collision avec notre $\beta$).

**Résultats chiffrés utilisables.**
1. **NDL Gen-3** (Tab. 2) :
   - portée maximale sur la ligne de visée 4 km, vitesse maximale 200 m/s ;
   - précision 2,2 m en distance et 0,02 m/s en vitesse ;
   - 20 Hz ;
   - mesures de 3 km AGL jusqu'à ≈ 30 m AGL (§III.D).
2. **Radar altimètre et vélocimètre** commerciaux : **10 à 25 fois moins précis** que la NDL, avec une altitude de fonctionnement plus basse (§III.D).
   - Converti : un écart-type de 22 à 55 m en distance et de 0,2 à 0,5 m/s en vitesse [SUPPOSÉ : multiplicateur appliqué aux écarts-types du Tab. 2 ; le papier ne donne pas la loi en fonction de la distance].
3. **Sensibilité de la réussite à la précision altimètre et vélocimètre** (Fig. 7, lecture graphique, normalisée au cas NDL) :

   | multiplicateur de l'écart-type | 10 | 25 | 50 | 100 |
   |---|---|---|---|---|
   | taux de réussite normalisé | ≈ 100 % | 99,7 % | 98,4 % | 97,0 % |

   La pente est **douce** : la précision verticale n'est pas le facteur dominant dans leur cas.
4. **Altitude d'acquisition** : faire démarrer la NDL à 5 km au lieu de 3 km augmente de **5 %** la part d'atterrissages entièrement réussis (§III.D). L'information verticale précoce compte plus que la précision.
5. **IMU** (§III.A, Tab. 1) :
   - taux d'échec de 0,8 % (haute qualité), 4,5 % (moyenne) et 15,2 % (basse) ;
   - le paramètre dominant est le **biais d'accéléromètre selon X**, de 84 à 900 µg dans le Tab. 1, réduit d'un facteur 10 en simulation par calibration en orbite ;
   - passer sous 500 µg suffit à dépasser l'IMU moyenne (Fig. 3).

**Ce qui bloque encore** (§III.D, §V) :
- les modèles d'altimètre et de vélocimètre sont « basse fidélité » ;
- **aucun biais, aucune panne, aucun aberrant, aucun déficit de poussée** : seule la précision (bruit) varie ;
- résultats propres à un véhicule et une trajectoire ;
- Fig. 7 normalisée, sans le taux absolu de référence ;
- travaux futurs : ergols, petits atterrisseurs CLPS, posture de risque HLS, accélération par NewSTEP.

**Pertinence pour Encelade : 3/5.**
- Donne des ordres de grandeur de précision (NDL contre radar) et l'idée qu'à leur échelle, un bruit ×10 ne coûte rien et ×100 coûte 3 %.
- Ne donne **pas** les chiffres demandés par Q68 : ni biais d'altimètre, ni taux d'aberrants, ni déficit de poussée. Pour ceux-là, voir B et la section C.

## B. Complément (texte intégral, lu en entier ; entrée existante passée des planches au papier) : Adams et al. 2025

**Référence.** D. W. Adams, K. C. Ward, K. W. Smith, S. M. Pedrotty, G. F. Mendeck, « Topographic Slant Range Modeling and Fault Detection for Precision Planetary Landing », AIAA SciTech 2025, Orlando, janv. 2025.
- Texte intégral NTRS 20240014100 : https://ntrs.nasa.gov/api/citations/20240014100/downloads/Topo_Slant_Range_%20Modeling_SciTech25.pdf (18 p.).
- Notre `LITTERATURE.md:49` (clé `adams2025slant`) ne cite que les **planches** (NTRS 20240016321). Il faut remplacer le lien et le champ « accès ».

**Méthode.**
- Mesure de distance oblique $z=\rho+b_{slr}+\nu_{slr}$, avec un **biais constant aléatoire** $b_{slr}$ par faisceau, **estimé** par l'EKF (éq. 9, état $b_s$ de l'éq. 1).
- Le modèle de distance se calcule par lancer de rayon sur le MNT, sans normale de surface (éq. 16–20, Fig. 3).
- **PITFAL** (§IV, éq. 21–27) : les 4 faisceaux donnent 4 « altitudes apparentes » $a_i=\rho_i\cos\theta_i$ (éq. 26), comparées par un vecteur de parité. Un test du $\chi^2$ à 1 degré de liberté avec seuil **6,635 (99 %)** signale la mesure. La mesure signalée **n'est pas rejetée** : sa variance est **gonflée** jusqu'à passer le test.

**MC (§V).**
- **1 000 tirages**, pôle Sud lunaire (−89,9°), MNT LOLA de la zone NPA : 5 m par pixel, erreur RMS 0,3–0,5 m.
- Départ en approche, environ 6 min avant l'atterrissage ; $1\sigma$ initial de 30 m, 3 m/s et 0,5°.
- NDL acceptée de 30 m à 5 km ; bruit de distance avec une **variance égale à 2 % de la distance mesurée** ; bruit de vitesse Doppler 0,1 m/s ; traitée à 5 Hz.
- Arrêt de la simulation à 30 m AGL.
- **Résultat clé** (§V, Fig. 11–16) : avec un modèle **ellipsoïdal** au lieu du terrain, le filtre **diverge** dès les premières mesures NDL. La cause : les **états de biais** des 4 faisceaux absorbent l'erreur de modèle, et le filtre ne s'en remet pas.
- Fig. 17 : PITFAL signale le faisceau 4 au passage d'un cratère et d'une crête.

**Ce qui bloque** : valeurs absolues masquées (contrôle à l'export, Fig. 5–6) ; pas de panne franche d'un faisceau ; pas de rejet ; pas de guidage dans la boucle d'évaluation.

**Catégorie** : `07 GNC systeme - hardware, autonomie, missions`.

**Pertinence pour Encelade : 4/5** (porte Q68, rejet des aberrants).
- Le pôle Sud d'Encelade a un relief fort (sillons des « tiger stripes ») : un altimètre à faisceau unique y verra des sauts de terrain comparables au « cratère et crête » de leur Fig. 17.
- **Leçon directe pour notre EKF à biais** (`ebias=1`) : un état de biais estimé peut absorber une erreur de modèle de terrain. C'est exactement le mécanisme de divergence qu'ils montrent. Il faut le tester dans le cas « biais d'altimètre » de l'Expérimentateur.

## C. Chiffres proposés pour les cas MC de la voie verticale (Q68)

| grandeur | valeur proposée | source | statut |
|---|---|---|---|
| bruit lidar en distance | 2,2 m ($1\sigma$, Gen-3) ; ou variance de 2 % de la distance (SPLICE) | Lee 2023 Tab. 2 ; Adams 2025 §V | [VÉRIFIÉ : lu] |
| bruit lidar en vitesse | 0,02 m/s (Gen-3) ; 0,1 m/s (SPLICE) | idem | [VÉRIFIÉ : lu] |
| bruit radar altimètre | ×10 à ×25 le lidar | Lee 2023 §III.D | [VÉRIFIÉ : lu ; conversion en mètres SUPPOSÉE] |
| biais d'altimètre | état de biais constant par faisceau, **sans valeur publiée** | Adams 2025 éq. 9 | [VÉRIFIÉ : aucune valeur dans les deux papiers] |
| seuil de rejet ou de gonflement | $\chi^2_1$ à 99 % = 6,635 ; gonflement plutôt que rejet | Adams 2025 §IV | [VÉRIFIÉ : lu] |
| erreur de MNT | RMS 0,3–0,5 m (LOLA, Lune) ; à Encelade, bien pire (cartes Cassini) | Adams 2025 §V | [VÉRIFIÉ pour la Lune ; SUPPOSÉ pour Encelade] |
| aberrant « marche de terrain » | marche de la taille du relief local, quelques km au bord d'un cratère | presse ispace sur Hakuto-R M1 (avr. 2023) | [SUPPOSÉ : communiqués et presse, non lus en entier ; aucun papier technique trouvé] |
| déficit de poussée | **aucune source 2023–2026 trouvée** cette nuit ; garder −1 à −3 % de la roadmap | — | [SUPPOSÉ] |

**Scénario d'aberrant le plus instructif.** D'après la presse, le filtre de Hakuto-R M1 a rejeté comme aberrante une mesure vraie après une marche de terrain : l'altitude estimée a dérivé jusqu'à « zéro » alors que la sonde était encore à environ 5 km, puis les ergols se sont épuisés.
- Pour notre MC, il faut tester un **rejet à tort**, c'est-à-dire une mesure vraie hors de la porte d'innovation après un saut de relief, et pas seulement l'acceptation d'un aberrant.
- [SUPPOSÉ : source primaire non lue ; communiqué ispace du 26 mai 2023 vu seulement dans les résultats de recherche]
