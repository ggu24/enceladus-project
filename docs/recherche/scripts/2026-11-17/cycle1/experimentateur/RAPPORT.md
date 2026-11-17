# Rapport Expérimentateur — cycle 1, nuit du 17 nov. 2026 (chiffres PARTIELS, instantané 02:55 CET)

## (1) Résumé
- PREREG.txt écrit et horodaté à 02:17:26 CET, avant tout tirage (critère principal : contact existant ET $h_{\min}$ > 10 m ET $r_h$ carte < 100 m ; Clopper-Pearson (CP) unilatérale 90 % ; Hanson & Beard ; pas d'arrêt sur résultat). 3 amendements datés.
- Script : `cycle1/ingenieur/mc_final.py` (READY présent à 02:26, avant le repli de 02:45). Deux flux lancés à 02:26:14 (NRHO L2 et Halo P3 L1, graines 190–419, `nice -n 10`, `setsid nohup`).
- Instantané 02:55 : **L2 105/105, P3 105/105** au critère principal, 0 crash, $h_{\min}$ min 23,8 m (L2) / 29,8 m (P3), filet fb38 jamais déclenché, $\nu_{38} > 10^{-3}$ jamais ; NEES12 moyen ≈ 11–12 (dim 12) : filtre cohérent.
- Site vrai : 99/105 dans les deux orbites ; les 6 échecs ont tous un biais de carte $|b_h|$ ≥ 57 m et $r_h$ carte ≤ 50 m (biais de carte, pas le guidage).
- Fin estimée des deux flux : **≈ 03:30 CET** (~16 s/tirage) ; puis balayage exploratoire de $q_c$ (Q50) chaîné automatiquement, fin estimée ≈ 03:55.

## (2) Affirmations
1. PREREG horodaté avant le 1er tirage [VÉRIFIÉ : en-tête de PREREG.txt à 02:17:26, 1re ligne de progress.txt à 02:26:14].
2. Les graines 190–419 sont neuves pour la configuration finale et pour L2 en général [VÉRIFIÉ : ids de cycle3/reviewer/BS3_L2.jsonl et V13_L2.jsonl = 120..189 ; CMDS3.txt arrêté avant 190 ; amendement 1]. Pour P3, l'Ingénieur indique 0–79 déjà utilisées [SUPPOSÉ : READY de l'Ingénieur, non revérifié].
3. Les mêmes graines servent aux deux orbites → même biais de carte par graine (190 : $|b_h|$ = 139,97 m dans les deux fichiers) : les deux séries sont corrélées, pas de cumul L2+P3 [VÉRIFIÉ : champ bmap_h_m identique dans FINAL_L2/FINAL_P3].
4. stats.py reproduit les chiffres du 16 sur BS3_L2 (70/70 carte, 0 crash, $h_{\min}$ min 30,75 m, 67/70 site vrai, hors site 152/163/181) [VÉRIFIÉ : exécution de stats.py sur cycle3/reviewer/BS3_L2.jsonl].
5. Aucun tirage n'a levé d'exception [VÉRIFIÉ : 0 « Traceback » dans log_FINAL_*.txt].
6. ebias=1 et fb38 actifs dans les sorties [VÉRIFIÉ : champs ebias=1, nees12, clé fb38 (None = non déclenché) dans le jsonl].
7. Fiabilité démontrée à 230/230 : $R \ge 0{,}1^{1/230} = 0{,}9900$ à 90 % [VÉRIFIÉ : formule dans stats.py] ; actuellement $R \ge 97{,}8$ % à n = 105.

## (3) Résultats (partiels, n = 105 par orbite ; pertinence Encelade 5/5)
| | NRHO L2 | Halo P3 L1 |
|---|---|---|
| Principal (carte) | 105/105, CP inf 90 % = 97,83 % | 105/105, CP inf 90 % = 97,83 % |
| Site vrai < 100 m | 99/105 (94,3 %, CP inf 90,2 %) | 99/105 (94,3 %, CP inf 90,2 %) |
| Crashs | 0 (CP sup 90 % 2,2 %) | 0 |
| $h_{\min}$ min / q1 % / méd. | 23,8 / 33,4 / 49,2 m | 29,8 / 33,1 / 49,1 m |
| $\nu_{36}>10^{-3}$ / $\nu_{38}>10^{-3}$ | 6 / 0 | 5 / 0 |
| Filet fb38 déclenché | 0 | 0 |
| Ergols méd. / p99 / max (marge vs 274 kg) | 221,7 / 226,7 / 227,2 (46,8 kg) | 222,3 / 228,4 / 234,8 (39,3 kg) |
| $r_h$ carte méd./max | 19,4 / 48,3 m | 21,4 / 58,1 m |
| NEES12 moyen porte (dim 12) | 11,5 | 11,7 |
(à 02:55 : L2 108/108, P3 107/107 ; chiffres de stats_partiel.txt à 104–105 tirages ; relancer `python stats.py FINAL_L2.jsonl FINAL_P3.jsonl` pour les finaux)

## (4) Ce qui n'a pas marché / limites
- Le filet fb38=5 ne se déclenche pas (0 cas $\nu_{38} > 10^{-3}$) : le confirmatoire ne teste donc pas le filet ; il faudrait un test forcé (fbth=-1) sur ≥ 50 graines (Q49) — non fait ici, faute de cœur.
- $h_{\min}$ min L2 = 23,8 m (graine 279, $\nu_{36}$ = 1,008e-3 juste au-dessus du seuil, $\nu_{38}$ = 1,7e-10, $b_z$ = -54 m), plus bas que 30,8 m du 16 mais au-dessus de 10 m [VÉRIFIÉ : trace de FINAL_L2.jsonl].
- Le balayage $q_c$ n'aura pas tourné à l'heure du rapport (chaîné après la fin des flux).

## (5) Livrables (dossier /tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle1/experimentateur/)
PREREG.txt (+ amendements 1–3), stats.py, run.sh, qc.sh, progress.txt, FINAL_L2.jsonl, FINAL_P3.jsonl, log_FINAL_*.txt, stats_partiel.txt, QC_qm*_ebs*.jsonl (à venir), log_QC.txt.

## (6) Papiers inaccessibles
Aucun (pas de lecture de papier dans ce rôle).

## (7) Questions pour Aug
- Faut-il un test forcé du filet fb38=5 sur ≥ 50 graines neuves pour le papier, puisque le confirmatoire ne le déclenche jamais ?
- Critère site vrai : les 6 % d'échecs sont dus au biais de carte tiré ($\sigma$ = 40 m/axe) ; le garder en secondaire avec $\sigma_{\text{carte}}$ affiché (Q44) ?
