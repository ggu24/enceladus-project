# RAPPORT : Reviewer, cycle 1, nuit du 17 nov. 2026 (rendu à 02:25, heure de Paris)

## (1) Résumé en 5 lignes
- Les 3 chiffres phares du 16 sont **exacts** dans les jsonl bruts : 70/70 carte et 0 crash ($h_{\min}$ min 30,75 m) pour V1 + $\beta^\star$ ; 2 crashs de V1 (graines 158, 161) ; marge de 43,17 kg sur P3.
- PREREG de l'Expérimentateur : bon sur le fond (un seul critère principal, CP 90 %, graines communes déclarées), mais **3 points bloquants** avant le 1er tirage : le code n'est pas figé (pas de sha256), « exception = échec » n'est pas implémenté (un échec disparaît du dénominateur), et la reproduction n'est pas une condition préalable.
- `mc_final.py` : le critère de succès est bien calculé sur l'**état vrai**. Pas de fuite grave. Mais avec `ebias=1`, le guidage vise l'**origine de l'estime** et non le site de la carte : sur 21 graines appariées, $r_h$ carte +8 m en moyenne, max 34,6 → 67,7 m, corrélé à 0,90 avec $|\hat b_h|$.
- Fuites mineures vérité → estimé : masse connue exactement ; $R$ du filtre calculé avec la hauteur vraie ; erreur d'estime gelée pendant la phase terminale et le filet (jusqu'à 700 s). Le filtre est aussi accordé exactement sur la loi des erreurs qu'on lui tire.
- Papier : la contribution suffit pour l'**IAC 2027** si le confirmatoire tient ; pour **JGCD**, non en l'état. Il manque d'abord une loi classique dans le même MC, un énoncé de nouveauté face à Leung & Kolmanovsky 2023, la sensibilité aux capteurs et un lander sourcé (L4). Plan sur 8 nuits dans `MANQUES_PAPIER.md`.

