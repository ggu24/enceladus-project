# Papier IAC 2027 — brouillon §7 et §8 (v0.1, Reviewer, 23 nov. 2026, cycle 1)

Note (FR). Ordre d'écriture : `scripts/2026-11-22/cycle2/reviewer/PLAN_PAPIER_IAC.md` l. 29–34. Dans ce plan, **§7 est la méthodologie MC pré-enregistrée** (l. 19) et les résultats sont en **§8** (l. 20–25) ; la consigne « §7 (résultats) » ne correspond donc pas au plan. J'ai écrit les deux : §7 (méthodologie) et §8.1–8.6 (résultats). Chaque chiffre porte sa source en commentaire `<!-- src: … -->` (chemins relatifs à `docs/recherche/scripts/`), à retirer à la mise en page. Les références bibliographiques sont des clés BibTeX du registre, non vérifiées ce cycle. Les numéros de figure suivent `2026-11-22/cycle1/experimentateur/PLAN_FIGURES.md` [SUPPOSÉ : non relu ce cycle]. Le co-critère (c) suit la lecture par strate de `AMENDEMENT_v3_CLOTURE.md` (même dossier).

Abréviations définies dans le texte : MC (Monte Carlo), CP (Clopper–Pearson), NRHO (near-rectilinear halo orbit), TRN (terrain-relative navigation), IMU (inertial measurement unit), EKF (extended Kalman filter).

---

## 7. Pre-registered Monte Carlo methodology

**7.1 Why pre-registration.** A reliability claim of the form "≥ 99 %" is sensitive to analyst choices made after seeing the data: which runs count, when a campaign stops, which seeds are discarded, and which variant of a statistic is reported. All confirmatory campaigns in this paper therefore followed a written plan that was hashed (SHA-256) before the first run, and a results template, also hashed before the end of the run, that fixed every sentence of this section up to the numbers in brackets. <!-- src: 2026-11-21/cycle4/reviewer/PLAN_CONFIRMATOIRE_A3P_v3.md l. 1–3, sha b6c4f31b… (2026-11-22/confirmatoire/AMENDEMENT_v3_LANCEMENT.md l. 3); gabarit 2026-11-22/confirmatoire/GABARIT_RESULTATS_v3.md, sha aeaca87b…, haché à 02:28:31 (2026-11-22/cycle3/reviewer/RESULTATS_v3.md l. 3) -->

**7.2 What the plan freezes.** Each plan fixes, before any run:
- the code, by the SHA-256 of each source file, copied into a fresh directory and checked with `sha256sum -c`; <!-- src: AMENDEMENT_v3_LANCEMENT.md l. 10 -->
- the run options of each arm, identical to the previous campaign except for the rule under test; <!-- src: PLAN_CONFIRMATOIRE_A3P_v3.md §1 -->
- the random seeds, in ranges that no earlier result file contains (checked by scanning every result file of the repository on launch day); <!-- src: AMENDEMENT_v3_LANCEMENT.md l. 8 -->
- the table of thrust deficits δ, generated from a declared `SeedSequence` value, stratified uniform on [−2, +2] %, and hashed; <!-- src: PLAN_CONFIRMATOIRE_A3P_v3.md §1; AMENDEMENT_v3_LANCEMENT.md l. 9 -->
- the success criterion (Section [5]), the hypotheses and their decision rules, the co-criteria and their thresholds, and the forecasts of each author.

**7.3 Decision rules.** Reliability hypotheses are tested with the one-sided 90 % Clopper–Pearson lower bound $\underline p_{90}$ on the $n$ contiguous runs completed at a pre-declared hard-stop time $H_{\text{stop}}$. The target $\underline p_{90} \ge 0.99$ requires 0 failures in 230 runs or at most 1 failure in 388 runs. <!-- src: GABARIT_RESULTATS_v3.md l. 26 (règle H1), l. 28 (H1′) --> Paired comparisons between two chains on the same seeds and the same δ use the exact one-sided McNemar test at 0.05, with a Newcombe paired 90 % confidence interval on the difference of success rates. <!-- src: PLAN_CONFIRMATOIRE_A3P_v3.md l. 34 --> A futility rule stops the main block early if at least 3 failures occur among its first 100 runs; it is evaluated once, at a pre-declared point. <!-- src: PLAN_CONFIRMATOIRE_A3P_v3.md l. 38 --> No run is repeated or excluded. <!-- src: PLAN_CONFIRMATOIRE_A3P_v3.md l. 39 -->

