# Gabarit de la section « Results » (papier IAC 2027) et de l'abstract v1.8

Reviewer, nuit du 21 nov. 2026, cycle 1. Gabarit écrit à 02:26 Paris, **avant toute lecture des résultats du confirmatoire**. Il part de `2026-11-20/cycle3/reviewer/ABSTRACT_IAC_v1_7.md`.

## Règles d'emploi, pour éviter le récit a posteriori

1. On choisit **une** variante par axe : L2, P3, H2, (b) et (c). On ne remplit que les crochets `[ ]`.
   - Toute phrase ajoutée hors du gabarit est marquée *post hoc (exploratory)* dans le papier, et *[post hoc]* dans le journal.
2. Ce qu'on n'a pas le droit de faire :
   - aucune exclusion de tirage ;
   - aucun tirage refait ;
   - aucun autre seuil ;
   - aucun « presque » (« only one failure, just below 10 m »), sauf la description factuelle de la trace prévue en R.4.
3. Si H1 est rejetée, le titre et la première phrase de l'abstract ne changent pas ; seule la phrase de fiabilité change. On ne présente pas de remède nouveau comme résultat de cette campagne.
4. Les chiffres viennent de `stats_conf.py` **et** de `chk_conf.py`. S'ils divergent, le gabarit n'est pas rempli avant d'avoir trouvé la cause (amendement v2c C6).
5. Vocabulaire interdit : « guarantee », « proves », « first », « certified ». Vocabulaire imposé : « pre-registered », « one-sided 90 % Clopper–Pearson lower bound », « under a navigation-frame-fixed 100 µg accelerometer bias ».

Notations : celles de la ROADMAP. Les deux symboles nouveaux sont $k_f$, le nombre d'échecs du critère principal, et $\underline p_{90}$, la borne CP unilatérale à 90 % (voir `AUDIT_PREREG_21.md`).

---

## R. Section « Results », texte EN à remplir

### R.1 Campaign (identique pour toutes les issues)

> The confirmatory campaign was pre-registered (plan v2 and amendments v2a–v2c, hashed before the first run). It comprised three blocks:
> - [390] NRHO-L2 runs with the compensated chain A″ (seeds 1100–1489);
> - a paired uncompensated arm A on the first [100] seeds;
> - [230] Halo-P3 runs with A″ (seeds 1500–1729).
>
> The thrust deficit δ followed a stratified uniform law on [−2, +2] %, from a fixed table (SHA-256 `d0b76ac6…`). The accelerometer bias was drawn from N(0, (100 µg)²), constant in the navigation frame and modelled consistently by the filter.
>
> A run succeeds when four conditions hold: touchdown with |v_z| ≤ 1.5 m/s and v_h ≤ 0.5 m/s, propellant ≤ 274 kg, h_min > 10 m, and map-frame horizontal error < 100 m. The safety net counts as success; its rate is reported.
>
> [n_L2] / [n_A] / [n_P3] contiguous runs were completed by [heure] (hard stop 06:35). No run was repeated or excluded.

*Si n < nominal : « The hard stop truncated block [X] at n = [ ] ; decisions use the pre-registered rule $\underline p_{90}\ge 0.990$ on the contiguous runs (amendment v2c C1). »*

### R.2 Primary hypothesis H1 (L2). Choisir UNE variante

- **L2-0 ($k_f$ = 0, n = 390). H1 accepted.**
  > All 390 L2 runs met the success criterion. The one-sided 90 % Clopper–Pearson lower bound on reliability is 99.41 %, so H1 (≥ 99.0 %) is accepted.
- **L2-1 ($k_f$ = 1, n = 390). H1 accepted, at the limit.**
  > 389 of 390 L2 runs met the criterion (lower bound 99.01 %), so H1 (≥ 99.0 %, at most one failure) is accepted. The single failure (seed [ ], δ = [ ] %, stratum [D/B]) is described in R.4.
  - Ne pas écrire « H1 comfortably accepted ». La borne est à 0,01 point du seuil.
- **L2-≥2 ($k_f$ ≥ 2, n = 390). H1 rejected.**
  > [n−k_f] of 390 L2 runs met the criterion. The lower bound is [ ] %, below the pre-registered 99.0 %, so H1 is **not** accepted. The [k_f] failures are listed in R.4: [k_D] lie in the deficit stratum (δ ≥ 0.5 %) and [k_B] outside it.
  - Optionnel, seulement si c'est vrai : « All failures occurred at δ ≥ [ ] %. » Cette phrase est descriptive, ce n'est pas une nouvelle hypothèse.
