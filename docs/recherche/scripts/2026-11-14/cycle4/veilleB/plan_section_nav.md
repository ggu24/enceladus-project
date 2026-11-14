# Plan des sections « Navigation et phase terminale » (papier IAC 2027, candidat 1) — Veille B, 14 nov. 2026, 05:25

Chemins relatifs à `docs/recherche/scripts/2026-11-14/`. Clés = registre LITTERATURE.md.

## §N1. Modèle de navigation : deux scénarios et une TRN (≈ 0,75 page)
Messages clés :
- A (vision, limbe et amers) contre B (inertiel + RF orbiteur). Ce sont les deux scénarios de l'appel ESA 1-13230. Valeurs de connaissance sourcées, pas inventées.
- TRN : acquisition à ~30 km, < 25 m en 3D à 5 km (orbilander2020report, App. C.2.1, Exh. C-13). Convergence exponentielle, τ_r ≈ 70–100 s et τ_v ≈ 30–40 s (adams2025slant, planches 14-15, lecture graphique).
- Chiffres : A = 100 m (1σ) en orbite, 200–300 m dans le cas conservateur (orbilander2020report, Exh. C-7/C-8/C-11). B = 300–1270 m par axe selon τ (`cycle2/theoricien/tau_bias.jsonl`).
- Contexte missions : lugo2022 (4,2 km au 99e centile, inertiel), newman2024gateway (DSN seul ≥ 10 km 3σ), kumar2026 (Chandrayaan-3 : ±0,9 km 3σ à 6,8 km), leonard2022osirisrex (< 5 m livré au NFT).

## §N2. Ce qui pilote la connaissance à l'allumage (≈ 1 page)
Messages :
- La géométrie orbiteur–lander (déphasage τ, coupure RF) change σ d'un facteur ×5,6–5,9. Ce facteur survit au biais de distance (≤ 1 %) et au bruit de processus (×3,3–3,7) (`cycle2/theoricien/tau_bias.jsonl`).
- Les variables de guidage continues ne pilotent presque rien : $t_{\text{lead}}$ est monotone (gain de 12–27 %) ; $h_p$, une TCM ou l'orbite changent σ de ≤ 2–15 % (`cycle1/theoricien/synth.txt`, `fuel_L2*.jsonl`).
- Mécanisme : temps de prédiction sans mesure, comme pour OSIRIS-REx (×21 entre 24 h et 7 j, leonard2022osirisrex, Tab. 3) et pour Gateway (la pire observabilité est au périlune, newman2024gateway, Fig. 8-9).
Figure F1 : σ à l'allumage en fonction de τ, avec RF continu et avec RF coupé 1 h avant, avec et sans bruit de processus.

## §N3. Seuil de connaissance et sa levée par la trust region (≈ 1 page)
Messages :
- Le succès présente un seuil en fonction de la connaissance à l'allumage (`cycle1/reviewer/R9,R10,R11,R12*.jsonl` : 90 / 75 / 15 %). Mais, à cause de la trust region fixe, ce seuil est en grande partie un **artefact de la RTI** (`cycle2/reviewer/T_tau0_*_D5.jsonl`).
- Règle $\Delta_j = \max(\Delta_0, \kappa\lVert S_x^{-1}(\hat x_j-\bar x_j)\rVert_\infty)$ (`cycle3/theoricien/regle_TR.md`, `K_*.jsonl`) : avec une TRN à 20 km, on passe de 1/12 à 19/20 ; à 5 km, 10/20 (limite d'autorité) ; aucune régression en A. Justification : Th. 6 de frey2024asrti.
- Séparabilité : marche en τ, pas en $h_{\text{TRN}}$ (`cycle2/theoricien/mc_tau*_j*.jsonl`).
Figure F2 : carte du succès sur la grille τ × $h_{\text{TRN}}$, Δ fixe contre Δ(innovation), avec intervalles de Wilson.

## §N4. Phase terminale (≈ 1 page)
Messages :
- Porte à 50 m / 1 m/s, plancher de 40 m, critère de surface évalué en continu. Cas principal : **97/100, borne de Wilson 91,5 %**, ergols 221,3 kg médian, 229,6 kg au 99e centile (`cycle3/reviewer/M_main*.jsonl`, `stats_term.py`).
- Variante « missions » : porte à 250 m, divert de 25 m, stationnaire de 30 s, critère de posé < 2 / 0,5 m/s (orbilander2020report, §3.7, Exh. 3-10 ; rallapalli2026att, stationnaires à 800 m et à 150 m). Résultat 40/40, **+12,6 kg** (`cycle3/reviewer/MIS_250.jsonl`, `mis_post.py`).
- Variante L4 (coupure puis chute libre) : règle analytique $h_c \le (v_{\max}^2-v_c^2)/(2g)$. Coupure à 10 m : impact ≤ 1,54 m/s, 39/40 (`cycle3/reviewer/L4_hc10.jsonl`). Comparaison lunaire : les coupures à 2–4 m sur la Lune équivalent à 28–57 m sur Encelade [SUPPOSÉ : sources du Terrain non lues].
Figures : F3, histogrammes de l'état à la porte et à l'impact (A, B, missions, L4) ; F4, ergols de la phase terminale selon la variante.

## §N5. Limites (à écrire franchement)
- Éclairage : en 2054, le Soleil est à 0–3° au pôle (`cycle2/terrain/saison.txt`). La TRN optique d'Orbilander suppose la même heure locale. Il faut donc soit une TRN lidar (atrn2025, amzajerdian2026), soit une contrainte de fenêtre d'arrivée.

## Trous qu'un relecteur JGCD verrait
1. **Navigation prescrite (Gauss–Markov), pas de filtre en boucle** pendant le freinage. L'erreur corrélée issue d'un filtre n'est pas encore faite (Théoricien, cycle 3). C'est l'objection n° 1.
2. Les niveaux de la TRN viennent d'une seule trajectoire lunaire simulée (Exh. C-13) et la forme de convergence d'une lecture graphique de résultats normalisés (adams2025slant). Aucune valeur absolue de vitesse n'est sourcée (0,02 m/s par axe = [SUPPOSÉ]).
3. Échantillons : 20 tirages par case pour la règle de trust region et 40 pour les variantes. κ n'est pas optimisé et aucune analyse de sensibilité à κ n'est faite.
4. Dynamique d'ENCORE utilisée pour le scénario L4. Pas d'HDA réelle ni de terrain ; le saut final d'Orbilander n'est pas modélisé.
5. Antériorité de la trust region adaptée à l'innovation : recherche faite sur les abstracts seulement (Veille A). Lire en entier au moins Lishkova & Cannon (arXiv:2302.07744) et Zavala & Biegler 2009.
6. Seuils de contact (|v_z| ≤ 1,5 m/s, v_h ≤ 0,5 m/s) choisis à la main dans le cas principal : les aligner sur ceux d'Orbilander.
7. Biais et bruit du lien RF orbiteur–lander : hypothèses de 10 m et 1 cm/s, sans source matérielle.
8. Papiers inaccessibles à obtenir : mcelrath2022 et hernandez2021 (Europa), NTRS 20220003783 (localisation lidar sur carte, Europa), NTRS 20230005736 (vélocimètre lidar).
