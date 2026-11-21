# Results et abstract v1.8, rempli avec la branche « L2-F » (futilité) du gabarit

Reviewer, 21 nov. 2026, cycle 2, 03:15 Paris.

- Gabarit appliqué : `GABARIT_RESULTATS_ABSTRACT_v1_8.md`, sha `11e8a16c…`.
- Chiffres : `res_L2A/STATS_L2A.txt` et `CHK_L2A.txt`. Je les ai recalculés à 03:09 avec `chk_conf.py` (sha `b954e5d9…`) [VÉRIFIÉ : sorties identiques].
- Le bloc P3 n'est pas encore connu : ses cases restent vides `[ ]`.
- Tout ce qui sort du gabarit est marqué *[post hoc]*.

Une précision de vocabulaire, imposée par les définitions et non par une interprétation : « crash » est ici le nom d'une **catégorie**, « pose hors des limites de vitesse ». Les 3 échecs sont des poses à 1,6–3,2 m/s, pas des impacts. Le papier écrit donc **« touchdown outside the velocity limits »**, et définit le mot « crash » s'il l'emploie.

## R.1 Campaign

> The confirmatory campaign was pre-registered (plan v2 and amendments v2a–v2c, hashed before the first run). It comprised three blocks:
> - 390 planned NRHO-L2 runs with the compensated chain A″ (seeds 1100–1489);
> - a paired uncompensated arm A on the first 100 seeds;
> - 230 Halo-P3 runs with A″ (seeds 1500–1729).
>
> The thrust deficit δ followed a stratified uniform law on [−2, +2] %, from a fixed table (SHA-256 `d0b76ac6…`). The accelerometer bias was drawn from N(0, (100 µg)²), constant in the navigation frame (stabilised-platform-like) and modelled consistently by the filter.
>
> A run succeeds when four conditions hold: touchdown with |v_z| ≤ 1.5 m/s and v_h ≤ 0.5 m/s, propellant ≤ 274 kg, h_min > 10 m, and map-frame horizontal error < 100 m. The safety net counts as success.
>
> 102 L2, 100 A and [ ] P3 contiguous runs were completed. No run was repeated or excluded.

## R.2 H1 (L2), variante L2-F

> The pre-registered futility rule (≥ 3 failures among the first 100 L2 runs) stopped the L2 block at n = 102, with 3 failures (99/102; one-sided 90 % Clopper–Pearson lower bound 93.6 %). **H1 (reliability ≥ 99 %) is rejected.** The paired arm ran to completion; the P3 block [ran to completion / was stopped at n = [ ]].
>
> The pre-registered forecast was P(k_f ≤ 1) ≈ 0.6 [0.4, 0.8]; it was wrong.

## R.3 H1′ (P3) : [en attente, ne pas remplir avant la fin du bloc]

## R.4 Traces des échecs (L2)

| Bloc | Graine | δ (%) | Strate | Condition violée | $h_{\min}$ (m) | $r_h$ carte (m) | Filet | $\hat\delta_{\text{final}}$ (%) | Ergols (kg) |
|---|---|---|---|---|---|---|---|---|---|
| L2 | 1129 | +1,47 | D | contact : $\lvert v_z\rvert$ 3,24 ; $v_h$ 0,88 | 379,8 | 94,9 | oui, nœud 38, h 380 m, $v_h$ 6,3 m/s | 1,393 | 219,4 |
| L2 | 1169 | +1,41 | D | contact : $\lvert v_z\rvert$ 2,17 ; $v_h$ 1,28 | 403,5 | 140,8 | oui, h 404 m, $v_h$ 6,4 m/s | 1,422 | 216,1 |
| L2 | 1173 | −1,12 | B | contact : $\lvert v_z\rvert$ 1,56 ; $v_h$ 2,36 | 398,3 | 204,1 | oui, h 398 m, $v_h$ 6,8 m/s | −1,124 | 217,2 |

Le champ `hmin_cont_m` de ces tirages vaut l'altitude au déclenchement du filet.

> All three failures followed a safety-net activation at node 38 and ended in a touchdown outside the velocity limits. One of them occurred under over-thrust (δ = −1.12 %). The cause has not been established in this campaign.

## R.5 H2 (A″ contre A, appariés, 1100–1199)

> Over 100 paired seeds, 30 runs succeeded with A″ only and 1 with A only (exact one-sided McNemar p = 1.5 × 10⁻⁸). H2 is supported. The success-rate difference is +0.29 (90 % Newcombe paired CI [+0.21, +0.37]).
>
> By stratum, A failed 32 times in D (δ ≥ 0.5 %; 7/39 successes) and 0 times in B; A″ failed 2 and 1 times.
>
> Paired propellant difference A″ − A: −1.93 kg [90 % CI −3.52, −0.33] over the 67 pairs with touchdown in both arms. Near nominal (|δ| ≤ 0.5 %, n = 29): −0.41 kg [−1.95, +1.12].

- L'écart d'ergols n'est calculé que sur les paires où les deux bras ont touché le sol : c'est une sélection.
- Les prévisions du plan étaient A ≈ 35 échecs (32 observés) et p < 1e-8 (1,5e-8 observé, donc à la lettre au-dessus du seuil prévu).

