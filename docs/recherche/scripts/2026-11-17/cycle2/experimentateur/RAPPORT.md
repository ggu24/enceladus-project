# Expérimentateur — cycle 2, nuit du 17 nov. 2026 (rapport de 04:30, heure de Paris)

Dossier : `/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle2/experimentateur/`

## (1) Résumé
1. **(a) Filet fb38=5 en déclenchement forcé (fbth=-1)**, NRHO L2, graines neuves 440–499 : **60/60 au critère principal, 0 crash, 0 exception**, filet déclenché 60/60. **Filet VALIDÉ** selon la règle pré-enregistrée (0 crash sur ≥ 50). Borne de Hanson & Beard : R ≥ 96,24 % (C = 90 %).
2. Coût du filet forcé : ergols **+2,83 kg en médiane** (224,63 contre 221,81 kg, non apparié), p99 233,56 contre 227,85 kg, max 237,20 contre 230,64 kg. La marge reste ≥ 36,8 kg sous 274 kg.
3. **(b) aimmap=1 apparié à FINAL_L2** (171 paires sur 210 à 04:30, stats partielles, les flux continuent) : principal 171/171 dans les deux bras (H&B ≥ 98,66 %). Le **secondaire principal r_h carte baisse** : médiane 20,7 → 17,7 m, p99 55,3 → 47,9 m, max 74,0 → 53,8 m ; différence appariée médiane −3,3 m ; Wilcoxon p = 1,5e-6, test du signe p = 4,0e-4. La prévision pré-enregistrée tient pour l'instant.
4. Le prix est payé au **site vrai**, qui se dégrade : r_h vrai médiane 48,4 → 50,1 m, p99 128 → 134 m, Wilcoxon p = 4,7e-4 ; succès au site vrai 161 → 156/171 (5 discordances, toutes en défaveur d'aimmap=1, McNemar p = 0,0625). aimmap=1 ne fait qu'échanger un critère contre l'autre.
5. **Balayage q_c** (9 couples × 20 graines) : $q_c$ (qm) n'a **aucun effet** entre 1e-7 et 1e-5 (écarts ≤ 0,01 m, à l'arrondi près). Seul ebs compte : ebs = 20 m réduit r_h carte (max 32,8 contre 55,8 m), mais le NEES12 passe à 15,8 > 12 à la porte ; ebs = 80 m double r_h carte (médiane 36,1 m).

## (2) Affirmations
1. Le filet forcé donne 60/60 au critère principal et 0 crash sur 440–499 [VÉRIFIÉ : `stats2.py fb FB5F_L2.jsonl …/FINAL_L2.jsonl 440 499` → `stats_partiel.txt` l. 1–11 ; contiguïté : 60 présentes, 0 manquante, 0 doublon].
2. Le filet s'est déclenché sur 60/60 tirages, au nœud 38, à une hauteur de 172–301 m (médiane 244 m) avec $v_h$ = 8,4–11,5 m/s [VÉRIFIÉ : `fb_detail.txt`]. Au contact, $|v_z|$ ≤ 1,05 m/s et $v_h$ ≤ 0,126 m/s ; palier de 80–194 s ; t_term ≤ 246 s, sous tmax = 700 s [VÉRIFIÉ : `fb_detail.txt`].
3. En mode filet, h_min (`hmin_cont_m`) ne mesure que la trajectoire convexe jusqu'au déclenchement (mc_final_v2.py:247–256). La descente du filet n'y entre pas : elle est jugée par le contact. Cette réserve a été écrite dans PREREG2 avant tout tirage [VÉRIFIÉ : lecture du code + PREREG2.txt]. Les valeurs de « h_min > 10 m » de (a) (min 172 m) ne prouvent donc rien sur la descente.
4. Les ergols supplémentaires du filet forcé valent +2,83 kg (médiane) et +2,87 kg (moyenne), Mann-Whitney p = 3,4e-13, comparaison non appariée [VÉRIFIÉ : stats2.py]. Le tirage le plus coûteux est la graine 453 (237,2 kg) [VÉRIFIÉ : fb_detail.txt].
5. Hors site vrai en (a) : graines 446 (113,3 m) et 456 (100,5 m), soit 58/60 au site vrai [VÉRIFIÉ : fb_detail.txt].
6. aimmap=1 réduit r_h carte (156 paires, voir le point 3 du résumé) [VÉRIFIÉ : `stats2.py aim` → `stats_partiel.txt`, PARTIEL n = 171/210]. Il augmente r_h vrai, ce qui est cohérent avec bh_err ≈ 47 m : viser le site de la carte corrigé par $\hat b$ revient à viser le site vrai décalé de l'erreur d'estimation du biais [SUPPOSÉ : mécanisme, non testé].
7. innov_max est plus grand avec aimmap=1 sur toutes les paires non nulles (0/96 plus petites), mais de +0,002 seulement en moyenne. L'effet est statistiquement net et pratiquement négligeable [VÉRIFIÉ : stats2.py].
8. Les tirages sont bien appariés : la graine 210 donne d0_r_m, d0_v_ms, bmap_h_m, bmap_z_m et e_ign_r_m identiques dans AIM1 et FINAL_L2 [VÉRIFIÉ : comparaison directe des champs, 03:52].
9. $q_c$ est inerte. Sur les graines 420–439, à ebs fixé, l'écart maximal entre qm = 1e-7, 1e-6 et 1e-5 vaut 0,01 m pour rh_map_m et 0,001 kg pour les ergols [VÉRIFIÉ : `qc_stats.txt`]. Explication probable : une marche aléatoire de 1e-5 m²/s sur environ 1000 s donne σ ≈ 0,1 m, à comparer à P0 = 40² m². Le cas où dt serait adimensionnel n'a pas été vérifié [SUPPOSÉ]. Pour avoir un effet, il faudrait qm ≳ 1 m²/s.
10. Les fichiers exécutés ont les mêmes sha256 que ceux du cycle 1 (mc_term_TR, seq, bstar, pkl) ; mc_final_v2.py = 86ecb676… [VÉRIFIÉ : PREREG2.txt contre cycle1/experimentateur/SHA256_0300.txt].
11. stats2.py reproduit l'aim_stats du cycle 1 (graines 190–209 : Wilcoxon p = 0,00486, écart moyen −6,43 m) et traite les lignes 'exc' comme échec et crash [VÉRIFIÉ : test avec une ligne 'exc' injectée, avant tirage].

