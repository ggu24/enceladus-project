# Papier IAC 2027 — brouillon assemblé v0.3 (Reviewer, 23 nov. 2026, cycle 4)

Note (FR). Fichier unique qui remplace, pour la lecture, `2026-11-23/cycle1/reviewer/PAPIER_IAC_S7_S8_v0_1.md` (§7, §8, début du §2) et `2026-11-23/cycle2/reviewer/PAPIER_IAC_v0_2_AJOUTS.md` (§3, §9, abstract v2.1), complétés par les résultats du cycle 3 (`cycle3/reviewer/RESULTATS_FBV.md`) et les énoncés finals du Théoricien (`cycle3/theoricien/NOTE_THEORICIEN_C3.md` §4). Chaque chiffre porte sa source en commentaire `<!-- src: … -->` (chemins relatifs à `docs/recherche/scripts/`, sauf `journal/…` relatif à `docs/recherche/`), à retirer à la mise en page. Les sources marquées [REPRIS] ont été recopiées des brouillons v0.1/v0.2 sans être relues ce cycle ; celles du cycle 3 ont été relues ce cycle [VÉRIFIÉ : lecture de `RESULTATS_FBV.md`, `ANA_FBV_sortie.txt` l. 7–36, `STATS_TW.txt` l. 1–5, `NOTE_THEORICIEN_C3.md`]. Ordre des sections : celui de `2026-11-22/cycle2/reviewer/PLAN_PAPIER_IAC.md`.

## 0. Ce qui manque encore (état au 23 nov., 05:00)

| § | Section | État dans v0.3 | Bloqué par |
|---|---|---|---|
| — | Abstract | v2.2 (= v2.1 + corrections du Théoricien), 285 mots | longueur limite IAC [SUPPOSÉ : inconnue] ; nouveauté face à Açıkmeşe 2011 (non lu) |
| 1 | Introduction | **vide** | énoncé de nouveauté (Q72 : Açıkmeşe 2011, Carson 2008 non lus) ; à écrire en dernier |
| 2 | Mission and dynamics | début seulement (lander, T/W, CR3BP) ; **manquent** orbites de Boone, ΔV, F1, phrase d'antériorités (tableau du Théoricien, `cycle2/theoricien/LEMME_FILET.md` §3) | sources publiques du lander (3 t, 500 N, 370 s) |
| 3 | Guidance chain | **vide** sauf la phrase sur le filet (et une phrase sur le critère) ; manquent SCvx/RTI, β\*, garde-fou, phase terminale, F2 | rien (acquis, à rédiger) |
| 4 | Navigation | **vide** | rien (acquis, à rédiger) |
| 5 | Thrust deficit and compensation | **vide** | rien ; définir ici le critère principal (site cartographié) et le co-critère (site vrai), cf. Q103 |
| 6 | Re-solvability with reserve (P25) | **vide** | aligner `P25_SECTION_v3.md` sur `nurel` ; (C) non tenue |
| 7 | Pre-registered MC methodology | rédigé (v0.1) ; ajout de la campagne C3 (pilote `fbv`) au tableau | statut de pré-enregistrement de C0 [SUPPOSÉ, non vérifié] |
| 8.1–8.6 | Results | rédigé ; ligne T/W du §8.6 remplie | F6, F7 (+ panneau A‴) à produire |
| 9 | Limitations | rédigé : filet (Lemma 1, Prop. 3, condition (S), pilote P7), T/W ; **manquent** les limites génériques (3-DoF, strapdown, relief, masse connue, β\* alloué sur L2) | rien |
| 10 | Conclusion | **vide** | à écrire après §1 |
| — | Références | clés BibTeX non vérifiées (dont li2026samds, menou2022aas, blackmore2010) | Veille |
| — | Figures | F2 (schéma) absente ; F3 titre ; F6, F7 ; `fig23_pilote_fbv.png` et `fig23_q99_filet.png` existent | Expérimentateur |

Abréviations à définir au premier emploi : MC (Monte Carlo), CP (Clopper–Pearson), NRHO (near-rectilinear halo orbit), CR3BP, SCvx (successive convexification), EKF (extended Kalman filter), TRN (terrain-relative navigation), IMU (inertial measurement unit), T/W (thrust-to-weight ratio).

---

## Abstract (v2.2)

