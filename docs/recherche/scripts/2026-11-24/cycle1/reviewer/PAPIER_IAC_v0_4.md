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

Enceladus' south polar terrain vents water from a subsurface ocean, and a landed mission there is among the themes retained for ESA's L4 class mission in the Voyage 2050 programme, with landing envisaged from the mid-2050s [esaL4report2024]. <!-- src: LITTERATURE.md l. 124 (esaL4report2024 : « lancement 2040–2045, atterrissage à partir de mi-2054, site éclairé, lander largué depuis la NRHO » ; lu en entier par WebFetch) ; l'éjection d'eau par le terrain polaire Sud n'est sourcée par aucune ligne du registre lue cette nuit [SUPPOSÉ : connaissance générale ; ajouter une réf. Cassini (Porco 2006) — À VÉRIFIER, non lue] --> Science orbits around Enceladus are strongly perturbed by Saturn, and libration-point orbits of the Saturn–Enceladus system, such as near-rectilinear halo orbits (NRHO), have been catalogued as candidate science and staging orbits [boone2026]; NASA's Orbilander concept also lands from a halo orbit [mackenzie2021]. <!-- src: PAPIERS_A_TROUVER.md l. 119 (boone2026, Table I et §II.E lus, reste survolé : [PARTIEL]) ; LITTERATURE.md l. 72 (orbilander2020report : DOI depuis une halo L1 de période 3, §3.7, [PARTIEL]) et l. 91 du registre (mackenzie2021) --> The ENCORE study, from which the representative lander of this paper is drawn, proposes a lander that descends under power to the surface. <!-- src: LITTERATURE.md l. 213 (page projet ENCORE, page web) ; ni poussée ni masse publiques (TW_ENCORE.md l. 60), d'où « representative » -->

At Saturn the one-way light time to Earth exceeds one hour, so the descent from orbit to touchdown, a few tens of minutes long, must be guided and navigated on board without ground intervention. <!-- src: calcul [SUPPOSÉ] : distance Terre–Saturne ≈ 8,0–11,1 UA, 1 UA ≈ 499 s ⇒ 66–92 min aller ; freinage nominal ≈ 1800–2050 s (PAPIER v0.3 §2) --> Convex optimisation is attractive for this on-board problem: the powered-descent problem admits a lossless convexification [luo2025dlcvx; malyuta2021tutorial], and successive convexification (SCvx) handles the remaining non-convexities with virtual control and trust regions [mao2016; szmuk2018]. <!-- src: LITTERATURE.md l. 58 (luo2025dlcvx, lu en entier), l. 139 du fichier (mao2016, intégral), l. 197 et l. 200 (Szmuk & Açıkmeşe 2018, tutoriel Malyuta 2021 : texte intégral partiel pour le tutoriel) --> Three features of Enceladus, however, are not those of the lunar and Martian cases in which these methods were developed. The gravity is weak ($g_E \approx 0.11$ m/s²) and the tidal acceleration of Saturn is not negligible near the surface, so the dynamics are those of a restricted three-body problem. A representative lander has a low thrust-to-weight ratio (1.47 at ignition), so authority, not propellant, is the binding constraint. And the landing site is defined on a map whose control network carries uncertainties of tens of metres [bland2020shape], so navigation errors enter the guidance through the replanning loop. <!-- src: PAPIER v0.3 §2 (g_E, T/W 1,47, marée 1,24 %) ; LITTERATURE.md l. 41 (bland2020shape, 37/36/57 m, [PARTIEL : lu par WebFetch]) -->

A replanning guidance loop of this kind faces a recursive-feasibility question: when the state estimate jumps after a measurement, or when the engine delivers less thrust than modelled, the next convex subproblem may have no solution. The mechanism is known: late in the descent thrust is near its maximum and no authority is left to absorb deviations [jung2024rlvmpg, after Lu and Callan [lu2023]]. <!-- src: LITTERATURE.md l. 39 (jung2024rlvmpg §IV.A, lu en entier) ; Lu & Callan 2023, JGCD 46(2), doi:10.2514/1.G007214 : [NON LU — notice NTRS sans PDF, journal/2026-11-18.md l. 16, 239] : citer seulement « as cited by Jung et al. » --> Remedies withhold part of the thrust: constant margins [jung2024rlvmpg], time-varying stochastic throttle margins obtained by covariance steering [ridderhof2019scitech; ridderhof2021thesis], and, in shrinking-horizon model predictive control, a margin released from one step to the next with a guarantee of reaching the terminal set under bounded disturbances [leung2023tdo]. <!-- src: LITTERATURE.md l. 39 ; l. 50–51 (Ridderhof thèse ch. 2 et SciTech 2019, lus en entier) ; l. 24 (leung2023tdo §5, Prop. 14, Th. 15, Rem. 17, lu en entier) --> A fixed partition of the control set between nominal and feedback parts gives deterministic re-solvability for bounded uncertainty in the robust MPC of Carson and Açıkmeşe [carson2008thesis; acikmese2011rnc]. <!-- src: LITTERATURE.md l. 169 (carson2008thesis : texte vu par WebFetch, NON compté comme lu en entier : [PARTIEL]) ; acikmese2011rnc : [ABSTRACT SEULEMENT — titre et DOI vérifiés par WebSearch le 24 nov., « A robust model predictive control algorithm for incrementally conic uncertain/nonlinear systems », IJRNC 21(5), doi:10.1002/rnc.1613 (volume À VÉRIFIER)] : la phrase ne dit rien de plus que le titre/abstract. Q72 OUVERTE. --> When a guidance problem is nevertheless infeasible, existing fallbacks move the target to the closest reachable point [blackmore2010] or negotiate mission parameters, such as the landing site or the incidence, with the engine flow held fixed [menou2022aas]. <!-- src: LITTERATURE.md l. 187 (blackmore2011tb : Tech Brief lu en entier ; JGCD 2010 non lu : [PARTIEL via résumé]) ; l. 184 (menou2022aas : lu en entier via WebFetch, Algorithme 1, contrainte 2f) -->

Thrust uncertainty is the other half of the problem. Flight reconstructions report steady thrust deviations below one percent for the Apollo 14 descent engine [avvenire1972a14dps], and adaptive allocation can estimate engine efficiency in flight from the inertial measurement unit (IMU) [green2018acp]. Robust convex formulations that account for mass and specific-impulse uncertainty tighten the glide-slope and terminal constraints rather than the thrust bounds [gao2026robmass]. <!-- src: LITTERATURE.md l. 54 (avvenire1972a14dps tab. 3, +0,7 à +0,9 %, lu en entier) ; l. 53 (green2018acp §IV éq. 10–17, lu en entier) ; l. 56 (gao2026robmass : texte intégral par WebFetch, NON compté comme lu en entier : [PARTIEL] ; « bornes de poussée non robustifiées » est dans la colonne limite du registre) --> We find that, in a convex replanning loop at a thrust-to-weight ratio of 1.5, an unmodelled thrust deficit of well under one percent is enough, in our measurements, to make the late subproblems infeasible (Section 5); once the deficit is estimated and compensated, the estimate consumes the withheld reserve in closed form (Section 6). <!-- src : correction demandée par le Théoricien (theoricien/CRITIQUE.md (b)) : « consume » n'est démontré que pour le déficit estimé (Prop. 1) -->

This paper reports an orbit-to-ground guidance chain for this setting and measures, rather than proves, its reliability. Its contributions are:
1. A sequential convex guidance chain from Saturn–Enceladus libration-point orbits to the south polar terrain, closed around a 12-state extended Kalman filter (EKF) with map-bias states and terrain-relative navigation (TRN), and evaluated in pre-registered Monte Carlo (MC) campaigns (Sections 2–4, 7).
2. The identification and measurement of a failure mechanism: an unmodelled thrust deficit of 0.55–0.7 % silently consumes the thrust reserve that each replan withholds (Section 5).
3. A compensation combining an accelerometer-based thrust-efficiency estimate in the authority bound with a rule that releases the reserve of a replan, with additional solver iterations, when its convex subproblem needs virtual control. Unlike the fallbacks above, the rule keeps the terminal set and releases only pre-allocated thrust authority; unlike the released margins of [leung2023tdo], it carries no guarantee: recursive feasibility under the release rule is not established (Section 6).
4. Two pre-registered confirmatory campaigns reported in full, including the one whose main hypothesis was rejected for futility, and the post-hoc analysis that connected them (Sections 7–8).
<!-- src contributions : 0,55–0,7 % : CHIFFRES_CLES.md l. 29–31 [REPRIS] ; règle nurel : RESULTATS_v3.md l. 22 [REPRIS] ; « terminal set unchanged » : journal/2026-11-23.md l. 161 ; P25 (C) non tenue sous nurel : MANQUES v1.7 rang 7 et CONTEXTE ; campagne négative : PAPIER v0.3 §8.3. Formulation : pas de priorité revendiquée ; la différence avec menou2022/blackmore2010 est énoncée sur l'objet relâché (autorité contre cible/paramètres), comme dans l'abstract v2.2. -->

Section 2 describes the mission and dynamics, Section 3 the guidance chain, Section 4 the navigation, and Section 5 the thrust deficit and its compensation. Section 6 states what can and cannot be said about re-solvability with a released reserve; Appendix A analyses the safety net. Section 7 gives the pre-registered MC methodology and Section 8 the results. Section 9 discusses limitations, including a post-hoc analysis of the hand-written safety net, and Section 10 concludes.

---

## 2. Mission and dynamics (partial: Boone orbits, ΔV and F1 still missing)

The lander is modelled as a point mass of 3000 kg at ignition, with 274 kg of usable propellant, a single throttleable engine of 500 N maximum thrust and a specific impulse of 370 s (a 150 N minimum thrust is assumed for the engine but not imposed by the planner in the campaigns); these values are representative and not those of a specific design. <!-- src: 2026-11-22/cycle1/experimentateur/TW_ENCORE.md l. 15–22 (simulation/descent.py l. 32–38) [REPRIS] ; T_min non imposé : mc_term_TR.py l. 75, 99–101, apo.py l. 25 (T2, vérifié par I et E) ; aucune source publique (TW_ENCORE.md l. 60) : d'où « representative » (MANQUES rang 3) --> With the surface gravity of Enceladus, $g_E = Gm_E/R^2 = 0.1135$ m/s², the thrust-to-weight ratio is 1.47 at ignition and 1.58 at the end of braking (2783 kg). <!-- src: TW_ENCORE.md l. 33, 41 [REPRIS] --> This is low: published landers start their descent at 1.8 to 3.3 (Apollo LM 1.8), and the Orbilander concept, of comparable mass at Enceladus, at 2.6; the notional Europa Lander concept requires more than 2.5 at the start of powered approach and more than 1.2 before touchdown. <!-- src: TW_ENCORE.md l. 61–63 [REPRIS dans la source : à vérifier dans Wilhite 2008 et l'étude Orbilander] ; Europa Lander : journal/2026-11-23.md l. 73 (Kulkarni, IPPW 2018, preuve faible : présentation) --> At full thrust, the 274 kg of propellant would be exhausted in 1988 s. The nominal descent from NRHO-L2, with 1800 s of braking, uses 216.8 kg: 5.4 kg for the de-orbit burn (6.58 m/s) and 211.3 kg for braking, i.e. 85 % of what full thrust would burn over the braking duration. <!-- src: ingenieur/NOMINAL_L2_sortie.txt l. 1–2 (nominal_NRHO_L2.pkl : t_b = 1800 s, Nb 40, freinage 211,335 kg, désorbitation 5,439 kg, dv 6,584 m/s, total 216,774 kg ; 248,04 kg à pleine poussée sur 1800 s ; 211,335/248 = 0,852 ; 274 kg en 1988 s) [VÉRIFIÉ : lu] ; FR : v0.3 écrivait « about 2050 s and uses 217.3 kg » (TW_ENCORE) : valeur d'une grille du 11 nov. (autre code, 70 itérations, avant l'homotopie de désorbitation du 16), selon l'Ingénieur (I4) ; 216,8 kg est le nominal de toutes les campagnes ; ne pas confondre avec la médiane du plan à l'allumage par graine, 216,9 kg (C2) / 217,1 kg (C0) (experimentateur/CRITIQUE.md, I4) -->
 Low authority, rather than propellant, is therefore the binding constraint of the problem.

Enceladus is large relative to its own Hill sphere ($R/L_H = 0.184$, against 0.020 for the Moon), so the tidal acceleration of Saturn reaches 1.24 % of Enceladus' gravity at the surface. <!-- src: docs/maree-saturne-modele-dynamique.md §4 (l. 111–150) [REPRIS] --> The dynamics are therefore integrated in the Saturn–Enceladus circular restricted three-body problem, in the frame rotating with Enceladus, which is also its body-fixed frame (synchronous rotation). <!-- src: même fichier, §4 [REPRIS] -->

The lander of ESA's L4 study is not yet defined; its expert committee mentions a lander of about 800 kg with a free-fall final phase [esaL4report2024]. A 3-t lander powered to the ground at a thrust-to-weight ratio of 1.47 is therefore used here as a stress case for authority, not as a design proposal. <!-- src: QUESTIONS.md Q21 l. 112–113 (« ~800 kg » §5.1.2, « free fall » §4.3.2.1, relu par le Terrain) ; objection n° 4 de reviewer/RELECTURE_IAC_v0_3.md ; FR : choix « un ou deux landers » ouvert (Aug) -->


⟨MANQUE : orbites de Boone (NRHO-L2, halo P3), ΔV de désorbitation (6.58 m/s, 5.44 kg), F1.⟩

---

## 3. Guidance chain

### 3.1 Site frame and state

