# Terrain cycle 1 (14 nov. 2026) — notes de travail

Scripts : scripts/nav_traj.py (balayage duree du vol balistique Dt), scripts/nav_phase.py (dephasage orbiteur tau, sans occultation),
scripts/nav_phase_los.py (idem + masque d'occultation par Encelade, R = 252,1 km). Logs : nav_traj_L2.log, nav_phase_L2.log,
nav_phase_los_L2.log, nav_phase_los_L1.log. Meme jouet que cycle5/terrain/rf_cov.py (Fisher lineaire, STM par DF, pas de bruit de process,
RF 10 m / 1 cm/s toutes les 60 s, orbiteur a priori 300 m / 6 cm/s estime conjointement, lander a priori 100 m / 2 cm/s + erreur DOI 1 % + 5 mm/s).
Sortie = max des 3 axes (1 sigma) a l'allumage t_c = t_p - 990 s.

## (i) Duree du vol balistique (NRHO L2, orbiteur co-localise, nav_traj_L2.log)
| Dt [h] | DOI [m/s] | sans mesure (A seul) | RF tout le vol |
|---|---|---|---|
| 6,0 | 4,15 | 1273 m / 0,44 m/s | 317 m / 0,12 |
| 4,0 | 4,90 | 701 / 0,25 | 268 / 0,08 |
| 2,0 | 6,91 | 327 / 0,13 | 182 / 0,06 |
| 1,0 | 10,26 | 208 / 0,07 | 156 / 0,06 |
| 0,6 | 14,65 | 168 / 0,12 | 112 / 0,05 |
Monotone : x7,6 en position sans mesure, payee en Delta v (x3,5). = effet « temps de prediction » (scalaire).

## (ii) Dephasage orbiteur tau (Dt = 6 h, occultation incluse, nav_phase_los_L2.log ; L1 a 2 % pres)
| tau [h] | rho [km] | RF tout le vol | RF coupe 1 h avant t_c | RF coupe 3 h avant |
|---|---|---|---|---|
| 0 | 0-62 | 317 / 0,119 | 1147 / 0,396 | 1214 / 0,421 |
| +1 | 248-681 | 229 / 0,094 | 270 / 0,109 | 1204 / 0,419 |
| +2 | 499-1069 | 263 / 0,115 | 263 / 0,115 | 1156 / 0,403 |
| +3 | 758-1309 | 159 / 0,058 | 181 / 0,064 | 556 / 0,236 |
| +4 | 1034-1462 | 149 / 0,056 | 427 / 0,155 | 542 / 0,198 |
| -1 | 248-548 | 213 / 0,090 | 567 / 0,215 | 1196 / 0,413 |
| -4 | 920-1367 | 262 / 0,100 | 753 / 0,247 | 1170 / 0,403 |
RF continu : x2,1 (149-317 m), non monotone (occultation a tau = +2 h). RF coupe 1 h avant : x6,3 (181-1147 m), non monotone.
Lecture : l'info RF est concentree dans la derniere heure quand l'orbiteur est co-localise (geometrie quasi figee avant) ; un orbiteur
dephase de 1-3 h donne de l'info plus tot. Mais toutes les valeurs « RF continu » restent sous le seuil A (300 m / 0,3 m/s) ou le MC
de la chaine sature (~86 %) : l'effet de trajectoire ne compte que si le lien est perdu avant la derniere heure.
Limites [SUPPOSE] : pas de bruit de process ni de biais de distance (Newman 2021 : le biais de distance est le 1er poste d'erreur en NRHO),
bruit RF non source, Fisher lineaire, visibilite = seule occultation geometrique (pas d'antenne/attitude).
