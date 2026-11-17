# Rapport Ingénieur — nuit du 17 nov. 2026, cycle 1 (exécution)

## (1) Résumé
- Script MC unique `mc_final.py` (+ `mc_term_TR.py`, `seq.py` locaux, plus aucun chemin absolu vers un vieux scratchpad) = fb38 (Reviewer c4) + ebias (Théoricien c4), défauts ebias=0, fb38=0.
- Q51 : homotopie par défaut + `TargetingError` si erreur au périapse > 1 m ; nominaux en cache pickle (écriture atomique). L2 : 6,584 m/s, 216,774 kg ; P3 : 6,417 m/s, 217,292 kg ; deux cas forcés lèvent bien l'erreur.
- Repro : 3 graines × 3 configurations (+1 P3) : tous les champs arrondis identiques à la décimale, sauf une bascule d'arrondi dans une trace ; **bit à bit identique** avec `homot=0` (L2) et en P3.
- READY écrit à 02:24 (Paris) ; l'Expérimentateur tourne déjà avec `mc_final.py` (29 L2 et 28 P3 tirages à 02:37, aucune trace d'erreur dans les logs).
- Patch `git diff` (module `autonomy/targeting.py` + `tests/test_targeting.py` + dossier de scripts du 17) testé dans une copie : avant, erreur de collecte ; après, 4 passed. `git apply --check` passe sur le repo.

## (2) Affirmations
1. La fusion = diff (cycle3/reviewer/mc_ekf.py → cycle4/theoricien/mc_ekf.py) appliqué par `patch` à cycle4/reviewer/mc_ekf.py ; un bloc (sortie ebias) mal placé par le décalage de `patch` (avant `out = dict`) a été remis après la ligne nees9 [VÉRIFIÉ : lecture de mc_final.py ; rejeux EB identiques].
2. Le nominal L2 des MC du 16 est **216,774 kg / 6,584 m/s** (seq.target, cycle2/reviewer), pas 215,37 kg [VÉRIFIÉ : cycle3/theoricien/mk_nom.txt « L2 total 216.774 dv 6.584 » ; mon nom_L2_seq.txt]. Le 215,37 kg de ROADMAP.md l.15 vient d'un autre réglage des 13–14 nov. [SUPPOSÉ : non retracé].
3. Homotopie et seq.target donnent sur L2 le même nominal à $1{,}9\times10^{-8}$ km près ($|\Delta T| = 2\times10^{-6}$ s) [VÉRIFIÉ : comparaison des pickles]. L'écart vient de la condition de périapse (centre d'Encelade dans target_homot, origine du repère du site dans seq.target) [VÉRIFIÉ : lecture du code ; seq.py l.26 et mc_term_TR.py].
4. P3 : homotopie 6,417 m/s, 5,301 + 211,991 = 217,292 kg, erreur $4{,}5\times10^{-6}$ m [VÉRIFIÉ : nom_P3.txt, identique à cycle3/theoricien/mk_nom.txt].
5. Test de convergence : P3 avec `homot=0` lève « erreur au périapse 1,64e+03 m » ; L2 en homotopie avec `tgit=1` (forcé) lève « 9,9e+03 m » [VÉRIFIÉ : nom_P3_seq_fail.txt, nom_L2_tgit1_fail.txt, rc=3].
6. Tolérance $\text{tgtol} = 1$ m : la convergence réelle est ~$5\times10^{-6}$ m, l'échec du cycle 2 manquait de 1 641 m ; 1 m est 300 fois sous l'erreur d'estime à l'allumage (300 m, scen=B) et 30 fois sous la porte (30 m). S'y ajoute un seuil de $10^{-5}$ sur le résidu de la condition de périapse ($(r-r_c)\cdot v\times10^2$, unités du modèle) [nouveau symbole $r_c$ : centre d'Encelade dans le repère du site].
7. Repro, défaut `homot=1` : BS3 120–122, EB 109/40/42, FB5F 120–122 : ok, why, fuel, rh_map, hmin, td et NEES identiques à la décimale. Différences : $\nu$ non arrondi (~1e-9 à 1e-11, résidu du solveur), td.hmin_before (km, non arrondi), et **une** valeur de trace (graine 121, nœud 24, h_m 3235,9 → 3235,8 m) [VÉRIFIÉ : cmp.py → cmp_out.txt].
8. Avec `homot=0`, BS3 121, EB 109 et FB5F 120 sont **bit à bit identiques** (tous les champs, $\nu$ compris) ; P3 BS graine 40 est bit à bit identique avec le défaut [VÉRIFIÉ : cmp_out.txt]. Donc la seule source d'écart est le nominal.
9. La combinaison ebias=1 + fb38=5 n'avait jamais tourné : test de fumée L2 graine 120 forcée (fbth=-1) posée, rh_map 19,77 m, NEES12 ~11–15 ; P3 graine 40 ok [VÉRIFIÉ : S_FINAL_*.jsonl ; graines déjà vues, pas un résultat].
10. Patch : `autonomy/targeting.py` reproduit bit à bit le nominal P3 du scratch [VÉRIFIÉ : différence max 0,0 sur xi, t, X, W] ; tests : avant = erreur de collecte (ImportError), après = 4 passed en 111 s sous charge, dont 1 test `slow` de 57 s (Newton direct P3) [VÉRIFIÉ : pytest_avant.txt, pytest_apres.txt].

