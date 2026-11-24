@@HEAD@@
# Papier IAC 2027 — brouillon assemblé v0.4 (Reviewer, 24 nov. 2026, cycle 1)

Note (FR). Assemblé par `reviewer/assemble_v04.py` (remplacements à occurrence unique, vérifiés par `assert`) à partir de `scripts/2026-11-23/cycle4/reviewer/PAPIER_IAC_v0_3.md`. Conventions de source inchangées (`<!-- src: … -->`, chemins relatifs à `docs/recherche/scripts/` sauf `journal/…` ; `experimentateur/…`, `theoricien/…`, `ingenieur/…`, `reviewer/…` = dossiers de la nuit du 24, `scratchpad/cycle1/`). Statuts par pièce : `reviewer/CRITIQUE.md`.

## 0. Changements depuis v0.3

| § | Changement | Origine | Statut |
|---|---|---|---|
| en-tête | ancien tableau « ce qui manque » remplacé par ce tableau ; manques restants : `reviewer/MANQUES_ENVOI_v1_8.md` | R | — |
| 1 | **rédigé** (contributions sans « first », situées face à menou2022, blackmore2010, Ridderhof, Green & Lindberg, Gao 2026, leung2023tdo, Lu & Callan via Jung) ; « consume » limité au déficit estimé | R1 + critique T | [À CONSOLIDER] (Açıkmeşe 2011 non lu) |
| 2 | « 150 N minimum » : non imposé par le planificateur ; $g_E=Gm_E/R^2$ ; **nominal harmonisé 216,8 kg** (t_b = 1800 s) avec la cause de l'écart à 217,3 kg ; phrase lander L4 (~800 kg) | T2, T7, I4, R4 | [PUBLIABLE] |
| 3 | **rédigé** = formulation du Théoricien (ex-« §4 Guidance formulation »), avec 3 corrections de l'Ingénieur (déclencheur SCvx = saut de $\hat\delta$ ; dmf l. 39 ; plafond en norme et filet) ; Table 3 des paramètres ; F2 référencée | T1 + I | [PUBLIABLE] |
| 4 | **rédigé** (Navigation, court, depuis le code : EKF à 12 états, altimètre, TRN, biais) | R | [À CONSOLIDER] (non relu par un autre rôle) |
| 5 | toujours vide sauf le critère ; renvoi de la formulation A″/A‴ au §3.5 | — | manque |
| 6 | **rédigé** = P25 v4 du Théoricien : Lemma 1, **Prop. 1** (réserve consommée par $\hat\delta$, Table 6), **Cor. 1** ; Prop. 2 retirée du corps (variante non testée) ; zone muette 100/3900 ; Iskender 2026 au §6.6 | T4, T5, V1 | [À CONSOLIDER] (LV2 non relue ligne à ligne) |
| 7 | §7.1 et §7.2 **corrigés pour C0** (plan non haché, code haché après le 1er tirage, 440–499 réutilisées par conception) ; note sous le tableau 7.5 | R3 (vérifié par I, E) | [PUBLIABLE] |
| 8 | **Tableau 8a à deux critères** (C0–C3, recalculé depuis les jsonl) en tête du §8 ; §8.4 « 17/17 » (et non 15/15) ; §8.5 graine 3277 (succès après filet) ; µg défini ; F6, F7 référencées | E1, E3, T7 | [PUBLIABLE] |
| 9 | limites génériques rédigées ; lemme du filet et Prop. 3 **déplacés en annexe A** (une inéquation (12) reste au §9) ; Q104 documentée (phrase exploratoire, `wvp` non adopté) ; condition (S) : 24/25 avec $a_{\text{net}}$ ; $H_G\to h_{\text{lock}}$ | R4 n° 6 + T, I3, T6, T7 | [PUBLIABLE] sauf Q104 [exploratoire] |
| 10 | **rédigé** (limites : 3-DoF, strapdown, relief, masse, latence 11,9 s, filet, re-solvabilité, Açıkmeşe 2011 non lu) | R1 | [PUBLIABLE] |
| A | Annexe A : Lemma A.1 et Proposition A.2 (ex-Lemma 1 et Prop. 3 du §9), texte inchangé | R4 + T | inchangé (post hoc, 1-D) |
| Réf. | renvoi à `reviewer/REFERENCES_v0_4.md` + 4 clés ajoutées (iskender2026, quan2025prisoft, lishkova2024, li2025throttle, acikmese2007) | R2, V1, T | 16 [À VÉRIFIER] |