## R.6 Co-critères

| | Co-critère | Seuil déclaré | L2 (A″, n = 102) | A (n = 100) | P3 | Tenu ? (L2) |
|---|---|---|---|---|---|---|
| (a) | Site vrai | aucun | 93/102 = 91,2 % [85,1 ; 95,3] | 64/100 | [ ] | — |
| (b) | $h_{\min}$ ≥ 20 m | ≥ 99 % | 102/102 ; min 23,3 ; 1er centile 24,4 | 97/100 | [ ] | **oui**, contre la prévision |
| (c) | Filet | ≤ 2 % | 9/102 = 8,8 % [4,7 ; 14,9] | 40/100 | [ ] | **non** |
| (d) | « Crash » au sens de la définition | 0 | 3 | 32 | [ ] | **non** |
| (e) | `n_exe_gap` > 0 ; replis a/b/c | comptés | 0 ; (5, 0, 0) | 0 ; (4, 0, 0) | [ ] | — |
| (f) | $\lvert\hat\delta_{\text{final}}-\delta\rvert$ : médiane / max / Spearman | — | 0,031 % / 0,087 % / 0,01 | n/a | [ ] | — |
| (g) | Pente des ergols en fonction de δ | — | −0,03 kg/% (r = −0,005) | n/a | [ ] | — |
| (h) | `tov.nb` > 0 | listés | 11 tirages, dépassement ≤ 1,8 % | 38 | [ ] | — |
| (i) | Strates D / B / N | D 146/146 → 98,44 % prévu | 38/40 (87,2 %) / 61/62 (93,9 %) / 30/30 (92,6 %) | 7/39 / 61/61 / 29/29 | [ ] | — |

> The pre-registered secondary margin (h_min ≥ 20 m in ≥ 99 % of runs) was met (102/102), contrary to our forecast. The safety-net rate (8.8 %) exceeded its declared 2 % threshold.

## R.7 Portée : texte du gabarit, sans changement

## Abstract v1.8, paragraphe 6 (variante L2-F)

**EN.**
> A pre-registered Monte Carlo campaign assessed the chain under a navigation-frame-fixed (stabilised-platform-like) 100 µg accelerometer bias and a thrust deficit stratified over [−2, +2] %. Its NRHO-L2 block was stopped by its pre-registered futility rule after 102 runs (3 failures; one-sided 90 % lower bound 93.6 %), so the 99 % reliability target was not demonstrated. Against a paired uncompensated arm, thrust-deficit compensation reduced failures from 32 to 3 in 100 runs (exact McNemar p = 1.5 × 10⁻⁸); in the deficit stratum, success rose from 7/39 to 37/39. Halo runs gave [ ]/[ ].

**FR.**
> Une campagne Monte Carlo pré-enregistrée évalue la chaîne sous un biais d'accéléromètre de 100 µg fixe dans le repère de navigation (comme sur une plateforme stabilisée), avec un déficit de poussée stratifié sur [−2 ; +2] %. Son bloc NRHO L2 a été arrêté par sa règle de futilité pré-enregistrée après 102 tirages : 3 échecs, borne unilatérale à 90 % de 93,6 %. L'objectif de fiabilité de 99 % n'est donc pas démontré. Face à un bras non compensé apparié, la compensation du déficit fait passer les échecs de 32 à 3 sur 100 tirages (McNemar exact p = 1,5 × 10⁻⁸) ; dans la strate de déficit, les succès passent de 7/39 à 37/39. En halo, [ ]/[ ].

- La strate D est comptée sur les 39 paires appariées : A″ y échoue 2 fois, d'où 37/39 [VÉRIFIÉ : `CHK_L2A.txt`, « strate D : 39 paires ; echecs A'' 2 ; echecs A 32 »].
- « 32 contre 3 » porte sur les **mêmes** 100 graines appariées (1100–1199), puisque les 3 échecs d'A″ y sont tous. A″ compte 67 + 30 = 97 succès, A en compte 67 + 1 = 68 [VÉRIFIÉ : `CHK_L2A.txt`].

## Ce qui reste publiable pour l'IAC

1. **H2, confirmatoire secondaire et pré-enregistrée : oui.** A″ réduit fortement les échecs sous déficit de poussée : +0,29 [0,21 ; 0,37] en appariés, p = 1,5e-8. C'est le résultat principal qui survit.
2. **« ≥ 99 % » : non.** La seule phrase de fiabilité autorisée est « 99/102, borne 93,6 %, objectif non démontré ».
3. **La couverture P25 mesurée et la limite d'IMU** (exploratoires du 20) restent publiables, comme exploratoires.
4. **Ce qu'on ne peut pas dire** :
   - « A″ is robust to ±2 % » : le remède ne protège pas contre la panne observée, qui survient aussi en sur-poussée et en strate B (1 échec et 4 filets en B, contre 0 échec et 2 filets pour A ; descriptif, n petit) ;
   - toute cause des 3 échecs avant un diagnostic déclaré.
5. Si P3 donne 230/230, on peut le rapporter comme H1′ acceptée. Il ne rachète pas H1, et l'abstract ne doit pas suggérer que P3 « compense » L2.
