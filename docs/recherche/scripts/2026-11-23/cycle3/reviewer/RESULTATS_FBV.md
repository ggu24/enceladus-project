# Résultats du pilote pré-enregistré du filet relevé (`fbv=1`) — Reviewer, 23 nov. 2026, cycle 3

Plans : `2026-11-23/cycle1/reviewer/PLAN_FILET_FBV_24_v0.md` (sha `2767df66…`), `cycle2/reviewer/AMENDEMENT_FBV_v1.md` (`b10847fb…`), `cycle2/reviewer/GABARIT_FBV.md` (`6ca4856f…`) [VÉRIFIÉ : sha256sum dans le dépôt, identiques aux hachages cités par le gabarit et le journal]. Données : `cycle2/ingenieur/code/FBV_A2_p{1,2}.jsonl` (A″, 400), `FBV_V_q{1,2}.jsonl` (A″ + `fbv`, 35) ; hachages `cycle3/SHA_RESULTATS_PILOTE.txt`.
Recalcul : `cycle3/reviewer/recalc_fbv_rev.py` (écrit par le Reviewer, définitions recopiées de `2026-11-22/confirmatoire/stats_conf3.py` l. 28–31 et 41, **sans** réutiliser `ana_fbv_pilote.py`) ; sortie `cycle3/reviewer/RECALC_sortie.txt`.

## 1. Verdict