All guidance quantities are expressed in a frame attached to the landing site. Because Enceladus rotates synchronously, the synodic frame of the circular restricted three-body problem (CR3BP), centred on Enceladus with axes $(\xi,\eta,\zeta)$ ($\xi$ away from Saturn, $\eta$ along the orbital velocity, $\zeta$ normal to the orbital plane), is also body-fixed, and the site is fixed in it. <!-- src: descent.py l. 8–11 ; notations (ξ, η, ζ) : maree-saturne-modele-dynamique.md l. 28 --> The site frame has its origin at the site, $\hat e_3$ along the local vertical and, at the south pole where south and east are undefined, $\hat e_1=-\hat\xi$ (towards Saturn) and $\hat e_2=+\hat\eta$. <!-- src: descent.py l. 13–14, site_frame l. 55–66 --> We write $C=[\hat e_1\,\hat e_2\,\hat e_3]$ for the rotation from site to synodic axes and $\vec R_S=R\,\hat e_3$ for the site position (site on the sphere of radius $R$). <!-- src: descent.py l. 100–102 -->

The state and control are those of lossless convexification (LCvx) [acikmese2007] <!-- [ABSTRACT SEULEMENT / NON LU au registre : à lire ou remplacer par malyuta2021tutorial] -->:
$$x=[\,\vec r,\ \vec v,\ z\,],\qquad z=\ln m,\qquad \text{controls } (\vec u,\sigma),\qquad \vec u=\vec T/m,\quad \lVert\vec u\rVert\le\sigma ,$$
$$\dot{\vec r}=\vec v,\qquad \dot{\vec v}=\vec a(\vec r,\vec v)+\vec u,\qquad \dot z=-\alpha\,\sigma,\qquad \alpha=\frac{1}{I_{sp}g_\oplus}. \tag{1}$$
<!-- src: descent.py l. 3–6 (docstring), f l. 168–175, B l. 195–200 ; alpha l. 41–43 (g_⊕ = G0 = 9.80665, l. 27 ; noté g_⊕ dans le papier pour ne pas heurter g_0 = Gm/R² de la note, voir table) -->
The natural acceleration $\vec a$ is the full CR3BP field near Enceladus written in the site frame: point-mass gravity of Enceladus ($Gm_E$) with $J_2=0.0025$, the exact tidal term of Saturn ($GM_S$, $\vec D$ from Enceladus to Saturn, $\lVert\vec D\rVert=a_{\text{SE}}$), and the Coriolis and centrifugal terms of the rotating frame,
$$\vec a(\vec r,\vec v)=C^\top\Big[\vec a_E(\vec r_{\text{syn}})+GM_S\Big(\tfrac{\vec D-\vec r_{\text{syn}}}{\lVert\vec D-\vec r_{\text{syn}}\rVert^3}-\tfrac{\vec D}{a_{\text{SE}}^3}\Big)-2\vec\omega\times\vec v_{\text{syn}}-\vec\omega\times(\vec\omega\times\vec r_{\text{syn}})\Big],\quad \vec r_{\text{syn}}=\vec R_S+C\vec r,\ \vec v_{\text{syn}}=C\vec v. \tag{2}$$
<!-- src: descent.py accel l. 156–164 ; gravité + J2 l. 109–117 (J2_BOONE l. 28) ; marée exacte l. 134–140 ; ω = n ζ̂ l. 103 ; D = (−a, 0, 0) l. 104 ; option saturn='exact' utilisée par la chaîne : apo.py l. 25 -->
Its Jacobian is evaluated analytically (finite differences for the $J_2$ part only). <!-- src: descent.py jac_x l. 178–193, gradient J2 par différences finies l. 124–130 --> Positions and velocities are scaled to km and km/s inside the solver; masses and times stay in kg and s. <!-- src: descent.py l. 16–17 ; apo.py l. 24–25 (L = 1e3) -->

**From CR3BP states to the site frame.** The Boone libration-point orbits are generated by SEMpy in barycentric synodic coordinates $(x,y,z)$, in units of $a_{\text{SE}}$ (Saturn–Enceladus distance) and $1/n$. A state is mapped to the site frame by a translation to Enceladus, $\xi=x-(1-\mu)$, a scaling by $a_{\text{SE}}$ and $a_{\text{SE}}n$, and the constant rotation $C^\top$:
$$\vec r=C^\top\big(a_{\text{SE}}\,[x-(1-\mu),\,y,\,z]^\top-\vec R_S\big),\qquad \vec v=C^\top\,a_{\text{SE}}\,n\,[\dot x,\,\dot y,\,\dot z]^\top. \tag{3}$$
Both steps are time-invariant because of synchronous rotation. <!-- src: descent.py from_cr3bp l. 221–234 (docstring l. 222–227) ; inverse to_cr3bp l. 236–241 ; ξ = x − (1−μ) : maree-saturne-modele-dynamique.md l. 29 -->

### 3.2 Sequential structure: de-orbit, ballistic arc, braking