**Non fait dans v0.4** : §2 orbites de Boone / ΔV / F1 ; §5 rédigé ; F2 à corriger (« 1 RTI iter. » → « ≤ 3 », termes de code) ; F3 titre ; passe de mise en forme (noms de code A″/A‴/`nurel`/`fbv`) ; recoupement des [REPRIS] des §6.5 et §8.
@@END HEAD@@

@@NET@@
**Safety net.** If the replan at node 38 is infeasible or needs $\lVert\nu\rVert_\infty>10^{-3}$, a hand-written safety net replaces the convex guidance until touchdown: a velocity-tracking law that first cancels the horizontal velocity while retargeting the site, then descends. Its commanded vertical acceleration is clipped to $g \pm a_{zc}$, with $a_{zc}$ = 0.04 m/s², before the thrust-magnitude limit is applied; at 500 N this is about 60 % of the available net vertical deceleration, $T_{\max}/m - g \approx$ 0.066 m/s². The safety net counts as a success in the primary criterion whenever its touchdown meets the velocity, site and propellant limits; it is analysed in Section 9 and Appendix A. <!-- src: texte de v0.3 §3 l. 65 (mc_final_vert2.py l. 421, 477, 224–225, 236, 223, 242 ; ana_instr_sortie.txt l. 4) [REPRIS de v0.2, lu au cycle 2] ; déclenchement : MF.py l. 420–421, l. 198 (FBTH = 1e-3) ; fb38=5 : RUN3 l. 8 -->
@@END NET@@

@@NOMINAL@@
At full thrust, the 274 kg of propellant would be exhausted in 1988 s. The nominal descent from NRHO-L2, with 1800 s of braking, uses 216.8 kg: 5.4 kg for the de-orbit burn (6.58 m/s) and 211.3 kg for braking, i.e. 85 % of what full thrust would burn over the braking duration. <!-- src: ingenieur/NOMINAL_L2_sortie.txt l. 1–2 (nominal_NRHO_L2.pkl : t_b = 1800 s, Nb 40, freinage 211,335 kg, désorbitation 5,439 kg, dv 6,584 m/s, total 216,774 kg ; 248,04 kg à pleine poussée sur 1800 s ; 211,335/248 = 0,852 ; 274 kg en 1988 s) [VÉRIFIÉ : lu] ; FR : v0.3 écrivait « about 2050 s and uses 217.3 kg » (TW_ENCORE) : valeur d'une grille du 11 nov. (autre code, 70 itérations, avant l'homotopie de désorbitation du 16), selon l'Ingénieur (I4) ; 216,8 kg est le nominal de toutes les campagnes ; ne pas confondre avec la médiane du plan à l'allumage par graine, 216,9 kg (C2) / 217,1 kg (C0) (experimentateur/CRITIQUE.md, I4) -->
@@END NOMINAL@@

@@L4@@
The lander of ESA's L4 study is not yet defined; its expert committee mentions a lander of about 800 kg with a free-fall final phase [esaL4report2024]. A 3-t lander powered to the ground at a thrust-to-weight ratio of 1.47 is therefore used here as a stress case for authority, not as a design proposal. <!-- src: QUESTIONS.md Q21 l. 112–113 (« ~800 kg » §5.1.2, « free fall » §4.3.2.1, relu par le Terrain) ; objection n° 4 de reviewer/RELECTURE_IAC_v0_3.md ; FR : choix « un ou deux landers » ouvert (Aug) -->
@@END L4@@

@@NAV@@
## 4. Navigation

