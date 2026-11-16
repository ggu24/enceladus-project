# Reviewer cycle 3 (16 nov. 2026) — MC confirmatoire V1+β* vs V1, NRHO L2, E_orb dégradé, carte 40/60 m, graines 120–189
Dossier R3 = `scratchpad/cycle3/reviewer/`. Repo non modifié. Critère écrit dans `R3/PREREG.txt` à 04:28:41 CET, avant tout MC. Sorties : `R3/stats_prereg_120.txt` (confirmatoire), `R3/stats_cumul.txt` (cumul), `R3/seeds_crash.txt`.
## (1) Résumé
1. **70 graines appariées jamais vues (120–189)** par variante (objectif ≥ 60 atteint ; arrêt manuel à 05:05 pour l'heure limite, `R3/progress.txt`).
2. **V1 seul percute le sol 2 fois / 70** (graines 158, 161 ; $h_{\min}$ = −9,1 / −28,7 m ; 251 / 243 kg) ; **V1+β\* : 0 crash, $h_{\min}$ min 30,8 m**. Fait nouveau : au cycle 2, V1 n'avait aucun crash sur 40–119.
3. Critère (i) site vrai : β\* 67/70 [Wilson 88,1 ; 98,5], V1 65/70 [84,3 ; 96,9] ; repère carte : **70/70 [94,8 ; 100]** vs 68/70. Apparié +2/−0, McNemar p = 0,50 (non significatif).
4. (ii) $P(h_{\min}<10)$ : β\* 0/70 → CP90 sup **3,24 %** ; V1 2/70 → 7,42 %. (iii) $\nu_{36}>10^{-3}$ : 14 → 2, discordants 12/0, **p = 4,9·10⁻⁴** (réplique le cycle 2).
5. Cumul 40–189 (n = 150, **40–119 non pré-enregistrées**) : β\* gagne 5 / perd 0 (p = 0,0625), $P(h_{\min}<10)$ CP90 2,57 % vs 6,92 %, $\nu_{36}$ 24/0 (p = 1,2·10⁻⁷), +0,75 kg [0,30 ; 1,19].
## (2) Affirmations
1. [VÉRIFIÉ `stats_prereg_120.txt`] Échecs β\* : 152, 163, 181, tous `rh` (site vrai, biais de carte) ; V1 : les mêmes 3 + crashs 158, 161.
2. [VÉRIFIÉ `seeds_crash.txt`] Crashs V1 : $\nu_{36}$ ≈ 5,8·10⁻³ / 5,5·10⁻³ **et** $\nu_{38}$ ≈ 1,06·10⁻² / 1,15·10⁻² : le filet du nœud 38 est lui-même infaisable. Mêmes graines sous β\* : $\nu_{38}$ < 10⁻⁹, posé, $h_{\min}$ 66,7 / 32,4 m.
3. [VÉRIFIÉ] Hanson & Beard (borne inf. CP unilatérale, confiance 90 %) : β\* carte 70/70 → R ≥ 96,8 % ; vrai 67/70 → 90,7 % ; V1 carte 92,6 %, vrai 87,2 %. Cumul β\* carte 149/150 → **97,4 %**.
4. [VÉRIFIÉ] Ergols β\*−V1 (120–189) : moy +0,37 kg [−0,52 ; +1,27] (gonflé côté V1 par les crashs) ; hors 158/161 : +0,99 kg (méd +0,72, n = 68).
5. [VÉRIFIÉ cycle 2, affirmation 6 ; non revérifié ici] `mc_ekf.py` sans `bprof` reproduit V1map (graine 40) : l'appariement du cumul avec `cycle1/.../V1map_L2.jsonl` est donc valide.
6. [SUPPOSÉ] CP « 90 % » pris unilatéral (borne sup), comme dans `cycle2/CRITIQUE.md` §3.
## (3) Tableau (graines 120–189, n = 70 appariées ; cumul 40–189 n = 150 entre parenthèses)
| Variante | (i) vrai [Wilson] | (i) carte [Wilson] | H&B R90 carte | (ii) $h_{\min}<10$ : k, CP90 sup | $h_{\min}$ min / p5 | $\nu_{36}>10^{-3}$ | Crashs | Ergols méd / p95 / max |
|---|---|---|---|---|---|---|---|---|
| V1+β\* | 67 [88,1 ; 98,5] (139/150) | 70 [94,8 ; 100] (149/150) | 96,8 % (97,4) | 0 ; 3,24 % (1 ; 2,57 %) | 30,8 / 33,0 m (5,9 / 30,7) | 2 (7) | 0 (0) | 221,7 / 227,2 / 232,2 kg |
| V1 | 65 [84,3 ; 96,9] (134/150) | 68 [90,2 ; 99,2] (144/150) | 92,6 % (93,1) | 2 ; 7,42 % (6 ; 6,92 %) | −28,7 / 23,2 m (−28,7 / 17,8) | 14 (31) | **2** (2) | 220,9 / 225,5 / 251,3 kg |
| Apparié | +2/−0, p = 0,50 (+5/−0, p = 0,0625) | idem | — | — | — | 12/0, p = 4,9·10⁻⁴ (24/0, p = 1,2·10⁻⁷) | 2/0, p = 0,50 | Δ +0,37 kg (+0,75 [0,30 ; 1,19]) |
## (4) Échecs
- 70 et non 80 graines : ~15–40 s/graine avec 3 processus sur 2 cœurs ; bloc de 20 réduit à 10 après 140 pour garder l'appariement (`CMDS2.txt`, `CMDS3.txt`). Aucune graine orpheline.
- Critère binaire toujours sans puissance (p_min avec 2 discordants = 0,5) ; seul (iii) est significatif.
## (5) Livrables (R3/)
`PREREG.txt`, `CMDS.txt`/`CMDS2.txt`/`CMDS3.txt`, `progress.txt`, `mc_ekf.py`, `mc_term_TR.py`, `bstar.json`, `prereg.py` (critère), `stats_map.py`, `BS3_L2.jsonl`, `V13_L2.jsonl`, `stats_prereg_120.txt`, `stats_cumul.txt`, `seeds_crash.txt`, logs `log_BS3.txt`, `log_V13.txt`.
## (6) Avocat du diable (mis à jour)
1. V1 crashe à ≈ 2,9 % (2/70, CP90 sup 7,4 %) : V1 seul est disqualifié comme référence de sûreté ; β\* passe à 0/70 mais CP90 3,2 % reste ≫ 1 %.
2. Le mécanisme crash = $\nu_{36}$ **et** $\nu_{38}$ > 10⁻³ : le « filet nœud 38 » n'est pas un filet ; β\* agit en amont, sans garantie (lemme 3–13 %).
3. β\* a encore 2 $\nu_{36}>10^{-3}$ sur 70 : un crash β\* reste plausible à n ≈ 400.
4. Précision au site vrai plafonnée par la carte (3/70 `rh`) : critère carte + estimation du biais requis.
5. 99 % démontré exigerait n = 230 à 0 échec (CRITIQUE cycle 2 §3) ; on en est à 70 confirmatoires.
6. Une seule orbite (L2), 3-DoF, TRN idéalisée, $j_{\min}$ = 28 choisi à la main.
## (7) Questions pour Aug
1. Acter V1+β\* comme référence (V1 crashe 2/70 sur graines neuves) ?
2. Lancer n ≥ 230 (99 % à 0 échec, critère carte + $h_{\min}$) sur L2 et P3 au run du 17 ?
3. Ajouter un rejet/contrainte quand $\nu_{38}>10^{-3}$ (abort/hover) plutôt que de compter sur le nœud 38 ?
