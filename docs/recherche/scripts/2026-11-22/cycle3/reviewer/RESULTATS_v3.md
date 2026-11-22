# Résultats du confirmatoire v3 (A‴), gabarit rempli mécaniquement

Reviewer, 22 nov. 2026, cycle 3 (à partir de 05:14, heure de Paris). Gabarit : `cycle1/reviewer/GABARIT_RESULTATS_v3.md` (sha `aeaca87b…`, haché à 02:28:31, avant la fin du run). Seuls les crochets ont été remplis. Une seule variante est retenue par axe, selon la règle du §1 du gabarit. Toute phrase ajoutée est marquée *[post hoc]*.

**Sources des chiffres** (identiques entre les trois scripts) :
- `res/STATS_conf3.txt` (`stats_conf3.py`) ;
- `res/CHK_conf3.txt` (`chk_conf3.py`), retrouvé à l'identique par mon rejeu (`cycle3/reviewer/chk_moi.txt`, `diff` vide) ;
- `cycle3/reviewer/recalc_moi.txt` (`recalc_v3_rev.py`, sha `56bbd1bb…`).

**Jsonl** : sha `54faab3f…` (L2), `ffc49260…` (A2), `71e552dd…` (P3), identiques entre `run_v3/` et `res/` [VÉRIFIÉ : `sha256sum`]. n contigus : 390 / 200 / 230 ; aucun doublon, aucune ligne illisible, 0 discordance entre la table de δ et les tirages ; pas de fichier `STOP_L2` ; futilité : $k_f$ = 0 sur 100 [VÉRIFIÉ : les trois scripts].

**Divergence expliquée (règle 3)** : le 1er centile de $h_{\min}$ diffère selon le script. `stats_conf3.py` et `chk_conf3.py` utilisent `np.percentile` (interpolation) : 27,40 m. Mon script prend la statistique d'ordre : 25,34 m. Pour le co-critère (j), l'écart est de −3,61 contre −4,37 m. C'est une différence de définition, pas d'erreur. Le papier utilise `np.percentile`, qui est la définition des deux scripts pré-enregistrés.

**Lecture des libellés (règle R1)** : dans les sorties, `L2`/`P3` désignent A‴ et `A2`/« A » désignent A″.

## Phrase de résultat

> Under the stated scope, the pre-registered reliability target was met on both orbits: 390/390 and 230/230 (lower bounds 99.41 % and 99.00 %).

## R.1 Campaign

> A second confirmatory campaign was pre-registered (plan v3 and launch amendment, hashed before any run) to test chain A‴, which adds one rule to A″: when the virtual control exceeds 10⁻³ after the convex iterations, the thrust reserve β_j of the current replan is released. This rule was designed after the earlier confirmatory campaign (Section [8.3]), on its failed seeds, and then checked on 100 fresh seeds (40 + 60, pilot pre-registered) before this campaign. The campaign comprised:
> - 390 NRHO-L2 runs with A‴ (seeds 3100–3489);
> - a paired arm with A″ on seeds 3100–3299 (200 runs);
> - 230 Halo-P3 runs with A‴ (seeds 3500–3729).
>
> The thrust deficit δ followed a stratified uniform law on [−2, +2] % from a fixed table (SHA-256 `2bc3c7b5…`), with an honest mass flow (the flow follows the actual thrust). The accelerometer bias was drawn from N(0, (100 µg)²), constant in the navigation frame (stabilised-platform-like) and modelled consistently by the filter. Terrain-relative navigation was active below 30 km. The reserve profile β* was allocated on the L2 nominal and reused for P3.
>
> A run succeeds when touchdown occurs with |v_z| ≤ 1.5 m/s and v_h ≤ 0.5 m/s, propellant ≤ 274 kg, h_min > 10 m and map-frame horizontal error < 100 m (criterion unchanged since 17 Nov.). The safety net counts as success; its rate is reported.
>
> 390 / 200 / 230 contiguous runs were completed by 05:12 (hard stop 06:35). No run was repeated or excluded. The default behaviour of the code (without the new rule) was checked field by field against four runs of earlier campaigns before the launch.

## R.2 H1 (L2) : variante L2-0

> All 390 L2 runs with A‴ met the success criterion. The one-sided 90 % Clopper–Pearson lower bound on reliability is 99.41 %, so H1 (≥ 99.0 %) is accepted under the stated scope (R.7).
>
> The earlier confirmatory campaign (chain A″, 21 Nov.) rejected the same hypothesis (99/102 L2 runs, lower bound 93.6 %, futility stop; 224/230 P3 runs). The two campaigns are reported separately and are not pooled.

