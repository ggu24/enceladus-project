# Sous-section P25 du papier, v3 (Théoricien, 22 nov. 2026, cycle 3, 06:00) — forme « H1 acceptée »

Cette version remplace `cycle2/theoricien/P25_SECTION_v2.md` et son amendement v2.1. Les notations, le cadre et le tableau de latence de la v2 sont inchangés ; seuls les points ci-dessous changent.

Issue du confirmatoire v3, selon le coordinateur (05:12) et recalculée ici pour H1 et H1′ :
- **H1 acceptée** : 390/390 [VÉRIFIÉ : `cond_C_v3_sortie.txt`, critère principal recopié de `chk_conf3.py` l. 78–81] ;
- **H1′ acceptée** : 230/230 [VÉRIFIÉ : même sortie] ;
- **H2′** : 7 contre 0, p = 0,0078 [SUPPOSÉ : chiffre du coordinateur, non recalculé ; il est cohérent avec $0{,}5^7$ = 0,0078].

Les phrases de résultat sont recopiées mot pour mot du gabarit `GABARIT_RESULTATS_v3.md` (variantes L2-0, P3-0, H2′-S). Les crochets restants se remplissent à partir des trois sources de chiffres (règle 3 du gabarit), pas d'ici.

## Changements par rapport à la v2

1. **(Hλ′) réécrite** selon les corrections de la Veille du cycle 2 :
   - le théorème de pénalité exacte est énoncé pour le problème convexe général, puis appliqué ;
   - on parle du **minimiseur** pénalisé ;
   - $\nu$ est exprimé en unités réduites par $S_x$ ;
   - seuls les multiplicateurs **de la dynamique** comptent, car $\nu$ n'entre que dans la dynamique (`mc_term_TR.py` l. 98 : `cp.multiply(Sx, nu[k])`).
2. **quan2025prisoft** : on écrit que `nurel` « relève du même principe que » leur relâchement par priorité, et non « en est l'instance ».
3. **leung2023tdo** est cité pour le mécanisme de la marge libérée, à côté de Ridderhof.
4. **Phrases ⟨CONF⟩ figées** dans la forme « H1 acceptée ».
5. **(C) mesurée** sur la campagne : signature indirecte, voir le paragraphe (C) ci-dessous.

## (Hλ′), texte proposé

> **Exact penalty (general convex form).** Consider $\min_x f(x)$ s.t. $h(x)=0$, $x\in\mathcal C$, with $f$ convex, $h$ affine and $\mathcal C$ closed convex, and its penalised version $\min_{x,\nu} f(x)+\lambda\lVert\nu\rVert_1$ s.t. $h(x)=\nu$, $x\in\mathcal C$. If the hard problem is feasible, satisfies Slater's condition, and admits a multiplier $y^\star$ of $h(x)=0$ with $\lambda>\lVert y^\star\rVert_\infty$, then every minimiser of the penalised problem has $\nu=0$ and solves the hard problem [Kerrigan & Maciejowski 2000, Th. 1, after Fletcher].

Application à $\mathcal P_j$ :
- $h$ est la dynamique linéarisée, $\nu$ en unités réduites par $S_x$ ;
- $\lambda=10^3$ [VÉRIFIÉ : `mc_term_TR.py` l. 130] ;
- la porte et la borne d'autorité sont dans $\mathcal C$, donc seuls les multiplicateurs de la dynamique comptent ;
- le minimiseur considéré est celui des itérations RTI, pas le minimum global du problème non linéaire.

**Ce qui est démontré sans (Hλ′).** Si $\mathcal P_j$ dur est infaisable, tout minimiseur pénalisé a $\nu\neq0$. Une infaisabilité n'est donc jamais manquée, sauf si $0<\lVert\nu\rVert_1\le\bar\nu$.

**Ce que fait (Hλ′).** Elle exclut les fausses alarmes. Elle peut échouer près de la limite d'autorité, où Slater se dégrade et où $\lVert y^\star\rVert$ croît (Kerrigan & Maciejowski §5).

**Non vérifiée** pour $\lambda=10^3$ : vérification proposée sur les plans `dumpcert`.

Transposition au SOCP par dualité forte sous Slater [SUPPOSÉ : le Th. 1 est énoncé pour un QP ; manuel cité non lu].

## Positionnement (remplace le paragraphe de la v2)

> The released-margin mechanism follows Leung and Kolmanovsky [leung2023tdo]; sizing the reserve from navigation statistics relates to stochastic throttle margins [Ridderhof & Tsiotras 2021]. Re-solvability through a fixed control partition is due to Carson [carson2008thesis]; our partition decreases. The recovery rule follows the same principle as priority-driven constraint softening [quan2025prisoft], with the virtual control as detector. Divert feasibility under navigation uncertainty has been assessed with stochastic controllable sets [lishkova2024], without thrust or dynamics uncertainty, and replanning under a throttling fault [li2025throttle] assumes the fault diagnosed; here the deficit is unmodelled and estimated online.

## Phrases de résultat figées (mot pour mot du gabarit)