## (3) Résultats (pertinence Encelade)
- Nominaux et test Q51 : voir 2–6 (pertinence 4 : un nominal faux coûtait ~20 kg d'ergols sur P3).
- Repro : voir 7–8 (pertinence 3 : condition de validité du MC confirmatoire).
- Coup d'œil aux sorties de l'Expérimentateur à 02:37 (pas mon analyse) : L2 29 tirages, 27 ok ; P3 28 tirages, 26 ok ; les 4 « non ok » sont `why=['rh']` (site vrai, 101–127 m) avec rh_map 11–25 m et biais de carte 112–140 m (graines 190, 213) ; fb38 jamais déclenché ; $h_{\min}$ ≥ 29,8 m.

## (4) Ce qui n'a pas marché
- « Les anciennes commandes redonnent les anciens résultats » n'est **pas** vrai à 100 % pour L2 avec le nouveau défaut homot=1 : il faut `homot=0` pour le bit à bit (écart d'une bascule d'arrondi sinon). Je n'ai pas mis homot=0 par défaut, puisque Q51 demande l'homotopie par défaut.
- 1er essai du module de patch : `model.length_unit` n'existe pas (c'est `model.L`), d'où 2 tests en échec. Corrigé ; ce sont les tests qui ont attrapé l'erreur.
- Dans la copie du repo, un script lancé par chemin importe `autonomy` depuis l'installation éditable (repo original) : il faut `PYTHONPATH=<copie>`. Dans le vrai repo après application du patch, ce n'est pas un problème.

## (5) Livrables (/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle1/ingenieur/)
mc_final.py, mc_term_TR.py, seq.py, bstar.json, nominal_NRHO_L2.pkl, nominal_NRHO_L2_seqtarget.pkl, nominal_Halo_P3_L1.pkl, mk_nom.py, cmp.py, cmp_out.txt, REPRO.txt, CMD_FINAL.txt, READY, R_*.jsonl, S_FINAL_*.jsonl, nom_*.txt, repro_run.sh, patch_q51_mc_final.diff (non appliqué), pytest_avant.txt, pytest_apres.txt, repo/enceladus-project (copie de test).
**Ne pas modifier mc_final.py ni mc_term_TR.py dans ce dossier pendant le MC de l'Expérimentateur.**

## (6) Papiers inaccessibles
Aucun (pas de lecture de papiers dans ce rôle).

## (7) Questions pour Aug
- ROADMAP l.15 « 215,37 kg (L2) » : à remplacer par 216,774 kg (nominal effectivement utilisé depuis le 16) ou à garder comme autre réglage ?
- OK pour faire entrer `autonomy/targeting.py` (ciblage + TargetingError) dans le code du projet, et `tests/test_targeting.py` (~45 s hors `slow`) ?
