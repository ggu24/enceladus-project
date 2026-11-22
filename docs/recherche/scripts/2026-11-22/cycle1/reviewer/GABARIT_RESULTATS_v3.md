# Gabarit des résultats du confirmatoire v3 (A‴) et du paragraphe 6 de l'abstract IAC (v1.9)

Reviewer, nuit du 22 nov. 2026, cycle 1. Écrit entre 02:24 et 02:27 (heure de Paris ; heure exacte du hachage dans `SHA_GABARIT_v3.txt`), **pendant le confirmatoire v3 (lancé à 02:18:53), sans avoir lu aucun de ses fichiers** (`CONF3_*.jsonl`, `progress.txt`, logs). Haché dans `SHA_GABARIT_v3.txt` ; l'heure du hachage y est notée.

Part de `scripts/2026-11-21/confirmatoire/GABARIT_RESULTATS_ABSTRACT_v1_8.md` (gabarit v1.8) et de sa version remplie `scripts/2026-11-21/cycle2/reviewer/RESULTATS_ABSTRACT_v1_8_REMPLI.md` (issue « futilité » du 21). Plan suivi : `scripts/2026-11-21/cycle4/reviewer/PLAN_CONFIRMATOIRE_A3P_v3.md` (sha `b6c4f31b…`) et l'amendement `scripts/2026-11-22/confirmatoire/AMENDEMENT_v3_LANCEMENT.md` (sha `a9f99936…`).

Sigles : IAC (International Astronautical Congress) ; CP (Clopper–Pearson) ; IC (intervalle de confiance) ; TRN (navigation relative au terrain) ; EKF (filtre de Kalman étendu) ; IMU (centrale inertielle) ; NRHO (orbite de halo quasi rectiligne).
Notations : A″ = chaîne compensée du 21 (`dhat=3 dhf=rls gb=1 hsub=1`) ; A‴ = A″ + `nurel=1e-3` (si le virtual control $\nu$ dépasse $10^{-3}$ après les itérations, la réserve $\beta_j$ de la replanification en cours est libérée) ; $k_f$ = nombre d'échecs du critère principal ; $\underline p_{90}(s,n)$ = borne CP unilatérale à 90 % pour $s$ succès sur $n$. Dans les sorties des scripts, `L2`/`P3` = A‴ et `A2` = A″.

## 0. Règles d'emploi

1. **Une variante par axe** (H1, H1′, H2′, (b), (c), (j)). On ne remplit que les crochets `[ ]`. Toute phrase hors gabarit est marquée *post hoc (exploratory)* dans le papier et *[post hoc]* dans le journal.
2. **Interdits** : exclure un tirage, refaire un tirage, changer un seuil, « presque » (« only one failure, just below… »). Vocabulaire interdit (EN et FR) : « first » / « premier », « guarantee(s) » / « garantit », « proves » / « prouve », « certified » / « certifié ». Vocabulaire imposé : « pre-registered », « one-sided 90 % Clopper–Pearson lower bound », « under a navigation-frame-fixed (stabilised-platform-like) 100 µg accelerometer bias ».
3. **Trois sources de chiffres** : `stats_conf3.py`, `chk_conf3.py` et `cycle1/reviewer/recalc_v3_rev.py` (Reviewer, indépendant, haché avec ce gabarit). Si deux d'entre elles divergent sur un nombre du gabarit, on ne remplit pas avant d'avoir la cause.
   - **Attention aux libellés hérités** : dans `stats_conf3.py`, les lignes « strate … échecs A'' / échecs A » et « ergols A'' − A » se lisent « échecs A‴ / échecs A″ » et « ergols A‴ − A″ ». Dans `chk_conf3.py`, « A'' seul / A seul » se lit « A‴ seul / A″ seul ». Ne pas recopier les libellés dans le papier.
   - Doublons : le **premier** enregistrement fait foi (`chk_conf3.py`, `recalc_v3_rev.py`) ; `stats_conf3.py` garde le dernier. En cas de doublon, on prend `chk_conf3.py`.