The chain is sequential (F2). <!-- src: TR.py docstring l. 2–3 (« chaîne séquentielle NRHO L2, h_p = 2 km, t_lead = 960 s, t_b = 1800 s, Nb = 40 ») -->
1. **De-orbit at apoapsis.** The descent starts at the apoapsis of the Boone orbit with respect to Enceladus (maximum of the distance $r_2$ to Enceladus along the SEMpy orbit). <!-- src: apo.py start_state l. 34–39 (argmax r2 pour 'apo') --> An impulsive $\Delta\vec v$ and the arrival time $t_p$ are found by Newton iterations, with a homotopy on the target point, so that the ballistic arc reaches a true periapsis at altitude $h_p$ above the site:
$$\vec r(t_p)=h_p\,\hat e_3,\qquad (\vec r(t_p)-\vec r_c)\cdot\vec v(t_p)=0,\qquad \vec r_c=-R\,\hat e_3, \tag{4}$$
with $h_p=2$ km. <!-- src: tgt.py l. 4 (condition de périapse vrai, r_c = centre d'Encelade), l. 28–35 (F(P, y) = [x_e(T) − P, (x_e − r_c)·v_e], P = (0, 0, h_p)) ; homotopie par défaut : TR.py l. 31, l. 54–55 ; h_p = 2 km : TR.py l. 38 ; tolérance 1 m au périapse : TR.py l. 33, 46–48 ; ancien Newton direct (r·v = 0) : seq.py l. 19–42 --> The de-orbit propellant follows from the rocket equation. <!-- src: TR.py l. 59 (m1 = m0 exp(−Δv/(Isp g_⊕))) ; valeur 5,44 kg : PAPIER_IAC_v0_3.md l. 57 et 2026-11-23/cycle1/ingenieur/tw_rejeu/progress.txt [REPRIS, non relu ce cycle] -->
2. **Ballistic arc.** The lander coasts with zero thrust until the ignition time $t_c=t_p-t_{\text{lead}}$, with $t_{\text{lead}}=960$ s. <!-- src: TR.py l. 61 (ti = T − TLEAD ; xi = seq.ball(x1, 0, ti)), l. 38 (TLEAD = 960) ; seq.py ball l. 14–16 (propagation à poussée nulle) -->
3. **Braking.** From $t_c$, the braking problem of Section 3.3 is solved over a fixed duration $t_b=1800$ s on $N_b=40$ uniform intervals of 45 s, up to a gate 50 m above the site. <!-- src: TR.py l. 38 (Nb, TB = 40, 1800), l. 61 (t = linspace(ti, ti + TB, Nb + 1)) ; porte HG = 0,050 km : TR.py l. 69 -->
4. **Terminal descent.** Below the gate a velocity-tracking law brings the lander to the ground (Section 3.6).

A joint formulation in which the de-orbit burn and the ballistic arc are two extra intervals of the same successive-convexification problem also exists in the code base; it was used to check the sequential split, not in the Monte Carlo campaigns. <!-- src: apo.py l. 1–9 (grille : intervalle 0 = désorbitation, 1 = coast, puis Nb freinage), l. 87–97 ; seq.py docstring l. 1–5 (« chaîne séquentielle contre SCvx joint ») -->

### 3.3 Braking problem (successive convexification)

The dynamics (1)–(2) are discretised with a zero-order hold on the **thrust**, $\vec T_k=m_k\vec u_k$ and $\Psi_k=m_k\sigma_k$ held on $[t_k,t_{k+1}]$, which is what an engine does; the mass flow is driven by $\Psi_k$. <!-- src: apo.py one_step_TG l. 53–58 ; ROADMAP : Ψ_k = m_kσ_k est noté Γ dans le code, renommé Ψ_k (collision avec la fonction de commutation Γ) --> Around a reference $(\bar x,\bar u,\bar\sigma)$ the step is linearised exactly to first order, including the dependence of the held thrust on $z_k$:
$$x_{k+1}=A_k x_k+B_k\begin{bmatrix}\vec u_k\\ \sigma_k\end{bmatrix}+c_k+S_x\,\nu_k, \tag{5}$$
where $A_k,B_k$ come from the state-transition matrix augmented with the held thrust, $c_k$ makes the model exact at the reference, and $\nu_k\in\mathbb R^7$ is a virtual control, expressed in the scaled units $S_x=\mathrm{diag}(1\,\text{km}\cdot I_3,\ 100\ \text{m/s}\cdot I_3,\ 1)$. <!-- src: apo.py zoh_holdT l. 61–84 (Ad l. 81, Bd l. 82, cd l. 83) ; (5) : TR.py l. 97 ; S_x : seq.py l. 10 (np.r_[ones(3), 0.1·ones(3), 1.0] en km, km/s, z) -->

**Thrust bound and $\ln m$.** With $\bar a_k=T_{\max}e^{-\bar z_k}$ the maximum thrust acceleration at the reference mass, the upper bound $\sigma_k\le f_j T_{\max}e^{-z_k}$ is replaced by its tangent at $\bar z_k$,
$$\lVert\vec u_k\rVert\le\sigma_k,\qquad \sigma_k\le f_j\,\bar a_k\big(1-(z_k-\bar z_k)\big), \tag{6}$$
which is conservative because $e^{-z}$ is convex. <!-- src: TR.py l. 96–98 (zr = X[k, 6] ; sg ≤ TF·T_max/L·exp(−zr)(1 − (z − zr))) ; même forme dans apo.py l. 146–148 et seq.py ; ā_k : ROADMAP (remplace ρ_k) --> Here $f_j\le1$ is the fraction of $T_{\max}$ that replan $j$ may plan with (Sections 3.4–3.5). No lower thrust bound is imposed in the campaigns ($T_{\min}=0$ in the planner), so relaxation (6) is not the non-convex annulus of LCvx; its tightness $\lVert\vec u_k\rVert=\sigma_k$ is checked on every executed command instead (Section 3.4). <!-- src: apo.py l. 25 (Lander(T_min=0.0)) ; TR.py l. 75, l. 99–101 (borne basse seulement si tmin > 0) ; RUN3 l. 7–9 (pas d'option tmin) ; FR : le T_min = 150 N de descent.py l. 38 est une HYPOTHÈSE du code, non utilisée dans C0–C3 -->

**Constraints.** Besides (5)–(6), each convex subproblem $\mathcal P_j$ contains
- a dry-mass bound $z_k\ge\ln m_{\text{dry}}$, $m_{\text{dry}}=2726$ kg; <!-- src: TR.py l. 123 ; descent.py l. 35 -->
- an altitude floor $h\ge h_{\text{floor}}=40$ m at the nodes, linearised around the reference (the altitude is convex in $\vec r$, so the linearisation under-estimates it), and at three Hermite sub-nodes per interval where the reference is below 1.5 km; <!-- src: TR.py l. 102–105 (nœuds), l. 106–117 (sous-nœuds s = 1/4, 1/2, 3/4, HSUBH = 1,5 km), l. 69 (HFLOOR = 0,040 km) ; hsub=1 : RUN3 l. 9 ; convexité : apo.py l. 150 (commentaire) -->
- a **box gate**: the terminal state lies in a box of half-widths $w_r=30$ m and $w_v=0.5$ m/s around the gate state $x_G$ (50 m above the site, descending at 1 m/s), component-wise in the site frame;
$$\lvert C(\vec r_N-\vec r_G)\rvert\le w_r,\qquad \lvert C(\vec v_N-\vec v_G)\rvert\le w_v; \tag{7}$$
<!-- src: TR.py l. 124–127 (soft=1 : boîte dure + pénalité ℓ1), l. 69–71 (XG : HG = 50 m, VG = 1 m/s vers le bas), l. 73 (BR = 0,030 km, BV = 0,5e-3 km/s, WG = 0,1) ; options RUN3 l. 7 (soft=1 br=0.030 bv=0.0005 wg=0.1) -->
- a trust region on the state, $\lVert S_x^{-1}(x_k-\bar x_k)\rVert_\infty\le\Delta$. <!-- src: TR.py l. 123 -->

**Cost.** The subproblem maximises the final mass and penalises the virtual control and the distance to the gate centre in $\ell_1$:
$$\min\ -100\,(z_N-z_0)\;+\;\lambda\sum_k\lVert\nu_k\rVert_1\;+\;w_g\lambda\Big(\frac{\lVert C(\vec r_N-\vec r_G)\rVert_1}{1\ \text{km}}+\frac{\lVert C(\vec v_N-\vec v_G)\rVert_1}{100\ \text{m/s}}\Big),\qquad \lambda=10^3,\ w_g=0.1. \tag{8}$$
<!-- src: TR.py l. 127 (Jg), l. 130 (objectif), l. 89 (lam = 1e3) ; ROADMAP : λ = poids du virtual control, w_g relatif à λ -->
The problem is a second-order cone program solved by CLARABEL through CVXPY. <!-- src: TR.py l. 132 -->

**Successive convexification at ignition.** At ignition the subproblem is iterated to convergence from the stored nominal (warm start), with the standard trust-region logic: the ratio $\rho$ of the actual to the predicted decrease of the nonlinear cost (the same cost with the true defects $x_{k+1}-F(x_k,w_k)$ in place of $\nu$) decides whether the step is accepted; $\Delta$ is halved if $\rho<0.1$ and doubled (up to 50) if $\rho>0.7$; the iteration stops when the step is below $10^{-5}$ with $\lVert\nu\rVert_\infty<10^{-8}$, when $\Delta<10^{-4}$, or after 12 iterations. <!-- src: TR.py scvx l. 160–182 (Jnl l. 164–166 ; ρ l. 174 ; règles l. 175–181) ; it0 = 12 : MF.py l. 328 ; ROADMAP : ρ du SCvx (collision avec ρ_E de la note : on écrit ρ seul, ρ_E n'apparaît pas dans le papier) -->

**Real-time iterations at replans.** The plan is recomputed at nodes $j\in\mathcal R=\{4,8,\dots,36\}\cup\{38\}$, from the navigation estimate $\hat x_j$ (Section 4). <!-- src: MF.py l. 329 (replan = range(4, N−3, 4) ∪ {N−2}) --> Each replan performs at most three convex iterations on the remaining horizon, stopping as soon as $\lVert\nu\rVert_\infty<10^{-6}$, with a trust region sized by the innovation,
$$\Delta_j=\max\big(\Delta_0,\ \kappa\,\lVert S_x^{-1}(\hat x_j-\bar x_j)\rVert_\infty\big),\qquad \Delta_0=0.5,\ \kappa=1.5, \tag{9}$$
where $\bar x_j$ is the current plan at node $j$. <!-- src: MF.py l. 393–395 (innov, D0 = 0,5, KAP), l. 398 (KM = kmax = 3), l. 402–405 (boucle RTI, arrêt si ν < 1e-6) ; κ = 1.5 : RUN3 l. 7 ; ROADMAP : Δ_j, Δ_0, κ (κ ≠ κ_b) --> If the deficit estimate $\hat\delta$ has changed by more than 0.005 since the previous replan, the replan runs the full successive convexification of the previous paragraph instead. <!-- correction Ingénieur (ingenieur/CRITIQUE.md, T1 (i)) : déclencheur = saut de δ̂ (dpl, MF l. 90–91, 389–390), pas de f_j --> <!-- src: MF.py l. 388–390 (MODE = 'scvx' si |dpl − DHP| > DHS), l. 77 (DHS = 0,005), l. 399–400 --> Between replans, the first command of the current plan is applied with thrust held, and the plan is shifted. <!-- src: MF.py l. 451 (step_dense(xt, wtrue(wj, xt), t[j], t[j+1])), l. 464 (X, W = X[1:], W[1:]) ; TR.py step_dense l. 221–227 -->

The reference of replan $j$ is the state sequence returned by the previous convex solution, not a nonlinear propagation of its controls; it is therefore dynamically consistent only up to the linearisation error and the previous virtual control (assumption (H2) of Section 6). <!-- src: TR.py l. 152 (renvoie xx.value) ; MF.py l. 396, 404 (Xs = X.copy()) ; lemme_P25_v2.md l. 42–49 (H2) -->

### 3.4 Relaxation check (guard)

Because no lower bound is imposed, a solution may carry slack $\sigma_k>\lVert\vec u_k\rVert$, i.e. a planned mass flow that the engine would not produce. Before a plan is executed, the slack $\varsigma_k=(\sigma_k-\lVert\vec u_k\rVert)/\bar a_k$ is checked on the commands that will actually be executed before the next replan; if it exceeds $10^{-4}$, the guard extends the iterations, falls back on the previous plan, or projects the commands, in that order. <!-- src: TR.py relax_gap l. 155–157, gap_win l. 185–187, project l. 190–200, GTHR l. 203 ; MF.py guard l. 332–366 (replis a, b, c), appel l. 367 et l. 422 ; gb=1 (repli b conditionné à ν et δ̂) : RUN3 l. 9, MF.py l. 79 -->

### 3.5 Thrust reserve, deficit compensation and release rule

**Reserve.** Replan $j$ plans with $f_j=1-\beta_j$, where the reserve $\beta_j$ is kept for the navigation updates of later replans and decreases to zero at the last one:
$\beta_j=2.995\,\%$ up to node 24, then $2.31$, $1.60$, $0.81$ and $0\,\%$ at nodes 28, 32, 36 and 38. <!-- src: bstar.json (valeurs exactes 0,02995 ; 0,0231 ; 0,016 ; 0,0081 ; 0,0) ; MF.py l. 195 (BPROF), l. 386 (TF = 1 − BPROF[j]) ; RUN3 l. 8 (beta=0.02995 bprof=bstar.json) ; FR : P25_SECTION_v2 écrit « 3,0 % » : la valeur exacte est 2,995 % --> The profile $\beta^\star$ was allocated off line on the NRHO-L2 nominal by a fixed-budget convex programme (Section 6) and reused unchanged for the halo orbit. <!-- src: P25_SECTION_v2.md (Cadre) ; lemme v2 prop. 5 ; « β* alloué sur L2 et réutilisé pour P3 » : PAPIER_IAC_v0_3.md l. 144 -->

**Deficit compensation (chain A″).** An unmodelled relative thrust deficit $\delta$ makes the real thrust $(1-\delta)$ times the commanded one. <!-- src: MF.py l. 39 (DTHR), l. 149–153 (wtrue) ; mass flow suit la poussée réelle (dmf=1) : MF.py l. 39 (correction Ingénieur), RUN3 l. 8 --> Chain A″ estimates $\delta$ on board from the accelerometer, by a weighted recursive least-squares (RLS) filter on $\hat\delta=1-\langle\vec a_{\text{meas}}-\hat{\vec b},\vec u_{\text{cmd}}\rangle/\lVert\vec u_{\text{cmd}}\rVert^2$, frozen after the gate; <!-- src: MF.py dh_update l. 136–146 (observation l. 142, RLS l. 143–145, poids (‖u‖/u_max)², bornes [−0,05 ; 0,10]) ; dhf=rls : RUN3 l. 9 --> it plans in real-thrust units with
$$f_j=\min\big(1-\beta_j,\ 1-\hat\delta_j\big), \tag{10}$$
and commands $\vec u/(1-\hat\delta_j)$, clipped in norm to $T_{\max}/m$; under saturation this clipping also reduces the vertical component, which matters for the safety net (Section 9). <!-- correction Ingénieur T1 (iii), Q104 --> <!-- src: MF.py plan_bound l. 84–92 (l. 91 : dhat=3, min(tf, 1 − d)), l. 389 ; wcmd l. 128–132 (division par 1 − δ̂ puis plafond en norme) ; dhat=3 : RUN3 l. 9 --> Equation (10) shows that the reserve is consumed by the estimated deficit: with $\hat\delta_j\ge\beta_j$ the planner has no reserve left (Section 6).

**Release rule (chain A‴ = A″ + `nurel`).** If, after the real-time iterations of replan $j$, the subproblem is infeasible or $\lVert\nu\rVert_\infty>\bar\nu=10^{-3}$, the reserve of this replan is released, $f_j\leftarrow1-\hat\delta_j$, and at least three more iterations are run. Nothing else changes: the gate (7), the floor, the cost and the trust region are those of the original subproblem. <!-- src: MF.py l. 407–417 (l. 409 : condition Xn is None ou ν > nurel ; l. 410 : TF = 1 − min(δ̂ + dhm, 0,2) ; l. 411 : max(KM, 3) itérations) ; nurel=1e-3 : RUN3 l. 10 ; « terminal set unchanged » : journal/2026-11-23.md l. 161 --> The release is local to the replan in the code only in the sense that the next replan recomputes $f_{j^+}$ from (10); the plan returned after a release may therefore violate the next bound (condition (C), Section 6). <!-- src: MF.py l. 385–391 (TF recalculé à chaque replanification) -->

### 3.6 Terminal descent and safety net

**Terminal descent.** Below the gate, a velocity-tracking law commands, in the site frame, $\vec a_{\text{cmd}}=k_v(-v_G\hat e_3-\hat{\vec v})-k_p(I-\hat e_3\hat e_3^\top)\hat{\vec r}$ minus the estimated natural acceleration, clipped in norm to $T_{\max}/m$, with $k_v=0.3$ s⁻¹, $v_G=1$ m/s and $k_p=0$ (land where the lander is: horizontal velocity damping only), integrated every 0.5 s on the full dynamics until touchdown. <!-- src: MF.py terminal_v l. 258–275 (a_s = kv(−vdz UH − v_s) + kp(−P r_s), u = C⁻¹a_s − f_n, plafond u_max) ; appel l. 479 avec kp = kw['kp'] ; kp=0 : RUN3 l. 7 ; VG = 1 m/s : TR.py l. 69 ; FR : nom du gain : k_p (table ROADMAP), distinct de k_v -->

**Safety net.** If the replan at node 38 is infeasible or needs $\lVert\nu\rVert_\infty>10^{-3}$, a hand-written safety net replaces the convex guidance until touchdown: a velocity-tracking law that first cancels the horizontal velocity while retargeting the site, then descends. Its commanded vertical acceleration is clipped to $g \pm a_{zc}$, with $a_{zc}$ = 0.04 m/s², before the thrust-magnitude limit is applied; at 500 N this is about 60 % of the available net vertical deceleration, $T_{\max}/m - g \approx$ 0.066 m/s². The safety net counts as a success in the primary criterion whenever its touchdown meets the velocity, site and propellant limits; it is analysed in Section 9 and Appendix A. <!-- src: texte de v0.3 §3 l. 65 (mc_final_vert2.py l. 421, 477, 224–225, 236, 223, 242 ; ana_instr_sortie.txt l. 4) [REPRIS de v0.2, lu au cycle 2] ; déclenchement : MF.py l. 420–421, l. 198 (FBTH = 1e-3) ; fb38=5 : RUN3 l. 8 -->
 <!-- src: MF.py l. 420–421 (fbn = {N−2} pour fb38=5 ; TRIG si ν > FBTH), l. 198 (FBTH = 1e-3), l. 477 (terminal_pv(..., retarget=True, desc=True)) ; fb38=5 : RUN3 l. 8 -->

The success criterion is defined in Section 5. <!-- src: critère principal : 2026-11-22/confirmatoire/stats_conf3.py l. 28–29 (contact, h_min > 10 m, rh_map < 100 m) ; site vrai : l. 30 ; NE PAS citer le champ ok de MF.py l. 482 (h_min > 0, site vrai) -->

### 3.7 Parameters (Table [3])

| Symbol | Meaning | Value | Source |
|---|---|---|---|
| $h_p$ | targeted periapsis altitude | 2 km | TR.py l. 38 |
| $t_{\text{lead}}$ | ignition lead on periapsis | 960 s | TR.py l. 38 |
| $t_b$, $N_b$ | braking duration, intervals | 1800 s, 40 (45 s) | TR.py l. 38 |
| $\mathcal R$ | replan nodes | 4, 8, …, 36, 38 | MF.py l. 329 |
| $\lambda$ | virtual-control weight | $10^3$ | TR.py l. 89 |
| $\bar\nu$ | release threshold (A‴) and net trigger (node 38) | $10^{-3}$ | RUN3 l. 10 ; MF.py l. 198 |
| $\Delta_0$, $\kappa$ | trust-region floor and innovation gain | 0.5, 1.5 | MF.py l. 394 ; RUN3 l. 7 |
| — | iterations: ignition / replan / after release | 12 / ≤ 3 / ≥ 3 more | MF.py l. 328, 398, 411 |
| $w_r$, $w_v$, $w_g$ | gate box, $\ell_1$ weight | 30 m, 0.5 m/s, 0.1 | TR.py l. 73 ; RUN3 l. 7 |
| $x_G$ | gate | 50 m, −1 m/s | TR.py l. 69 |
| $h_{\text{floor}}$ | altitude floor | 40 m | TR.py l. 69 |
| $\beta^\star$ | reserve profile | 2.995 % → 0 | bstar.json |
| $k_v$, $k_p$ | terminal gains | 0.3 s⁻¹, 0 | MF.py l. 258 ; RUN3 l. 7 |

(Fig. [F2]: `experimentateur/figs/fig_F2_chain.png`.)

---

## 4. Navigation

The guidance is fed by an error-state extended Kalman filter (EKF) expressed in the site frame, with 12 states: position and velocity errors, a constant accelerometer bias, and a map bias, i.e. the offset between the true terrain and the map used by terrain-relative navigation (TRN). <!-- src: 2026-11-21/cycle4/pilote/code/mc_final_vert2.py l. 11 (EKF à état d'erreur, 9 états, repère du site), l. 163–166 (EBIAS=1 : 3 états de biais de carte, NX = 12) ; ebias=1 : run_confirmatoire_v3.sh l. 8 --> The estimate is propagated through the full nonlinear dynamics with the measured thrust acceleration, i.e. the commanded one plus the accelerometer error; the covariance uses the point-mass gravity gradient of Enceladus. <!-- src: MF.py l. 14–16 (docstring : mécanisation non linéaire, F = [[0,I,0],[G,0,−I],[0,0,0]]), l. 180–190 (Phi_Q, Van Loan) -->

Measurements are processed at every node (45 s) with a Joseph-form update. A radar altimeter is used below 20 km, with $\sigma = 1\ \text{m} + 0.01\,h$. TRN provides a three-axis position fix below 30 km, with $\sigma=\max(20\ \text{m},\,0.005\,h)$ per axis, and observes position plus map bias; the altimeter is not biased by the map. <!-- src: MF.py l. 17–18 (docstring), l. 32 (HALT = 20 km, PALT = 0.01, STRN = 20 m par défaut), l. 200–219 (MEAS : altimètre l. 202–208, TRN l. 209–213, Joseph l. 217) ; htrn=30, ptrn=0.005 : run_confirmatoire_v3.sh l. 7 --> The map bias is drawn per run with standard deviations of 40 m horizontally and 60 m vertically, consistent with the 37/36/57 m (1σ) uncertainties of the Cassini control network [bland2020shape], and is modelled in the filter as a random walk with the same initial covariance. <!-- src: smap=40 smapz=60 : run_confirmatoire_v3.sh l. 7 ; MF.py l. 160, 299 (tirage par graine), l. 166 (EBS = 40, EBSZ = 60), l. 186 (QM) ; LITTERATURE.md l. 41 --> At ignition, the estimation error is drawn from the covariance of a preceding orbit-determination filter (491 m and 0.23 m/s per axis). <!-- src: MF.py l. 12–13, l. 30 (SER0 = 491,1 m, SEV0 = 0,2291 m/s) ; FR : corrélations du filtre RF non reprises [SUPPOSÉ dans le code] -->

**Accelerometer bias.** In the second confirmatory campaign the true bias is drawn from $\mathcal N(0,(100\ \mu g)^2)$ per axis and held constant in the site frame, the case of a stabilised platform, and the filter models it consistently. A bias fixed in the body frame along the thrust axis, the case of a strapdown unit, is not observable separately from the thrust deficit; it is not covered (Sections 8.6 and 10). <!-- src: sb=9.80665e-4 m/s² = 100 µg : run_confirmatoire_v3.sh l. 8 ; MF.py l. 15 (b ~ N(0, sb²) tenu constant), l. 31 ; « inobservable séparément du déficit » : même direction que la poussée, cf. option eu_ug MF.py l. 42–43 [SUPPOSÉ : argument géométrique, non démontré] ; 4/20 : §8.6 -->

The thrust-deficit estimate that compensates the guidance (Section 3.5) uses the same accelerometer measurements. Below the gate, the terminal law uses the filter estimate frozen at the gate for the bias.
<!-- src: MF.py l. 136–146 (dh_update), l. 19 (« Phase verticale : biais tenu = erreur du filtre à la porte ») -->

---

## 5. Thrust deficit and compensation

⟨VIDE — seuil 0,55–0,7 %, ablation, justification de ±2 % (Apollo 14 +0,7–0,9 %, avvenire1972a14dps) et δ constant (non testé : δ dépendant de la manette) ; la formulation A″/A‴ est maintenant au §3.5 : ce §5 ne garde que le mécanisme, les chiffres et le critère.⟩

**Success criterion (à placer ici ; texte prêt).** A run succeeds if it touches down with $\lvert v_z\rvert \le 1.5$ m/s, $v_h \le 0.5$ m/s, within 100 m of the **mapped** site, with $h_{\min} > 10$ m before the site and at most 274 kg of propellant. Reaching the **true** site (within 100 m, which also requires the map bias to be estimated) is a stricter co-criterion, reported separately and never used for a decision. <!-- src: 2026-11-23/cycle1/experimentateur/marge_azc.py l. 7, 9 (|vz| ≤ 1.5, vh ≤ 0.5, ergols ≤ 274) [REPRIS de v0.2] ; définitions 2026-11-22/confirmatoire/stats_conf3.py l. 28–31 (relues par le Reviewer au cycle 3, RESULTATS_FBV.md l. 4) ; site vrai = contact ET r_h vrai < 100 m ET h_min > 10 m : RESULTATS_FBV.md l. 36 ; FR : choix du critère du papier ouvert (QUESTIONS Q103) -->

---

## 6. Re-solvability with a thrust reserve

### 6.1 Setting

At each replan $j\in\mathcal R$ the guidance solves the convex subproblem $\mathcal P_j$ of Section 3.3 from the estimate $\hat x_j$, linearised around the current plan $\bar x$. We say that $\mathcal P_j$ is *feasible without virtual control* if it has a feasible point with $\nu\equiv0$. The question of this section is whether a navigation update, i.e. the jump $\delta x_j=\hat x_j-\bar x_j$ between the estimate and the plan, can make $\mathcal P_j$ infeasible, and how much thrust has to be withheld to prevent it. <!-- src: LV2 §1 (définition « faisable sans commande virtuelle », saut δ = x̂_j − x̄_j) ; notation δx_j : ROADMAP (renomme δ du lemme v2, collision avec le déficit δ) -->

Every statement below concerns the **linearised convex subproblem** $\mathcal P_j$ (one convexification, solved exactly by the interior-point solver), not the nonlinear braking problem; the real-time iteration performs at most three such convexifications per replan, and its convergence error is not bounded. <!-- src: MF.py l. 398, 402–405 (≤ 3 itérations RTI) ; P25v2 (« à l'erreur de convergence de la RTI près ») -->

Replan $j$ plans with the fraction $f_j$ of $T_{\max}$, eq. (6); $\eta_j$ denotes the thrust-acceleration margin that replan $j$ gains over its reference. We write $j'$ and $j^+$ for the previous and next replans, $\bar a_k=T_{\max}e^{-\bar z_k}$, and $T_j=t_N-t_j$ for the remaining horizon. <!-- src: ROADMAP (ā_k, T_j, j', j⁺) ; TR.py l. 98 -->

**Assumptions.**
- **(H1) Linearised model.** On $[t_j,t_N]$ the deviation from the plan follows $\dot{\Delta\vec r}=\Delta\vec v$, $\dot{\Delta\vec v}=G(t)\Delta\vec r-2\vec\omega\times\Delta\vec v+\Delta\vec a$, with $\lVert G\rVert_2\le\omega_G^2=2Gm_E/R^3+3n^2$ ($\omega_G=9.53\times10^{-4}$ s⁻¹ at the surface). <!-- src: LV2 l. 37–43 (H1), ω_G vérifié par calc_p25.py (LV2 l. 47) ; FR : LV2 écrit GM/R³ pour la masse d'Encelade : dans le papier Gm (m = Encelade, M = Saturne, note de dynamique l. 17) -->
- **(H2) Consistent reference.** The plan satisfies the linearised dynamics of $\mathcal P_j$ exactly, or with known defects $D_k$. In the code the plan is the state of the previous convex solution, so $D_k=O(\lVert x-\bar x^{\text{old}}\rVert^2)+S_x\nu_{j'}$ is not zero in general. <!-- src: LV2 l. 42–49 ; TR.py l. 152 (xx.value) ; MF.py l. 404 -->
- **(H3) Reference thrust.** The plan uses at most the fraction $\varphi$ of the authority on the remaining nodes, $\lVert\bar u_k\rVert\le\bar\sigma_k\le\varphi\,\bar a_k$ for $k\ge j$, with $\varphi<f_j$. Without release, $\varphi=f_{j'}$. <!-- src: LV2 (H3) l. 51–52, où φ = 1 − β_{j'} ; généralisation à φ quelconque : voir note (a) en fin de fichier -->
- **(H4) Box margin.** The plan ends inside the gate box (7) with margins $\tilde w_r,\tilde w_v\ge0$. <!-- src: LV2 (H4) l. 53 -->
- **(H5) Trust-region and floor margins.** The correction built in the proof stays within $\Delta_j$ and above the altitude floor. <!-- src: LV2 (H5) l. 55–59 -->
- **(H6)** *(probabilistic statements only)* The jump is exogenous, $\delta x_j\sim\mathcal N(0,\Sigma_j)$, and its law does not depend on the reserve profile. <!-- src: LV2 (H6) l. 61 -->
- **(Hδ) Compensation (A″).** The planner uses $f_j=\min(1-\beta_j,1-\hat\delta_j)$ and commands $\vec u/(1-\hat\delta_j)$, eq. (10). <!-- src: MF.py l. 91, l. 128–132 -->
- **(Hλ′) Exact penalty.** On a bounded set of initial states and references containing the near-saturation regime, the hard subproblem ($\nu\equiv0$), when feasible, satisfies Slater's condition and has dynamics multipliers $y_j^\star$ with $\lambda>\sup\lVert y_j^\star\rVert_\infty$. <!-- src: P25v2 amendement v2.1 ; Kerrigan & Maciejowski 2000, Th. 1 (lu en entier par la Veille, 2026-11-22/cycle2/veille/NOUVEAUTE_v4.md §2–3) ; λ = 10³ : TR.py l. 89, 130 -->

### 6.2 Feasibility test

Define the minimal correction $m_j(\delta x)$ as the optimal value of the convex programme that finds the smallest two-step acceleration correction, in the reduced norm of [LV2], that brings the deviated state back into the gate box under (H1). <!-- src: LV2 §3 « Correction minimale » (m_j(δ) := min ‖α‖⋆/T² s.c. Φ_jξ_0 + L_jα ∈ boîte réduite) -->

> **Lemma 1 (sufficient feasibility test).** (i) Under (H1)–(H5), with $\eta_j=(f_j-\varphi)\min_{k\ge j}\bar a_k$, if
> $$m_j(\delta x_j)\,\big(1+\alpha\,\bar a_{\max}T_j\big)\le\eta_j, \tag{11}$$
> then $\mathcal P_j$ is feasible without virtual control.
> (ii) If (H2) holds only up to defects $D_k$, (i) holds with $\delta x_j$ replaced by $\delta x_j^{\text{eff}}=\delta x_j+\sum_k\Phi(t_j,t_{k+1})D_k$.
> (iii) Under (H6), $P(\mathcal P_j\ \text{feasible without virtual control})\ge F_j(\eta_j)$, where $F_j$ is log-concave in $\eta_j$; allocating the reserve under a fixed total budget is then a convex programme. <!-- src: LV2 Lemme 1 (l. 70–75), cor. 2 (borne fermée g_j ≥ m_j), prop. 3 (δ^eff), prop. 4–5 (version probabiliste, allocation convexe) ; ROADMAP : F_j(r), β*, B_0 ; FR : énoncés repris sans changement sauf (H3) écrite avec φ -->

The test is exact for a correction aligned with the planned thrust and conservative for an orthogonal one, because it bounds $\lVert\bar u+\Delta u\rVert$ by $\lVert\bar u\rVert+\lVert\Delta u\rVert$. Under chain A″ the test covered 97.5 %, 94.5 % and 72.7 % of the jumps observed at nodes 28–38 for $\delta=0$, 0.8 % and 2 % (30 seeds). <!-- src: P25v2 (« exact pour une correction alignée… ») ; couverture : ROADMAP l. 32 via P25v2 tableau final [REPRIS, mesuré, 30 graines] -->

### 6.3 The reserve is consumed by the deficit (chain A″)

> **Proposition 1 (released margin under compensation).** Under (Hδ), in real-time-iteration mode (no full re-convexification between $j'$ and $j$, Section 3.3), with $\hat\delta$ constant between $j'$ and $j$ and no release, the reserve left to replan $j$ and the margin it releases are
> $$1-\hat\delta-f_j=(\beta_j-\hat\delta)^+,\qquad \eta_j=\big[(\beta_{j'}-\hat\delta)^+-(\beta_j-\hat\delta)^+\big]\min_{k\ge j}\bar a_k .$$
> In particular $\eta_j=(\beta_{j'}-\beta_j)\min\bar a_k$ if $\hat\delta\le\beta_j$, and $\eta_j=0$ if $\hat\delta\ge\beta_{j'}$.
>
> *Proof.* $f_j=1-\max(\beta_j,\hat\delta)$ and $\max(\beta,\hat\delta)-\hat\delta=(\beta-\hat\delta)^+$. $\square$
<!-- src: MF.py l. 91 (min(tf, 1 − d)) ; vérification numérique de la forme fermée sur δ̂ ∈ [−5, 10] % : marge_reserve_sortie.txt l. 2 (écart max 9,0e-17) -->

With the reserve profile $\beta^\star$, the margin released between nodes 36 and 38 is 0.81 % of $T_{\max}$ at $\hat\delta\le0$, 0.31 % at $\hat\delta=0.5$ %, 0.01 % at 0.8 % and zero from 0.81 %; at $\hat\delta=2$ % the last two releases (32→36, 36→38) are zero and only 1.0 % of reserve remains after node 24, against 3.0 % at $\hat\delta=0$ (Table [6]). <!-- src: marge_reserve_sortie.txt l. 4–14 [VÉRIFIÉ : exécuté ce cycle] -->

| $\hat\delta$ | 24→28 | 28→32 | 32→36 | 36→38 | reserve after node 24 |
|---|---|---|---|---|---|
| ≤ 0 % | 0.685 | 0.710 | 0.790 | 0.810 | 2.995 |
| 0.5 % | 0.685 | 0.710 | 0.790 | 0.310 | 2.495 |
| 1.0 % | 0.685 | 0.710 | 0.600 | 0 | 1.995 |
| 2.0 % | 0.685 | 0.310 | 0 | 0 | 0.995 |

*Table [6]: margin $\eta_j/\min\bar a_k$ released at each change of $\beta^\star$, in % of $T_{\max}$, under (10) with constant $\hat\delta$. The last column is $\beta_{24}-\max(\hat\delta,0)$, the part of the reserve not already used by a positive deficit estimate.* <!-- précision de légende : experimentateur/CRITIQUE.md (d) --> <!-- src: marge_reserve_sortie.txt -->

Two consequences follow. First, a positive deficit removes the late margins first, which are those the late navigation updates (terrain-relative navigation, nodes 32–38) need; this is consistent with the drop of the measured coverage from 97.5 % to 72.7 % at $\delta=2$ % (Section 6.2), but the link is not tested. Second, an error $\hat\delta\ne\delta$ creates a systematic execution defect: the real thrust is $(1-\delta)/(1-\hat\delta)$ times the planned one, so (H6) fails and only Lemma 1 (ii) applies. <!-- src: wcmd/wtrue MF.py l. 128–132, 149–150 (poussée réelle = (1 − δ) × commande, commande = plan/(1 − δ̂)) ; « (H6) tombe » : P25v2 « Pourquoi une règle de recouvrement » ; FR : lien couverture ↔ Prop. 1 [SUPPOSÉ : cohérent, non testé] --> Proposition 1 does not explain every failure of A″: in the paired campaign, 4 of its 7 failures had $\delta<0.5$ %. <!-- src: PAPIER_IAC_v0_3.md l. 148 (3 en D, 4 en B) ; RESULTATS_v3.md l. 73 [REPRIS] -->

### 6.4 Releasing the reserve (`nurel`, chain A‴)

The release rule (Section 3.5) uses the virtual control as an infeasibility detector. Two facts make this possible.
- *Without any assumption on $\lambda$:* if $\mathcal P_j$ is infeasible without virtual control, every minimiser of the penalised problem has $\nu\ne0$. An infeasible replan is therefore never missed, except when $0<\lVert\nu\rVert_\infty\le\bar\nu$; in the second campaign, 100 of the 3900 NRHO-L2 replans (2.6 %) ended with $10^{-6}\le\lVert\nu\rVert_\infty\le10^{-3}$ and were executed without release (exploratory count). <!-- zone muette : theoricien/zone_nu_sortie.txt, recompte experimentateur/critique/recompte_zone_nu_sortie.txt (100/3900 strictement sans libération) --> <!-- src: P25v2 amendement v2.1 (« asymétrie, sans hypothèse ») ; ν̄ = 10⁻³ : RUN3 l. 10 -->
- *Under (Hλ′):* if $\mathcal P_j$ is feasible without virtual control, every minimiser has $\nu=0$, so $\lVert\nu\rVert_\infty>\bar\nu$ is not a false alarm. Near the authority limit the multipliers can grow without bound and (Hλ′) may fail, in the direction of false alarms; (Hλ′) was not checked for $\lambda=10^3$. <!-- src: Kerrigan & Maciejowski 2000 §5 via P25v2 v2.1 ; « non vérifiée » : P25v3 -->

After a release at node $j_r$, the plan uses up to $f=1-\hat\delta_{j_r}$, but the next replan returns to $f_{j_r^+}=\min(1-\beta_{j_r^+},1-\hat\delta_{j_r^+})$. Whether the released plan is still an admissible reference at $j_r^+$ is the condition
$$\text{(C)}\qquad \varphi_r:=\max_{k\ge j_r^+}\frac{\bar\sigma^{(r)}_k}{\bar a_k}\ \le\ f^{\text{A″}}_{j_r}=1-\max(\beta_{j_r},\hat\delta_{j_r}),$$
i.e. the tail of the released plan does not use the released reserve. <!-- src: P25v2 « Règle de recouvrement » ((C) écrite 1 − ‖u^(r)_k‖/ā_k ≥ 1 − f^{A″}_{j_r}) ; FR : réécrite ici avec σ̄ (borne réelle de (6)) au lieu de ‖u‖, équivalent quand la relaxation est serrée (garde-fou, §4.4) -->

> **Corollary 1 (global release, as tested).** For the rule of the campaigns, which releases the reserve on the whole remaining plan, Lemma 1 applies at $j_r^+$ with
> $$\eta_{j_r^+}=\big(f_{j_r^+}-\varphi_r\big)\min_{k\ge j_r^+}\bar a_k ,$$
> which is no smaller than without release if (C) holds, smaller if it fails, and negative — the test certifies nothing — if the released plan uses more than $f_{j_r^+}$ on some later node. In that case feasibility at $j_r^+$ rests on the next detection and release.
>
> *Proof.* Lemma 1 (i) with $\varphi=\varphi_r$ in (H3). $\square$
<!-- src: MF.py l. 409–410 (TF = 1 − min(δ̂ + dhm, 0,2) pour tout le plan), l. 385–391 (borne recalculée au plan suivant) ; FR : voir note (a) -->

The rule that was tested is the global one. A variant that releases the reserve only on the commands executed before $j_r^+$ would satisfy (C) by construction and keep the margin of Lemma 1 at $j_r^+$; it was **not** tested. <!-- ex-Prop. 2 du Théoricien, retirée du corps (non testée) : S6_P25_v4.md l. 78–81 --> <!-- src: P25v2 tableau « Variante locale en MC : non testée » ; P25v3 -->

### 6.5 What the campaign shows about (C)

(C) is not logged directly; its indirect signature is a re-trigger of the rule at a later replan. In the second confirmatory campaign the rule fired in 148 of 390 NRHO-L2 runs (194 releases) and 72 of 230 halo runs (92 releases). After an initial release, a later replan triggered it again in 32 of 148 L2 runs and 18 of 72 halo runs, 13 and 9 of them at the very next replan. The excess of late triggers (nodes ≥ 28) after an early one (≤ 24) was small and not significant (L2: 14/132 against 16/258, Fisher p = 0.091; halo: 5/63 against 9/167, p = 0.33). The five safety-net activations of A‴ all occurred in multiply-triggered runs, with 8–12 m/s of horizontal velocity at node 38; two (L2) show the early-then-late pattern that a violation of (C) would produce, three (halo) only late triggers at nodes 36 and 38. All five nets met the primary criterion. *(Post hoc, exploratory: none of these counts was pre-registered except the release count.)* <!-- src: P25v3 tableau « (C) dans la campagne » ; cond_C_v3_sortie.txt, cond_C_v3b_sortie.txt (2026-11-22/cycle3/theoricien) [REPRIS : vérifiés au cycle 3 du 22, non recalculés ce cycle] ; 148/390, 194 ; 72/230, 92 : aussi PAPIER_IAC_v0_3.md l. 150 -->

Hence (C) is not structural for the tested rule: it held after a single trigger in 78 % (L2) and 75 % (halo) of the triggered runs, and Corollary 1 then gives back the nominal margin; in the other runs the measured reliability rests on repeated detection, not on Lemma 1. <!-- src: P25v3 « Lecture » (78 %, 75 %) = 1 − 32/148, 1 − 18/72 [VÉRIFIÉ : arithmétique, 116/148 = 0,784, 54/72 = 0,75] -->

### 6.6 Positioning

The released-margin mechanism follows Leung and Kolmanovsky [leung2023tdo]; sizing the reserve from navigation statistics relates to stochastic throttle margins [ridderhof2019scitech; ridderhof2021thesis]. Worst-case thrust and mass uncertainty has been folded into the input tightening of a tube MPC for rendezvous [iskender2026], without online estimation. <!-- iskender2026 : arXiv:2608.08921, éq. 12 et 17e, lu en entier par la Veille (V1), vérifié par le Théoricien (theoricien/CRITIQUE.md (c)) --> Re-solvability through a fixed control partition is due to Carson [carson2008thesis]; our partition decreases and is sized by navigation. The release rule follows the same principle as priority-driven constraint softening [quan2025prisoft], with the virtual control as detector. Divert feasibility under navigation uncertainty has been assessed with stochastic controllable sets [lishkova2024], without thrust or dynamics uncertainty, and replanning under a throttling fault [li2025throttle] assumes the fault diagnosed; here the deficit is unmodelled and estimated online. <!-- src: P25v3 « Positionnement » (texte inchangé) ; FR : Carson 2008 et Açıkmeşe–Carson–Bayard 2011 NON LUS (bloquant nouveauté, CONTEXTE.md) : la phrase « fixed control partition » reste [SUPPOSÉ : abstract / lecture indirecte] -->

**Latency.** Replanning is modelled as instantaneous. With a latency $L_c$ and latency compensation, Lemma 1 holds with $T_j-L_c$ in place of $T_j$; the required correction grows by $(T_j/(T_j-L_c))^2$ in position and $T_j/(T_j-L_c)$ in velocity; for the worst replan time measured on the ground (12 s), this is a factor 1.33 in position and 1.15 in velocity at node 38, the last replan. <!-- src: P25v2 « Latence » (tableau L = 23 s : ×1,80 / ×1,34 au nœud 38) ; 12 s : PAPIER_IAC_v0_3.md l. 172 ; facteurs pour 12 s : T_j = 90 s → (90/78)² = 1,331 et 90/78 = 1,154 [VÉRIFIÉ : arithmétique] ; FR : latence notée L_c (L est l'unité de longueur du code et la latence dans P25v2) ; P25v2 donnait ×1,31/×1,15 au nœud 36 pour 23 s, ne pas confondre -->

### 6.7 Status of the statements (Table [6b])

| Statement | Status |
|---|---|
| Lemma 1 (i)–(iii): feasibility test, defects, probabilistic version, convex allocation | proved [LV2] <!-- [À CONSOLIDER] preuve de LV2 non relue ligne à ligne ce cycle --> |
| Proposition 1: reserve consumed by the estimated deficit | proved (one line); closed form checked numerically (two independent scripts) |
| Window-limited release (variant) | **not tested** |
| Corollary 1: margin after a global release depends on (C) | proved (Lemma 1 with $\varphi=\varphi_r$) |
| Detection: infeasibility never missed above $\bar\nu$ | proved, for the convex subproblem; RTI convergence error not bounded |
| No false alarm | under (Hλ′), **not verified** for $\lambda=10^3$ |
| Coverage of the test under A″ (97.5 / 94.5 / 72.7 %) | measured, 30 seeds |
| (C) in the campaign (re-triggers 32/148, 18/72) | measured indirectly, post hoc |
| Reliability of A‴ | pre-registered campaign (Section 8.5) |
| Recursive feasibility of A‴ | **not established** (abstract) |


---

## 7. Pre-registered Monte Carlo methodology

**7.1 Why pre-registration.** A reliability claim of the form "≥ 99 %" is sensitive to analyst choices made after seeing the data: which runs count, when a campaign stops, which seeds are discarded, and which variant of a statistic is reported. The campaigns of chains A″ and A‴ (C1, C2) and the pilot C3 followed a written plan that was hashed (SHA-256) before the first run, and a results template, also hashed before the end of the run, that fixed every sentence of this section up to the numbers in brackets. The earlier campaign of chain A (C0, three segments run on 17–18 November) followed written, time-stamped plans that fixed seeds, criterion, statistics and stopping rule, but had no results template; for its largest segment the code was hashed only after the first run and checked unchanged at the end, and one 60-seed segment reused, by design, seeds already drawn under a forced safety-net configuration. <!-- src: reviewer/STATUT_PREREG_C0.md (PREREG.txt du 17 l. 1, 35–43 ; SHA256_0300.txt ; journal/2026-11-17.md l. 60, 120 ; PREREG3.txt l. 17–18 ; FB5F_L2.jsonl) ; vérifié par l'Ingénieur et l'Expérimentateur (CRITIQUE.md, R3) -->
 <!-- src: 2026-11-21/cycle4/reviewer/PLAN_CONFIRMATOIRE_A3P_v3.md l. 1–3, sha b6c4f31b… ; gabarit 2026-11-22/confirmatoire/GABARIT_RESULTATS_v3.md, sha aeaca87b… [REPRIS] -->

**7.2 What the plan freezes.** Each plan fixes, before any run:
- the code, by the SHA-256 of each source file, copied into a fresh directory and checked with `sha256sum -c`; <!-- src: 2026-11-22/confirmatoire/AMENDEMENT_v3_LANCEMENT.md l. 10 [REPRIS] -->
- the run options of each arm, identical to the previous campaign except for the rule under test; <!-- src: PLAN_CONFIRMATOIRE_A3P_v3.md §1 [REPRIS] -->
- the random seeds, in ranges that no earlier result file contains (checked by scanning every result file of the repository on launch day), except seeds 440–499 of C0, reused by design to pair a safety-net cost measurement; <!-- src: AMENDEMENT_v3_LANCEMENT.md l. 8 ; pour C3 : journal/2026-11-23.md l. 146 (aucune graine 5000–5399 dans les 490 jsonl) -->
- the table of thrust deficits δ, generated from a declared `SeedSequence` value, stratified uniform on [−2, +2] %, and hashed; <!-- src: PLAN_CONFIRMATOIRE_A3P_v3.md §1 ; C3 : SeedSequence(20261130), journal/2026-11-23.md l. 14 -->
- the success criterion (Section 5), the hypotheses and their decision rules, the co-criteria and their thresholds, and the forecasts of each author.

**7.3 Decision rules.** Reliability hypotheses are tested with the one-sided 90 % Clopper–Pearson lower bound $\underline p_{90}$ on the $n$ contiguous runs completed at a pre-declared hard-stop time $H_{\text{stop}}$. The target $\underline p_{90} \ge 0.99$ requires 0 failures in 230 runs or at most 1 failure in 388 runs. <!-- src: GABARIT_RESULTATS_v3.md l. 26, 28 [REPRIS] --> Paired comparisons between two chains on the same seeds and the same δ use the exact one-sided McNemar test at 0.05, with a Newcombe paired 90 % confidence interval on the difference of success rates. <!-- src: PLAN_CONFIRMATOIRE_A3P_v3.md l. 34 [REPRIS] --> A futility rule stops the main block early if at least 3 failures occur among its first 100 runs; it is evaluated once, at a pre-declared point. <!-- src: PLAN_CONFIRMATOIRE_A3P_v3.md l. 38 [REPRIS] --> No run is repeated or excluded. <!-- src: PLAN_CONFIRMATOIRE_A3P_v3.md l. 39 [REPRIS] -->

**7.4 Checks before and after.** Before launch, the default behaviour of the code (without the rule under test) is replayed on earlier runs and compared field by field, excluding only CPU-time and instrumentation fields; all replays were identical. <!-- src: C2 : AMENDEMENT_v3_LANCEMENT.md l. 11, 2026-11-22/cycle1/reviewer/cmp_rejeu_out.txt (4 rejeux, 516–626 champs) [REPRIS] ; C3 : 1129 et 3214, 642 feuilles, 0 différence hors fbtrace, journal/2026-11-23.md l. 146, cycle2/ingenieur/ID_sortie_fbtrace_exclu.txt --> After the run, analysis scripts hashed before the run, and one recalculation written independently, were applied to the raw result files and agreed on every decision. <!-- src: C2 : RESULTATS_v3.md l. 5–8 [REPRIS] ; C3 : cycle2/experimentateur/ana_fbv_pilote.py (sha 4a02ba8d…) et cycle3/reviewer/recalc_fbv_rev.py, RESULTATS_FBV.md §2 --> Deviations from the plan were declared in a launch amendment and a closing amendment; none affected a decision (Section 8.5).

**7.5 Campaigns.** Table [7] lists all pre-registered campaigns, including the one whose main hypothesis was rejected.

| Campaign | Chain | Orbit | Seeds | n | Hypothesis | Outcome |
|---|---|---|---|---|---|---|
| C0 (17–18 Nov.)\* | A, nominal thrust | NRHO-L2 | 190–419, 440–499, 730–789 | 350 | reliability ≥ 99 % | 350/350, $\underline p_{90}$ = 99.34 % |
| C0\* | A, nominal thrust | Halo-P3 | 190–419 (same seeds as L2) | 230 | reliability ≥ 99 % | 230/230, 99.00 % |
| C1 (21 Nov.) | A″ | NRHO-L2 | 1100–1201 | 102 | H1: ≥ 99 % | rejected (futility), 99/102, 93.57 % |
| C1 | A″ vs A | NRHO-L2 | 1100–1199 | 100 pairs | H2: A″ better | 30 vs 1, p = 1.5 × 10⁻⁸ |
| C1 | A″ | Halo-P3 | 1500–1729 | 230 | H1′: ≥ 99 % | rejected, 224/230, 95.47 % |
| C2 (22 Nov.) | A‴ | NRHO-L2 | 3100–3489 | 390 | H1: ≥ 99 % | accepted, 390/390, 99.41 % |
| C2 | A‴ | Halo-P3 | 3500–3729 | 230 | H1′: ≥ 99 % | accepted, 230/230, 99.00 % |
| C2 | A‴ vs A″ | NRHO-L2 | 3100–3299 | 200 pairs | H2′: A‴ better | 7 vs 0, p = 0.0078 |
| C3 (23 Nov., pilot) | A″ vs A″ + modified net | NRHO-L2 | 5000–5399 (25 net pairs) | 400 / 25 pairs | H3: modified net better | accepted, 12 vs 0, p = 2.4 × 10⁻⁴ |

<!-- src: C0 : 2026-11-22/cycle1/experimentateur/CHIFFRES_CLES.md l. 24, 26 ; C1 : même fichier l. 33, 34, 36 ; C2 : 2026-11-22/cycle3/reviewer/RESULTATS_v3.md l. 18, 35, 45, 69 [REPRIS] ; C3 : cycle2/ANA_FBV_sortie.txt l. 7 et cycle3/reviewer/RESULTATS_FBV.md §2 (b = 12, c = 0, p = 2^-12) [VÉRIFIÉ : relu ce cycle]. C0 : statut tranché le 24, reviewer/STATUT_PREREG_C0.md (vérifié aussi par I et E) -->

\*C0: written, time-stamped plans without a results template; see Section 7.1. The L2 and P3 series share seeds and are not pooled. C3: net parameters chosen on seen seeds; chain A″ only.

---

## 8. Results

### 8.0 All campaigns under both criteria (Table [8a])

<!-- src : experimentateur/q103/TABLE_Q103_paper.md (q103_deux_criteres.py → q103_sortie.txt, recalculé depuis les jsonl le 24 nov., relancé à l'identique par l'Ingénieur) ; bornes des lignes « net seeds only » retirées par le Reviewer (sous-population choisie, pas une fiabilité) -->

| Campaign | Chain | Orbit | Seeds | $n$ | Primary: mapped site | $\underline p_{90}$ | True site | $\underline p_{90}$ | min $h_{\min}$ (m) | Propellant mean / max (kg) | Net activations |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C0\* | A | NRHO-L2 | 190–419, 440–499, 730–789 | 350 | 350/350 | 99.34 % | 329/350 | 92.03 % | 23.8 | 222.0 / 230.6 | 0 |
| C0\* | A | Halo-P3 | 190–419 | 230 | 230/230 | 99.00 % | 217/230 | 91.86 % | 20.8 | 222.6 / 234.8 | 0 |
| C1 | A″ | NRHO-L2 | 1100–1201 | 102 | 99/102 | 93.57 % | 93/102 | 86.43 % | 23.3 | 222.8 / 266.4 | 9 |
| C1 | A (paired arm) | NRHO-L2 | 1100–1199 | 100 | 68/100 | 61.29 % | 64/100 | 57.18 % | 14.4 | 221.5 / 263.3 | 40 |
| C1 | A″ | Halo-P3 | 1500–1729 | 230 | 224/230 | 95.47 % | 212/230 | 89.40 % | 20.0 | 223.2 / 263.1 | 14 |
| C2 | A‴ | NRHO-L2 | 3100–3489 | 390 | 390/390 | 99.41 % | 370/390 | 93.13 % | 16.0 | 221.7 / 247.7 | 2 |
| C2 | A‴ | Halo-P3 | 3500–3729 | 230 | 230/230 | 99.00 % | 218/230 | 92.37 % | 23.3 | 222.6 / 236.9 | 3 |
| C2 | A″ (paired arm) | NRHO-L2 | 3100–3299 | 200 | 193/200 | 94.18 % | 184/200 | 88.96 % | 22.1 | 222.2 / 255.2 | 15 |
| C2 | A‴ on the same 200 seeds | NRHO-L2 | 3100–3299 | 200 | 200/200 | 98.86 % | 191/200 | 92.99 % | 23.5 | 221.7 / 232.2 | 1 |
| C3 (pilot) | A″ | NRHO-L2 | 5000–5399 | 400 | 388/400 | 95.59 % | 365/400 | 89.16 % | 18.7† | 222.0 / 247.0 | 25 |
| C3 (pilot) | A″, net seeds only | NRHO-L2 | 25 seeds | 25 | 13/25 | — | 12/25 | — | —† | 228.6 / 247.0 | 25 |
| C3 (pilot) | A″ + fbv net, same 25 seeds | NRHO-L2 | 25 seeds | 25 | 25/25 | — | 23/25 | — | —† | 242.9 / 257.5 | 25 |

**Paired tests under both criteria** (exact one-sided McNemar; "X only / Y only" = discordant pairs):

| Comparison | Pairs | Primary: X only / Y only, $p$ | True site: X only / Y only, $p$ |
|---|---|---|---|
| C1: A″ vs A | 100 | 30 / 1, $1.5\times10^{-8}$ | 28 / 1, $5.6\times10^{-8}$ |
| C2: A‴ vs A″ | 200 | 7 / 0, 0.0078 | 7 / 0, 0.0078 |
| C3: A″ + fbv vs A″ (net seeds) | 25 | 12 / 0, $2.4\times10^{-4}$ | 11 / 0, $4.9\times10^{-4}$ |

*Notes.* Primary criterion (pre-registered, used for every decision): touchdown with $|v_z|\le1.5$ m/s, $v_h\le0.5$ m/s, propellant $\le$ 274 kg, $h_{\min}>10$ m, and horizontal distance to the **mapped** site < 100 m. True site: same, with the distance to the **true** site < 100 m; it is reported only and enters no decision. $\underline p_{90}$: one-sided 90 % Clopper–Pearson lower bound. Propellant and $h_{\min}$ are over all runs; for runs with a safety-net activation they are recorded when the net is triggered (node 38), so they understate the true use and (†) $h_{\min}$ is the altitude at the trigger (≥ 192 m in the C3 net seeds); the C3 row min $h_{\min}$ = 18.7 m comes from a run without net. Of the runs that meet the primary criterion but miss the true site, at most two per row followed a net activation (C1 A: 1; C1 P3: 1; C2 L2: 1; C3 A″: 1; C3 fbv: 2); all others occurred without one, i.e. they are navigation (map-bias) misses, not guidance failures. C3 is a pilot whose net parameters were chosen on seen seeds, with chain A″ only. \*C0: see Section 7.1. No campaign reaches 99 % at the true site (highest lower bound 93.1 %).

### 8.1 Chain A at nominal thrust

At nominal thrust, chain A met the landing criterion in 350 of 350 NRHO-L2 runs (one-sided 90 % CP lower bound 99.34 %) and in 230 of 230 Halo-P3 runs (99.00 %). <!-- src: CHIFFRES_CLES.md l. 24, 26 [REPRIS] --> The median propellant use was 221.6 kg (L2) and 222.2 kg (P3), against a budget of 274 kg; the minimum of the lowest altitude reached before the landing site, $h_{\min}$, was 23.8 m (L2) and 20.8 m (P3). No safety-net activation occurred. <!-- src: CHIFFRES_CLES.md l. 24, 26 [REPRIS] --> The true landing site was reached in 329/350 (L2) and 217/230 (P3) runs. <!-- src: CHIFFRES_CLES.md l. 24, 26 [REPRIS] --> (Fig. [F3]; title must state "nominal thrust".)

### 8.2 Comparison with a classical Klumpp law

On 60 paired seeds, both the convex chain and a classical Klumpp law met the criterion in 60/60 runs; the Klumpp law used 23.6 kg more propellant [90 % CI 22.8, 24.4]. <!-- src: CHIFFRES_CLES.md l. 27 [REPRIS] --> Most of this difference (21.8 kg at nominal) is due to the tuning of the Klumpp law at the gate. <!-- src: CHIFFRES_CLES.md l. 28 [REPRIS, non recalculé] --> (Fig. [F4].)

### 8.3 First confirmatory campaign: chain A″ under thrust deficit

Without compensation, braking tolerates only about 0.55–0.7 % of unmodelled thrust deficit (success rates 26/30 at 0.5 % and 9/30 at 0.8–1 %). <!-- src: CHIFFRES_CLES.md l. 29–31, 50 [REPRIS ; deux points sur graines différentes : ordre de grandeur] --> Chain A″ adds the deficit estimate to the authority bound and to the commanded thrust (Section 5). In its pre-registered campaign, the NRHO-L2 block was stopped by its futility rule after 102 runs (99 successes; lower bound 93.57 %), so the 99 % target was not demonstrated. All three failures followed a safety-net activation (9 activations in 102 runs). <!-- src: CHIFFRES_CLES.md l. 33 [REPRIS] --> Against the uncompensated chain A on 100 paired seeds, 30 runs succeeded with A″ only and 1 with A only (exact one-sided McNemar p = 1.5 × 10⁻⁸); in the stratum δ ≥ 0.5 %, A″ succeeded in 37 of 39 runs and A in 7 of 39. <!-- src: CHIFFRES_CLES.md l. 34 [REPRIS] --> On Halo-P3, A″ succeeded in 224 of 230 runs (lower bound 95.47 %), with all six failures after a safety-net activation. <!-- src: CHIFFRES_CLES.md l. 36 [REPRIS] --> (Fig. [F6]: `experimentateur/figs/fig_F6_H2_bw.png`.)

### 8.4 Post-hoc diagnosis and the release rule (A‴)

*This subsection is post hoc: it uses seeds already seen.* Replays of the failed seeds attributed the residual failures to leakage of the accelerometer bias into the thrust-efficiency estimate. <!-- src: ROADMAP l. 25–27 ; journal/2026-11-21.md cycles 3–4 [REPRIS, non relu] --> We added one rule: when the virtual control of the convex subproblem exceeds $10^{-3}$ after the convex iterations, the thrust reserve $\beta_j$ of the current replan is released; the terminal set and the gate are unchanged. <!-- src: RESULTATS_v3.md l. 22 [REPRIS] ; terminal set : journal/2026-11-23.md l. 161 --> On the 17 seen failure or safety-net cases, the rule recovered all 17. <!-- src: experimentateur/verif8/verif_s8_sortie.txt l. 12 (« graines vues nurel : 17/17 principal, filets 0 ») ; v0.3 écrivait 15 (CHIFFRES_CLES.md l. 40) : correction E3 --> On 100 fresh seeds (a 40-seed pre-pilot and a pre-registered 60-seed pilot), A‴ succeeded in 100/100 with no safety-net activation (lower bound 97.72 %), against 98/100 with 8 activations for A″ on the same seeds; this difference is not significant. <!-- src: CHIFFRES_CLES.md l. 37–38 (98/100, erratum de 97/100) ; journal/2026-11-22.md l. 90 [REPRIS] --> (Fig. [F7]: `experimentateur/figs/fig_F7_mechanism.png`; post hoc, seen seeds.)

### 8.5 Second confirmatory campaign: chain A‴

**Campaign.** The campaign comprised 390 NRHO-L2 runs with A‴ (seeds 3100–3489), a paired arm with A″ on seeds 3100–3299 (200 runs), and 230 Halo-P3 runs with A‴ (seeds 3500–3729). The thrust deficit followed a stratified uniform law on [−2, +2] %, with an honest mass flow. The accelerometer bias was drawn from $\mathcal N(0,(100\ \mu g)^2)$ ($g$ = 9.80665 m/s²), constant in the navigation frame (stabilised-platform-like) and modelled consistently by the filter. Terrain-relative navigation was active below 30 km. The reserve profile $\beta^\star$ was allocated on the L2 nominal and reused for P3. <!-- src: RESULTATS_v3.md l. 22–27 [REPRIS] --> All runs were completed before the hard stop; none was repeated or excluded; the futility rule did not trigger (0 failures in the first 100 runs). <!-- src: RESULTATS_v3.md l. 10, 31 [REPRIS] -->

**Reliability.** All 390 L2 runs with A‴ met the success criterion: the one-sided 90 % CP lower bound is 99.41 %, so H1 (≥ 99.0 %) is accepted under the stated scope (Section 9). All 230 Halo-P3 runs succeeded (lower bound 99.00 %); H1′ is accepted. <!-- src: RESULTATS_v3.md l. 35, 45 ; 2026-11-22/confirmatoire/res/STATS_conf3.txt l. 55–56 ; 2026-11-22/cycle3/reviewer/recalc_moi.txt l. 6, 16 [REPRIS] --> The earlier campaign (Section 8.3) rejected the same hypothesis; the two campaigns are reported separately and are not pooled. <!-- src: RESULTATS_v3.md l. 37 [REPRIS] --> Before the campaign, the authors' forecasts were P(H1) ≈ 0.5–0.55 and P(H1′) ≈ 0.35–0.4. <!-- src: RESULTATS_v3.md l. 40–41, 47 [REPRIS] -->

**Paired comparison.** Over 200 paired seeds, 7 runs succeeded with A‴ only and 0 with A″ only (exact one-sided McNemar p = 0.0078); H2′ is supported. The success-rate difference is +0.035 (90 % Newcombe paired CI [+0.014, +0.063]). <!-- src: RESULTATS_v3.md l. 69 [REPRIS] --> All seven A″ failures followed a safety-net activation at node 38 and ended in a touchdown outside the velocity limits; the same seeds all succeeded under A‴, one of them (seed 3277) after a safety-net activation. <!-- E3 : verif_s8_sortie.txt l. 21 (A3 sur 3100–3299 : 1 filet [3277]) --> <!-- src: RESULTATS_v3.md l. 53–65 [REPRIS] --> By deficit stratum (D: δ ≥ 0.5 %; B: δ < 0.5 %; N ⊂ B: |δ| ≤ 0.5 %, a near-nominal subset), A″ failed 3 times in D and 4 in B, 2 of which in N; A‴ failed in none. <!-- src: RESULTATS_v3.md l. 73 ; recalc_moi.txt l. 25–27 [REPRIS] ; définition des strates (N ⊂ B) : stats_conf3.py l. 41, RESULTATS_FBV.md l. 38 [VÉRIFIÉ ce cycle par relecture] ; FR : v0.1 disait « 3 in D, 4 in B and 2 in N (N overlaps B) » : reformulé, chiffres inchangés -->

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

**Scope.** The results hold for a point-mass (three-degree-of-freedom) lander of known mass on a smooth spherical surface with a map bias, with a thrust deficit that is constant over the descent, and with an accelerometer bias held fixed in the site frame. The reserve profile $\beta^\star$ was allocated on the NRHO-L2 nominal and reused for the halo orbit, and all tuning was done at 500 N. Propellant and $h_{\min}$ of runs that trigger the safety net are recorded at the trigger, so they understate the actual use; no statement in this paper says that a chain saves propellant through the safety net. <!-- src: v0.3 §9 MANQUE (journal/2026-11-23.md l. 86) ; note du tableau Q103 (experimentateur/q103/TABLE_Q103_paper.md) ; δ constant : objection n° 8 (RELECTURE_IAC_v0_3.md) -->


**Safety-net stopping condition (post hoc).** The analysis below concerns the hand-written safety net (Section 3), not the convex chain, and uses a one-dimensional vertical model with perfect state knowledge. <!-- src: cycle3/theoricien/NOTE_THEORICIEN_C3.md §4, hypothèses (A1)–(A3) ; étiquette « 1-D vertical, état parfait » exigée par le Reviewer, journal/2026-11-23.md l. 156 -->

In a one-dimensional vertical model with perfect state knowledge and a constant deficit (Appendix A, assumptions (A1)–(A3)), a net that starts at altitude $h_0$ with descent rate $w_0$ and whose realised net upward deceleration cannot exceed $\bar a_{\text{up}}$ can touch down at $w_{\text{td}}\le v_{\text{td}}$ only if
$$w_0^2\le v_{\text{td}}^2+2\,\bar a_{\text{up}}\,h_0 , \tag{12}$$
with $\bar a_{\text{up}}=a_{\text{phys}}=(1-\delta)T_{\max}/m-g$ for any law and $\bar a_{\text{up}}=a_{\text{net}}=\min\bigl(a_{zc}-\delta(g+a_{zc}),\,a_{\text{phys}}\bigr)$ for the fixed-cap net, which attains it under saturation (Lemma A.1). <!-- src: énoncé de l'ex-Lemma 1 de v0.3 (NOTE_THEORICIEN_C3.md §4), déplacé en annexe A ; inéquation conservée au §9 à la demande du Théoricien (theoricien/CRITIQUE.md (d)) -->


At 500 N the cap $a_{zc}$ = 0.04 m/s² is the binding term, about 60 % of $T_{\max}/m-g$ (Section 3). During the net, the commanded net deceleration was exactly 0.0400 m/s² while the engine was saturated in norm ($\lVert T\rVert/T_{\max}$ = 1.000), the remaining authority going to cancelling the horizontal velocity. <!-- src: 2026-11-23/cycle1/experimentateur/ana_instr_sortie.txt l. 4–5, 14–15 [REPRIS] --> A positive deficit is not compensated once the thrust norm saturates, which is why $a_{\text{net}}$ carries $\delta$. <!-- src: NOTE_THEORICIEN_C3.md §2.4 (wcmd, mc_final_vert2.py l. 128–132 ; 5006 : 0,0385 mesuré = prédit) ; FR : appliqué pour δ > 0 seulement (δ⁺) ; Q104 ouverte --> With vertical priority under saturation (an exploratory option), the realised net deceleration returns to $a_{zc}$, and (12) predicts the touchdown speed of the four vertical failures among the 12 net activations of the pilot below with $\hat\delta>0$ (selected on the final deficit estimate) within 0.02 m/s; only one is recovered, at 1.495 m/s against a 1.5 m/s limit (exploratory, seen seeds; the option is not part of any chain reported here). <!-- src: Q104 : prévision hachée ingenieur/PREVISION_Q104_WVP.md (02:18:06, SHA_PREVISION_Q104.txt) ; résultats ingenieur/ANA_Q104_sortie.txt (5006 : 1,795 → 1,495 m/s, a_net_sat 0,0385 → 0,0400) ; recompte experimentateur/critique/recompte_q104_sortie.txt (8/12 → 9/12 principal) ; borne : theoricien/critique_q104_lemme_sortie.txt (écart ≤ 0,02 m/s) ; décision « documenter, ne pas adopter » : reviewer/CRITIQUE.md (c) -->
 Applied after the fact to the 43 net activations of the two earlier confirmatory campaigns, the sign of the stopping margin $h_0 - (w_0^2 - v_{\text{td}}^2)/(2a_{zc})$ separated 42 of them: all 15 vertical-velocity failures had a negative margin and all 27 recoveries a positive one. <!-- src: 2026-11-23/cycle1/experimentateur/marge_azc_sortie.txt l. 2–17, 46–47 (table {(F,F):15, (T,F):1, (T,T):27}) [REPRIS] --> With $a_{\text{net}}$ in place of $a_{zc}$, the vertical outcome of all 43 activations, and of the 25 activations of the pilot below (on fresh seeds), is classified correctly. <!-- src: NOTE_THEORICIEN_C3.md §2.3 tableau (canal vertical 43/43 et 25/25 avec a_net) ; cond_laterale_sortie.txt -->

**Hover condition (S), post hoc.** The vertical margin is not sufficient: the net retargets horizontally while it brakes, and only switches to the final descent after the target is reached. A net that does not come to a complete stop before the ground, i.e. with
$$h_s = h_0-\frac{w_0^2}{2a_{\text{net}}} < h_{\text{lock}} = 2\ \text{m},$$
touches down while still braking and while the horizontal retargeting is active. Every horizontal-velocity failure among the 68 net activations we observed (20 of 20) is of this type, and none of the 38 activations that reached a hover failed; condition (S) classifies 42 of the 43 earlier activations and 24 of the 25 pilot activations; the exception (seed 5053) did not stop but drifted onto the site and touched down at about 1 m/s. <!-- T6 / TABLE_NOTATIONS_v0_4.md §4 ; 25/25 avec a_zc : NOTE_THEORICIEN_C3.md l. 49–50, juste pour une mauvaise raison --> <!-- src: NOTE_THEORICIEN_C3.md §2.2 (définition, H_G = 2 m, l. 240 du code), §2.3 tableau (25 paires : 25/25 avec a_zc, 24/25 avec a_net, exception 5053 ; 43 filets : 42/43 dans les deux cas, exceptions 3187 / 3176 ; 68 filets : 20/20 échecs vh sans stationnaire, 0 échec parmi les 38 qui s'arrêtent) ; cond_laterale_sortie.txt ; règle observée a posteriori, journal/2026-11-23.md l. 207 --> This rule was found after seeing the data and is not proven: the horizontal channel is outside the stopping bound (12). The relevant stopping margin is therefore taken to $w=0$, not to $v_{\text{td}}$.

A modified net law whose upward limit is $\max(a_{zc},k_{\text{fb}}a_{\text{req}})$, with $a_{\text{req}}$ the deceleration needed to stop above a height $h_{\text{fb}}$, attains the bound (12) for every law when the thrust saturates (Appendix A, Proposition A.2). The price is horizontal: with vertical priority, the horizontal channel receives $\sqrt{u_{\max}^2-(g+a)^2}$, 0.093 m/s² at $a_{zc}$ and zero at $a_{\text{phys}}$; with $k_{\text{fb}}=1.5$, any activation with $a_{\text{req}}\ge$ 0.044 m/s² is braked with no horizontal authority. Neither statement bounds propellant or time, and under estimation errors the hover sinks (exploratory) at the descent-rate error (one low hover in 25 touched down still retargeting). The stopping-distance logic itself is classical [li2026samds]; the modified law is a remedy of the fallback, not a contribution. <!-- src: prix horizontal : cycle2/theoricien/LEMME_FILET.md Remarque (a) (0,093 / 0,044) et NOTE_THEORICIEN_C3.md §4 Remarque (a) ; hover qui s'enfonce : NOTE §3 et Remarque (b) (5072, e_vz = +0,039 m/s, h_hov 9,7 m) ; Prop. 3 avec le prix horizontal dans la même phrase : condition du Reviewer, journal l. 156 ; li2026samds : journal l. 165 -->

**Pre-registered pilot of the modified net (P7 of the template).** In a pre-registered pilot on 400 fresh seeds (5000–5399) of chain A″, which triggers the safety net more often than A‴, we replayed every run that triggered the net (25 runs) with a modified net law whose upward limit on net vertical deceleration is $\max(a_{zc},\,1.5\,a_{\text{req}})$, where $a_{\text{req}}$ is the deceleration needed to stop 20 m above the ground; its three parameters were chosen on seeds already seen. The modified law recovered 25 of 25 triggered nets against 13 of 25 for the original law (12 vs 0 discordant pairs, exact one-sided McNemar p = 2.4 × 10⁻⁴), within the propellant budget (maximum 257.5 kg, margin 16.5 kg) and with horizontal touchdown velocity at most 0.29 m/s. Because A‴ triggers the net in 0.5 % of runs, this changes its measured reliability by at most a few runs in a thousand; the reliability figures of Section 8.5 refer to the original law. The pilot is a test of one frozen law on fresh seeds, not of how it was tuned. The three parameters of the modified law were chosen on seeds already seen, and the pilot was run on chain A″ at 500 N only; the chain whose reliability is reported keeps the original net law.

<!-- src: phrases de l'issue 7 de cycle2/reviewer/GABARIT_FBV.md (sha 6ca4856f…), remplies dans cycle3/reviewer/RESULTATS_FBV.md §3, + phrase de portée §6 ; chiffres : cycle2/ANA_FBV_sortie.txt et cycle3/reviewer/RECALC_sortie.txt (25 filets, 13/25 vs 25/25, b = 12, c = 0, p = 2^-12 = 2,44e-4, max 257,53 kg graine 5273, marge 16,47 kg, vh max 0,290 m/s graine 5072) [VÉRIFIÉ : relu ce cycle, deux calculs concordants] ; 0,5 % : RESULTATS_v3.md l. 83 [REPRIS] ; contrôles 10/10 identiques : RESULTATS_FBV.md l. 32. FR : la phrase de portée répète « chosen on seeds already seen » : à fusionner à la mise en page (je garde le gabarit intact, comme il l'exige). -->

The pilot also changed the true-site outcome, which is reported separately and was not tested: on the 25 pairs, the true site was reached in 23 runs with the modified law and 12 with the original one (11 vs 0 discordant). <!-- src: RESULTATS_FBV.md l. 36 et §4 point 6 (descriptif, hors test) [VÉRIFIÉ : relu] --> In the full A″ block, 388 of 400 runs met the primary criterion (lower bound 95.6 %) and 365 of 400 reached the true site; all 12 primary failures followed a net activation. <!-- src: ANA_FBV_sortie.txt l. 7–8 [VÉRIFIÉ : relu ce cycle] ; FR : la ligne « 400/400, 99,43 % » du bras fbv est [NON PUBLIABLE] (RESULTATS_FBV.md §1) et n'apparaît pas -->

The modified law has no effect when the thrust, not the cap, is binding ($T_{\max}/m-g\le a_{zc}$): at 400 N, the six net activations of the exploratory runs were bit-identical with and without it. <!-- src: journal/2026-11-23.md l. 212–213 ; cycle3/ingenieur/CMP_FBV_sortie.txt, DIAG_fbv_sortie.txt (T_max/m − g ∈ [0,032 ; 0,036]) [REPRIS du journal, non relu] ; exploratoire -->

**Thrust-to-weight ratio.** All tuning (reserve profile $\beta^\star$, gate, net, release rule) was done at 500 N. A nominal descent from NRHO-L2 remains feasible at 1000 N (213.8 kg of propellant against 216.8 kg at 500 N, budget 274 kg), whereas at 400 N it is infeasible with the 1800 s braking duration and becomes feasible only with 2400 s (247.9 kg). <!-- src: 2026-11-23/cycle1/ingenieur/tw_rejeu/progress.txt l. 8, 21, 27, 33, 39 (+ 5,44 kg de désorbitation) ; journal/2026-11-23.md l. 56–64 [REPRIS] --> Doubling the thrust saves only 3 kg because the nominal at 1000 N inserts a ballistic arc and arrives faster at the gate. <!-- src: journal/2026-11-23.md l. 67 [REPRIS] --> With the 500 N tuning frozen, exploratory runs on fresh seeds gave 19/20 successes at 1000 N, the single failure being a net activation whose touchdown velocity (−7.83 m/s) the stopping condition above predicts with $a_{\text{net}}$ = 0.037 m/s², and 4/10 at 400 N, where five runs exceeded the propellant budget (297–314 kg) after 470–630 s of hovering in the net, and one touched down with 7.0 m/s of horizontal velocity, 745 m from the site. <!-- src: 2026-11-23/cycle1/ingenieur/mc_tw/STATS_TW.txt l. 1–5 (4219 : filet h 596,2 m, vz −10,267, td vz −7,83 ; 4220 t_hover 469,5 ; 4221 td vh 7,036, rh 745,07) [VÉRIFIÉ : relu l. 1–5 ce cycle] ; 297–314 kg et 631,5 s : STATS_TW.txt l. 4–9 [REPRIS] ; a_net = a_zc − δ(g + a_zc) = 0,037, √(10,27² − 2·0,037·596) = 7,83 : journal l. 69. FR : v0.2 écrivait « 460–630 s » ; j'écris « 470–630 s » (469,5 arrondi au plus proche). --> These runs are not a test; they show that the tuning does not transfer across thrust-to-weight ratios, and no thrust-to-weight threshold should be inferred from them. <!-- src: règle hachée 2026-11-23/cycle1/reviewer/REGLES_T_W.md (SHA_REGLES_T_W.txt) ; journal/2026-11-23.md l. 71 -->

---

## 10. Conclusion

A sequential convex guidance chain, with a 12-state EKF and terrain-relative navigation in the loop, lands a representative 3-t, 500-N lander from the NRHO-L2 and halo P3 orbits of the Saturn–Enceladus system on the south polar terrain. At this thrust-to-weight ratio, an unmodelled thrust deficit of less than one percent consumes the thrust reserve withheld at each replan. An accelerometer-based deficit estimate in the authority bound was not sufficient in a pre-registered campaign, which stopped for futility (99/102 NRHO-L2 runs). Adding a rule that releases the reserve of a replan when its convex subproblem needs virtual control, a second pre-registered campaign met the 99 % reliability target at 90 % confidence on both orbits (390/390 and 230/230) and removed all 7 failures of the earlier chain on 200 paired seeds, with no measurable propellant cost. <!-- src : abstract v2.2 et §8.3, §8.5 du v0.3 (mêmes sources [REPRIS]) -->

These results hold within a stated scope:
- **Three degrees of freedom.** The lander is a point mass; attitude dynamics, the thrust-pointing rate and the coupling of attitude errors into the thrust direction are not modelled. A six-degree-of-freedom extension, for which free-final-time SCvx formulations exist [szmuk2018], is the next step. <!-- src : PAPIER v0.3 §2 (« point mass ») ; LITTERATURE.md l. 197 -->
- **Accelerometer bias frame.** The bias was held fixed in the navigation frame, as for a stabilised platform. For a strapdown IMU fixed to the body, the bias follows the thrust axis; in exploratory runs with a 300 µg bias along the thrust axis, only 4 of 20 runs succeeded, against 18 of 20 with the bias fixed in the site frame. This case, which is the relevant one for a modern lander, is not covered. <!-- src : PAPIER v0.3 §8.6 l. 1 ; RESULTATS_v3.md l. 100 [REPRIS] ; ROADMAP.md l. 41 (strapdown = cas dur, Q90) -->
- **Terrain.** Navigation and touchdown assume a smooth sphere with a map bias; relief, slopes and hazard detection are not modelled.
- **Known mass and tuning.** The vehicle mass is known to the guidance, and every tuning parameter was set at 500 N; at 1000 N and 400 N the frozen tuning did not transfer (Section 9).
- **Computation.** Replanning latency is not simulated. In Python on one core, the worst replan took 11.9 s (median 0.37 s), below the 90–180 s between replans but not negligible against the 45 s navigation step; most of the time is spent in discretisation and problem construction, not in the solver. <!-- src : PAPIER v0.3 §8.6 l. 3 et paragraphe suivant ; journal/2026-11-22.md l. 235–238 [REPRIS] -->
- **Safety net.** The hand-written fallback below the last replan is analysed only in a one-dimensional vertical model with perfect state; its modified law was piloted on the earlier chain at 500 N only (Section 9).
- **Re-solvability.** Recursive feasibility with the release rule is not established; the effect of the rule is measured, on seeds not used to design it.
- **Prior work not read in full.** The robust MPC algorithm of Açıkmeşe, Carson and Bayard [acikmese2011rnc] and Carson's thesis [carson2008thesis], which give deterministic re-solvability by a fixed partition of the control set, could not be read in full; the relation of the release rule to their results is therefore stated only as far as their abstracts allow. <!-- src : CONTEXTE.md l. 18 ; LITTERATURE.md l. 169 ; FR : à retirer si les deux sont lus avant envoi, sinon à garder (honnêteté envers le relecteur) -->

Future work follows from these limits: a strapdown bias model with the thrust-efficiency estimate made observable against it, a six-degree-of-freedom chain, relief and hazard avoidance in the final phase, the simulation of replanning latency with a compiled solver, and a thrust-to-weight study in which the reserve profile is re-allocated for each engine rather than transported.

---

## Appendix A. Safety-net stopping analysis (post hoc; one-dimensional vertical channel, perfect state)

*(FR : texte de l'ex-§9 de v0.3, inchangé sauf la numérotation (Lemma 1 → Lemma A.1, Proposition 3 → Proposition A.2, ε → ε_a) ; déplacé en annexe sur l'objection n° 6 de RELECTURE_IAC_v0_3.md, accord partiel du Théoricien.)*


> **Assumptions.** (A1) *Vertical channel only*: the horizontal channel is ignored, except through the vertical-priority allocation. (A2) *Perfect state*: the net uses the true altitude $h$, descent rate $w=-v_z>0$ and gravity $g$. (A3) *Constant thrust deficit* $\delta\in[0,1)$ on the net arc, and the commanded net acceleration is realised up to the deficit: $a=(1-\delta)\min(g+a_c,u_{\max})-g$, with $u_{\max}=T_{\max}/m$ non-decreasing in time. Write $a_{\text{phys}}=(1-\delta)u_{\max}-g$ and $\underline a_{\text{phys}}=a_{\text{phys}}(t_0)$.
>
> **Lemma A.1 (stopping bound, any law; 1-D vertical channel, perfect state).** Under (A1)–(A3), let the net start at $(h_0,w_0)$ and suppose $a(t)\le\bar a_{\text{up}}$ on the arc. A touchdown with $w_{\text{td}}\le v_{\text{td}}$ requires
> $$w_0^2\le v_{\text{td}}^2+2\,\bar a_{\text{up}}\,h_0 .$$
> No law can exceed $\bar a_{\text{up}}=a_{\text{phys}}$. The fixed-cap net cannot exceed $\bar a_{\text{up}}=a_{\text{net}}=\min\bigl(a_{zc}-\delta(g+a_{zc}),\,a_{\text{phys}}\bigr)$. For the fixed-cap net the bound is also attained, up to the boundary layer $a_{\text{net}}/k_v$.
>
> *Proof.* While $w>0$, $\mathrm d(w^2)/\mathrm dh=2a\le2\bar a_{\text{up}}$; integrate from $h_0$ to $0$. Under saturation $a=a_{\text{net}}$ and the inequality is an equality. $\square$

<!-- src: énoncé et preuve recopiés de cycle3/theoricien/NOTE_THEORICIEN_C3.md §4 (sha dans NOTE_THEORICIEN_C3.sha256), sans modification sauf l'étiquette du titre et une incise raccourcie (« while w > v_dz + a_net/k_v the command is saturated and w² = … exactly » retirée du lemme : déjà dans la preuve). Vérifications : jouet 1-D, filet1d_fbv_sortie.txt (0,01 m/s de la borne pour h0 = 150–600 m) ; v_td = 1,5 m/s : marge_azc.py l. 7 -->

> **Proposition A.2 (required-deceleration cap; 1-D vertical channel, perfect state).** Under (A1)–(A3), let the net use $\bar a=\max(a_{zc},k_{\text{fb}}a_{\text{req}})$ with $a_{\text{req}}=(w^2-v_{\text{fb}}^2)/\bigl(2(h-h_{\text{fb}})\bigr)$ for $w>v_{\text{fb}}$ and $k_{\text{fb}}\ge1$. Along any trajectory with $h>h_{\text{fb}}$,
> $$\dot a_{\text{req}}=\frac{w}{h-h_{\text{fb}}}\,(a_{\text{req}}-a).\tag{$\ast$}$$
> (i) If the command is saturated and $a_{\text{req}}(t_0)\le\underline a_{\text{phys}}$, then $a\ge a_{\text{req}}$ along the arc, $a_{\text{req}}$ is non-increasing, and $w$ reaches $v_{\text{fb}}$ at an altitude no lower than $h_{\text{fb}}$.
> (ii) If $a_{\text{req}}(t_0)>a_{\text{phys}}$, the law brakes at full vertical authority until touchdown, which is the time-optimal vertical braking. Hence, up to the boundary layer, the net reaches $w_{\text{td}}\le v_{\text{td}}$ exactly when $w_0^2\le v_{\text{td}}^2+2a_{\text{phys}}h_0$: it attains the bound of Lemma 1 for every law.
> (iii) If only $a\ge(1-\epsilon_a)\bar a$ is realised, (i) still holds for $\epsilon_a\le1-1/k_{\text{fb}}$ ($1/3$ at $k_{\text{fb}}=1.5$).
>
> *Proof.* With $N=w^2-v_{\text{fb}}^2$ and $D=h-h_{\text{fb}}$: $\dot N=-2wa$ and $\dot D=-w$, which give $(\ast)$. (i) Saturation and $k_{\text{fb}}\ge1$ give $a\ge\min(a_{\text{req}},a_{\text{phys}})$. While $a_{\text{req}}\le\underline a_{\text{phys}}$ this is $a\ge a_{\text{req}}$, so $\dot a_{\text{req}}\le0$ and the inequality persists. $D\to0$ with $w>v_{\text{fb}}$ would force $a_{\text{req}}\to\infty$, a contradiction. (ii) $a_{\text{req}}>a_{\text{phys}}$ implies $\bar a>a_{\text{phys}}$, so $a=a_{\text{phys}}$ and $\dot a_{\text{req}}>0$; the state persists. Optimality follows from Lemma A.1. (iii) Replace $a\ge\min(\bar a,a_{\text{phys}})$ by $a\ge(1-\epsilon_a)k_{\text{fb}}a_{\text{req}}\ge a_{\text{req}}$. $\square$

<!-- src: NOTE_THEORICIEN_C3.md §4, recopié sans changement sauf l'étiquette ; vérification de (*) : dérivée numérique 6e-11, RK4 1e-12 (journal/2026-11-23.md l. 154) ; jouet 1-D à 0,01 m/s de la borne physique, cycle2/theoricien/filet1d_fbv_sortie.txt -->


---

## References

Full list with AIAA formatting and verification status: `reviewer/REFERENCES_v0_4.md` (34 entries). Keys added in v0.4 by §3 and §6:
- iskender2026: Iskender, O. B., "Horizon-Dependent Tube MPC for Spacecraft Rendezvous on Elliptical Orbits with Conditional Robust Constraint Satisfaction," arXiv:2608.08921, 2026. [venue À VÉRIFIER ; lu en entier par la Veille]
- quan2025prisoft, lishkova2024, li2025throttle: as in `LITTERATURE.md` l. 179, 182, 180. [format AIAA À FAIRE]
- acikmese2007: Açıkmeşe, B., and Ploen, S. R., "Convex Programming Approach to Powered Descent Guidance for Mars Landing," *Journal of Guidance, Control, and Dynamics*, Vol. 30, No. 5, 2007. [NON LU au registre ; DOI À VÉRIFIER]
