# Reviewer cycle 4 (16 nov. 2026, Q49) — règle de repli quand la replanification du nœud 38 est infaisable (V1, NRHO L2, carte 40/60 m)
Dossier R4 = `scratchpad/cycle4/reviewer/`. Repo non modifié. Règle écrite dans `R4/PREREG.txt` à 05:14:57 CET avant tout test ; 5 amendements horodatés (post hoc).
## (1) Résumé
1. **La règle pré-enregistrée (`fb38=1` : ν₃₈ > 10⁻³ → P66 = `M.terminal`, saturation par la norme) ÉCHOUE** : 5 déclenchements / 31 graines, 5 contacts durs ($v_z$ −4,10 à −4,35 m/s, $v_h$ 2,0–3,0 m/s) ; 158/161 restent des crashs, 40/66/98 (posés sous V1) sont dégradés.
2. Cause [VÉRIFIÉ `FB_V1.jsonl`, champ `fb38`] : au nœud 38 (h 200–236 m, 90 s avant la porte) le véhicule descend à 2,8–4,1 m/s mais file encore à **9,0–10,7 m/s à 345–490 m du site** ; $T_{\max}/m$ ≈ 0,18 m/s² contre $g$ = 0,113 : une loi P66 « à la Apollo » (faible $v_h$) ne s'applique pas.
3. Variante post hoc `fb38=5` (reciblage en descente : $v_{h,cmd}$ = min(0,01 r, √(2·0,05·r), 10) vers le site, $v_{z,cmd}$ → palier 40 m, correction verticale ±0,04 m/s²) : **5/5 posés, 0 crash, rh vrai 27–82 m, ergols 232–245 kg ≤ 274**.
4. Robustesse de la loi seule (déclenchement **forcé** au nœud 38, graines 120–139 non utilisées pour le réglage) : **20/20 posés**, rh vrai ≤ 85 m, carte ≤ 43 m, $v_z$ −0,90 à −1,20 m/s, ergols ≤ 232,4 kg (+1,5 à +11,9 kg vs V1, moy. +6,1), début de descente finale ≥ 24,7 m.
5. Les 26 graines non déclenchées et V1+β\* (149, 161) sont **identiques** à V1 / BS3 (contrôle de non-régression) ; aucun déclenchement sous β\*.
## (2) Affirmations
1. [VÉRIFIÉ `cmp.py REPRO_V1.jsonl V13_L2.jsonl`] Sans `fb38`, la copie reproduit V13 sur 120 et 158 (tous champs hors cpu).
2. [VÉRIFIÉ `stats_fb.txt`] Sur 31 graines ν₃₆ > 10⁻³ (14 V13 + 17 V1map), ν₃₈ > 10⁻³ seulement pour 158, 161, 40, 66, 98 ; les 3 « posés » 40/66/98 avaient sous V1 $h_{\min}$ = 0,9 / 7,2 / 7,4 m (< 10 m : déjà hors critère (b)).
3. [VÉRIFIÉ `FB3_V1.jsonl`] `fb38=3` (P66 + stationnaire, priorité verticale) : 0 crash mais contact à 386–506 m du site (dépassement), 230–242 kg.
4. [VÉRIFIÉ `FB4_V1.jsonl`] `fb38=4` (stationnaire puis reciblage 2 m/s) : 4/5 posés (rh 27–84 m) mais stationnaire 453–511 s, 265–269 kg ; 158 sans contact à 700 s, 279,5 kg.
5. [VÉRIFIÉ `FB5_V1.jsonl`] `fb38=5` : $v_z$ −0,81 à −0,99 m/s, $v_h$ ≤ 0,13 m/s, rh carte 17–42 m, début de descente finale à 31–49 m.
6. [SUPPOSÉ] $h_{\min}$ du repli ≈ hauteur de début de descente finale (31–49 m) : le minimum avant descente finale n'est pas enregistré séparément.
7. [SUPPOSÉ] Navigation gelée pendant le repli (erreur EKF du nœud 38 tenue, comme la phase verticale V1) ; repli jusqu'à 330 s sans TRN : optimiste.
## (3) Tableau (V1 → V1+règle ; rh vrai / carte en m ; ergols kg)
| Graine | V1 | `fb38=1` (pré-enreg.) | `fb38=3` | `fb38=4` | `fb38=5` (post hoc) |
|---|---|---|---|---|---|
| 158 | crash, $h_{\min}$ −9,1 ; 251,3 | dur −4,19 m/s ; 110/118 ; 219,3 | 480/470 ; 242,3 | pas de contact ; 279,5 | **ok** 31/42 ; 244,8 |
| 161 | crash, $h_{\min}$ −28,7 ; 243,4 | dur −4,35 ; 202/114 ; 211,0 | 386/469 ; 231,7 | ok 84/27 ; 265,4 | **ok** 82/22 ; 237,5 |
| 40 | ok, $h_{\min}$ 0,9 ; 38/34 ; 215,8 | dur −4,10 ; 76/83 ; 210,6 | 492/486 ; 232,7 | ok 27/32 ; 268,6 | **ok** 27/27 ; 236,6 |
| 66 | ok, $h_{\min}$ 7,2 ; 78/27 ; 223,3 | dur −4,18 ; 118/97 ; 217,2 | 433/420 ; 238,8 | ok 71/17 ; 268,7 | **ok** 74/17 ; 239,7 |
| 98 | ok, $h_{\min}$ 7,4 ; 66/41 ; 216,0 | dur −4,11 ; 81/94 ; 210,2 | 506/484 ; 230,0 | ok 56/32 ; 264,9 | **ok** 54/29 ; 231,8 |
| 26 autres + β\* 149/161 | — | non déclenchée, identique | — | — | non déclenchée (même seuil) |
| Forcé 120–139 | 20 ok | — | — | — | **20 ok**, rh ≤ 85, ≤ 232,4 kg |
## (4) Échecs
- Critère pré-enregistré (a) **non atteint** par la règle pré-enregistrée ; `fb38=5` est réglé **sur les 5 cas mêmes** (3 amendements après résultats) : hypothèse, pas confirmation.
- Étape (4) sans objet : β\* ne déclenche jamais la règle (ν₃₈ < 10⁻³ sur 149, 161).
## (5) Livrables (R4/)
`PREREG.txt` (+ amendements), `CMDS.txt`…`CMDS7.txt`, `mc_ekf.py` (options `fb38=1/2/3/4/5`, `fbth=`), `mc_term_TR.py`, `bstar.json`, `cmp.py`, `table.py`, `stats_fb.txt`, `REPRO_V1.jsonl`, `FB_V1.jsonl`, `FB3_V1.jsonl`, `FB4_V1.jsonl`, `FB5_V1.jsonl`, `FB5F_V1.jsonl`, `FB_BS.jsonl`, logs.
## (6) Questions pour Aug
1. Pré-enregistrer `fb38=5` tel quel et le confirmer sur graines neuves avec déclenchement naturel (n ≈ 400 pour ~10 déclenchements) + forcé sur ≥ 50 graines ?
2. Déclencher plus tôt (nœud 36, ν₃₆ > 10⁻³ : 31/150 graines) alors que le repli coûte +1,5 à +21 kg (+16 à +21 kg sur 40/66/98) ?
3. Garder la TRN active pendant le repli (EKF en boucle) plutôt que la navigation gelée ?