## (3) Résultats (pertinence Encelade)
- (a) Filet validé, 60/60, coût ≈ +2,8 kg : **5/5** (ferme Q49 ; le papier peut citer le filet comme filet de sécurité testé en forcé).
- (b) aimmap=1 : r_h carte −3,3 m en médiane (différence appariée), p99 −7 m, max −20 m, mais site vrai +2,3 m en médiane : **4/5**. C'est un compromis et non un gain : le Reviewer doit choisir le critère, sachant que le critère carte est le principal.
- q_c : **3/5**. Le balayage montre que q_c n'est pas un paramètre de réglage dans cette plage ; seul P0 du biais (ebs) compte.

## (4) Ce qui n'a pas marché
- La charge CPU n'était pas réservée : entre 03:50 et 04:10 tournaient en parallèle `cycle2/theoricien/cert_run.py` (nice 10, plus de 8 min, alors que COMMUN.md réserve les longs MC à l'Expérimentateur) et 3 × `cycle2/ingenieur/mc_final_v3.py` (nice 19). Les tirages ont pris environ 30–40 s au lieu de 14 s ; le rythme est revenu à environ 14 s après 04:10. Je n'ai rien tué.
- (b) n'était pas terminé à 04:30 (171/210). Fin estimée : flux A vers 04:34, flux B (dernier bloc 350–359) vers 04:37, heure de Paris.

## (5) Livrables
`PREREG2.txt` (horodaté 03:44 CET, avant tirage, sha256), `run2.sh`, `stats2.py`, `pstats.sh`, `stats_partiel.txt`, `qc_stats.txt`, `fb_detail.txt`, `FB5F_L2.jsonl` (complet), `AIM1_L2_B.jsonl` (210–359), `AIM1_L2_A.jsonl` (360–419), `progress.txt`, `log_A.txt`, `log_B.txt`.
Stats finales : `sh pstats.sh`, puis lire `stats_partiel.txt` (la ligne CONTIGUITE doit afficher 210 présentes et 0 manquante).

## (6) Papiers inaccessibles
Aucun (pas de lecture de papiers dans ce rôle).

## (7) Questions pour Aug
1. aimmap=1 améliore le repère de la carte et dégrade le site vrai : lequel des deux critères le papier doit-il optimiser ? Faut-il présenter aimmap comme une option ?
2. Le filet coûte ≈ 3 kg en forcé et ne s'est jamais déclenché en conditions normales sur 230 tirages : faut-il le garder dans la configuration du papier ?
3. Faut-il retirer q_c des paramètres du papier, ou le balayer sur une plage réaliste (≥ 1 m²/s) ?