- **L2-F (futilité : $k_f$ ≥ 3 sur 1100–1199).**
  > The pre-registered futility rule (≥ 3 failures among the first 100 L2 runs) stopped the L2 block at n = [ ], with [k_f] failures (lower bound [ ] %). H1 is rejected. The paired arm and the P3 block ran to completion.
- **L2-T (n < 390 à cause de l'arrêt dur ou d'une erreur).** Appliquer la règle v2c C1, sans exception :
  - H1 est acceptée seulement avec $k_f$ = 0 et n ≥ 230, ou avec $k_f$ = 1 et n ≥ 388 ;
  - sinon : « H1 could not be accepted on the [n] completed runs (lower bound [ ] %). »

**Prévision déclarée, à rapporter quelle que soit l'issue :**
> The pre-registered forecast was P(k_f ≤ 1) ≈ 0.6 [0.4, 0.8] (addendum, before any run).

### R.3 H1′ (P3). Choisir UNE variante

- **P3-0 (230/230). H1′ accepted.**
  > All 230 Halo-P3 runs succeeded (lower bound 99.00 %); H1′ is accepted.
- **P3-≥1. H1′ rejected.**
  > [230−k] of 230 P3 runs succeeded (lower bound [ ] %); H1′ (zero failures) is not accepted. Failures: R.4.
- **P3-T (n < 230).**
  > The P3 block was truncated at n = [ ]; H1′ is not decidable and the bound is [ ] %.

Réserve à écrire dans toutes les variantes : « β* was allocated on the L2 nominal and reused for P3 (as on 17 Nov.). »

### R.4 Failure traces (si $k_f$ ≥ 1, dans un bloc quelconque)

Tableau obligatoire, une ligne par échec, sans tri ni commentaire causal :

| Bloc | Graine | δ (%) | Strate | Condition violée (contact / $h_{\min}$ / $r_h$ carte / exception) | $h_{\min}$ (m) | $r_h$ carte (m) | Filet | $\hat\delta_{\text{final}}$ | Ergols (kg) |
|---|---|---|---|---|---|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

Phrase de cause : « [cause] » **seulement** si un test causal déclaré la soutient. Sinon : « The cause has not been established in this campaign. »

### R.5 H2 (A″ contre A, appariés, 1100–1199)

> Over [100] paired seeds, [b] runs succeeded with A″ only and [c] with A only (exact one-sided McNemar p = [ ]). The success-rate difference is [ ] (90 % Newcombe paired CI [ ; ]). By stratum, A failed [ ] times in D and [ ] in B; A″ failed [ ] and [ ].

- Prévision : A ≈ 35 échecs ; p < 1e-8 (v2 §6).
- **Si p ≥ 0,05**, écrire : « H2 (secondary) is not supported at this sample size. »
- **Ergols** : « Paired propellant difference A″ − A: [ ] kg [90 % CI ; ] (pairs with touchdown in both arms, n = [ ]); near nominal (|δ| ≤ 0.5 %): [ ] kg [ ; ]. »

### R.6 Co-critères (descriptifs, seuils déclarés avant la campagne)

| | Co-critère | Seuil déclaré | L2 | P3 | A | Tenu ? |
|---|---|---|---|---|---|---|
| (a) | Site vrai (contact, `td.rh` < 100, $h_{\min}$ > 10) | aucun ; ≈ 95 % attendu | [k/n, IC90] | [ ] | [ ] | — |
| (b) | $h_{\min}$ ≥ 20 m | ≥ 99 % ; **prévu non tenu**, 95–97 % (addendum) | [ ] ; min [ ] ; 1er centile [ ] | [ ] | [ ] | [oui/non] |
| (c) | Filet | ≤ 2 % sur A″ | [k/n, IC90] | [ ] | [ ] | [oui/non] |
| (d) | Crash | 0 | [ ] | [ ] | [ ] | [oui/non] |
| (e) | `n_exe_gap` > 0 ; replis a/b/c | comptés | [ ] | [ ] | [ ] | — |
| (f) | $\lvert\hat\delta_{\text{final}}-\delta\rvert$ médiane / max / Spearman | — | [ ] | [ ] | n/a | — |
| (g) | Pente ergols / δ | — | [ ] kg/% | [ ] | n/a | — |
| (h) | `tov.nb` > 0 | listés | [ ] | [ ] | [ ] | — |
| (i) | Par strate D / B / N : k/n, $\underline p_{90}$ | D 146/146 → 98,44 % | [ ] | [ ] | [ ] | — |

Phrases imposées pour (b) :
- **(b) non tenu** : « The pre-registered secondary margin (h_min ≥ 20 m in ≥ 99 % of runs) was not met ([ ] %), as forecast; shortfalls concentrate in stratum [ ]. »
- **(b) tenu** : « …was met ([ ] %), contrary to our forecast. »

