# Prévision de l'Ingénieur (cycle 3, 23 nov. 2026) — écrite AVANT tout rejeu fbv
Horodatage : 2026-11-23 04:29:04 CET
Statut : EXPLORATOIRE, graines VUES (4220, 4221, 4223, 4225, 4227, 4229 du MC TW_T400, cycle 1) ; aucune décision confirmatoire.
Rejeu : options de TW_T400 (run_mc_tw.sh + tmax=400 tb=2400 tlead=1260) + fbv=1 fbvk=1.5 fbv0=1.0 fbvh=20.
Base (TW_T400.jsonl) : 5 échecs 'ergols' (297,4 ; 300,2 ; 297,8 ; 300,4 ; 314,1 kg ; t_hover 459–632 s), 4221 échec vh/rh (263,9 kg, vh 7,04 m/s).

P1. fbv ne rattrape AUCUN des 5 échecs 'ergols' (0/5) : à l'entrée du filet  \approx 8$–11 m/s ; le long stationnaire sert à annuler $, pas $ ; fbv ne touche que la borne verticale montante.
P2. Ergols : pour au moins 4 des 5 graines 'ergols', fuel(fbv) >= fuel(base) (aggravation ou égalité à 1 kg près) ; Δ médian sur les 6 graines dans [0 ; +15] kg. (Pari du Théoricien : oui, ça coûte ; je parie sur un effet faible car à 400 N la borne relevée est vite écrêtée par {\max}$.)
P3. 4221 (vh) : reste en échec (vh > seuil), vz final dans les tolérances.
P4. Aucun crash nouveau (6/6 posés).
Réfutation : P1 réfutée si >= 1 graine 'ergols' passe ; P2 réfutée si >= 2 des 5 baissent de > 1 kg.
