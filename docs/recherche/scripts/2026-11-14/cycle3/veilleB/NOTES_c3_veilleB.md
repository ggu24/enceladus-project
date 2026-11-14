# Veille B, cycle 3 — notes (14 nov. 2026, ~04:46)

Papier lu en entier (planches, 20 pages) : Adams, Ward, Smith, Pedrotty, Mendeck (NASA JSC / Draper), « Topographic Slant Range Modeling and Fault Detection for Precision Planetary Landing », AIAA SciTech 2025 (9 janv. 2025), NTRS 20240016321. PDF : https://ntrs.nasa.gov/api/citations/20240016321/downloads/Site_Rel_Topo_NDL.pdf. Absent de LITTERATURE.md (grep sur 20240016321 et « slant range »).

- Planche 3 : capteurs = IMU, NDL (distance + vitesse), TRN par images, lidar de détection d'obstacles (HDL) donnant un DEM en 1 balayage à ~500 m de distance oblique. États estimés : position, vitesse et attitude, biais IMU, biais NDL, désalignement de la caméra TRN, position du site.
- Planches 7-11 : modèle de distance oblique sur le DEM, sans normale locale au terrain. Détection de fautes PITFAL : test du χ² sur les 4 altitudes apparentes redondantes du NDL.
- Planche 13 : descente lunaire, initialisation à ~100 km ; pseudo-TRN à 1 Hz ; NDL à 4 faisceaux à 5 Hz sur le DEM LOLA ; MC de 1000 tirages ; guidage par dual quaternions.
- Planches 14-15 : erreurs **normalisées par l'objectif au contact** (valeur absolue non donnée). Les bornes 3σ passent d'environ ±20 fois l'objectif au début à moins de 1 fois l'objectif vers 300 s [lecture graphique]. La vitesse converge plus vite que la position : environ ±3 fois l'objectif à 100 s. Petit saut des bornes de position au balayage HDL (~360 s). Au contact, tout le nuage est à < 0,5 fois l'objectif en vitesse, à ~1 fois l'objectif en position pour quelques points.
- Planche 19 : l'exigence clé (KPP) de navigation de SPLICE est atteinte ; le retrait de la normale locale améliore l'observabilité du site.
- Pas d'éclairage traité. Aucune altitude ni σ absolu.

Valeurs injectables [SUPPOSÉ : lecture graphique ; normalisées] : convergence quasi exponentielle avec une constante de temps de ~70–100 s en position (rapport 20 → 1 en ~300 s, soit ln 20 ≈ 3 constantes de temps) et de ~30–40 s en vitesse, à partir de l'allumage de la descente propulsée.
