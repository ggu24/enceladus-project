# Veille B, cycle 2 — notes (14 nov. 2026, ~03:55)

## Papier lu en entier : rallapalli2026att
Rallapalli, Kumar, Rijesh, Kakula, Kumar GVP (ISRO URSC), « Decoupled Thrust-Axis Attitude Control Using Quaternions for Chandrayaan-3 Lunar Landing Mission », arXiv:2605.29409v1 (28 mai 2026), eess.SY. Absent de LITTERATURE.md : rallapalli2025 (arXiv:2512.00767) et kumar2026 (arXiv:2605.29412) sont d'autres papiers. Texte : p1/x.txt.
- NGC autonome activée au périlune, à ~30 km. 4 moteurs de 800 N, 8 RCS de 58 N (Sect. I, l.39-43).
- Scénario terminal (Sect. V, l.280-290 ; Tab. I-II) : vol stationnaire à 800 m pendant 12 s (guidage PV, éq. 10) ; descente verticale 800 → 150 m par polynôme cubique d'accélération, $T_{go}$ = 130 s (éq. 7-9) ; vol stationnaire à 150 m pendant 30 s pour l'imagerie et la détection d'obstacles. 900 kg ; 2 × (800–360) N ; bande passante du guidage 0,06 Hz, du contrôle 0,5 Hz.
- Ce qui bloque : le pointage du capteur (rotation autour de l'axe de poussée) se couple au guidage par le chemin le plus court du quaternion (Fig. 3) ; il est résolu par découplage. En vol, la rotation demandée était nulle (l.332-342).
- Pas d'altitude d'acquisition de TRN ni de vélocimètre dans ce papier.

## Orbilander (NTRS 20205008712), relu : §3.7 et App. C.2 (orb/x.txt l.1648-1682, l.7152-7375)
- §3.7 : DOI à l'apoapse vers un périapse à 5 km ; ellipse de 5 × 5 km ; DEM téléversés avant l'atterrissage ; correction de visée intégrée à la PDI au périapse ; 258 m/s + 100 kg d'ergols pour TRN, évitement d'obstacles et rotation finale.
- Guidage terminal de 5 km à 10 m : la TRN amène à < 0,5 km du site ; corrélation image–DEM jusqu'à ~500 m, puis image–image (vélocimétrie). Porte de décision à 250 m. De 250 m à 10 m, décalage latéral de 25 m. À 10 m : moteur principal ~5 s puis coupure, bascule par RCS jusqu'à 20 m de haut et 25 m de translation, posé à < 2 m/s vertical et < 0,5 m/s horizontal (Exhibit 3-10).
- C.2.1 : APLNav, 2 NavCams 256 × 256 px, champ de 50° (Malin ECAM-M50) ; DEM de 60 m sur toute la descente et de 5 m autour du site ; **hypothèse : imagerie de référence à la même heure locale** (ombres identiques). Site de substitution lunaire (pas de DEM d'Encelade). TRN dès ~30 km ; passage au DEM local vers ~12 km ; **< 25 m d'erreur 3D à 5 km** (Exhibit C-13 ; 1 seule trajectoire). Attitude par viseurs d'étoiles, donc mesures de position seulement.
- C.2.2 : OLA (Exhibit C-14) : portée > 4 km à l'albédo d'Encelade, bruit de distance 1,1 cm, 10 kHz ; laser de haute énergie pour l'altimétrie > 20 km d'altitude. À 800 m : GSD < 20 cm, zone de 165 × 188 m en 78 s. 10 min de 5 km à 200 m. Exigence de pente < 5–10°.
- Rien sur le vélocimètre en dehors du mode image–image ; aucune erreur de vitesse de la TRN chiffrée.
