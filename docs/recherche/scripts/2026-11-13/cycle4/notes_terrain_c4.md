# Terrain, cycle 4 (13 nov. 2026, 04:02–04:20) — notes brutes

## Sources consultées (points précis, aucun papier lu en entier)
- Orbilander, rapport de concept de mission (PMCS 2020), NTRS 20205008712, texte intégral NTRS `orbilander/o.txt` (grep ciblé) :
  - §3.7 (l. 2724-2745) : ellipse sûre 5 × 5 km ; DOI à l'apoapse vers un périapse de 5 km ; TRN image-vers-MNT pendant la descente, correction de ciblage intégrée à la PDI près du périapse ; 258 m/s + 100 kg pour TRN/HDA ; TRN amène à < 0,5 km ; image-MNT jusqu'à ~500 m ; porte de décision à 250 m.
  - Orbite scientifique (Exhibit 3-16, l. 3274-3279) : périapse 19,8-64,3 km, apoapse 1000-1110 km, période 12,1 h ; halo L1 de période 3 (CR3BP Saturne-Encelade, §3.13 / l. 3085-3109).
  - Ops (l. 3334-3344) : maintien d'orbite par navigation autonome toutes les 12 h ; « DOI à l'apoapse, freinage propulsé de 20 min au périapse » ; couverture DSN 34 m continue pendant l'atterrissage.
  - ΔV (Exhibit 3-15) : atterrissage 250 + 7,5 m/s.
  - Annexe B (l. 7455-7462) : positions aux apsides à ~2,5 km du nominal en maintien d'orbite optimal.
- Berry et al. 2020 (AAS 20-088, NTRS 20200000774, déjà au registre) : départ ~1 km du centre, ~4 h jusqu'à Checkpoint (125 m), Matchpoint à 50 m ; Tables 4-6 : dispersions après départ 4,7/3,3-8,1/19-20 m (3σ) ; avant Checkpoint 10-13/42-50/3-4 m ; au contact 5,7-8,1 m (3σ) ; exigence initiale 25 m.
- Hayabusa2 : dossiers de presse JAXA 8 nov. 2018 (TD1-R3 : position d'attente 20 km, marqueur à 15,4 m du centre de L08-B) et 5 mars 2019 (TD1 : GCP-NAV jusqu'au stationnaire de 45 m, puis autonome ; ~1 m d'écart, cercle de 3 m ; départ retardé de ~5 h après un écart de position au point Gate 1).
- Philae : sci.esa.int (séparation ~22,5 km du centre, ~7 h, zone de « quelques centaines de mètres », quelques jours en orbite de pré-largage pour vérifier l'état) ; Muñoz et al. ISSFD 2015 (via journal du 11 nov. : 118 m d'écart, OD 76 m).
- Chang'e-3 : Universe Today (orbite 15 km de périsélène le 10 déc. 2013, PDI à ~15 km le 14, ~12 min) ; AGU FM 2017 P13A-2553 (radio + VLBI, reconstruction < 100 m, point final à < 50 m de la position LRO). Preuve faible.
- Mars 2020 (descente directe depuis l'hyperbole, sans orbite) : NTRS 20240015538 (1,7 km du point prévu, ellipse 7,5 × 5,2 km) ; NTRS 20230007014 (TRN : exigence 60 m sur la cible choisie).
- Europa Lander : NTRS 20210008853 (McElrath, Lo, Russell, Restrepo 2018, résumé : orbites de Lissajous de mise en attente, variétés instables → trajectoires d'atterrissage balistiques) ; NTRS 20230005648 (McElrath, Kennedy, Vaquero, résumé : interface navigation sol / DDL à bord) ; IAC-18 A7.2.4 (Zimmer, résumé : caméra + lidar contre carte Clipper après largage de l'étage de désorbitation) ; Sell IPPW 2018 (précision 100 m, « DTE tones only » en DDL). Aucun chiffre d'OD avant freinage.
- ESA L4 : rapport du comité (WebFetch) §4.3.1.1 (orbiteur relais pendant la phase d'atterrissage), §5.1.2 (orbiteur reste en NRHO), §4.3.2.2 (« quelques kilomètres » d'une fracture active ; site après reconnaissance), §4.3.2.1 (chute libre finale, HDA autonome) ; aucun délai chiffré. Appel d'offres 1-13230 (tenderdetail.com) : deux scénarios de navigation « vision » et « inertiel + mesures du lien RF avec l'orbiteur, sans vision », modèles de performance simplifiés, précision 1 km TBC. EPSC2026-499 : 600 kg pour le lander, caméra « Descent + High resolution imager », rien sur la navigation. astronomy.com (Helbert) : HDA autonome, l'orbiteur ne relaie plus après sa mise au rebut.
- Actu : NASA, 23 oct. 2026 (mise à jour le 26) : Orion et les landers HLS ne se rejoignent plus en NRHO (Starship : orbite terrestre puis LLO ; Blue Moon : orbite polaire elliptique).

## Bloqués
- WebFetch sur ntrs.nasa.gov/citations/20210008853 : permission non accordée (l'API JSON via curl marche).
- curl : iafastro.directory, jpl.nasa.gov, issfd.org, europeanspaceflight.com → proxy 403.