**7.4 Checks before and after.** Before launch, the default behaviour of the code (without the rule under test) is replayed on four runs of earlier campaigns and compared field by field, excluding only CPU-time fields; all four were identical (between 516 and 626 compared fields). <!-- src: AMENDEMENT_v3_LANCEMENT.md l. 11; 2026-11-22/cycle1/reviewer/cmp_rejeu_out.txt (verdicts IDENTIQUE) --> After the run, three analysis scripts, two adapted by minimal diff from the previous campaign and one written independently and hashed before the run, were applied to the raw result files and agreed on every decision. <!-- src: RESULTATS_v3.md l. 5–8 --> Deviations from the plan were declared in a launch amendment and a closing amendment; none affected a decision (Section 8.5).

**7.5 Campaigns.** Table [7] lists all confirmatory campaigns, including the one whose main hypothesis was rejected.

| Campaign | Chain | Orbit | Seeds | n | Hypothesis | Outcome |
|---|---|---|---|---|---|---|
| C0 (17–18 Nov.) | A, nominal thrust | NRHO-L2 | 190–419, 440–499, 730–789 | 350 | reliability ≥ 99 % | 350/350, $\underline p_{90}$ = 99.34 % |
| C0 | A, nominal thrust | Halo-P3 | 190–419 | 230 | reliability ≥ 99 % | 230/230, 99.00 % |
| C1 (21 Nov.) | A″ | NRHO-L2 | 1100–1201 | 102 | H1: ≥ 99 % | rejected (futility), 99/102, 93.57 % |
| C1 | A″ vs A | NRHO-L2 | 1100–1199 | 100 pairs | H2: A″ better | 30 vs 1, p = 1.5 × 10⁻⁸ |
| C1 | A″ | Halo-P3 | 1500–1729 | 230 | H1′: ≥ 99 % | rejected, 224/230, 95.47 % |
| C2 (22 Nov.) | A‴ | NRHO-L2 | 3100–3489 | 390 | H1: ≥ 99 % | accepted, 390/390, 99.41 % |
| C2 | A‴ | Halo-P3 | 3500–3729 | 230 | H1′: ≥ 99 % | accepted, 230/230, 99.00 % |
| C2 | A‴ vs A″ | NRHO-L2 | 3100–3299 | 200 pairs | H2′: A‴ better | 7 vs 0, p = 0.0078 |

<!-- src: C0 : 2026-11-22/cycle1/experimentateur/CHIFFRES_CLES.md l. 24, 26 ; C1 : même fichier l. 33, 34, 36 ; C2 : 2026-11-22/cycle3/reviewer/RESULTATS_v3.md l. 18, 35, 45, 69. Caveat : C0 était-il pré-enregistré au même standard (gabarit haché) ? [SUPPOSÉ, à vérifier : ROADMAP l. 35 ne le dit pas] ; les graines 190–419 de C0 sont-elles « confirmatoires » au sens du §7.2 ? à vérifier avant envoi. -->

---

## 8. Results

### 8.1 Chain A at nominal thrust

At nominal thrust, chain A met the landing criterion in 350 of 350 NRHO-L2 runs (one-sided 90 % CP lower bound 99.34 %) and in 230 of 230 Halo-P3 runs (99.00 %). <!-- src: CHIFFRES_CLES.md l. 24, 26 --> The median propellant use was 221.6 kg (L2) and 222.2 kg (P3), against a budget of 274 kg; the minimum of the lowest altitude reached before the landing site, $h_{\min}$, was 23.8 m (L2) and 20.8 m (P3). No safety-net activation occurred. <!-- src: CHIFFRES_CLES.md l. 24, 26 --> The true landing site, a stricter co-criterion than the map-frame criterion, was reached in 329/350 (L2) and 217/230 (P3) runs. <!-- src: CHIFFRES_CLES.md l. 24, 26 --> (Fig. [F3]; its title must state "nominal thrust", CHIFFRES_CLES.md l. 51.)