- **Issue du gabarit : ligne 7 « accepté »** (H3 acceptée, $E=0$, $V=0$, co-critères tenus, run valide).
- Phrase P7 en §9 (IAC) / sous-section (JGCD) : **[PUBLIABLE]**, avec la portée du §4 ci-dessous.
- `fbv` comme partie de la chaîne publiée, ou dans un chiffre de fiabilité : **[NON PUBLIABLE]** (règle (i) du gabarit).
- La ligne « bloc complet A″+fbv 400/400, CP90u 99,43 % » de `ANA_FBV_sortie.txt` : **[NON PUBLIABLE]** (issue imputée hors filets [SUPPOSÉ dans le script lui-même], chaîne A″, et la règle (i) l'interdit).

## 2. Recalcul indépendant [VÉRIFIÉ : `recalc_fbv_rev.py`, sortie intégrale dans `RECALC_sortie.txt`]

| Quantité | Reviewer | `ANA_FBV_sortie.txt` |
|---|---|---|
| A″ : $n$, doublons, contiguïté | 400, 0, 5000–5399 | idem |
| Préfixe analysé ; $H_{\text{stop}}$ | 5000–5399 complet ; fin 04:24:40, $H_{\text{stop}}$ = 06:45 (amendement §1.6) non atteint | idem |
| A″ principal (bloc) | 388/400, CP90u 95,59 % | idem |
| A″ site vrai (bloc) | 365/400 | idem |
| Filets A″ ($F$) | 25 | 25 |
| Bras `fbv` = L1 ∪ L2 | 35 = 25 + 10, aucun contrôle à filet | idem |
| Paires : $s_A$, $s_V$ | 13/25, 25/25 | idem |
| $b$ (fbv seul), $c$ (A″ seul) | 12, 0 | 12, 0 |
| McNemar exact unilatéral | $p=2^{-12}=2{,}44\cdot10^{-4}$ | idem |
| $E$ (> 274 kg, bras fbv) | 0 ; max 257,53 kg (5273), marge 16,47 kg | idem |
| $V$ ($v_h$ > 0,5 m/s, bras fbv) | 0 ; max 0,290 m/s (5072) | idem |
| Échecs fbv en $v_z$ / $v_h$ / `pas_pose` / crash | 0 / 0 / 0 / 0 | idem |
| Échecs A″ (les 12, tous des filets) : causes | $v_z$ 10, $v_h$ 6, `rh_map` 4 (cumulables), `pas_pose` 0, ergols 0, $h_{\min}$ 0 | idem |
| $h_{\min}$ min | A″ 18,7 m (5242) ; fbv 32,0 m (5091, contrôle) ; sur les paires, identique entre bras | idem |
| `fb38` identique sur les 25 paires | oui | oui |
| Contrôles (hors `cpu`, `t_replan_med_s`, `fbtrace`, `fbv`) | 10/10 identiques, 0 différence | idem (comptes de feuilles 645–647 chez eux, 625–627 chez moi : aplatissement différent, 0 différence dans les deux) |
| Ergols fbv − A″ (paires) | médiane +12,1 kg, max +41,3 kg | idem |
| $t_{\text{term}}$ fbv (paires) | médiane 370,9 s, max 522,4 s | — |

**Site vrai, rapporté à part** (contact ET $r_h$ vrai < 100 m ET $h_{\min}$ > 10 m) : sur les paires, A″ 12/25, fbv 23/25 ; discordantes 11 (fbv seul) contre 0. Les deux échecs fbv au site vrai sont 5072 ($r_h$ = 102,5 m, `rh_map` = 19,4 m) et 5352 (116,7 m, concordant : A″ y échoue aussi au site vrai). Dans le bloc A″, 22 tirages **sans filet** manquent le site vrai (erreur de navigation, `rh_map` < 100 m) : c'est le décalage entre le champ `ok` du simulateur (qui teste $r_h$ vrai) et le critère principal (qui teste `rh_map`) ; il explique les « `ok` faux » de `CMP_BRAS_sortie.txt` pour 5072 et 5352, qui ne contredisent pas l'analyse.

**Strates D/B/N : définition, pas bug d'affichage.** `stats_conf3.py` l. 41 définit D = $\delta\ge0{,}5\,\%$, B = $\delta<0{,}5\,\%$, N = $\lvert\delta\rvert\le0{,}5\,\%$ : D et B partitionnent, **N est une sous-strate de B** (aucun tirage D∩N dans cette table) [VÉRIFIÉ : bloc D 150 + B 250 = 400, N 100 ⊂ B]. Donc 10 + 15 = 25 paires, et les 3 paires N (5103, 5229, 5347) sont aussi comptées dans B ; l'étiquette « BN » signifie « B et N ». Le « 28 » est un double compte. À écrire dans le papier : « D/B, with N ⊂ B as a near-nominal subset ». Par strate (paires) : D 10 (échecs A″ 4, fbv 0) ; B 15 (8, 0) ; N 3 (1, 0).

**Point d'avocat du diable (pas un co-critère, mais à dire) : 5072.** La plus petite marge physique d'arrêt des 25 (+28,8 m, `ANA_FBV_sortie.txt`, non recalculée [SUPPOSÉ]). Avec `fbv`, $t_{\text{term}}$ = 368,2 s < $t_{\text{hover}}$ = 368,5 s, `h_desc` = None, $v_z$ = −0,04 m/s au contact : le freinage s'est terminé **au sol**, pas à 20 m, et le stationnaire n'a jamais eu lieu. C'est un succès au critère, mais sans marge, et c'est aussi le $v_h$ max (0,29 m/s) et un échec au site vrai. La loi fait ce que le lemme prévoit (« freine à fond si nécessaire ») ; un filet un peu plus haut ou plus rapide échouerait. Le pilote ne dit rien de la queue au-delà de la frontière physique.

## 3. Gabarit rempli (issue 7, phrases inchangées)

> In a pre-registered pilot on 400 fresh seeds (5000–5399) of chain A″, which triggers the safety net more often than A‴, we replayed every run that triggered the net (25 runs) with a modified net law whose upward limit on net vertical deceleration is $\max(a_{zc},\,1.5\,a_{\text{req}})$, where $a_{\text{req}}$ is the deceleration needed to stop 20 m above the ground; its three parameters were chosen on seeds already seen.
> The modified law recovered 25 of 25 triggered nets against 13 of 25 for the original law (12 vs 0 discordant pairs, exact one-sided McNemar p = 2.4 × 10⁻⁴), within the propellant budget (maximum 257.5 kg, margin 16.5 kg) and with horizontal touchdown velocity at most 0.29 m/s. Because A‴ triggers the net in 0.5 % of runs, this changes its measured reliability by at most a few runs in a thousand; the reliability figures of Section 8.5 refer to the original law.
> The pilot is a test of one frozen law on fresh seeds, not of how it was tuned.

Mots interdits (first, guarantee, proves, certif) : absents [VÉRIFIÉ : relecture].

## 4. Portée (à garder avec la phrase)

1. Paramètres $k$ = 1,5, $v_0$ = 1,0 m/s, $h$ = 20 m choisis sur 7 graines vues (amendement §1.4) : le pilote teste la loi figée, pas son réglage.
2. Chaîne A″ seulement (filet 6,2 % des tirages) ; aucune donnée sur A‴ + `fbv` (filet 0,5 %).
3. Non-régression échantillonnée : 10 contrôles ; une contamination de 10 % des tirages sans filet passerait avec probabilité 0,35 (amendement §3). L'égalité de `fb38` sur les 25 paires et le code (seul appel `desc=True`) couvrent le reste.
4. 500 N seulement ; rien sur T/W (le bras 1000 N a été supprimé ; 4219 est post hoc).
5. 25 paires : IC 90 % du taux de rattrapage fbv sur filets [88,7 ; 100] % (`ANA`, Clopper–Pearson bilatéral) ; $b$ = 12 dépasse largement le seuil (5), mais $F$ est au bas de la prévision (24–36).
6. Le gain au site vrai (11 contre 0) est descriptif, hors test.

## 5. Score des prévisions hachées

Reviewer (v0 §5, amendement §4, gabarit §3) — 9/9 justes :
filets 24–36 → 25 ✓ ; échecs A″ 10–20 tous par le filet → 12, tous filets ✓ (au critère principal) ; échecs fbv 0–3 → 0 ✓ ; P(H3) 0,8 → oui (Brier 0,04) ; ergols max 255–272 → 257,5 ✓ ; P($E\ge1$) 0,2 → non (Brier 0,04) ; L1 ∪ L2 34–46 → 35 ✓ ; contrôles à filet 0–2 → 0 ✓ ; ligne la plus probable 7 (0,55) ✓.

Expérimentateur (`cycle2/experimentateur/PREVISIONS_PILOTE_FBV.md`, sha `e9f82030…` vérifié) — 8/11 :
P1 30 [20 ; 40] → 25 ✓ ; P2 14 [8 ; 21], ≥ 95 % filets → 12, 100 % ✓ ; P3 0,47 [0,30 ; 0,60], ≥ 80 % en $v_z$ → 0,48, 10/12 ✓ ; **P4 ≥ 90 % classés → 22/25 = 88 % ✗** (de justesse ; P = 0,8) ; P5 0–1 échec fbv → 0 ✓ ; **P6 discordantes 13–14 contre 0 → 12 ✗** (de justesse ; P(H3) 0,92, Brier 0,006) ; **P7 max 266 [258 ; 276] → 257,5 ✗** (sous l'intervalle ; P($E\ge1$) 0,15, Brier 0,02) ; P8 $h_{\min}$ > 10 m, inchangé par le filet ✓ ; P9 contrôles identiques, et le piège de la clé `fbv` correctement anticipé ✓ ; P10 filets D 6,7 % > B 6,0 % ✓ (écart non significatif) ; P11 marge physique fbv > 0 partout → min +28,8 m ✓. Bilan : 8/11 strictes, centrales bonnes, intervalles d'ergols trop hauts.

Théoricien (`cycle2/theoricien/PREVISIONS_PILOTE_FBV.md`, sha `0d5da65a…` vérifié) — 7/13 :
T1 ✓ ; T2 14 [7–23] → 12 ✓ ; **T3 33 échecs totaux [22–46], « Reviewer faux » → au critère pré-enregistré (`rh_map`), 12 ✗** ; au site vrai, 35 ✓ : sa prévision visait le champ `ok` du simulateur, pas le critère principal ; l'intuition (≈ 5 % de manques de navigation sans filet) est juste (22/375 = 5,9 %), mais elle n'est pas un échec du critère principal ; T4 ≥ 80 % $v_z$, ≈ 1/10 en $v_h$ seul → 10/12, 1 seul en $v_h$ seul (5221), 5131 en $v_h$ + `rh_map` ✓ ; T5 2 [0–4] → 0 ✓ (P(0) = 0,12 : issue jugée peu probable ; au site vrai, 2 échecs, dont 1 concordant, exactement le scénario `rh` qu'il décrit) ; T6 aucun échec `vz` ✓ (lemme non réfuté) ; **T7 267 [262–273] → 257,5 ✗** ; T8 P($E\ge1$) 0,08 (Brier 0,006) ✓ ; T9 P(H3) 0,93 (Brier 0,005) ✓ ; **T10 $\lvert v_z\rvert$ 0,3–1,05 → min 0,04 (5072) ✗** ; **T11 $v_h$ ≤ 0,2 → 0,29 ✗** ; T12 médiane 440 s, max 560–650 → 371 s, 522 s ✗ (trop long) ; T13 0 contrôle à filet ✓.
Bilan honnête : 7/13 au sens strict (T3, T7, T10, T11, T12 faux ; T5 juste mais dans la queue). Le lemme (T6) tient ; la cinématique fine (durée, $v_h$, $v_z$) est moins bien prévue.

Lecture commune : les trois ont surestimé les ergols du bras fbv (centres 255–272 kg) ; les rejeux du cycle 1 (241,7–261,0 kg) étaient biaisés vers des cas durs (graines choisies parce qu'elles échouaient).

## 6. Ce que ça change pour le papier

**§9 (IAC), à la suite du paragraphe « Safety-net stopping condition » :** les trois phrases du §3 ci-dessus, telles quelles, plus, en option, une phrase de portée :
> The three parameters of the modified law were chosen on seeds already seen, and the pilot was run on chain A″ at 500 N only; the chain whose reliability is reported keeps the original net law.

Et une citation de li2026samds (distance d'arrêt classique) : `fbv` n'est pas une contribution.

**Abstract v2.1 : ne pas l'y mettre.** Raisons : (a) 279 mots pour ≈ 300 ; la ligne « 32 → 3 » passe avant (note du v2.1) ; (b) `fbv` n'est pas dans la chaîne mesurée, et une phrase dans l'abstract inviterait la question « pourquoi pas dans la chaîne ? » sans réponse chiffrée sur A‴ ; (c) antériorité (logique de distance d'arrêt). Au plus, si une phrase de limites existe dans l'abstract : rien de plus que « a modified net law is tested in a pre-registered pilot » — je ne le recommande pas.

## 7. Suite pour le 24–25

1. **Pas de confirmatoire A‴ + `fbv` pour l'IAC.** A‴ déclenche ≈ 2 filets sur 400 : H3 est intestable, et la fiabilité (390/390) ne peut pas monter de façon mesurable ; changer la chaîne du papier à ce stade obligerait à rejouer le v3 (≈ 620 tirages) pour un gain nul attendu et un risque de régression.
2. **Ne pas intégrer `fbv` à la chaîne du papier IAC** ; le décrire en §9 comme remède testé de la loi de secours.
3. Si l'on veut une phrase T/W sur `fbv` (JGCD) : plan neuf haché, A‴ contre A‴ + `fbv` à 1000 N (là où 4219 échoue par $a_{zc}$), même protocole L1/L2, ≥ 40 graines neuves 5400+, **prévision de $F$ d'abord** (si $F<5$ attendu, ne pas lancer).
4. Pour répondre au point 1 de la portée (réglage sur graines vues) : une sensibilité $k\in\{1{,}0 ; 1{,}5 ; 2{,}0\}$ sur les 25 paires de cette nuit, **étiquetée exploratoire** (graines désormais vues).
5. À vérifier : la marge de 5072 (freinage terminé au sol) — rejouer avec $h_{\text{fb}}$ = 20 m en traçant $h$ à la fin du freinage, pour savoir si la cible de 20 m est jamais atteinte quand $a_{\text{req}}$ approche $a_{\text{phys}}$.
6. Corriger l'affichage « BN » et le commentaire de strates dans `ana_fbv_pilote.py` / le papier (N ⊂ B).