The guidance is fed by an error-state extended Kalman filter (EKF) expressed in the site frame, with 12 states: position and velocity errors, a constant accelerometer bias, and a map bias, i.e. the offset between the true terrain and the map used by terrain-relative navigation (TRN). <!-- src: 2026-11-21/cycle4/pilote/code/mc_final_vert2.py l. 11 (EKF à état d'erreur, 9 états, repère du site), l. 163–166 (EBIAS=1 : 3 états de biais de carte, NX = 12) ; ebias=1 : run_confirmatoire_v3.sh l. 8 --> The estimate is propagated through the full nonlinear dynamics with the measured thrust acceleration, i.e. the commanded one plus the accelerometer error; the covariance uses the point-mass gravity gradient of Enceladus. <!-- src: MF.py l. 14–16 (docstring : mécanisation non linéaire, F = [[0,I,0],[G,0,−I],[0,0,0]]), l. 180–190 (Phi_Q, Van Loan) -->

Measurements are processed at every node (45 s) with a Joseph-form update. A radar altimeter is used below 20 km, with $\sigma = 1\ \text{m} + 0.01\,h$. TRN provides a three-axis position fix below 30 km, with $\sigma=\max(20\ \text{m},\,0.005\,h)$ per axis, and observes position plus map bias; the altimeter is not biased by the map. <!-- src: MF.py l. 17–18 (docstring), l. 32 (HALT = 20 km, PALT = 0.01, STRN = 20 m par défaut), l. 200–219 (MEAS : altimètre l. 202–208, TRN l. 209–213, Joseph l. 217) ; htrn=30, ptrn=0.005 : run_confirmatoire_v3.sh l. 7 --> The map bias is drawn per run with standard deviations of 40 m horizontally and 60 m vertically, consistent with the 37/36/57 m (1σ) uncertainties of the Cassini control network [bland2020shape], and is modelled in the filter as a random walk with the same initial covariance. <!-- src: smap=40 smapz=60 : run_confirmatoire_v3.sh l. 7 ; MF.py l. 160, 299 (tirage par graine), l. 166 (EBS = 40, EBSZ = 60), l. 186 (QM) ; LITTERATURE.md l. 41 --> At ignition, the estimation error is drawn from the covariance of a preceding orbit-determination filter (491 m and 0.23 m/s per axis). <!-- src: MF.py l. 12–13, l. 30 (SER0 = 491,1 m, SEV0 = 0,2291 m/s) ; FR : corrélations du filtre RF non reprises [SUPPOSÉ dans le code] -->

**Accelerometer bias.** In the second confirmatory campaign the true bias is drawn from $\mathcal N(0,(100\ \mu g)^2)$ per axis and held constant in the site frame, the case of a stabilised platform, and the filter models it consistently. A bias fixed in the body frame along the thrust axis, the case of a strapdown unit, is not observable separately from the thrust deficit; it is not covered (Sections 8.6 and 10). <!-- src: sb=9.80665e-4 m/s² = 100 µg : run_confirmatoire_v3.sh l. 8 ; MF.py l. 15 (b ~ N(0, sb²) tenu constant), l. 31 ; « inobservable séparément du déficit » : même direction que la poussée, cf. option eu_ug MF.py l. 42–43 [SUPPOSÉ : argument géométrique, non démontré] ; 4/20 : §8.6 -->

The thrust-deficit estimate that compensates the guidance (Section 3.5) uses the same accelerometer measurements. Below the gate, the terminal law uses the filter estimate frozen at the gate for the bias.
<!-- src: MF.py l. 136–146 (dh_update), l. 19 (« Phase verticale : biais tenu = erreur du filtre à la porte ») -->
@@END NAV@@

@@S71@@
The campaigns of chains A″ and A‴ (C1, C2) and the pilot C3 followed a written plan that was hashed (SHA-256) before the first run, and a results template, also hashed before the end of the run, that fixed every sentence of this section up to the numbers in brackets. The earlier campaign of chain A (C0, three segments run on 17–18 November) followed written, time-stamped plans that fixed seeds, criterion, statistics and stopping rule, but had no results template; for its largest segment the code was hashed only after the first run and checked unchanged at the end, and one 60-seed segment reused, by design, seeds already drawn under a forced safety-net configuration. <!-- src: reviewer/STATUT_PREREG_C0.md (PREREG.txt du 17 l. 1, 35–43 ; SHA256_0300.txt ; journal/2026-11-17.md l. 60, 120 ; PREREG3.txt l. 17–18 ; FB5F_L2.jsonl) ; vérifié par l'Ingénieur et l'Expérimentateur (CRITIQUE.md, R3) -->
@@END S71@@

@@LIM9@@
**Scope.** The results hold for a point-mass (three-degree-of-freedom) lander of known mass on a smooth spherical surface with a map bias, with a thrust deficit that is constant over the descent, and with an accelerometer bias held fixed in the site frame. The reserve profile $\beta^\star$ was allocated on the NRHO-L2 nominal and reused for the halo orbit, and all tuning was done at 500 N. Propellant and $h_{\min}$ of runs that trigger the safety net are recorded at the trigger, so they understate the actual use; no statement in this paper says that a chain saves propellant through the safety net. <!-- src: v0.3 §9 MANQUE (journal/2026-11-23.md l. 86) ; note du tableau Q103 (experimentateur/q103/TABLE_Q103_paper.md) ; δ constant : objection n° 8 (RELECTURE_IAC_v0_3.md) -->
@@END LIM9@@

@@STOP9@@
In a one-dimensional vertical model with perfect state knowledge and a constant deficit (Appendix A, assumptions (A1)–(A3)), a net that starts at altitude $h_0$ with descent rate $w_0$ and whose realised net upward deceleration cannot exceed $\bar a_{\text{up}}$ can touch down at $w_{\text{td}}\le v_{\text{td}}$ only if
$$w_0^2\le v_{\text{td}}^2+2\,\bar a_{\text{up}}\,h_0 , \tag{12}$$
with $\bar a_{\text{up}}=a_{\text{phys}}=(1-\delta)T_{\max}/m-g$ for any law and $\bar a_{\text{up}}=a_{\text{net}}=\min\bigl(a_{zc}-\delta(g+a_{zc}),\,a_{\text{phys}}\bigr)$ for the fixed-cap net, which attains it under saturation (Lemma A.1). <!-- src: énoncé de l'ex-Lemma 1 de v0.3 (NOTE_THEORICIEN_C3.md §4), déplacé en annexe A ; inéquation conservée au §9 à la demande du Théoricien (theoricien/CRITIQUE.md (d)) -->
@@END STOP9@@

@@Q104@@
With vertical priority under saturation (an exploratory option), the realised net deceleration returns to $a_{zc}$, and (12) predicts the touchdown speed of the four vertical failures among the 12 net activations of the pilot below with $\hat\delta>0$ (selected on the final deficit estimate) within 0.02 m/s; only one is recovered, at 1.495 m/s against a 1.5 m/s limit (exploratory, seen seeds; the option is not part of any chain reported here). <!-- src: Q104 : prévision hachée ingenieur/PREVISION_Q104_WVP.md (02:18:06, SHA_PREVISION_Q104.txt) ; résultats ingenieur/ANA_Q104_sortie.txt (5006 : 1,795 → 1,495 m/s, a_net_sat 0,0385 → 0,0400) ; recompte experimentateur/critique/recompte_q104_sortie.txt (8/12 → 9/12 principal) ; borne : theoricien/critique_q104_lemme_sortie.txt (écart ≤ 0,02 m/s) ; décision « documenter, ne pas adopter » : reviewer/CRITIQUE.md (c) -->
@@END Q104@@

@@APPA@@
## Appendix A. Safety-net stopping analysis (post hoc; one-dimensional vertical channel, perfect state)

*(FR : texte de l'ex-§9 de v0.3, inchangé sauf la numérotation (Lemma 1 → Lemma A.1, Proposition 3 → Proposition A.2, ε → ε_a) ; déplacé en annexe sur l'objection n° 6 de RELECTURE_IAC_v0_3.md, accord partiel du Théoricien.)*
@@END APPA@@

@@REFS@@
## References

Full list with AIAA formatting and verification status: `reviewer/REFERENCES_v0_4.md` (34 entries). Keys added in v0.4 by §3 and §6:
- iskender2026: Iskender, O. B., "Horizon-Dependent Tube MPC for Spacecraft Rendezvous on Elliptical Orbits with Conditional Robust Constraint Satisfaction," arXiv:2608.08921, 2026. [venue À VÉRIFIER ; lu en entier par la Veille]
- quan2025prisoft, lishkova2024, li2025throttle: as in `LITTERATURE.md` l. 179, 182, 180. [format AIAA À FAIRE]
- acikmese2007: Açıkmeşe, B., and Ploen, S. R., "Convex Programming Approach to Powered Descent Guidance for Mars Landing," *Journal of Guidance, Control, and Dynamics*, Vol. 30, No. 5, 2007. [NON LU au registre ; DOI À VÉRIFIER]
@@END REFS@@
