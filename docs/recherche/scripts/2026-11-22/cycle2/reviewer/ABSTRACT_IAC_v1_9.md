# Abstract IAC 2027, v1.9 (Reviewer, 22 nov. 2026, cycle 2, 03:35 Paris)

Version écrite **avant** le résultat du confirmatoire v3. Les emplacements ⟨CONF:…⟩ se remplissent **mécaniquement** à partir de `cycle1/reviewer/GABARIT_RESULTATS_v3.md` (sha `aeaca87b…`) :
- §1 du gabarit : règle de lecture ;
- slots S1–S5 et la table « Centre de l'abstract ».

Aucun autre mot ne change. Sources des chiffres hors ⟨CONF⟩ :
- ROADMAP (« Où on en est ») ;
- `scripts/2026-11-21/confirmatoire/RESULTATS_L2A.md` ;
- `cycle1/experimentateur/CHIFFRES_CLES.md`, pour le seuil de 0,55–0,7 %.

Corrections intégrées depuis la v1.8 :
- seuil du déficit sans remède : « 0.55–0.7 % » (Expérimentateur, E-a) ;
- « before terrain-relative navigation » retiré, car Q95 le contredit ;
- T/W (rapport poussée/poids) de 1,47 explicité.

Environ 300 mots en EN, hors titre.

## EN

**Sequential convex guidance from libration-point orbits to Enceladus' south pole, with navigation in the loop and thrust-deficit compensation**

We present an orbit-to-ground guidance chain for a 3-t, 500-N lander (thrust-to-weight ratio 1.47), descending from the Boone libration-point orbits of the Saturn–Enceladus restricted three-body problem to the south polar terrain. Successive convexification re-solves the braking problem at each navigation update. A 12-state extended Kalman filter closes the loop, with map-bias states and terrain-relative navigation.

A reserve on thrust authority protects re-plans; this adapts stochastic throttle margins (Ridderhof and Tsiotras) to replanning. Without compensation, braking tolerates only 0.55–0.7 % of unmodelled thrust deficit, because the deficit silently consumes the reserve kept for navigation updates. An accelerometer-based thrust-efficiency estimate enters the authority bound and the commanded thrust.

The chain tolerates a 100 µg accelerometer bias that is constant in the navigation frame and modelled by the filter, as on a stabilised platform. A bias fixed along the thrust axis is not covered (exploratory: 4/20 against 18/20 successes at 300 µg).

A pre-registered Monte Carlo campaign with this compensation stopped for futility (99/102 NRHO-L2 runs; one-sided 90 % Clopper–Pearson lower bound 93.6 %). Against a paired uncompensated arm, compensation reduced failures from 32 to 3 in 100 runs (exact McNemar p = 1.5 × 10⁻⁸). All failures followed a safety-net activation, traced to accelerometer-bias leakage into the efficiency estimate.

⟨CONF:S1⟩ ⟨CONF:S2⟩ ⟨CONF:S3⟩ ⟨CONF:S4⟩

## Règles de remplissage

- **Ordre.** Le paragraphe 4 de cette version **est** le slot S5 du gabarit, déjà rempli (chiffres du 21). Il est placé avant le résultat v3 pour l'ordre chronologique : on ne le répète pas.
- **S1–S4** : copier mot pour mot la variante choisie par la règle du §1 du gabarit.
  - Si H1 est rejetée, S4 « non significatif » ou futilité : le paragraphe 5 se réduit à S1 + S2 + S3, et le centre reste H2 du 21 (table « Centre de l'abstract »).
- **Mention exploratoire.** Si le mini-pilote `htrn=5` déclenche la restriction (`PREVISIONS_HTRN5.md`, cas 1), ajouter au paragraphe 3 : « Terrain-relative navigation starts at 30 km; a 5 km start degraded the chain in exploratory runs. » Sinon, rien.
- **Contrôle final.**
  - `grep -inE "first|guarantee|proves|certif"` doit être vide.
  - Compter les mots : 330 au maximum.
  - Le « traced to » du paragraphe 4 est un diagnostic **post hoc** sur graines vues, vérifié dans ces graines (journal du 21, cycle 3). S'il gêne la sélection IAC, le remplacer par « which post-hoc replays attribute to… ».