4. **$H_{\text{stop}}$ = 06:35.** Si le run n'est pas fini à 06:35, le n analysé est celui des blocs terminés à 06:35 selon `progress.txt` (`recalc_v3_rev.py hstop=06:35:00 prog=…`), pas celui du fichier au moment de l'analyse.
5. **Deux campagnes, pas de cumul.** Le confirmatoire du 21 (A″, H1 rejetée) est cité **au même niveau** que celui-ci. On ne cumule ni les tirages du 21 (1100–1201, 1500–1729), ni le pré-pilote (2860–2899), ni le pilote (2800–2859) avec 3100–3729.
6. **Antériorité du remède** : `nurel` a été conçu **après** le premier confirmatoire, sur ses graines en échec, puis testé sur graines neuves (pré-pilote 40, pilote 60), puis soumis à ce confirmatoire. Cette phrase est obligatoire dans le papier (R.1), quelle que soit l'issue.
7. Si H1 est rejetée, le titre et la première phrase de l'abstract ne changent pas, et aucun remède nouveau n'est présenté comme résultat.

## 1. Règle de lecture des issues (à appliquer mécaniquement)

| Axe | Règle pré-enregistrée (plan v3 §3) | Lecture |
|---|---|---|
| H1 (L2, A‴, 3100–3489) | $\underline p_{90}(n-k_f,n)\ge 0{,}990$ sur les n tirages contigus | n = 390 : acceptée ssi $k_f\le1$ (bornes 99,41 % à $k_f$ = 0 ; 99,01 % à $k_f$ = 1 ; 98,64 % à $k_f$ = 2). n < 390 : acceptée ssi ($k_f$ = 0 et n ≥ 230) ou ($k_f$ = 1 et n ≥ 388) |
| Futilité | comptage unique à « L2 3190 fin » ; $k_f\ge3$ sur 3100–3199 ⇒ arrêt du processus 1 | H1 rejetée. Le bloc 3200–3209, déjà lancé quand le comptage est fait, se termine et est **rapporté** (n = 110), sans changer la décision (borne ≤ 94,0 % avec $k_f$ = 3) |
| H1′ (P3, A‴, 3500–3729) | même règle ; n = 230 ⇔ 0 échec | 230/230 : acceptée (borne 99,004 %). Un échec : rejetée (borne 98,32 %). n < 230 : rejetée (non démontrée) |
| H2′ (A‴ contre A″, 3100–3299) | McNemar exact unilatéral, seuil 0,05 | Avec 0 paire « A″ seul », p < 0,05 exige **au moins 5** paires « A‴ seul » ($0{,}5^5$ = 0,031 ; $0{,}5^4$ = 0,0625). Prévu : A″ 3–10 échecs sur 200 ⇒ H2′ peut ne pas être significatif **même si A‴ ne rate rien** |
| (c) filet | ≤ 2 % sur A‴, toutes strates, rapporté par strate | descriptif ; la comparaison des filets A‴/A″ n'est **pas** un test pré-enregistré : pas de p-valeur dans l'abstract |
| (j) | déclenchements de `nurel` ; $h_{\min}$ apparié A‴ − A″ (min, 1er centile) | sur les paires **sans filet** (définition de `stats_conf3.py`) : sur une paire à filet, $h_{\min}$ vaut ≈ 380 m (hauteur du filet) et la différence n'a pas de sens physique (vérifié sur le pilote réétiqueté : −350 m) ; les deux variantes sont imprimées par `recalc_v3_rev.py` |