### 8.2 Comparison with a classical Klumpp law

On 60 paired seeds, both the convex chain and a classical Klumpp law met the criterion in 60/60 runs; the Klumpp law used 23.6 kg more propellant [90 % CI 22.8, 24.4]. <!-- src: CHIFFRES_CLES.md l. 27 --> Most of this difference (21.8 kg at nominal) is due to the tuning of the Klumpp law at the gate. <!-- src: CHIFFRES_CLES.md l. 28 [REPRIS, non recalculé]; ROADMAP l. 45 --> (Fig. [F4].)

### 8.3 First confirmatory campaign: chain A″ under thrust deficit

Without compensation, braking tolerates only about 0.55–0.7 % of unmodelled thrust deficit (success rates 26/30 at 0.5 % and 9/30 at 0.8–1 %). <!-- src: CHIFFRES_CLES.md l. 29–31, l. 50 (deux points sur graines différentes : ordre de grandeur) --> Chain A″ adds the deficit estimate to the authority bound and to the commanded thrust (Section [5]). In its pre-registered campaign, the NRHO-L2 block was stopped by its futility rule after 102 runs (99 successes; lower bound 93.57 %), so the 99 % target was not demonstrated. All three failures followed a safety-net activation (9 activations in 102 runs). <!-- src: CHIFFRES_CLES.md l. 33 --> Against the uncompensated chain A on 100 paired seeds, 30 runs succeeded with A″ only and 1 with A only (exact one-sided McNemar p = 1.5 × 10⁻⁸); in the stratum δ ≥ 0.5 %, A″ succeeded in 37 of 39 runs and A in 7 of 39. <!-- src: CHIFFRES_CLES.md l. 34 --> On Halo-P3, A″ succeeded in 224 of 230 runs (lower bound 95.47 %), with all six failures after a safety-net activation. <!-- src: CHIFFRES_CLES.md l. 36 --> (Fig. [F6].)

### 8.4 Post-hoc diagnosis and the release rule (A‴)

*This subsection is post hoc: it uses seeds already seen.* Replays of the failed seeds attributed the residual failures to leakage of the accelerometer bias into the thrust-efficiency estimate. <!-- src: ROADMAP l. 25–27 ; journal/2026-11-21.md cycles 3–4 [non relu ce cycle] --> We added one rule: when the virtual control of the convex subproblem exceeds $10^{-3}$ after the convex iterations, the thrust reserve $\beta_j$ of the current replan is released. <!-- src: RESULTATS_v3.md l. 22 --> On the 15 seen failure or safety-net cases, the rule recovered 15. <!-- src: CHIFFRES_CLES.md l. 40 --> On 100 fresh seeds (a 40-seed pre-pilot and a pre-registered 60-seed pilot), A‴ succeeded in 100/100 with no safety-net activation (lower bound 97.72 %), against 98/100 with 8 activations for A″ on the same seeds; this difference is not significant. <!-- src: CHIFFRES_CLES.md l. 37–38 (98/100, erratum de 97/100) ; journal/2026-11-22.md l. 90 --> (Fig. [F7].)

### 8.5 Second confirmatory campaign: chain A‴

**Campaign.** The campaign comprised 390 NRHO-L2 runs with A‴ (seeds 3100–3489), a paired arm with A″ on seeds 3100–3299 (200 runs), and 230 Halo-P3 runs with A‴ (seeds 3500–3729). The thrust deficit followed a stratified uniform law on [−2, +2] %, with an honest mass flow. The accelerometer bias was drawn from $\mathcal N(0,(100\ \mu g)^2)$, constant in the navigation frame (stabilised-platform-like) and modelled consistently by the filter. Terrain-relative navigation was active below 30 km. The reserve profile $\beta^\star$ was allocated on the L2 nominal and reused for P3. <!-- src: RESULTATS_v3.md l. 22–27 --> All runs were completed before the hard stop; none was repeated or excluded; the futility rule did not trigger (0 failures in the first 100 runs). <!-- src: RESULTATS_v3.md l. 10, 31 -->

