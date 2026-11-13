# Veille A, cycle 5 — fiche caruso2025aerospace (+ état des recherches Miceli / Ivanyukhin)

## Accès tentés (13 nov. 2026, 04:41–04:52 Paris)
- (b) Miceli et al. GLEX 2020 : pas de texte intégral ouvert trouvé. curl vers oatao.univ-toulouse.fr, iafastro.directory, core.ac.uk, api.archives-ouvertes.fr, api.semanticscholar.org : proxy 403 (connect_rejected). hal.science : page anti-robot. WebSearch (oatao, hal, LaTOM) : seulement l'abstract IAF et le dépôt LaTOM.
  - Abstract IAF (via WebFetch, https://iafastro.directory/iac/paper/id/55560/abstract-pdf/GLEX-2020,IP,2,x55560.brief.pdf) : vrai titre « Optimal Control of Trajectory of a Reusable Launcher in OpenMDAO/Dymos » ; masse unitaire, Isp 450 s, T/W initial 2,1 ; NLP OpenMDAO/Dymos, IPOPT et SNOPT ; poussée 0–max → bang-bang ; décollage/atterrissage vertical ; transferts planaires LLO → HEO préliminaires et « simulation » sol → NRHO en CR3BP Terre–Lune.
  - README LaTOM (https://github.com/mid2SUPAERO/LaTOM, via WebFetch) : auteurs Fossà & Miceli, « MAE2 Research Project » ; cas 2-D seulement (ascension sol → LLO, descente LLO → sol, LLO → HEO), aucune descente depuis NRHO.
- (a) Ivanyukhin 2020 : iopscience PDF → WebFetch refusé (permission non accordée), curl 403 ; notice RUDN (repository.rudn.ru/en/records/article/record/64384) : pas de PDF ; Semantic Scholar API refusé.
- (c) arXiv (API export.arxiv.org, accessible) : aucun papier 2023–2026 de guidage convexe à t_f libre traitant explicitement de la sensibilité à l'instant d'allumage (requêtes « powered descent » × ignition / free final time / coast / descent orbit insertion / PDI). Chung et al. 2025 (enveloppe d'allumage) est déjà au registre.
- Choisi à la place : Caruso, De Angelis, Leonardi & Pontani, Aerospace 2025 (MDPI, CC BY), lu en entier via WebFetch (6 passes, offsets 0 à 500 000 ; curl et l'URL /pdf refusés).

## Fiche
- Clé : caruso2025aerospace
- Référence : M. Caruso, G. De Angelis, E. M. Leonardi, M. Pontani, « Minimum-Fuel Trajectories and Near-Optimal Explicit Guidance for Pinpoint Landing from Low Lunar Orbit », Aerospace 12(3):183, 25 févr. 2025, doi:10.3390/aerospace12030183. Éditeur MDPI, accès ouvert CC BY.
- Lien : https://mdpi.com/2226-4310/12/3/183 (PDF : https://www.mdpi.com/2226-4310/12/3/183/pdf)
- Catégorie : `07 GNC systeme - hardware, autonomie, missions` (même dossier que pontani2025caruso, son papier frère).
- Texte intégral lu : oui (§1–6, annexe A, tableaux 1–5 ; figures : légendes seulement).

### Problème, motivation
Descente à consommation minimale d'une LLO circulaire de 200 km jusqu'à un vol stationnaire à 50 m au-dessus du pôle Sud lunaire (vitesse nulle), §1, §3.1 ; la descente verticale 50 m → sol renvoie à leur travail [23]. Motivation : avant-postes au pôle Sud, Chandrayaan-3 (§1).

### Méthode exacte
1. Modèle : LPE200 (harmoniques |J_lm| > 5e-5), Terre et Soleil 3e corps, coordonnées sphériques en RTN, état avec x7 = m/m0, c = 3 km/s (§2, éq. 6–12). Pas de CR3BP, pas de halo.
2. Chaîne **séquentielle à deux impulsions** : Δv1 à t0 (injection), vol balistique Δt, Δv2 au point final (§3.1, éq. 13). Variables : composantes RTN de Δv1, **Δt (temps de vol libre)** et **θ_t0, argument de latitude de départ (instant d'allumage libre)**.
3. Recherche préliminaire par Lambert (keplérien) sur la grille (i, θ_t0, Δt), contraintes : pas de passage sous 50 m, arcs passant par le périlune exclus (§3.2) ; puis raffinement haute fidélité par **fmincon (point intérieur), NLP**, 3 contraintes d'égalité sur la position finale (§3.3). Non convexe.
4. Guidage impulsionnel itératif : Lambert + fmincon à chaque pas (Δt_s = 1), temps restant cherché dans une fenêtre de **3 min** autour de l'estimation ; arrêt quand Δt_opt < Δt_s (§4).
5. Freinage terminal à poussée finie : LF-NOG, lois fermées issues du principe de Pontriaguine en repère localement plat, gravité gelée par intervalle, mise à jour 1 s (§5, éq. 18–24). Indirect, non convexe.

### Chiffres
- Polaire, keplérien : θ_t0 = 90,1°, Δt = 58,87 min, Δv1 = 43,9 m/s, Δv2 = 1724,9 m/s, ΔV = 1768,8 m/s (§3.2, fig. 1).
- Haute fidélité (tableau 1) : i = 90° → Δt 58,33 min, Δv1 44,1, Δv2 1724,3, ΔV 1768,4 m/s, x7,f 0,5546 ; i = 80° → Δt **25,67 min**, ΔV 1949,9 ; i = 70° → 29,34 min, 2188,3 ; i = 0° → 3700,0 m/s. Saut de Δt de 25,7 à 58,3 min entre 80° et 90° : l'optimum polaire est sur une **autre branche** de solutions (arc long) ; §3.2 note que θ_t0 et Δt varient « steeply » près de 90° alors que ΔV varie « more smoothly ».
- Ratio Δv1/Δv2 ≈ 2,5 % au polaire (Δv2 « always remained larger », §3.3).
- MC impulsionnel (100 tirages par inclinaison ; erreurs gaussiennes tronquées à 3σ : instant d'injection σ = 3 min, altitude 10 km, vitesse 5 m/s par axe, amplitude de manœuvre 5 %, pointage 3°, §4.1), tableaux 2–3, polaire : Δv1 59,3 ± 19,9 m/s ; ΣΔv_k 14,7 ± **53,3** m/s (les autres inclinaisons : 13–25 m/s d'écart-type) ; Δv_tot 1,789 ± 0,096 km/s ; **Δt 60,17 ± 2,47 min** (contre ± 4e-4 à 0,28 min aux autres inclinaisons) ; erreur d'altitude 1,49 ± 1,77 m ; distance 19,8 ± 10,8 m ; x7,f 0,5512 ± 0,0187. ~14,5 s par tirage (i7-9750H).
- MC avec LF-NOG (100 tirages, polaire, tableau 5) : Δv1 58,7 ± 25,1 ; ΣΔv_k 6,9 ± 4,1 ; durée du freinage 4,49 ± 0,034 min ; Δt total 61,86 ± 2,08 min ; **x7,f 0,5377 ± 0,0056** ; erreur d'altitude < 1 m, vitesses finales de l'ordre du m/s (§5.2) ; 138,4 s par tirage.
- [VÉRIFIÉ : calcul] x7,f 0,5546 (impulsionnel nominal) → 0,5377 (poussée finie + dispersions) : +3,8 % d'ergols, Δv équivalent 1768 → 1861 m/s (+93 m/s, pertes de gravité + dispersions mêlées). Le papier ne donne ni T/W ni masse.

### Ce qui bloque selon les auteurs
- L'impulsionnel est « relatively inaccurate » pour le grand freinage final (§6) → LF-NOG.
- LF-NOG : gravité gelée, poussée moyennée sur 1 s (§5.1) ; un seul cas (polaire) pour le MC à poussée finie (§5.2).
- Pas de section limites ; la descente 50 m → sol, le relief et l'évitement de dangers ne sont pas traités (§1).

### Pertinence Encelade : 3/5
Même architecture que le candidat n° 1 (désorbitation impulsionnelle à instant libre → vol balistique → freinage à poussée finie vers un point au-dessus du pôle Sud), mais lunaire, depuis une LLO, NLP + indirect, sans CR3BP ni halo, et le freinage n'est pas optimisé (guidage explicite quasi optimal).

## Ce que ça change
1. Revendication du papier : une **4e chaîne séquentielle non convexe** vers un pôle (après Orbilander, Pontani & Caruso 2025, Mahajan & Condon 2022), et celle-ci optimise **ensemble** l'instant d'allumage (θ_t0) et le temps de vol. « Optimiser l'allumage et le temps de vol d'une chaîne séquentielle » n'est donc pas nouveau. Ce qui reste défendable : (i) départ depuis halo/NRHO en CR3BP Saturne–Encelade, (ii) freinage convexe (LCvx/SCvx) avec certificat, (iii) traitement de la falaise par t_f libre, (iv) MC sous les scénarios de navigation de l'ESA. Phrase prudente : « à notre connaissance, aucune chaîne séquentielle à freinage convexe depuis une orbite halo/NRHO ».
2. Falaise (critère 2 du cycle) : indice indirect que **t_f libre absorbe l'erreur d'horaire** : sous σ = 3 min d'erreur d'injection, le guidage polaire laisse glisser Δt (σ = 2,47 min, tableau 3) et garde l'atterrissage à ~20 m. Mais c'est aussi le cas polaire qui a la plus grosse queue de corrections (σ ΣΔv_k = 53,3 m/s contre 13–25), sur la branche à arc long : la sensibilité à l'horaire se concentre exactement là où l'optimum est. [SUPPOSÉ] analogue de notre falaise : à mesurer chez nous à −60 / +60 s avec t_f libre.
3. Le saut de branche (Δt 25,7 → 58,3 min entre i = 80° et 90°) avertit qu'une recherche 1-D de t_lead peut avoir plusieurs minima locaux : faire le balayage sur une grille large avant la recherche dorée.
4. MC (critère 3) : gabarit de dispersions publié et réutilisable (σ instant 3 min, 10 km, 5 m/s, 5 %, 3°, 100 tirages) pour comparer aux scénarios ESA A/B.
5. Q31 : pas résolue (texte de Miceli inaccessible), mais **cadrée** : d'après l'abstract IAF et le README LaTOM, c'est un projet de recherche MAE2 (étudiants), centré sur l'ascension, en 2-D, en NLP (Dymos/IPOPT/SNOPT), avec une partie sol → NRHO présentée comme « simulation » préliminaire ; le code public ne contient aucune descente depuis une NRHO. La chaîne NRHO → sol convexe d'Aug ne le recouvre donc pas [SUPPOSÉ : abstract + README seulement] ; il faut quand même le citer et demander le PDF à S. Lizy-Destrez.