## (2) Affirmations
1. BS3_L2.jsonl : 70 tirages, graines 120..189, NRHO L2 ; succès carte 70/70 (et 70/70 avec $h_{\min}$ > 10 m) ; site vrai 67/70 ; aucun $h_{\min} \le 0$, tous posés ; $h_{\min}$ min 30,75 m ; ergols max 232,235 kg. [VÉRIFIÉ : recalcul python avec le critère `okmap` de `cycle3/reviewer/stats_map.py`, sur le fichier brut]
2. V13_L2.jsonl (V1 seul) : 68/70 carte ; 2 crashs, graines 158 ($h_{\min}$ −9,10 m) et 161 (−28,73 m), `why` = surface_freinage + pas_posé ; $\nu_{36}$ = 5,8e-3 / 5,5e-3 et $\nu_{38}$ = 1,06e-2 / 1,15e-2 (double infaisabilité confirmée). Sous $\beta^\star$, mêmes graines : $h_{\min}$ 66,72 et 32,39 m ; mais la graine 161 garde $\nu_{36}$ = 2,0e-3 (c'est l'un des « 2 » restants), $\nu_{38}$ ≈ 1e-9. [VÉRIFIÉ : python sur les jsonl]
3. BS_P3.jsonl : 40 tirages, graines 40..79, Halo P3 L1 ; ergols max 230,827 kg ⇒ marge 43,17 kg sous 274 kg (journal : 43,2 kg). Les ergols incluent la désorbitation (fuel − fuel_brk ∈ [1,4 ; 9,5] kg). Cette marge est un **maximum sur 40 tirages**, pas une borne : à présenter avec le p99 du confirmatoire. [VÉRIFIÉ : python ; budget 274 kg = critère `ok`, `mc_ekf.py` l. 194 et ROADMAP l. 71]
4. Le critère de succès (`ok`, `rh_map_m`, `hmin_cont_m`) est calculé sur l'état **vrai** (`ingenieur/mc_final.py` l. 249, 255-258 ; `hmin` vient de `step_dense` sur `xt`). [VÉRIFIÉ : lecture du code]
5. `mc_final.py` l. 272 : pas de try/except ; `experimentateur/stats.py` prend n = nombre de lignes. Une exception retire donc la graine du dénominateur et arrête le flux. [VÉRIFIÉ : lecture du code]
6. Avec `ebias=1`, sur les 21 graines appariées du 16 (cycle4/theoricien/EB.jsonl contre cycle2/reviewer/BS_L2.jsonl, mêmes tirages vrais vérifiés par d0 et bmap) : $r_h$ carte pire sur 13/21, +8,0 m en moyenne (médiane +2,7), max 34,6 → 67,7 m ; $r_h$ vrai −8,4 m en moyenne ; corr($\Delta r_h$ carte, $|\hat b_h|$) = 0,90 ; $|\hat b_h|$ médiane 15,8 m, max 69,5 m ; $h_{\min}$ min 5,9 → 19,3 m (le gain attendu). [VÉRIFIÉ : python] Interprétation : le guidage vise $\hat r = 0$ (origine de l'estime, repère éphémérides), alors que le site du critère principal est en $-b$ ; avec `ebias=0`, l'estime suivait $r+b$, donc le guidage visait de fait la carte. [SUPPOSÉ : mécanisme, cohérent avec la corrélation de 0,90]
7. Avec fb38=5, la boucle s'arrête au nœud 38 (l. 206) : `hmin_cont_m`, `gate_err_*` et le NEES « porte » s'arrêtent là. Le reciblage et le palier (`terminal_pv`, jusqu'à 700 s) ne sont pas dans $h_{\min}$. [VÉRIFIÉ : lecture du code]
8. Fuites vérité → estimé : masse vraie copiée dans l'estime (l. 229) ; $T_{\max}/m$ calculé avec la masse vraie dans `terminal`/`terminal_pv` ; écart-type des mesures calculé avec $h$ vrai (`MEAS`) ; erreur d'estime gelée à `eb` pendant toute la phase terminale. Aucune n'utilise le biais de carte vrai dans le guidage ; le déclenchement du filet utilise $\nu_{38}$ du problème posé sur l'**estime** (l. 200), pas la hauteur vraie. [VÉRIFIÉ : lecture du code]
9. Accord filtre/vérité : SMAP = EBS = 40 m et SMAPZ = EBSZ = 60 m (options du PREREG, défauts l. 43) ; $P_0$ du filtre = loi de tirage de $e_0$ (l. 157-163). [VÉRIFIÉ : lecture du code]
10. Graines communes aux orbites : la graine de dispersion, celle du filtre et celle de la carte ne dépendent pas de l'orbite (l. 137, 142, 143) ⇒ même biais de carte en L2 et en P3 pour un même $i$. [VÉRIFIÉ : lecture du code]
11. La reproduction de l'Ingénieur (`ingenieur/cmp_out.txt`) donne les mêmes ergols, $r_h$ carte et $h_{\min}$ à la décimale sur BS3 (120–122), EB (109, 40, 42) et FB5F (120–122). Seuls $\nu$, `hmin_before` et un `trace.h_m` diffèrent (écart relatif ≤ 8,5e-2 sur des $\nu$ ~1e-10). Elle tourne en homot=1, alors que le 16 utilisait seq.target, et **n'inclut pas les graines critiques 158 et 161** (où $\nu$ est proche du seuil de 1e-3). [VÉRIFIÉ : lecture de cmp_out.txt, repro_run.sh] Leur rejeu reste à faire.
12. Le sous-problème n'a pas de poussée minimale ($\sigma \ge 0$ seulement, `mc_term_TR.py` l. 64) ; CasADi et cyipopt ne sont pas installés. [VÉRIFIÉ : lecture du code, import python]
13. Bornes : CP inf. 90 % à n = 150 : 149/150 → 0,974, 148/150 → 0,965 ; à n = 230 : 227 → 0,971, 226 → 0,966 ; l'intervalle ANEES à 95 % (dim 12) vaut [11,38 ; 12,64] pour N = 230. [VÉRIFIÉ : scipy]

## (3) Résultats (pertinence Encelade 1–5)
- Chiffres du 16 confirmés (affirmations 1–3) : 5/5. C'est la base du papier.
- Point visé incohérent avec `ebias=1` (affirmation 6) : 4/5. Il touche le critère principal de la configuration « finale ». Sous le seuil de 100 m il passe, mais il dégrade la précision rapportée. Recommandation pour cette nuit : garder la configuration et pré-déclarer en secondaire le p99/max de `rh_map` et `bh_hat_m` ; la correction ($-\hat b_h$) sert de contre-essai exploratoire (patch fourni, compilé, **non exécuté**).
- PREREG : 3 bloquants, 6 amendements, 3 remarques sur le cherry-picking (`PREREG_REVIEW.txt`) : 4/5.
- Papier : liste classée de 12 manques avec coûts, plan des 8 nuits, verdict IAC oui / JGCD non en l'état (`MANQUES_PAPIER.md`) : 5/5.

## (4) Ce qui n'a pas marché
- Je n'ai pas exécuté le patch (`aimmap=1`, try/except) : seulement `py_compile`. Le CPU est réservé à l'Expérimentateur, et il était trop tard pour une reproduction propre.
- Revue du PREREG écrite vers 02:21, avant le créneau prévu (02:35–02:45), parce qu'il existait déjà. Le PREREG n'avait reçu aucun nouvel amendement à 02:23 ; s'il change avant le 1er tirage, ma revue ne couvre pas ces changements.
- L'estimation a priori de $|\hat b_h|$ (rapport des variances, ~1 %) était fausse : la mesure donne 15,8 m en médiane. C'est le fichier qui fait foi.

## (5) Livrables (dans /tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle1/reviewer/)
- `PREREG_REVIEW.txt` : revue horodatée du PREREG.
- `MANQUES_PAPIER.md` : ce qui manque au papier, coûts, plan des 8 nuits, verdict.
- `reviewer_mc_final.patch` (format git diff) et `mc_final_reviewer_patched.py` : try/except qui écrit l'exception comme échec, plus option `aimmap=1` (exploratoire, défaut 0 = comportement inchangé). NB : `stats.py` devra alors traiter les lignes `exc` (pas de champ `td`).
- `RAPPORT.md` : ce fichier.

## (6) Papiers inaccessibles
Aucun lu cette nuit (tâche de relecture) ; les citations viennent de `LITTERATURE.md` (lignes 24, 83, etc.).

## (7) Questions pour Aug
1. Le site visé est-il défini sur la carte ou en coordonnées d'éphémérides ? Cela décide de la correction du point visé avec `ebias=1`.
2. ENCORE (sans source publique) ou L4 comme lander principal du papier ?
3. IAC 2027 seul, ou IAC puis JGCD (Engineering Note) ? Le plan des nuits 21–23 en dépend.