**Reliability.** All 390 L2 runs with A‴ met the success criterion: the one-sided 90 % CP lower bound is 99.41 %, so H1 (≥ 99.0 %) is accepted under the stated scope (Section 9). All 230 Halo-P3 runs succeeded (lower bound 99.00 %); H1′ is accepted. <!-- src: RESULTATS_v3.md l. 35, 45 ; 2026-11-22/confirmatoire/res/STATS_conf3.txt l. 55–56 ; 2026-11-22/cycle3/reviewer/recalc_moi.txt l. 6, 16 --> The earlier campaign (Section 8.3) rejected the same hypothesis; the two campaigns are reported separately and are not pooled. <!-- src: RESULTATS_v3.md l. 37 --> Before the campaign, the authors' forecasts were P(H1) ≈ 0.5–0.55 and P(H1′) ≈ 0.35–0.4. <!-- src: RESULTATS_v3.md l. 40–41, 47 -->

**Paired comparison.** Over 200 paired seeds, 7 runs succeeded with A‴ only and 0 with A″ only (exact one-sided McNemar p = 0.0078); H2′ is supported. The success-rate difference is +0.035 (90 % Newcombe paired CI [+0.014, +0.063]). <!-- src: RESULTATS_v3.md l. 69 --> All seven A″ failures followed a safety-net activation at node 38 and ended in a touchdown outside the velocity limits; the same seeds all succeeded under A‴. <!-- src: RESULTATS_v3.md l. 53–65 --> By deficit stratum, A″ failed 3 times in stratum D, 4 in B and 2 in N (N overlaps B); A‴ failed in none. <!-- src: RESULTATS_v3.md l. 73 ; recalc_moi.txt l. 25–27 -->

**Cost of the rule.** On the 185 pairs with touchdown and no safety net in either arm, the paired propellant difference A‴ − A″ is +0.02 kg [90 % CI −0.01, +0.06]: no measurable propellant cost. <!-- src: RESULTATS_v3.md l. 71 ; recalc_moi.txt l. 30 --> The reserve was released in 148 of 390 L2 runs (194 releases) and 72 of 230 P3 runs (92 releases). The paired $h_{\min}$ difference (pairs without safety net) has a minimum of −4.48 m and a 1st percentile of −3.61 m. <!-- src: RESULTATS_v3.md l. 71, 90 ; percentile : np.percentile, RESULTATS_v3.md l. 12 -->

**Co-criteria (Table [8]).**
- The secondary margin ($h_{\min}$ ≥ 20 m in ≥ 99 % of runs) was met (99.7 %). The single A‴ run below 20 m (seed 3368, 16.0 m, no safety net, normal touchdown) remained above the 10 m criterion. <!-- src: RESULTATS_v3.md l. 82, 93, 96 -->
- The safety net was triggered in 2 of 390 L2 runs with A‴ (0.5 %, threshold 2 %) and in 15 of 200 paired runs with A″; on the paired seeds, A‴ triggered it once. <!-- src: RESULTATS_v3.md l. 83, 94 --> In the Halo-P3 block, the safety net was triggered in 3 of 230 runs (1.3 %), all in the high-deficit stratum D (3 of 86, 3.5 %), which exceeds the pre-registered 2 % per-stratum threshold. <!-- src: recalc_moi.txt l. 16–19 ; lecture par strate : AMENDEMENT_v3_CLOTURE.md §3 --> This co-criterion is descriptive and does not condition H1′. The safety net counts as a success in the primary criterion.
- No crash occurred with A‴ (A″: 7). <!-- src: RESULTATS_v3.md l. 84 -->
- The true landing site was reached in 370/390 (94.9 %, L2) and 218/230 (94.8 %, P3) runs with A‴, and 184/200 (92.0 %) with A″. <!-- src: RESULTATS_v3.md l. 81 -->
- The final deficit-estimate error $|\hat\delta_{\text{final}}-\delta|$ had a median of 0.027 % and a maximum of 0.129 % (L2). <!-- src: RESULTATS_v3.md l. 86 -->