- **S1** (l. 143) : « A second pre-registered Monte Carlo campaign assessed chain A‴, in which the thrust reserve of a replan is released when the convex subproblem needs virtual control, under a navigation-frame-fixed (stabilised-platform-like) 100 µg accelerometer bias and a thrust deficit stratified over [−2, +2] %. »
- **R.2, L2-0** (l. 56) : « All 390 L2 runs with A‴ met the success criterion. The one-sided 90 % Clopper–Pearson lower bound on reliability is 99.41 %, so H1 (≥ 99.0 %) is accepted under the stated scope (R.7). »
- **R.3, P3-0** (l. 73) : « All 230 Halo-P3 runs with A‴ succeeded (lower bound 99.00 %); H1′ is accepted. β* was allocated on the L2 nominal and reused for P3. »
- **R.5, H2′-S** (l. 90), crochets à remplir par les scripts : « Over [200] paired seeds, [7] runs succeeded with A‴ only and [0] with A″ only (exact one-sided McNemar p = [0.0078]); H2′ is supported. The success-rate difference is [ ] (90 % Newcombe paired CI [ ; ]). »
- **(j)**, crochets : « The reserve was released in [148] of [390] L2 runs ([194] releases); paired h_min difference (pairs without safety net): minimum [ ] m, 1st percentile [ ] m. »
  - Les valeurs 148 et 194 sont recomptées ici, en prenant le premier enregistrement par graine [VÉRIFIÉ : `cond_C_v3_sortie.txt`].
- **(c)** (l. 120), crochets : « The safety net was triggered in [2] of [390] L2 runs with A‴ ([0.5] %, threshold 2 %) and in [ ] of [200] paired runs with A″. »
  - Le 2/390 est compté sur le champ `fb38` ; il est à recouper avec `chk_conf3.py`.
- **R.7** (portée) : inchangée, citée telle quelle.
- **Règle 6**, obligatoire : `nurel` a été conçu après la campagne antérieure (21 nov.), sur ses graines en échec, puis testé sur graines neuves (pré-pilote 40, pilote 60), avant cette campagne.

## (C) dans la campagne

Les définitions sont celles de `NUREL_P25.md` du 21 : un déclenchement est une entrée de `nurel.rel` ; une libération est inefficace si $\nu$ reste au-dessus de $10^{-3}$ après la libération.

[VÉRIFIÉ : `cond_C_v3.py` → `cond_C_v3_sortie.txt` ; `cond_C_v3b.py` → `cond_C_v3b_sortie.txt`]

| | L2 (390) | P3 (230) |
|---|---|---|
| Graines déclenchées / libérations | 148 / 194 | 72 / 92 |
| Nœud du 1er déclenchement | 4 : 10 ; 12 : 19 ; 16 : 34 ; 20 : 30 ; 24 : 39 ; 32 : 1 ; 36 : 15 | 4 : 4 ; 12 : 12 ; 16 : 17 ; 20 : 17 ; 24 : 13 ; 36 : 9 |
| ≥ 2 déclenchements | **32/148** (22 %) | **18/72** (25 %) |
| dont au plan suivant immédiat | 13 | 9 |
| Signature de (C) violée (1er ≤ 24, redéclenchement ≥ 28) | 14 graines | 5 graines |
| Déclenchement tardif (≥ 28) : avec / sans déclenchement précoce | 14/132 contre 16/258, Fisher p = 0,091 | 5/63 contre 9/167, p = 0,33 |
| Libérations inefficaces (nœuds) | 29 (36 : 16 ; 4 : 10 ; 38 : 2 ; 32 : 1) | 14 (36 : 7 ; 4 : 4 ; 38 : 3) |
| Filets | 2, tous parmi les graines à ≥ 2 déclenchements (3277 : [12, 16, 36, 38] ; 3311 : [16, …, 38]) | 3, tous de motif [36, 38] (3532, 3604, 3652) |
| $h_{\min}$ (contact) : 1 déclenchement / ≥ 2 / aucun, min (médiane) | 27,7 (47,4) / **16,0** (47,4) / 23,5 (48,9) m | 32,0 (49,4) / 28,8 (51,4) / 23,3 (49,0) m |

**Lecture** (exploratoire : aucun de ces comptages n'est pré-enregistré, sauf (j) qui est descriptif) :
- **(C) a tenu après un seul déclenchement dans 78 % (L2) et 75 % (P3) des graines déclenchées.** Au 21, c'était 15/18 sur le pré-pilote.
- **L'excès de déclenchements tardifs après un déclenchement précoce est faible et non significatif** (p = 0,09 et 0,33). Les déclenchements tardifs existent aussi sans déclenchement précoce (sauts de navigation des nœuds 32–36). La signature ne mesure donc pas (C) seule.
- **Les 5 filets sont tous chez des graines à déclenchements multiples**, et ont une vitesse horizontale de 8 à 12 m/s à 156–278 m au nœud 38 [VÉRIFIÉ : champ `fb38`]. C'est cohérent avec le mécanisme latéral (`cycle2/theoricien/FILET_LATERAL.md`).
  - Deux (L2) ont le motif « précoce puis tardif » que (C) décrit.
  - Trois (P3) n'ont que des déclenchements tardifs [36, 38], **sans rapport avec (C)**.
- Aucun ne compte comme échec du critère principal : le filet a réussi.

**Phrase pour le papier** (*post hoc (exploratory)*) :
> « After an initial release, the next replans re-triggered the rule in 32 of 148 L2 runs and 18 of 72 halo runs; the five safety-net activations all occurred in multiply-triggered runs, with 8–12 m/s horizontal velocity at the net. Condition (C) is therefore not structural for the tested rule; a window-limited release satisfies it by construction (Prop. N) and was not tested. »