Prévisions, rapportées quelle que soit l'issue :
- plan v3 §6 : P(H1) ≈ 0,5 [0,3 ; 0,7] ;
- coordinateur : P(H1) ≈ 0,55.

## R.3 H1′ (P3) : variante P3-0

> All 230 Halo-P3 runs with A‴ succeeded (lower bound 99.00 %); H1′ is accepted. β* was allocated on the L2 nominal and reused for P3.

Prévisions : P(H1′) ≈ 0,35 (plan) et ≈ 0,4 (coordinateur).

## R.4 Traces des échecs

A‴ n'a aucun échec, ni en L2 ni en P3. Le bras A″ en compte 7. Le gabarit exige leur tableau, sans tri ni commentaire causal :

| Bloc | Graine | δ (%) | Strate | Condition violée | $h_{\min}$ (m) | $r_h$ carte (m) | Filet (nœud, h) | `nurel` | Ergols (kg) | Même graine sous A‴ |
|---|---|---|---|---|---|---|---|---|---|---|
| A″ | 3128 | +1,31 | D | contact (vz, vh) + $r_h$ | 387,2 | 168,7 | 38, 387 m | n/a | 216,0 | succès |
| A″ | 3182 | −0,70 | B | contact (vz, vh) | 367,4 | 94,2 | 38, 367 m | n/a | 217,6 | succès |
| A″ | 3187 | +1,21 | D | contact (vh) | 386,0 | 80,7 | 38, 386 m | n/a | 221,1 | succès |
| A″ | 3214 | +0,16 | B, N | contact (vz, vh) + $r_h$ | 370,0 | 300,6 | 38, 370 m | n/a | 215,1 | succès |
| A″ | 3222 | −0,38 | B, N | contact (vz, vh) + $r_h$ | 408,8 | 711,2 | 38, 409 m | n/a | 214,1 | succès |
| A″ | 3273 | −1,44 | B | contact (vz, vh) + $r_h$ | 403,6 | 270,8 | 38, 404 m | n/a | 216,5 | succès |
| A″ | 3277 | +1,78 | D | contact (vz) + $r_h$ | 360,1 | 422,9 | 38, 360 m | n/a | 216,4 | succès (avec filet) |

Pour ces 7 tirages, $h_{\min}$ et les ergols sont relevés au déclenchement du filet (artefact R11).

> All seven A″ failures followed a safety-net activation at node 38 and ended in a touchdown outside the velocity limits. The cause has not been established in this campaign.

## R.5 H2′ : variante H2′-S

> Over 200 paired seeds, 7 runs succeeded with A‴ only and 0 with A″ only (exact one-sided McNemar p = 0.0078); H2′ is supported. The success-rate difference is +0.035 (90 % Newcombe paired CI [+0.014, +0.063]).
>
> Paired propellant difference A‴ − A″: +0.02 kg [90 % CI −0.01, +0.06] over the 185 pairs with touchdown and no safety net in either arm. The reserve was released in 148 of 390 L2 runs (194 releases); paired h_min difference (pairs without safety net): minimum −4.48 m, 1st percentile −3.61 m.

Par strate, A″ échoue 3 fois en D, 4 en B et 2 en N (N recoupe B) ; A‴ n'échoue nulle part.

Prévisions : A″ 3–10 échecs (plan) et 4–8 (coordinateur), observé 7 ; P(H2′) ≈ 0,75 (plan) et ≈ 0,5–0,6 (ma note du gabarit).

## R.6 Co-critères