### R.7 Portée (identique pour toutes les issues)

> These results hold under an accelerometer bias constant in the navigation frame, of the 100 µg class and consistent with the filter. This error model is that of a stabilised-platform IMU such as Apollo's PGNCS [Holley et al. 1976, TN D-8227], not that of a modern strapdown unit, whose bias, scale factor and misalignment are fixed in the sensor (body) frame [Bishop et al. 2016, eq. 22; Ward et al. 2024, eq. 4]. A body-fixed bias along the thrust axis is not covered: exploratory runs gave 4/20 successes at 300 µg against 18/20 for the same bias fixed in the site frame. A thrust-axis scale-factor error is indistinguishable from δ in our estimator and was not simulated. Terrain relief and T/W were not varied.

*[Ajout du 21 nov., 02:36, avant les résultats, après la critique Terrain : il précise la portée et ne change aucun critère.]*

---

## A. Abstract v1.8. Seul le dernier paragraphe change selon l'issue

Paragraphes 1 à 5 : ceux de la v1.7, sans changement (EN et FR).

Le paragraphe 5 garde « 4 of 20 … against 18 of 20 » et le marque comme exploratoire : en EN « (exploratory) », en FR « (exploratoire) ».

### Paragraphe 6, EN. Choisir UNE variante

- **L2-0 ou L2-1, avec P3-0 :**
  > A pre-registered Monte Carlo campaign assessed the chain under a navigation-frame-fixed (stabilised-platform-like) 100 µg accelerometer bias and a thrust deficit stratified over [−2, +2] %. [390−k_f] of 390 NRHO-L2 runs and 230 of 230 halo runs met the landing criterion. The one-sided 90 % Clopper–Pearson lower bounds are [99.41/99.01] % and 99.00 %. A paired uncompensated arm failed [ ] of 100 runs (exact McNemar p = [ ]).
- **L2-0 ou L2-1, avec P3-≥1 :**
  > … [390−k_f]/390 NRHO-L2 runs (lower bound [ ] %) met the criterion, meeting the pre-registered 99 % target. Halo runs gave [ ]/230 ([ ] %), below their zero-failure target. …
- **L2-≥2 ou L2-F :**
  > A pre-registered Monte Carlo campaign … gave [n−k_f]/[n] NRHO-L2 successes. Its one-sided 90 % lower bound is [ ] %, below the pre-registered 99 % target. Failures concentrate at [deficits above [ ] % / description factuelle]. Halo runs gave [ ]/230. The uncompensated arm failed [ ] of 100 paired runs (p = [ ]).
  - Cas futilité : « … was stopped by its pre-registered futility rule after [n] runs ([k_f] failures). »
- **L2-T :** comme la variante qui s'applique, avec « [n] of a planned 390 runs (hard stop) ».

### Paragraphe 6, FR. Même variante que l'EN

- **L2-0/1 + P3-0 :**
  > Une campagne Monte Carlo pré-enregistrée évalue la chaîne sous un biais d'accéléromètre de 100 µg fixe dans le repère de navigation, avec un déficit de poussée stratifié sur [−2 ; +2] %. [390−k_f] tirages sur 390 en NRHO L2 et 230 sur 230 en halo satisfont le critère d'atterrissage. Les bornes de Clopper–Pearson unilatérales à 90 % valent [99,41/99,01] % et 99,00 %. Le bras non compensé apparié échoue [ ] fois sur 100 (McNemar exact p = [ ]).
- **L2-0/1 + P3-≥1 :**
  > … [ ]/390 en L2 (borne [ ] %), ce qui atteint l'objectif pré-enregistré de 99 %. En halo, [ ]/230 ([ ] %), sous l'objectif de zéro échec. …
- **L2-≥2 / F :**
  > … [ ]/[ ] succès en NRHO L2. La borne unilatérale à 90 % vaut [ ] %, sous l'objectif pré-enregistré de 99 %. Les échecs se concentrent [description factuelle]. En halo, [ ]/230. Le bras non compensé échoue [ ] fois sur 100 tirages appariés (p = [ ]).

### Contrôle avant d'envoyer l'abstract

- [ ] Les chiffres correspondent à `stats_conf.py` **et** à `chk_conf.py`.
- [ ] La variante choisie correspond à la règle v2c C1.
- [ ] La prévision (≈ 0,6) et l'issue de (b) sont citées dans le papier, pas forcément dans l'abstract.
- [ ] Aucune phrase hors gabarit ; à défaut, elle est marquée *post hoc*.
- [ ] La portée sur l'IMU figure dans l'abstract : « under a navigation-frame 100 µg accelerometer bias ».