**Deviations.** One deviation was declared at closing: an exploratory process ran in parallel for about 3 min near the end of the campaign, on two cores. No decision of the code depends on wall-clock time, so only the CPU-time fields of 20 runs are affected; no CPU time from this campaign is reported. <!-- src: RESULTATS_v3.md l. 104–116 ; AMENDEMENT_v3_CLOTURE.md §2 E4 -->

### 8.6 Exploratory runs (not pre-registered as tests)

| Question | Setting | Result |
|---|---|---|
| IMU bias frame | 300 µg bias fixed along the thrust axis vs fixed in the site frame | 4/20 vs 18/20 successes |
| Late TRN start | TRN from 5 km, 60 paired seeds | A‴ 59/60 (lower bound 93.7 %), A″ 54/60; A‴ 2 safety nets, A″ 17 |
| Computation time | 30 A‴ runs, fresh seeds, one idle core, Python + CVXPY + CLARABEL | replan median 0.37 s, 99th percentile 10.5 s, max 11.9 s; ignition max 14.0 s; solver ≈ 4 % of time |
| Thrust-to-weight | [T/W runs of 23 Nov., per `REGLES_T_W.md`] | [ ] |

<!-- src: ligne 1 : RESULTATS_v3.md l. 100 ; ligne 2 : journal/2026-11-22.md l. 229–230, borne 59/60 calculée ce cycle (beta.ppf(0.10, 59, 2) = 0.9367) ; ligne 3 : journal/2026-11-22.md l. 235–238, 2026-11-22/cycle3/ingenieur/TEMPS_INSTR.txt [non relu ce cycle] ; ligne 4 : règles hachées, scratchpad cycle1/reviewer/REGLES_T_W.md, sha a01e1282… -->

The worst replan time (12 s on the ground, in Python) stays below the 90–180 s between replans but is not negligible against the 45 s navigation step; replanning latency is not simulated. Most of the time is spent in discretisation (68 %) and problem construction (28 %), not in the solver. <!-- src: journal/2026-11-22.md l. 237–238 -->

---

## 2. Mission and dynamics (début, v0.1)

*Note (FR) : premier jet partiel, à compléter (orbites de Boone, F1, ΔV) ; chiffres repris de `2026-11-22/cycle1/experimentateur/TW_ENCORE.md` et de `docs/maree-saturne-modele-dynamique.md` (chemin relatif à la racine du dépôt).*

The lander is modelled as a point mass of 3000 kg at ignition, with 274 kg of usable propellant, a single throttleable engine of 500 N maximum and 150 N minimum thrust, and a specific impulse of 370 s. <!-- src: TW_ENCORE.md l. 15–22 (simulation/descent.py l. 32–38) ; [SUPPOSÉ : aucune source publique pour ces valeurs, TW_ENCORE.md l. 60 — à déclarer comme "representative" ou à sourcer, Q96] --> With the surface gravity of Enceladus, $g_E = GM/R^2 = 0.1135$ m/s², the thrust-to-weight ratio is 1.47 at ignition and 1.58 at the end of braking (2783 kg). <!-- src: TW_ENCORE.md l. 33, 41 --> This is low: published landers start their descent at 1.8 to 3.3 (Apollo LM 1.8), and the Orbilander concept, of comparable mass at Enceladus, at 2.6. <!-- src: TW_ENCORE.md l. 61–63 [REPRIS dans la source : à vérifier dans Wilhite 2008 et l'étude Orbilander avant envoi] --> At full thrust, the propellant would be exhausted in 1988 s, while the nominal braking from NRHO-L2 lasts about 2050 s and uses 217.3 kg. <!-- src: TW_ENCORE.md l. 54, 69 --> Low authority, rather than propellant, is therefore the binding constraint of the problem.

Enceladus is large relative to its own Hill sphere ($R/L_H = 0.184$, against 0.020 for the Moon), so the tidal acceleration of Saturn reaches 1.24 % of Enceladus' gravity at the surface. <!-- src: docs/maree-saturne-modele-dynamique.md §4 (l. 111–150) --> The dynamics are therefore integrated in the Saturn–Enceladus circular restricted three-body problem, in the frame rotating with Enceladus, which is also its body-fixed frame (synchronous rotation). <!-- src: même fichier, §4 -->