| | Co-critère | Seuil déclaré | L2 (A‴) | P3 (A‴) | A″ (bras) | Tenu ? |
|---|---|---|---|---|---|---|
| (a) | Site vrai | aucun | 370/390 = 94,9 % [92,6 ; 96,6] | 218/230 = 94,8 % [91,7 ; 97,0] | 184/200 = 92,0 % [88,1 ; 94,9] | — |
| (b) | $h_{\min}$ ≥ 20 m | ≥ 99 % | 389/390 = 99,7 % ; min 16,02 m (graine 3368, δ en strate D, sans filet) ; 1er centile 27,40 m | 230/230 ; min 23,32 m | 200/200 ; min 22,05 m | **oui** (L2 et P3) |
| (c) | Filet | ≤ 2 % sur A‴, toutes strates | 2/390 = 0,5 % [0,1 ; 1,6] ; D 2/146, B 0, N 0 | 3/230 = 1,3 % [0,4 ; 3,3] ; D 3/86, B 0, N 0 | 15/200 = 7,5 % (non soumis au seuil) | **oui** au global. Lu strate par strate : P3-D = 3,5 % > 2 % |
| (d) | Crash | 0 | 0 | 0 | 7 | **oui** sur A‴ |
| (e) | `n_exe_gap` > 0 ; replis a/b/c | comptés | 0 ; replis (16, 0, 0) | 0 ; (8, 0, 0) | 0 ; (6, 0, 0) | — |
| (f) | $\lvert\hat\delta_{\text{final}}-\delta\rvert$ médiane / max | — | 0,027 % / 0,129 % | 0,031 % / 0,125 % | 0,030 % / 0,124 % | — |
| (g) | Pente ergols / δ | — | −0,013 kg/% (r = −0,01) ; médiane 221,43 kg | +0,094 kg/% ; médiane 222,11 kg | −0,108 kg/% ; médiane 221,33 kg | — |
| (h) | `tov.nb` > 0 | listés | `res/CHK_conf3.txt` | idem | idem | — |
| (i) | Par strate D / B / N | — | 146/146 (98,44 %) / 244/244 (99,06 %) / 98/98 (97,68 %) | 86/86 / 144/144 / 57/57 | 64/67 / 129/133 / 53/55 | — |
| (j) | `nurel` ; $h_{\min}$ A‴ − A″ | — | 148/390 graines, 194 libérations ; min −4,48 m, 1er centile −3,61 m (185 paires sans filet) | 72/230 graines, 92 libérations | n/a | — |

Phrases imposées :
- **(b) tenu** : « The secondary margin (h_min ≥ 20 m in ≥ 99 % of runs) was met (99.7 %). »
- **(c)** : « The safety net was triggered in 2 of 390 L2 runs with A‴ (0.5 %, threshold 2 %) and in 15 of 200 paired runs with A″. » Sur les graines appariées 3100–3299, A‴ n'a déclenché le filet qu'une fois (graine 3277), contre 15 fois pour A″ [VÉRIFIÉ : `recalc_moi.txt`, filets par strate des paires]. En P3 : 3 filets sur 230, tous en strate D.

*[post hoc]* Le seul $h_{\min}$ < 20 m d'A‴ (graine 3368, 16,0 m, sans filet, contact normal) reste au-dessus du critère de 10 m. Le plan prévoyait un $h_{\min}$ minimal de 15 à 22 m.

## R.7 Portée (texte du gabarit, inchangé)

> These results hold under an accelerometer bias constant in the navigation frame, of the 100 µg class and consistent with the filter, as on a stabilised platform. A bias fixed in the body frame (strapdown IMU) is not covered: in exploratory runs, a 300 µg bias fixed along the thrust axis gave 4/20 successes against 18/20 for the same bias fixed in the site frame. Terrain-relative navigation was active from 30 km altitude; a later start was not tested. β* was allocated on the L2 nominal and reused for P3. The mass flow followed the actual thrust. Terrain relief, thrust-to-weight ratio and 6-DoF effects were not varied.

La phrase « a later start was not tested » sera remplacée par le résultat du mini-pilote `htrn=5`, selon `cycle2/reviewer/PREVISIONS_HTRN5.md`, quand il sera fini.

## Écart E4 (chevauchement des processus)

**Constat.** Le mini-pilote `htrn=5` (demi 1) a démarré à 04:54:31, avant la fin du dernier bloc L2 (« L2 3480 fin 04:57:43 », `progress.txt` l. 79). Pendant environ 3 minutes, trois processus ont donc tourné sur deux cœurs.

**Effet sur les décisions : aucun** [VÉRIFIÉ : lecture].
- Les seuls appels à `time.time()` du code (`mc_final_vert2.py` l. 326, 395, 419, 487 ; `mc_term_TR.py` l. 276, 287, 293, 312 ; `seq.py` l. 59, 124–125) alimentent des champs de sortie : `cpu`, `t_replan_med_s`, `t_replan_max_s`, `target_cpu`.
- Le solveur est appelé sans limite de temps : `p.solve(solver='CLARABEL')`, `mc_term_TR.py` l. 132, `seq.py` l. 80. Que le défaut de Clarabel soit illimité est [SUPPOSÉ : documentation, non relue cette nuit].

**Effet sur les temps : réel.** Le `cpu` des graines 3480–3489 monte jusqu'à 42,5 s, pour une médiane de 21,9 s sur L2.

**Conséquence.** Les champs de temps du bloc L2 3480 et des blocs P3 qui ont tourné entre 04:54 et 04:58 sont exclus de toute analyse de temps de calcul. Le temps de calcul du papier vient du run `instr`, sur un cœur au repos.

**Gravité : faible.** C'est un écart de protocole : le plan exigeait la fin du v3 avant tout autre calcul. Il est à déclarer dans l'amendement de clôture.