*(FR : deux corrections par rapport à la v2.1, demandées par le Théoricien, `journal/2026-11-23.md` l. 161 : « target » → « terminal set » ; « only pre-allocated thrust authority is returned » → « only the pre-allocated thrust reserve is released (with additional solver iterations) », car la libération ajoute au moins 3 itérations SCvx. Rien sur le filet ni sur T/W dans l'abstract (RESULTATS_FBV.md §6).)*

**Sequential convex guidance from libration-point orbits to Enceladus' south pole, with navigation in the loop and thrust-deficit compensation**

We present an orbit-to-ground guidance chain for a representative 3-t, 500-N lander (thrust-to-weight ratio 1.47) descending from the Boone libration-point orbits of the Saturn–Enceladus restricted three-body problem to the south polar terrain. Successive convexification re-solves the braking problem with a 12-state extended Kalman filter in the loop, including map-bias states and terrain-relative navigation from 30 km. At nominal thrust, 350/350 NRHO-L2 runs succeeded.

Each replan withholds a thrust reserve, as in released and stochastic throttle margins (Leung and Kolmanovsky; Ridderhof and Tsiotras). Without compensation, braking tolerates only 0.55–0.7 % of unmodelled thrust deficit, which silently consumes this reserve. An accelerometer-based thrust-efficiency estimate (cf. Green and Lindberg) enters the authority bound and the commanded thrust. An earlier compensated chain stopped for futility in a pre-registered campaign (99/102 runs; one-sided 90 % Clopper–Pearson lower bound 93.6 %). After post-hoc replays, we added one rule: when the convex subproblem needs virtual control, the reserve of that replan is released. Existing fallbacks act on infeasibility by moving the target (minimum landing error, Blackmore et al.) or negotiating mission parameters with thrust fixed (Ménou et al.); here the terminal set is unchanged and only the pre-allocated thrust reserve is released (with additional solver iterations). Recursive feasibility is not established; the effect is measured.

In a second pre-registered campaign, with a navigation-frame-fixed 100 µg accelerometer bias and a thrust deficit stratified over [−2, +2] %, 390/390 NRHO-L2 runs met the landing criterion (lower bound 99.41 %, meeting the 99 % target), and 230/230 halo runs (99.00 %). Against the earlier chain on 200 paired seeds, failures fell from 7 to 0 (exact McNemar p = 0.0078) at no measurable propellant cost. A bias fixed along the thrust axis is not covered.

<!-- src abstract : 3 t, 500 N, T/W 1.47 : 2026-11-22/cycle1/experimentateur/TW_ENCORE.md l. 15–22, 33 [REPRIS] ; 350/350 : 2026-11-22/cycle1/experimentateur/CHIFFRES_CLES.md l. 24 [REPRIS] ; 0.55–0.7 % : CHIFFRES_CLES.md l. 29–31, 50 [REPRIS] ; 99/102, 93.6 % : CHIFFRES_CLES.md l. 33 [REPRIS] ; règle nurel : 2026-11-22/cycle3/reviewer/RESULTATS_v3.md l. 22 [REPRIS] ; 390/390, 99.41 %, 230/230, 99.00 % : RESULTATS_v3.md l. 35, 45 [REPRIS] ; 7 → 0, p = 0.0078 : RESULTATS_v3.md l. 69 [REPRIS] ; coût +0.02 kg [−0.01 ; +0.06] : RESULTATS_v3.md l. 71 [REPRIS] ; Ménou : 2026-11-23/cycle1/veille/VEILLE_cycle1.md l. 5–19 ; Blackmore : journal/2026-11-23.md l. 79 ; « terminal set unchanged » : vérifié dans le code par le Théoricien (nurel ne modifie que la borne de poussée, mc_final_vert2.py l. 407–417 ; porte fixe mc_term_TR.py l. 69–71 ; seul le filet recible, l. 477), journal/2026-11-23.md l. 161 ; « additional solver iterations » : ≥ 3 itérations, même source -->

*(FR : 285 mots hors titre (v2.1 : 279) [VÉRIFIÉ : `wc -w` sur les trois paragraphes] ; « first », « guarantee », « proves », « certif » absents de l'abstract [VÉRIFIÉ : grep ; « first » n'apparaît ailleurs qu'au sens ordinal, jamais comme revendication de priorité].)*

---

## 1. Introduction

⟨VIDE — à écrire en dernier (plan, ordre d'écriture point 4). Contributions prévues : la chaîne, deux campagnes pré-enregistrées dont une négative, le mécanisme « réserve consommée par un déficit non modélisé ». « first » interdit.⟩

---

## 2. Mission and dynamics (partial)

The lander is modelled as a point mass of 3000 kg at ignition, with 274 kg of usable propellant, a single throttleable engine of 500 N maximum and 150 N minimum thrust, and a specific impulse of 370 s; these values are representative and not those of a specific design. <!-- src: 2026-11-22/cycle1/experimentateur/TW_ENCORE.md l. 15–22 (simulation/descent.py l. 32–38) [REPRIS] ; aucune source publique (TW_ENCORE.md l. 60) : d'où « representative » (MANQUES rang 3) --> With the surface gravity of Enceladus, $g_E = GM/R^2 = 0.1135$ m/s², the thrust-to-weight ratio is 1.47 at ignition and 1.58 at the end of braking (2783 kg). <!-- src: TW_ENCORE.md l. 33, 41 [REPRIS] --> This is low: published landers start their descent at 1.8 to 3.3 (Apollo LM 1.8), and the Orbilander concept, of comparable mass at Enceladus, at 2.6; the notional Europa Lander concept requires more than 2.5 at the start of powered approach and more than 1.2 before touchdown. <!-- src: TW_ENCORE.md l. 61–63 [REPRIS dans la source : à vérifier dans Wilhite 2008 et l'étude Orbilander] ; Europa Lander : journal/2026-11-23.md l. 73 (Kulkarni, IPPW 2018, preuve faible : présentation) --> At full thrust, the propellant would be exhausted in 1988 s, while the nominal braking from NRHO-L2 lasts about 2050 s and uses 217.3 kg. <!-- src: TW_ENCORE.md l. 54, 69 [REPRIS] ; FR : 2050 s / 217,3 kg (TW_ENCORE) diffère de 216,8 kg (nominal du 23, t_b = 1800 s + t_lead, journal l. 60) : à harmoniser avant envoi --> Low authority, rather than propellant, is therefore the binding constraint of the problem.

Enceladus is large relative to its own Hill sphere ($R/L_H = 0.184$, against 0.020 for the Moon), so the tidal acceleration of Saturn reaches 1.24 % of Enceladus' gravity at the surface. <!-- src: docs/maree-saturne-modele-dynamique.md §4 (l. 111–150) [REPRIS] --> The dynamics are therefore integrated in the Saturn–Enceladus circular restricted three-body problem, in the frame rotating with Enceladus, which is also its body-fixed frame (synchronous rotation). <!-- src: même fichier, §4 [REPRIS] -->

⟨MANQUE : orbites de Boone (NRHO-L2, halo P3), désorbitation (5.44 kg), ΔV, F1 ; paragraphe d'antériorités (texte proposé : `2026-11-23/cycle2/theoricien/LEMME_FILET.md` §3, à vérifier contre Açıkmeşe 2011).⟩

---

## 3. Guidance chain (only the safety-net sentence so far)

⟨MANQUE : SCvx de freinage, RTI, réserve β\*, garde-fou, `nurel`, phase terminale, F2.⟩

If the replan at node 38 fails, or needs virtual control above a threshold, a hand-written safety net replaces the convex guidance until touchdown: a velocity-tracking law that first cancels the horizontal velocity while retargeting the site, then descends. <!-- src: 2026-11-21/cycle4/pilote/code/mc_final_vert2.py l. 421 (déclenchement), l. 477 (terminal_pv(..., retarget=True, desc=True)), l. 224–225 (docstring), l. 236 (stationnaire tant que occupé) [REPRIS de v0.2, lu au cycle 2] --> Its commanded vertical acceleration is clipped to $g \pm a_{zc}$, with $a_{zc}$ = 0.04 m/s², before the thrust-magnitude limit is applied; at 500 N this is about 60 % of the available net vertical deceleration, $T_{\max}/m - g \approx$ 0.066 m/s². <!-- src: mc_final_vert2.py l. 223 (azc=0.04), l. 242 (np.clip(uz - gz, -azc, azc)) ; 2026-11-23/cycle1/experimentateur/ana_instr_sortie.txt l. 4 (a_net cmd 0.0400, plafond net 0.0660, fraction 0.61, graine 3214) [REPRIS] --> The safety net counts as a success in the primary criterion whenever its touchdown meets the velocity, site and propellant limits.

*(FR : phrase purement descriptive ; le mécanisme d'échec va en §9.)*

---

## 4. Navigation

⟨VIDE — EKF à 12 états (biais de carte), TRN sous 30 km, altimètre, biais d'IMU fixe dans le repère de navigation.⟩

---

## 5. Thrust deficit and compensation

⟨VIDE — seuil 0,55–0,7 %, A″ (borne $\min(1-\beta_j,1-\hat\delta)T_{\max}$ + estimateur), ablation, A‴ = A″ + `nurel`.⟩

**Success criterion (à placer ici ; texte prêt).** A run succeeds if it touches down with $\lvert v_z\rvert \le 1.5$ m/s, $v_h \le 0.5$ m/s, within 100 m of the **mapped** site, with $h_{\min} > 10$ m before the site and at most 274 kg of propellant. Reaching the **true** site (within 100 m, which also requires the map bias to be estimated) is a stricter co-criterion, reported separately and never used for a decision. <!-- src: 2026-11-23/cycle1/experimentateur/marge_azc.py l. 7, 9 (|vz| ≤ 1.5, vh ≤ 0.5, ergols ≤ 274) [REPRIS de v0.2] ; définitions 2026-11-22/confirmatoire/stats_conf3.py l. 28–31 (relues par le Reviewer au cycle 3, RESULTATS_FBV.md l. 4) ; site vrai = contact ET r_h vrai < 100 m ET h_min > 10 m : RESULTATS_FBV.md l. 36 ; FR : choix du critère du papier ouvert (QUESTIONS Q103) -->

---

## 6. Re-solvability with reserve (P25)

⟨VIDE — couverture 97,5 / 94,5 / 72,7 % aux nœuds 28–38 ; (C) non tenue sous `nurel` : résultat empirique.⟩

---

## 7. Pre-registered Monte Carlo methodology

**7.1 Why pre-registration.** A reliability claim of the form "≥ 99 %" is sensitive to analyst choices made after seeing the data: which runs count, when a campaign stops, which seeds are discarded, and which variant of a statistic is reported. All confirmatory campaigns in this paper therefore followed a written plan that was hashed (SHA-256) before the first run, and a results template, also hashed before the end of the run, that fixed every sentence of this section up to the numbers in brackets. <!-- src: 2026-11-21/cycle4/reviewer/PLAN_CONFIRMATOIRE_A3P_v3.md l. 1–3, sha b6c4f31b… ; gabarit 2026-11-22/confirmatoire/GABARIT_RESULTATS_v3.md, sha aeaca87b… [REPRIS] -->

**7.2 What the plan freezes.** Each plan fixes, before any run:
- the code, by the SHA-256 of each source file, copied into a fresh directory and checked with `sha256sum -c`; <!-- src: 2026-11-22/confirmatoire/AMENDEMENT_v3_LANCEMENT.md l. 10 [REPRIS] -->
- the run options of each arm, identical to the previous campaign except for the rule under test; <!-- src: PLAN_CONFIRMATOIRE_A3P_v3.md §1 [REPRIS] -->
- the random seeds, in ranges that no earlier result file contains (checked by scanning every result file of the repository on launch day); <!-- src: AMENDEMENT_v3_LANCEMENT.md l. 8 ; pour C3 : journal/2026-11-23.md l. 146 (aucune graine 5000–5399 dans les 490 jsonl) -->
- the table of thrust deficits δ, generated from a declared `SeedSequence` value, stratified uniform on [−2, +2] %, and hashed; <!-- src: PLAN_CONFIRMATOIRE_A3P_v3.md §1 ; C3 : SeedSequence(20261130), journal/2026-11-23.md l. 14 -->
- the success criterion (Section 5), the hypotheses and their decision rules, the co-criteria and their thresholds, and the forecasts of each author.

**7.3 Decision rules.** Reliability hypotheses are tested with the one-sided 90 % Clopper–Pearson lower bound $\underline p_{90}$ on the $n$ contiguous runs completed at a pre-declared hard-stop time $H_{\text{stop}}$. The target $\underline p_{90} \ge 0.99$ requires 0 failures in 230 runs or at most 1 failure in 388 runs. <!-- src: GABARIT_RESULTATS_v3.md l. 26, 28 [REPRIS] --> Paired comparisons between two chains on the same seeds and the same δ use the exact one-sided McNemar test at 0.05, with a Newcombe paired 90 % confidence interval on the difference of success rates. <!-- src: PLAN_CONFIRMATOIRE_A3P_v3.md l. 34 [REPRIS] --> A futility rule stops the main block early if at least 3 failures occur among its first 100 runs; it is evaluated once, at a pre-declared point. <!-- src: PLAN_CONFIRMATOIRE_A3P_v3.md l. 38 [REPRIS] --> No run is repeated or excluded. <!-- src: PLAN_CONFIRMATOIRE_A3P_v3.md l. 39 [REPRIS] -->

**7.4 Checks before and after.** Before launch, the default behaviour of the code (without the rule under test) is replayed on earlier runs and compared field by field, excluding only CPU-time and instrumentation fields; all replays were identical. <!-- src: C2 : AMENDEMENT_v3_LANCEMENT.md l. 11, 2026-11-22/cycle1/reviewer/cmp_rejeu_out.txt (4 rejeux, 516–626 champs) [REPRIS] ; C3 : 1129 et 3214, 642 feuilles, 0 différence hors fbtrace, journal/2026-11-23.md l. 146, cycle2/ingenieur/ID_sortie_fbtrace_exclu.txt --> After the run, analysis scripts hashed before the run, and one recalculation written independently, were applied to the raw result files and agreed on every decision. <!-- src: C2 : RESULTATS_v3.md l. 5–8 [REPRIS] ; C3 : cycle2/experimentateur/ana_fbv_pilote.py (sha 4a02ba8d…) et cycle3/reviewer/recalc_fbv_rev.py, RESULTATS_FBV.md §2 --> Deviations from the plan were declared in a launch amendment and a closing amendment; none affected a decision (Section 8.5).

**7.5 Campaigns.** Table [7] lists all pre-registered campaigns, including the one whose main hypothesis was rejected.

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
| C3 (23 Nov., pilot) | A″ vs A″ + modified net | NRHO-L2 | 5000–5399 (25 net pairs) | 400 / 25 pairs | H3: modified net better | accepted, 12 vs 0, p = 2.4 × 10⁻⁴ |

<!-- src: C0 : 2026-11-22/cycle1/experimentateur/CHIFFRES_CLES.md l. 24, 26 ; C1 : même fichier l. 33, 34, 36 ; C2 : 2026-11-22/cycle3/reviewer/RESULTATS_v3.md l. 18, 35, 45, 69 [REPRIS] ; C3 : cycle2/ANA_FBV_sortie.txt l. 7 et cycle3/reviewer/RESULTATS_FBV.md §2 (b = 12, c = 0, p = 2^-12) [VÉRIFIÉ : relu ce cycle]. Caveat : C0 au même standard (gabarit haché, graines réservées) ? [SUPPOSÉ, à vérifier : MANQUES rang 6]. C3 : la note de bas de tableau doit dire « parameters chosen on seen seeds ; chain A″ only ». -->

---

## 8. Results

### 8.1 Chain A at nominal thrust

At nominal thrust, chain A met the landing criterion in 350 of 350 NRHO-L2 runs (one-sided 90 % CP lower bound 99.34 %) and in 230 of 230 Halo-P3 runs (99.00 %). <!-- src: CHIFFRES_CLES.md l. 24, 26 [REPRIS] --> The median propellant use was 221.6 kg (L2) and 222.2 kg (P3), against a budget of 274 kg; the minimum of the lowest altitude reached before the landing site, $h_{\min}$, was 23.8 m (L2) and 20.8 m (P3). No safety-net activation occurred. <!-- src: CHIFFRES_CLES.md l. 24, 26 [REPRIS] --> The true landing site was reached in 329/350 (L2) and 217/230 (P3) runs. <!-- src: CHIFFRES_CLES.md l. 24, 26 [REPRIS] --> (Fig. [F3]; title must state "nominal thrust".)

### 8.2 Comparison with a classical Klumpp law

On 60 paired seeds, both the convex chain and a classical Klumpp law met the criterion in 60/60 runs; the Klumpp law used 23.6 kg more propellant [90 % CI 22.8, 24.4]. <!-- src: CHIFFRES_CLES.md l. 27 [REPRIS] --> Most of this difference (21.8 kg at nominal) is due to the tuning of the Klumpp law at the gate. <!-- src: CHIFFRES_CLES.md l. 28 [REPRIS, non recalculé] --> (Fig. [F4].)

### 8.3 First confirmatory campaign: chain A″ under thrust deficit

Without compensation, braking tolerates only about 0.55–0.7 % of unmodelled thrust deficit (success rates 26/30 at 0.5 % and 9/30 at 0.8–1 %). <!-- src: CHIFFRES_CLES.md l. 29–31, 50 [REPRIS ; deux points sur graines différentes : ordre de grandeur] --> Chain A″ adds the deficit estimate to the authority bound and to the commanded thrust (Section 5). In its pre-registered campaign, the NRHO-L2 block was stopped by its futility rule after 102 runs (99 successes; lower bound 93.57 %), so the 99 % target was not demonstrated. All three failures followed a safety-net activation (9 activations in 102 runs). <!-- src: CHIFFRES_CLES.md l. 33 [REPRIS] --> Against the uncompensated chain A on 100 paired seeds, 30 runs succeeded with A″ only and 1 with A only (exact one-sided McNemar p = 1.5 × 10⁻⁸); in the stratum δ ≥ 0.5 %, A″ succeeded in 37 of 39 runs and A in 7 of 39. <!-- src: CHIFFRES_CLES.md l. 34 [REPRIS] --> On Halo-P3, A″ succeeded in 224 of 230 runs (lower bound 95.47 %), with all six failures after a safety-net activation. <!-- src: CHIFFRES_CLES.md l. 36 [REPRIS] --> (Fig. [F6].)

### 8.4 Post-hoc diagnosis and the release rule (A‴)

*This subsection is post hoc: it uses seeds already seen.* Replays of the failed seeds attributed the residual failures to leakage of the accelerometer bias into the thrust-efficiency estimate. <!-- src: ROADMAP l. 25–27 ; journal/2026-11-21.md cycles 3–4 [REPRIS, non relu] --> We added one rule: when the virtual control of the convex subproblem exceeds $10^{-3}$ after the convex iterations, the thrust reserve $\beta_j$ of the current replan is released; the terminal set and the gate are unchanged. <!-- src: RESULTATS_v3.md l. 22 [REPRIS] ; terminal set : journal/2026-11-23.md l. 161 --> On the 15 seen failure or safety-net cases, the rule recovered 15. <!-- src: CHIFFRES_CLES.md l. 40 [REPRIS] --> On 100 fresh seeds (a 40-seed pre-pilot and a pre-registered 60-seed pilot), A‴ succeeded in 100/100 with no safety-net activation (lower bound 97.72 %), against 98/100 with 8 activations for A″ on the same seeds; this difference is not significant. <!-- src: CHIFFRES_CLES.md l. 37–38 (98/100, erratum de 97/100) ; journal/2026-11-22.md l. 90 [REPRIS] --> (Fig. [F7].)

### 8.5 Second confirmatory campaign: chain A‴

**Campaign.** The campaign comprised 390 NRHO-L2 runs with A‴ (seeds 3100–3489), a paired arm with A″ on seeds 3100–3299 (200 runs), and 230 Halo-P3 runs with A‴ (seeds 3500–3729). The thrust deficit followed a stratified uniform law on [−2, +2] %, with an honest mass flow. The accelerometer bias was drawn from $\mathcal N(0,(100\ \mu g)^2)$, constant in the navigation frame (stabilised-platform-like) and modelled consistently by the filter. Terrain-relative navigation was active below 30 km. The reserve profile $\beta^\star$ was allocated on the L2 nominal and reused for P3. <!-- src: RESULTATS_v3.md l. 22–27 [REPRIS] --> All runs were completed before the hard stop; none was repeated or excluded; the futility rule did not trigger (0 failures in the first 100 runs). <!-- src: RESULTATS_v3.md l. 10, 31 [REPRIS] -->

**Reliability.** All 390 L2 runs with A‴ met the success criterion: the one-sided 90 % CP lower bound is 99.41 %, so H1 (≥ 99.0 %) is accepted under the stated scope (Section 9). All 230 Halo-P3 runs succeeded (lower bound 99.00 %); H1′ is accepted. <!-- src: RESULTATS_v3.md l. 35, 45 ; 2026-11-22/confirmatoire/res/STATS_conf3.txt l. 55–56 ; 2026-11-22/cycle3/reviewer/recalc_moi.txt l. 6, 16 [REPRIS] --> The earlier campaign (Section 8.3) rejected the same hypothesis; the two campaigns are reported separately and are not pooled. <!-- src: RESULTATS_v3.md l. 37 [REPRIS] --> Before the campaign, the authors' forecasts were P(H1) ≈ 0.5–0.55 and P(H1′) ≈ 0.35–0.4. <!-- src: RESULTATS_v3.md l. 40–41, 47 [REPRIS] -->

**Paired comparison.** Over 200 paired seeds, 7 runs succeeded with A‴ only and 0 with A″ only (exact one-sided McNemar p = 0.0078); H2′ is supported. The success-rate difference is +0.035 (90 % Newcombe paired CI [+0.014, +0.063]). <!-- src: RESULTATS_v3.md l. 69 [REPRIS] --> All seven A″ failures followed a safety-net activation at node 38 and ended in a touchdown outside the velocity limits; the same seeds all succeeded under A‴. <!-- src: RESULTATS_v3.md l. 53–65 [REPRIS] --> By deficit stratum (D: δ ≥ 0.5 %; B: δ < 0.5 %; N ⊂ B: |δ| ≤ 0.5 %, a near-nominal subset), A″ failed 3 times in D and 4 in B, 2 of which in N; A‴ failed in none. <!-- src: RESULTATS_v3.md l. 73 ; recalc_moi.txt l. 25–27 [REPRIS] ; définition des strates (N ⊂ B) : stats_conf3.py l. 41, RESULTATS_FBV.md l. 38 [VÉRIFIÉ ce cycle par relecture] ; FR : v0.1 disait « 3 in D, 4 in B and 2 in N (N overlaps B) » : reformulé, chiffres inchangés -->

**Cost of the rule.** On the 185 pairs with touchdown and no safety net in either arm, the paired propellant difference A‴ − A″ is +0.02 kg [90 % CI −0.01, +0.06]: no measurable propellant cost. <!-- src: RESULTATS_v3.md l. 71 ; recalc_moi.txt l. 30 [REPRIS] --> The reserve was released in 148 of 390 L2 runs (194 releases) and 72 of 230 P3 runs (92 releases). The paired $h_{\min}$ difference (pairs without safety net) has a minimum of −4.48 m and a 1st percentile of −3.61 m. <!-- src: RESULTATS_v3.md l. 71, 90 [REPRIS] -->

**Co-criteria (Table [8]).**
- The secondary margin ($h_{\min}$ ≥ 20 m in ≥ 99 % of runs) was met (99.7 %). The single A‴ run below 20 m (seed 3368, 16.0 m, no safety net, normal touchdown) remained above the 10 m criterion. <!-- src: RESULTATS_v3.md l. 82, 93, 96 [REPRIS] -->
- The safety net was triggered in 2 of 390 L2 runs with A‴ (0.5 %, threshold 2 %) and in 15 of 200 paired runs with A″; on the paired seeds, A‴ triggered it once. <!-- src: RESULTATS_v3.md l. 83, 94 [REPRIS] --> In the Halo-P3 block, the safety net was triggered in 3 of 230 runs (1.3 %), all in the high-deficit stratum D (3 of 86, 3.5 %), which exceeds the pre-registered 2 % per-stratum threshold. <!-- src: recalc_moi.txt l. 16–19 ; AMENDEMENT_v3_CLOTURE.md §3 [REPRIS] --> This co-criterion is descriptive and does not condition H1′; with 86 runs, two activations already exceed it, a defect of the plan that we report. <!-- src: journal/2026-11-23.md l. 85 --> The safety net counts as a success in the primary criterion.
- No crash occurred with A‴ (A″: 7). <!-- src: RESULTATS_v3.md l. 84 [REPRIS] -->
- **True site (reported separately).** The true landing site was reached in 370/390 (94.9 %, L2) and 218/230 (94.8 %, P3) runs with A‴, and 184/200 (92.0 %) with A″. The misses are navigation errors (map bias), not guidance failures; they do not enter any decision. <!-- src: RESULTATS_v3.md l. 81 [REPRIS] ; « navigation, pas P25 » : journal/2026-11-23.md l. 69 (4212) et RESULTATS_FBV.md l. 36 (22 manques sans filet, rh_map < 100 m) [SUPPOSÉ pour C2 : la cause des 20 manques L2 n'a pas été recomptée ce cycle] -->
- The final deficit-estimate error $|\hat\delta_{\text{final}}-\delta|$ had a median of 0.027 % and a maximum of 0.129 % (L2). <!-- src: RESULTATS_v3.md l. 86 [REPRIS] -->

**Deviations.** One deviation was declared at closing: an exploratory process ran in parallel for about 3 min near the end of the campaign, on two cores. No decision of the code depends on wall-clock time, so only the CPU-time fields of 20 runs are affected; no CPU time from this campaign is reported. <!-- src: RESULTATS_v3.md l. 104–116 ; AMENDEMENT_v3_CLOTURE.md §2 E4 [REPRIS] -->

### 8.6 Exploratory runs (not pre-registered as tests)

| Question | Setting | Result |
|---|---|---|
| IMU bias frame | 300 µg bias fixed along the thrust axis vs fixed in the site frame | 4/20 vs 18/20 successes |
| Late TRN start | TRN from 5 km, 60 paired seeds | A‴ 59/60 (lower bound 93.7 %), A″ 54/60; A‴ 2 safety nets, A″ 17 |
| Computation time | 30 A‴ runs, fresh seeds, one idle core, Python + CVXPY + CLARABEL | replan median 0.37 s, 99th percentile 10.5 s, max 11.9 s; ignition max 14.0 s; solver ≈ 4 % of time |
| Thrust-to-weight, 500 N tuning frozen | A‴, 1000 N (seeds 4200–4219) and 400 N with 2400 s braking (4220–4229) | 1000 N: 19/20 (1 crash, safety net); 400 N: 4/10 (5 over the propellant budget after long hovers, 1 crash at 7.0 m/s horizontal velocity) — see Section 9 |

<!-- src: l. 1 : RESULTATS_v3.md l. 100 [REPRIS] ; l. 2 : journal/2026-11-22.md l. 229–230, borne beta.ppf(0.10, 59, 2) = 0.9367 [REPRIS] ; l. 3 : journal/2026-11-22.md l. 235–238 [REPRIS] ; l. 4 : 2026-11-23/cycle1/ingenieur/mc_tw/STATS_TW.txt l. 1 (TW_T1000 : principal 19/20, crash 1, filet 1) et l. 3 (TW_T400 : principal 4/10, filet 6) [VÉRIFIÉ : relu ce cycle] ; règle de lecture hachée : cycle1/reviewer/REGLES_T_W.md (SHA_REGLES_T_W.txt) -->

The worst replan time (12 s on the ground, in Python) stays below the 90–180 s between replans but is not negligible against the 45 s navigation step; replanning latency is not simulated. Most of the time is spent in discretisation (68 %) and problem construction (28 %), not in the solver. <!-- src: journal/2026-11-22.md l. 237–238 [REPRIS] -->

---

## 9. Limitations

⟨MANQUE : paragraphe générique — 3-DoF ; strapdown non couvert (cf. 8.6 l. 1) ; pas de relief ; masse connue ; phase terminale commandée en vitesse ; β\* alloué sur L2 ; ergols et $h_{\min}$ relevés au déclenchement du filet (ne jamais écrire qu'A‴ économise des ergols, journal/2026-11-23.md l. 86).⟩

**Safety-net stopping condition (post hoc).** The analysis below concerns the hand-written safety net (Section 3), not the convex chain, and uses a one-dimensional vertical model with perfect state knowledge. <!-- src: cycle3/theoricien/NOTE_THEORICIEN_C3.md §4, hypothèses (A1)–(A3) ; étiquette « 1-D vertical, état parfait » exigée par le Reviewer, journal/2026-11-23.md l. 156 -->

> **Assumptions.** (A1) *Vertical channel only*: the horizontal channel is ignored, except through the vertical-priority allocation. (A2) *Perfect state*: the net uses the true altitude $h$, descent rate $w=-v_z>0$ and gravity $g$. (A3) *Constant thrust deficit* $\delta\in[0,1)$ on the net arc, and the commanded net acceleration is realised up to the deficit: $a=(1-\delta)\min(g+a_c,u_{\max})-g$, with $u_{\max}=T_{\max}/m$ non-decreasing in time. Write $a_{\text{phys}}=(1-\delta)u_{\max}-g$ and $\underline a_{\text{phys}}=a_{\text{phys}}(t_0)$.
>
> **Lemma 1 (stopping bound, any law; 1-D vertical channel, perfect state).** Under (A1)–(A3), let the net start at $(h_0,w_0)$ and suppose $a(t)\le\bar a_{\text{up}}$ on the arc. A touchdown with $w_{\text{td}}\le v_{\text{td}}$ requires
> $$w_0^2\le v_{\text{td}}^2+2\,\bar a_{\text{up}}\,h_0 .$$
> No law can exceed $\bar a_{\text{up}}=a_{\text{phys}}$. The fixed-cap net cannot exceed $\bar a_{\text{up}}=a_{\text{net}}=\min\bigl(a_{zc}-\delta(g+a_{zc}),\,a_{\text{phys}}\bigr)$. For the fixed-cap net the bound is also attained, up to the boundary layer $a_{\text{net}}/k_v$.
>
> *Proof.* While $w>0$, $\mathrm d(w^2)/\mathrm dh=2a\le2\bar a_{\text{up}}$; integrate from $h_0$ to $0$. Under saturation $a=a_{\text{net}}$ and the inequality is an equality. $\square$

<!-- src: énoncé et preuve recopiés de cycle3/theoricien/NOTE_THEORICIEN_C3.md §4 (sha dans NOTE_THEORICIEN_C3.sha256), sans modification sauf l'étiquette du titre et une incise raccourcie (« while w > v_dz + a_net/k_v the command is saturated and w² = … exactly » retirée du lemme : déjà dans la preuve). Vérifications : jouet 1-D, filet1d_fbv_sortie.txt (0,01 m/s de la borne pour h0 = 150–600 m) ; v_td = 1,5 m/s : marge_azc.py l. 7 -->

At 500 N the cap $a_{zc}$ = 0.04 m/s² is the binding term, about 60 % of $T_{\max}/m-g$ (Section 3). During the net, the commanded net deceleration was exactly 0.0400 m/s² while the engine was saturated in norm ($\lVert T\rVert/T_{\max}$ = 1.000), the remaining authority going to cancelling the horizontal velocity. <!-- src: 2026-11-23/cycle1/experimentateur/ana_instr_sortie.txt l. 4–5, 14–15 [REPRIS] --> A positive deficit is not compensated once the thrust norm saturates, which is why $a_{\text{net}}$ carries $\delta$. <!-- src: NOTE_THEORICIEN_C3.md §2.4 (wcmd, mc_final_vert2.py l. 128–132 ; 5006 : 0,0385 mesuré = prédit) ; FR : appliqué pour δ > 0 seulement (δ⁺) ; Q104 ouverte --> Applied after the fact to the 43 net activations of the two earlier confirmatory campaigns, the sign of the stopping margin $h_0 - (w_0^2 - v_{\text{td}}^2)/(2a_{zc})$ separated 42 of them: all 15 vertical-velocity failures had a negative margin and all 27 recoveries a positive one. <!-- src: 2026-11-23/cycle1/experimentateur/marge_azc_sortie.txt l. 2–17, 46–47 (table {(F,F):15, (T,F):1, (T,T):27}) [REPRIS] --> With $a_{\text{net}}$ in place of $a_{zc}$, the vertical outcome of all 43 activations, and of the 25 activations of the pilot below (on fresh seeds), is classified correctly. <!-- src: NOTE_THEORICIEN_C3.md §2.3 tableau (canal vertical 43/43 et 25/25 avec a_net) ; cond_laterale_sortie.txt -->

**Hover condition (S), post hoc.** The vertical margin is not sufficient: the net retargets horizontally while it brakes, and only switches to the final descent after the target is reached. A net that does not come to a complete stop before the ground, i.e. with
$$h_s = h_0-\frac{w_0^2}{2a_{\text{net}}} < H_G = 2\ \text{m},$$
touches down while still braking and while the horizontal retargeting is active. Every horizontal-velocity failure among the 68 net activations we observed (20 of 20) is of this type, and none of the 38 activations that reached a hover failed; condition (S) classifies 42 of the 43 earlier activations and 24 of the 25 pilot activations (with $a_{zc}$ instead of $a_{\text{net}}$: 25 of 25). <!-- src: NOTE_THEORICIEN_C3.md §2.2 (définition, H_G = 2 m, l. 240 du code), §2.3 tableau (25 paires : 25/25 avec a_zc, 24/25 avec a_net, exception 5053 ; 43 filets : 42/43 dans les deux cas, exceptions 3187 / 3176 ; 68 filets : 20/20 échecs vh sans stationnaire, 0 échec parmi les 38 qui s'arrêtent) ; cond_laterale_sortie.txt ; règle observée a posteriori, journal/2026-11-23.md l. 207 --> This rule was found after seeing the data and is not proven: the horizontal channel is outside Lemma 1. The relevant stopping margin is therefore taken to $w=0$, not to $v_{\text{td}}$.

*(FR : le « 24/25 avec $a_{\text{net}}$ » et le « 25/25 avec $a_{zc}$ » sont dans le bon sens d'après le tableau du Théoricien, mais le 25/25 à $a_{zc}$ classe 5006 en « vh » alors qu'il échoue en vz : je cite le chiffre $a_{\text{net}}$ comme principal. À trancher avec le Théoricien : garder les deux ou un seul.)*

> **Proposition 3 (required-deceleration cap; 1-D vertical channel, perfect state).** Under (A1)–(A3), let the net use $\bar a=\max(a_{zc},k_{\text{fb}}a_{\text{req}})$ with $a_{\text{req}}=(w^2-v_{\text{fb}}^2)/\bigl(2(h-h_{\text{fb}})\bigr)$ for $w>v_{\text{fb}}$ and $k_{\text{fb}}\ge1$. Along any trajectory with $h>h_{\text{fb}}$,
> $$\dot a_{\text{req}}=\frac{w}{h-h_{\text{fb}}}\,(a_{\text{req}}-a).\tag{$\ast$}$$
> (i) If the command is saturated and $a_{\text{req}}(t_0)\le\underline a_{\text{phys}}$, then $a\ge a_{\text{req}}$ along the arc, $a_{\text{req}}$ is non-increasing, and $w$ reaches $v_{\text{fb}}$ at an altitude no lower than $h_{\text{fb}}$.
> (ii) If $a_{\text{req}}(t_0)>a_{\text{phys}}$, the law brakes at full vertical authority until touchdown, which is the time-optimal vertical braking. Hence, up to the boundary layer, the net reaches $w_{\text{td}}\le v_{\text{td}}$ exactly when $w_0^2\le v_{\text{td}}^2+2a_{\text{phys}}h_0$: it attains the bound of Lemma 1 for every law.
> (iii) If only $a\ge(1-\varepsilon)\bar a$ is realised, (i) still holds for $\varepsilon\le1-1/k_{\text{fb}}$ ($1/3$ at $k_{\text{fb}}=1.5$).
>
> *Proof.* With $N=w^2-v_{\text{fb}}^2$ and $D=h-h_{\text{fb}}$: $\dot N=-2wa$ and $\dot D=-w$, which give $(\ast)$. (i) Saturation and $k_{\text{fb}}\ge1$ give $a\ge\min(a_{\text{req}},a_{\text{phys}})$. While $a_{\text{req}}\le\underline a_{\text{phys}}$ this is $a\ge a_{\text{req}}$, so $\dot a_{\text{req}}\le0$ and the inequality persists. $D\to0$ with $w>v_{\text{fb}}$ would force $a_{\text{req}}\to\infty$, a contradiction. (ii) $a_{\text{req}}>a_{\text{phys}}$ implies $\bar a>a_{\text{phys}}$, so $a=a_{\text{phys}}$ and $\dot a_{\text{req}}>0$; the state persists. Optimality follows from Lemma 1. (iii) Replace $a\ge\min(\bar a,a_{\text{phys}})$ by $a\ge(1-\varepsilon)k_{\text{fb}}a_{\text{req}}\ge a_{\text{req}}$. $\square$

<!-- src: NOTE_THEORICIEN_C3.md §4, recopié sans changement sauf l'étiquette ; vérification de (*) : dérivée numérique 6e-11, RK4 1e-12 (journal/2026-11-23.md l. 154) ; jouet 1-D à 0,01 m/s de la borne physique, cycle2/theoricien/filet1d_fbv_sortie.txt -->

The price is horizontal: with vertical priority, the horizontal channel receives $\sqrt{u_{\max}^2-(g+a)^2}$, 0.093 m/s² at $a_{zc}$ and zero at $a_{\text{phys}}$; with $k_{\text{fb}}=1.5$, any activation with $a_{\text{req}}\ge$ 0.044 m/s² is braked with no horizontal authority. Neither statement bounds propellant or time, and under estimation errors the hover sinks at the descent-rate error (one low hover in 25 touched down still retargeting). The stopping-distance logic itself is classical [li2026samds]; the modified law is a remedy of the fallback, not a contribution. <!-- src: prix horizontal : cycle2/theoricien/LEMME_FILET.md Remarque (a) (0,093 / 0,044) et NOTE_THEORICIEN_C3.md §4 Remarque (a) ; hover qui s'enfonce : NOTE §3 et Remarque (b) (5072, e_vz = +0,039 m/s, h_hov 9,7 m) ; Prop. 3 avec le prix horizontal dans la même phrase : condition du Reviewer, journal l. 156 ; li2026samds : journal l. 165 -->

**Pre-registered pilot of the modified net (P7 of the template).** In a pre-registered pilot on 400 fresh seeds (5000–5399) of chain A″, which triggers the safety net more often than A‴, we replayed every run that triggered the net (25 runs) with a modified net law whose upward limit on net vertical deceleration is $\max(a_{zc},\,1.5\,a_{\text{req}})$, where $a_{\text{req}}$ is the deceleration needed to stop 20 m above the ground; its three parameters were chosen on seeds already seen. The modified law recovered 25 of 25 triggered nets against 13 of 25 for the original law (12 vs 0 discordant pairs, exact one-sided McNemar p = 2.4 × 10⁻⁴), within the propellant budget (maximum 257.5 kg, margin 16.5 kg) and with horizontal touchdown velocity at most 0.29 m/s. Because A‴ triggers the net in 0.5 % of runs, this changes its measured reliability by at most a few runs in a thousand; the reliability figures of Section 8.5 refer to the original law. The pilot is a test of one frozen law on fresh seeds, not of how it was tuned. The three parameters of the modified law were chosen on seeds already seen, and the pilot was run on chain A″ at 500 N only; the chain whose reliability is reported keeps the original net law.

<!-- src: phrases de l'issue 7 de cycle2/reviewer/GABARIT_FBV.md (sha 6ca4856f…), remplies dans cycle3/reviewer/RESULTATS_FBV.md §3, + phrase de portée §6 ; chiffres : cycle2/ANA_FBV_sortie.txt et cycle3/reviewer/RECALC_sortie.txt (25 filets, 13/25 vs 25/25, b = 12, c = 0, p = 2^-12 = 2,44e-4, max 257,53 kg graine 5273, marge 16,47 kg, vh max 0,290 m/s graine 5072) [VÉRIFIÉ : relu ce cycle, deux calculs concordants] ; 0,5 % : RESULTATS_v3.md l. 83 [REPRIS] ; contrôles 10/10 identiques : RESULTATS_FBV.md l. 32. FR : la phrase de portée répète « chosen on seeds already seen » : à fusionner à la mise en page (je garde le gabarit intact, comme il l'exige). -->

The pilot also changed the true-site outcome, which is reported separately and was not tested: on the 25 pairs, the true site was reached in 23 runs with the modified law and 12 with the original one (11 vs 0 discordant). <!-- src: RESULTATS_FBV.md l. 36 et §4 point 6 (descriptif, hors test) [VÉRIFIÉ : relu] --> In the full A″ block, 388 of 400 runs met the primary criterion (lower bound 95.6 %) and 365 of 400 reached the true site; all 12 primary failures followed a net activation. <!-- src: ANA_FBV_sortie.txt l. 7–8 [VÉRIFIÉ : relu ce cycle] ; FR : la ligne « 400/400, 99,43 % » du bras fbv est [NON PUBLIABLE] (RESULTATS_FBV.md §1) et n'apparaît pas -->

The modified law has no effect when the thrust, not the cap, is binding ($T_{\max}/m-g\le a_{zc}$): at 400 N, the six net activations of the exploratory runs were bit-identical with and without it. <!-- src: journal/2026-11-23.md l. 212–213 ; cycle3/ingenieur/CMP_FBV_sortie.txt, DIAG_fbv_sortie.txt (T_max/m − g ∈ [0,032 ; 0,036]) [REPRIS du journal, non relu] ; exploratoire -->

**Thrust-to-weight ratio.** All tuning (reserve profile $\beta^\star$, gate, net, release rule) was done at 500 N. A nominal descent from NRHO-L2 remains feasible at 1000 N (213.8 kg of propellant against 216.8 kg at 500 N, budget 274 kg), whereas at 400 N it is infeasible with the 1800 s braking duration and becomes feasible only with 2400 s (247.9 kg). <!-- src: 2026-11-23/cycle1/ingenieur/tw_rejeu/progress.txt l. 8, 21, 27, 33, 39 (+ 5,44 kg de désorbitation) ; journal/2026-11-23.md l. 56–64 [REPRIS] --> Doubling the thrust saves only 3 kg because the nominal at 1000 N inserts a ballistic arc and arrives faster at the gate. <!-- src: journal/2026-11-23.md l. 67 [REPRIS] --> With the 500 N tuning frozen, exploratory runs on fresh seeds gave 19/20 successes at 1000 N, the single failure being a net activation whose touchdown velocity (−7.83 m/s) the stopping condition above predicts with $a_{\text{net}}$ = 0.037 m/s², and 4/10 at 400 N, where five runs exceeded the propellant budget (297–314 kg) after 470–630 s of hovering in the net, and one touched down with 7.0 m/s of horizontal velocity, 745 m from the site. <!-- src: 2026-11-23/cycle1/ingenieur/mc_tw/STATS_TW.txt l. 1–5 (4219 : filet h 596,2 m, vz −10,267, td vz −7,83 ; 4220 t_hover 469,5 ; 4221 td vh 7,036, rh 745,07) [VÉRIFIÉ : relu l. 1–5 ce cycle] ; 297–314 kg et 631,5 s : STATS_TW.txt l. 4–9 [REPRIS] ; a_net = a_zc − δ(g + a_zc) = 0,037, √(10,27² − 2·0,037·596) = 7,83 : journal l. 69. FR : v0.2 écrivait « 460–630 s » ; j'écris « 470–630 s » (469,5 arrondi au plus proche). --> These runs are not a test; they show that the tuning does not transfer across thrust-to-weight ratios, and no thrust-to-weight threshold should be inferred from them. <!-- src: règle hachée 2026-11-23/cycle1/reviewer/REGLES_T_W.md (SHA_REGLES_T_W.txt) ; journal/2026-11-23.md l. 71 -->

---

## 10. Conclusion

⟨VIDE — après §1.⟩