Prévisions déclarées avant le run (à rapporter quelle que soit l'issue) : plan v3 §6 (Reviewer, avant le pilote) P(H1) ≈ 0,5 [0,3 ; 0,7], P(H1′) ≈ 0,35, A″ 3–10 échecs sur 200, P(H2′ : p < 0,05) ≈ 0,75, filet A‴ 0–2 %, $h_{\min}$ minimal d'A‴ 15–22 m, (b) tenu avec P ≈ 0,6 ; coordinateur (amendement) P(H1) ≈ 0,55, P(H1′) ≈ 0,4, A″ 4–8 échecs.
Note du Reviewer (22 nov., 02:26, avant le résultat) : avec A″ à 3–8 échecs sur 200 et A‴ à 0–1, P(p < 0,05) est plutôt ≈ 0,5–0,6 que 0,75 (seuil de 5 paires discordantes ci-dessus) ; la prévision du plan reste celle qui fait foi.

## R. Section « Results », texte EN à remplir

### R.1 Campaign (identique pour toutes les issues)

> A second confirmatory campaign was pre-registered (plan v3 and launch amendment, hashed before any run) to test chain A‴, which adds one rule to A″: when the virtual control exceeds 10⁻³ after the convex iterations, the thrust reserve β_j of the current replan is released. This rule was designed after the earlier confirmatory campaign (Section [ ]), on its failed seeds, and then checked on 100 fresh seeds (40 + 60, pilot pre-registered) before this campaign. The campaign comprised:
> - [390] NRHO-L2 runs with A‴ (seeds 3100–3489);
> - a paired arm with A″ on seeds 3100–3299 ([200] runs);
> - [230] Halo-P3 runs with A‴ (seeds 3500–3729).
>
> The thrust deficit δ followed a stratified uniform law on [−2, +2] % from a fixed table (SHA-256 `2bc3c7b5…`), with an honest mass flow (the flow follows the actual thrust). The accelerometer bias was drawn from N(0, (100 µg)²), constant in the navigation frame (stabilised-platform-like) and modelled consistently by the filter. Terrain-relative navigation was active below 30 km. The reserve profile β* was allocated on the L2 nominal and reused for P3.
>
> A run succeeds when touchdown occurs with |v_z| ≤ 1.5 m/s and v_h ≤ 0.5 m/s, propellant ≤ 274 kg, h_min > 10 m and map-frame horizontal error < 100 m (criterion unchanged since 17 Nov.). The safety net counts as success; its rate is reported.
>
> [n_L2] / [n_A″] / [n_P3] contiguous runs were completed by [heure] (hard stop 06:35). No run was repeated or excluded. The default behaviour of the code (without the new rule) was checked field by field against four runs of earlier campaigns before the launch.

*Si n < nominal : « The hard stop truncated block [X] at n = [ ]; decisions use the pre-registered rule $\underline p_{90}\ge 0.990$ on the contiguous runs. »*

### R.2 H1 (L2). Choisir UNE variante

- **L2-0 ($k_f$ = 0, n = 390). H1 accepted.**
  > All 390 L2 runs with A‴ met the success criterion. The one-sided 90 % Clopper–Pearson lower bound on reliability is 99.41 %, so H1 (≥ 99.0 %) is accepted under the stated scope (R.7).
- **L2-1 ($k_f$ = 1, n = 390). H1 accepted, at the limit.**
  > 389 of 390 L2 runs met the criterion (lower bound 99.01 %), so H1 (≥ 99.0 %, at most one failure) is accepted under the stated scope (R.7). The single failure (seed [ ], δ = [ ] %, stratum [D/B]) is described in R.4.
  - Ne pas écrire « comfortably ». La borne est à 0,01 point du seuil.
- **L2-≥2 ($k_f$ ≥ 2, n = 390). H1 rejected.**
  > [390−k_f] of 390 L2 runs met the criterion. The lower bound is [ ] %, below the pre-registered 99.0 %, so H1 is **not** accepted. The [k_f] failures are listed in R.4: [k_D] in the deficit stratum (δ ≥ 0.5 %), [k_B] outside it; [k_net] followed a safety-net activation.
- **L2-F (futilité).**
  > The pre-registered futility rule (≥ 3 failures among the initial 100 L2 runs) stopped the L2 block after [n] runs ([k_f] failures; lower bound [ ] %). H1 is rejected. The paired arm and the P3 block ran to completion.
- **L2-T (n < 390, arrêt dur ou erreur).**
  > H1 [is accepted / could not be accepted] on the [n] completed runs ([k_f] failures, lower bound [ ] %).

Phrase obligatoire dans toutes les variantes :
> The earlier confirmatory campaign (chain A″, 21 Nov.) rejected the same hypothesis (99/102 L2 runs, lower bound 93.6 %, futility stop; 224/230 P3 runs). The two campaigns are reported separately and are not pooled.

### R.3 H1′ (P3). Choisir UNE variante

- **P3-0 (230/230). H1′ accepted.**
  > All 230 Halo-P3 runs with A‴ succeeded (lower bound 99.00 %); H1′ is accepted. β* was allocated on the L2 nominal and reused for P3.
- **P3-≥1. H1′ rejected.**
  > [230−k] of 230 P3 runs succeeded (lower bound [ ] %); H1′ (zero failures) is not accepted. Failures: R.4. No P3-specific pilot preceded this block.
- **P3-T (n < 230).**
  > The P3 block was truncated at n = [ ] ([k] failures, lower bound [ ] %); H1′ is not demonstrated.

### R.4 Traces des échecs (tout bloc, si au moins un échec)

| Bloc | Graine | δ (%) | Strate | Condition violée (contact / $h_{\min}$ / $r_h$ carte / exception) | $h_{\min}$ (m) | $r_h$ carte (m) | Filet (nœud, h) | `nurel` déclenché (nœuds) | $\hat\delta_{\text{final}}$ | Ergols (kg) | Même graine sous A″ (bras apparié) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [succès / échec / hors bras] |

Phrase de cause : « [cause] » **seulement** si un test causal déclaré la soutient ; sinon : « The cause has not been established in this campaign. » Le mécanisme du 21 (fuite du biais d'IMU dans $\hat\delta$) ne peut pas être affirmé pour ces graines sans rejeu déclaré.

### R.5 H2′ (A‴ contre A″, appariés, 3100–3299). Choisir UNE variante

- **H2′-S (p < 0,05).**
  > Over [200] paired seeds, [b] runs succeeded with A‴ only and [c] with A″ only (exact one-sided McNemar p = [ ]); H2′ is supported. The success-rate difference is [ ] (90 % Newcombe paired CI [ ; ]).
- **H2′-NS (p ≥ 0,05, au moins une paire discordante).**
  > Over [200] paired seeds, [b] runs succeeded with A‴ only and [c] with A″ only (exact one-sided McNemar p = [ ]). H2′ (secondary) is not supported at this sample size. The success-rate difference is [ ] (90 % CI [ ; ]).
  - Si c = 0 et b ≤ 4 : ajouter « With no discordant pair in favour of A″, at least five were needed for significance; A″ failed only [b] times. » (constat arithmétique, pas une excuse).
- **H2′-0 (aucune paire discordante).**
  > Both chains gave the same outcome on all [200] paired seeds (A″ [ ] failures, A‴ [ ]); H2′ is not supported.

Ergols et marge, dans toutes les variantes :
> Paired propellant difference A‴ − A″: [ ] kg [90 % CI ; ] over the [n] pairs with touchdown and no safety net in either arm. The reserve was released in [ ] of [n] L2 runs ([ ] releases); paired h_min difference (pairs without safety net): minimum [ ] m, 1st percentile [ ] m.


- Ergols « toutes paires » (ligne « ergols A'' − A (paires avec contact des deux) » de `stats_conf3.py`, « contact des deux » de `chk_conf3.py`) : **ne pas les citer** comme coût ; ergols et $h_{\min}$ d'un tirage à filet sont relevés au déclenchement du filet (journal du 21, cycle 4, l. 273), c'est un artefact. Pilote réétiqueté : +0,03 kg sans filet contre −1,73 kg toutes paires.

### R.6 Co-critères (descriptifs, seuils déclarés avant la campagne)

| | Co-critère | Seuil déclaré | L2 (A‴) | P3 (A‴) | A″ (bras) | Tenu ? |
|---|---|---|---|---|---|---|
| (a) | Site vrai | aucun | [k/n, IC90] | [ ] | [ ] | — |
| (b) | $h_{\min}$ ≥ 20 m | ≥ 99 % (prévu tenu avec P ≈ 0,6) | [ ] ; min [ ] ; 1er centile [ ] | [ ] | [ ] | [oui/non] |
| (c) | Filet | ≤ 2 %, toutes strates, sur A‴ | [k/n, IC90] ; D [ ], B [ ], N [ ] | [ ] | [ ] (non soumis au seuil) | [oui/non] |
| (d) | Crash | 0 | [ ] | [ ] | [ ] | [oui/non] |
| (e) | `n_exe_gap` > 0 ; replis a/b/c | comptés | [ ] | [ ] | [ ] | — |
| (f) | $\lvert\hat\delta_{\text{final}}-\delta\rvert$ médiane / max | — | [ ] | [ ] | [ ] | — |
| (g) | Pente ergols / δ | — | [ ] kg/% | [ ] | [ ] | — |
| (h) | `tov.nb` > 0 | listés | [ ] | [ ] | [ ] | — |
| (i) | Par strate D / B / N : k/n, $\underline p_{90}$ | — | [ ] | [ ] | [ ] | — |
| (j) | `nurel` : graines / libérations ; $h_{\min}$ A‴ − A″ (min, 1er centile, paires sans filet) | — (coût de la réserve consommée) | [ ] | [ ] (déclenchements seulement) | n/a | — |

Phrases imposées :
- (b) non tenu : « The secondary margin (h_min ≥ 20 m in ≥ 99 % of runs) was not met ([ ] %); shortfalls concentrate in stratum [ ]. » (b) tenu : « …was met ([ ] %). »
- (c) : « The safety net was triggered in [ ] of [n] L2 runs with A‴ ([ ] %, threshold 2 %) and in [ ] of [200] paired runs with A″. »

### R.7 Portée (identique pour toutes les issues)

> These results hold under an accelerometer bias constant in the navigation frame, of the 100 µg class and consistent with the filter, as on a stabilised platform. A bias fixed in the body frame (strapdown IMU) is not covered: in exploratory runs, a 300 µg bias fixed along the thrust axis gave 4/20 successes against 18/20 for the same bias fixed in the site frame. Terrain-relative navigation was active from 30 km altitude; a later start was not tested. β* was allocated on the L2 nominal and reused for P3. The mass flow followed the actual thrust. Terrain relief, thrust-to-weight ratio and 6-DoF effects were not varied.

Ne plus écrire « before terrain-relative navigation » pour la fuite du biais dans $\hat\delta$ (abstract v1.8, diagnostic post hoc) : avec `htrn=30`, la TRN est active dès le nœud 4 (QUESTIONS.md Q95) ; écrire « during the braking burn, while terrain fixes do not yet separate δ from the axial bias » ou rien.

## A. Abstract v1.9, paragraphe 6. Phrase de résultat et paragraphe par issue

Paragraphes 1–5 : ceux de la v1.8 (inchangés). Le paragraphe 6 est assemblé dans cet ordre : **S1** (campagne) + **S2** (L2) + **S3** (P3) + **S4** (H2′) + **S5** (rappel de la première campagne). Une seule variante par slot.

### Phrase de résultat (première phrase de la section Results, et ligne du journal)

| Issue | Phrase EN |
|---|---|
| H1 acceptée, H1′ acceptée | « Under the stated scope, the pre-registered reliability target was met on both orbits: [390−k_f]/390 and 230/230 (lower bounds [ ] % and 99.00 %). » |
| H1 acceptée, H1′ rejetée | « The pre-registered reliability target was met on NRHO-L2 ([390−k_f]/390, lower bound [ ] %) but not on the halo orbit ([ ]/230). » |
| H1 rejetée (n = 390), H1′ quelconque | « The pre-registered reliability target was not met ([ ]/390, lower bound [ ] %). » |
| Futilité | « The L2 block was stopped by its pre-registered futility rule ([k_f] failures in the initial 100 runs); the reliability target was not met. » |

### S1 (toutes issues)

- EN : « A second pre-registered Monte Carlo campaign assessed chain A‴, in which the thrust reserve of a replan is released when the convex subproblem needs virtual control, under a navigation-frame-fixed (stabilised-platform-like) 100 µg accelerometer bias and a thrust deficit stratified over [−2, +2] %. »
- FR : « Une seconde campagne Monte Carlo pré-enregistrée évalue la chaîne A‴, qui libère la réserve de poussée d'une replanification quand le sous-problème convexe a besoin de commande virtuelle, sous un biais d'accéléromètre de 100 µg fixe dans le repère de navigation (comme sur une plateforme stabilisée) et un déficit de poussée stratifié sur [−2 ; +2] %. »

### S2 (L2)

- **H1 acceptée.** EN : « [390−k_f] of 390 NRHO-L2 runs met the landing criterion (one-sided 90 % Clopper–Pearson lower bound [99.41/99.01] %), meeting the pre-registered 99 % target. » FR : « [390−k_f] tirages sur 390 en NRHO L2 satisfont le critère d'atterrissage (borne de Clopper–Pearson unilatérale à 90 % de [99,41/99,01] %), ce qui atteint l'objectif pré-enregistré de 99 %. »
- **H1 rejetée.** EN : « [n−k_f] of [n] NRHO-L2 runs met the criterion (lower bound [ ] %), below the pre-registered 99 % target. » FR : « [n−k_f] tirages sur [n] en NRHO L2 satisfont le critère (borne [ ] %), sous l'objectif pré-enregistré de 99 %. »
- **Futilité.** EN : « Its NRHO-L2 block was stopped by its pre-registered futility rule after [n] runs ([k_f] failures; lower bound [ ] %), so the 99 % target was not demonstrated. » FR : « Son bloc NRHO L2 a été arrêté par sa règle de futilité pré-enregistrée après [n] tirages ([k_f] échecs ; borne [ ] %) : l'objectif de 99 % n'est pas démontré. »

### S3 (P3)

- **H1′ acceptée.** EN : « Halo runs gave 230/230 (lower bound 99.00 %), with the reserve profile allocated on the L2 nominal. » FR : « En halo, 230/230 (borne 99,00 %), avec le profil de réserve alloué sur le nominal L2. »
- **H1′ rejetée.** EN : « Halo runs gave [ ]/230 (lower bound [ ] %), below their zero-failure target. » FR : « En halo, [ ]/230 (borne [ ] %), sous l'objectif de zéro échec. »

### S4 (H2′)

- **Significatif.** EN : « Against the previous chain on [200] paired seeds, failures fell from [ ] to [ ] (exact McNemar p = [ ]), and safety-net activations from [ ] to [ ]. » FR : « Face à la chaîne précédente sur [200] tirages appariés, les échecs passent de [ ] à [ ] (McNemar exact p = [ ]), et les déclenchements du filet de [ ] à [ ]. »
- **Non significatif.** EN : « Against the previous chain on [200] paired seeds, failures went from [ ] to [ ] (exact McNemar p = [ ], not significant); safety-net activations went from [ ] to [ ] (descriptive). » FR : « Face à la chaîne précédente sur [200] tirages appariés, les échecs passent de [ ] à [ ] (McNemar exact p = [ ], non significatif) ; les déclenchements du filet de [ ] à [ ] (descriptif). »
- Si `nurel` a un coût visible en ergols ou en $h_{\min}$ (IC 90 % des ergols hors de [−0,5 ; +0,5] kg, ou 1er centile de $h_{\min}$ apparié < −5 m) : ajouter « at a paired cost of [ ] kg of propellant / [ ] m of minimum clearance ». Sinon : « at no measurable propellant cost ([ ] kg [ ; ]). »

### S5 (toutes issues, obligatoire)

- EN : « An earlier pre-registered campaign with the same criterion, without the release rule, had stopped for futility (99/102 L2 runs); thrust-deficit compensation then reduced failures from 32 to 3 in 100 runs against an uncompensated arm (p = 1.5 × 10⁻⁸). »
- FR : « Une campagne pré-enregistrée antérieure avec le même critère, sans la règle de libération, s'était arrêtée pour futilité (99/102 en L2) ; la compensation du déficit y faisait passer les échecs de 32 à 3 sur 100 tirages face à un bras non compensé (p = 1,5 × 10⁻⁸). »

### Centre de l'abstract selon l'issue (titre inchangé dans tous les cas)

| Issue | Ce que l'abstract met en avant |
|---|---|
| H1 et H1′ acceptées | la borne de fiabilité sous la portée déclarée (R.7) + H2 du 21 ; « 99 % » n'est écrit qu'avec « under a navigation-frame-fixed 100 µg accelerometer bias » |
| H1 acceptée, H1′ rejetée | la borne L2 ; P3 non démontré ; pas de phrase « on both orbits » |
| H1 rejetée, H2′ significatif | H2 (21) et H2′ (22) : la compensation puis la libération réduisent les échecs ; « 99 % not demonstrated » |
| H1 rejetée, H2′ non significatif, ou futilité | H2 du 21 seulement ; `nurel` décrit dans le papier comme règle testée en confirmatoire sans succès démontré (résultat négatif rapporté) ; pas dans le titre |

## Contrôle avant d'envoyer l'abstract

- [ ] Les nombres concordent entre `stats_conf3.py`, `chk_conf3.py` et `recalc_v3_rev.py` (libellés relus selon la règle 3).
- [ ] La variante choisie suit le tableau §1, et n a été coupé à $H_{\text{stop}}$ si besoin.
- [ ] Les prévisions (plan §6 et amendement) et l'issue de (b), (c), (j) sont citées dans le papier.
- [ ] La première campagne (21 nov.) est citée au même niveau, sans cumul (règle 5), et l'antériorité de `nurel` est dite (règle 6).
- [ ] Portée R.7 présente ; la phrase sur l'IMU figure dans l'abstract.
- [ ] Aucun mot interdit (règle 2) : `grep -inE "first|guarantee|proves|certif|premi|garanti|prouve"` sur le texte final (aucune exception dans le texte du papier : écrire « earlier », « initial », « 1st percentile »).
