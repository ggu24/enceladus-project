# Ingénieur — nuit du 19 nov. 2026, cycle 1 (Q69, Q70) : exactitude de la relaxation, garde-fou, $T_{\min}$ terminal, MC $\chi$ = 0,6

Dossier : `/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur/` (noté `I/` ci-dessous ; chemins absolus en (5)).
Notations : table de ROADMAP.md et note du Théoricien du 18 (`cycle3/theoricien/LCVX_TMIN.md`, l. 11) : $\varsigma_k = (\sigma_k - \lVert u_k\rVert)/(T_{\max}e^{-z_k})$, $\chi = T_{\min}/T_{\max}$. Symbole de travail nouveau : $n_w$, la fenêtre exécutée (nombre de commandes jouées avant la prochaine replanification : 4, ou 2 aux nœuds 36 et 38).

## (1) Résumé en 5 lignes
1. $\varsigma$ est maintenant mesuré à chaque sous-problème résolu, y compris à $T_{\min}=0$ : 1 288 sous-problèmes sur 60 tirages. Le 1er itéré du SCvx d'allumage n'est jamais exact (max $\varsigma$ 0,56–0,91, 60/60) ; les plans exécutés le sont presque toujours.
2. Le garde-fou (actif par défaut, `guard=0` le coupe) a refusé **2 plans sur 660**, dont **1 à $T_{\min}=0$** (graine 1072, $\varsigma$ = 0,27 en RTI, $\nu$ = 1,6e-11). Il ne s'agit donc pas du seul cas « $\nu$ domine ». Les deux fois, le repli (a) (un sous-problème de plus) a suffi. Sans garde-fou, ce plan est exécuté et brûle 3,9 kg d'ergols sans poussée correspondante.
3. Test unitaire : il échoue sur les scripts du 18 ($\varsigma$ exécuté 0,40 ; $\lVert T\rVert/T_{\max}$ terminal 0,02 et 0,41 < 0,6) et passe sur le code patché. Le défaut (`tmin=0 guard=0`) est identique à l'original sur la graine 1060 (41/41 champs).
4. $T_{\min}$ est respecté en terminal et dans le filet, sans retourner le véhicule, et la poussée est enregistrée. $\chi$ = 0,6 reste compatible avec un contact à −1 m/s : contact −1,027 à −0,970 m/s, 30/30. La marge est faible : le poids vaut 0,628 $T_{\max}$, d'où une accélération descendante maximale d'environ 0,005 m/s².
5. MC apparié 1060–1089 : principal 30/30 dans les deux bras. Le coût en ergols est **+4,0 kg [3,1 ; 4,9]** à $\chi$ = 0,6, contre une prévision de +0,3 à +1,5 kg : **prévision P4 fausse**. Le nominal (+0,76 kg) n'est pas représentatif, parce que le bras $T_{\min}=0$ commande des arcs à poussée ≈ 0 dans 30/30 tirages.

## (2) Affirmations numérotées
A1. Le défaut du code patché (`tmin=0 guard=0`) reproduit l'original : graine 1060, 41 champs d'origine, 0 différence hors cpu/temps. 14 champs sont ajoutés. [VÉRIFIÉ : `I/CHK1060_cmp.txt`, `cmp.py` sur `base/CHK1060_base.jsonl` vs `work/CHK1060_work_g0.jsonl`, relancé sur le code final après l'amendement 1.]
A2. `garde.diff` s'applique proprement sur `docs/recherche/scripts/2026-11-18/cycle3/ingenieur/{mc_final.py,mc_term_TR.py}` et redonne exactement `work/`. `seq.py` est inchangé. [VÉRIFIÉ : `git apply --check` puis `cmp` dans `I/applytest/`.]
A3. Le 1er itéré du SCvx d'allumage est inexact dans 60/60 tirages : max $\varsigma$ 0,841–0,878 (médiane 0,856) à $\chi$ = 0,6, et 0,563–0,908 (médiane 0,873) à $\chi$ = 0. Ce plan n'est jamais exécuté : le plan rendu par le SCvx (12 itérations) est exact. [VÉRIFIÉ : `STATS_TMIN06.txt`, champs `gap_it1_max`, `gplan`.] Cela confirme le Théoricien du 18 (LCVX_TMIN.md l. 156–159) sur 60 nouveaux tirages.
A4. Sur 660 plans contrôlés (fenêtre $n_w$), 2 ont $\max\varsigma > 10^{-4}$ :
- T06 graine 1070, replanification $j$ = 8 : $\varsigma$ = 0,14 avec $\nu$ = 4,3e-11 ;
- T00 graine 1072, $j$ = 4 : $\varsigma$ = 0,274 au 2e itéré RTI, avec $\nu$ = 1,6e-11.

Dans les deux cas, le repli (a) ramène $\varsigma$ à 7,9e-7 et 4,9e-7. [VÉRIFIÉ : `STATS_TMIN06.txt`, `gplan`, `gtr`, `trace` des deux tirages.] Ce sont des sous-problèmes **faisables** ($\nu\approx 0$) qui ne sont pas exacts. Cela correspond au cas (a) de LCVX_TMIN.md l. 67 (face optimale non unique, centre analytique du solveur à points intérieurs) [SUPPOSÉ : mécanisme non isolé nœud par nœud ce soir].
A5. Sans garde-fou, ces plans sont exécutés :
- 1072 (T00) : une commande exécutée à $\varsigma$ = 0,274, 226,381 kg d'ergols contre 222,486 kg avec garde-fou (**+3,9 kg brûlés sans poussée**) ;
- 1070 (T06) : $\varsigma$ = 0,14, +0,9 kg.

[VÉRIFIÉ : `GUARD_OFF_CMP.txt`, relances `guard=0` sur ces deux graines.] Conséquence : l'énoncé du 18, « relaxation exacte sur toutes les commandes exécutées », n'est pas universel, même à $T_{\min}=0$, la configuration A confirmatoire. La fréquence observée est de 1/30 tirages par bras. Ce cas n'était pas mesurable dans les MC confirmatoires, parce que `GAPS` n'était rempli que si tmin > 0.
A6. Avec garde-fou, aucune commande exécutée n'a $\varsigma > 10^{-4}$ (60/60 tirages) : maximum 5,98e-6 (T06) et 3,66e-5 (T00). Les replis (b) et (c) ne se sont jamais déclenchés (0 nœud projeté). [VÉRIFIÉ : `STATS_TMIN06.txt`.]
A7. Test unitaire `test_garde.py` :
- mode `run` (graine 1060, $\chi$ = 0,6, `it0=1`, SCvx d'allumage tronqué au 1er itéré) : sur les scripts du 18, $\varsigma$ exécuté = 0,3996 aux commandes 1–4, AssertionError, et 234,26 kg brûlés contre 223,70 kg ; sur le code patché, max 1,05e-6, repli (a) à $j$ = 0, OK ;
- mode `term` (cas jouets) : sur les scripts du 18, le terminal commande 0,0203 $T_{\max}$ (23 pas < 0,6) et le filet 0,4054 $T_{\max}$ (84 pas < 0,6), AssertionError ; sur le code patché, min 0,6000, OK.

La mesure est indépendante du code testé : enveloppes autour de `step_dense` et `solve_ivp`. [VÉRIFIÉ : `TEST_GARDE_SORTIES.txt`.]
A8. Le poids au contact vaut 0,628 $T_{\max}$ : $g$ simulé 0,11328 m/s² au site (marée comprise), m = 2772 kg. L'accélération descendante maximale à $\chi$ = 0,6 vaut donc $g(1-\chi T_{\max}/(mg))\approx$ 0,005 m/s². Cas jouet : départ de 50 m à −0,3 m/s, contact à **−0,762 m/s** après 93,8 s, soit $v^2$ cohérent avec $a$ = 0,0049 m/s². La limite dure est $\chi < mg/T_{\max}$ ≈ 0,62–0,63 en fin de descente (0,618 à masse sèche) : au-delà, le véhicule ne peut plus descendre à vitesse constante. [VÉRIFIÉ : calcul `model.f` au site, `TEST_GARDE_SORTIES.txt` ; masse sèche 2726 kg de `ld.m_dry`.]
A9. Dans le MC, le plancher terminal n'agit que dans 4/30 tirages (1061, 1072, 1077, 1078 : 2, 41, 1 et 26 pas de 0,5 s). Le contact reste dans [−1,027 ; −0,970] m/s, avec un écart apparié médian de −0,004 m/s. Le filet ne s'est déclenché dans aucun des 60 tirages : $T_{\min}$ dans le filet n'est donc vérifié que par le cas jouet (A7). [VÉRIFIÉ : `STATS_TMIN06.txt`.]
A10. Ergols, différence appariée T06 − T00 : +3,995 kg, IC 95 % [+3,092 ; +4,899], min −0,93, max +11,44. Le freinage en explique +3,94 kg et le terminal +0,05 kg. Le plan d'allumage coûte déjà +3,73 kg (`fuel_plan0`). Le bras T00 exécute des commandes à $\lVert T\rVert/T_{\max}\le 0{,}001$ dans 30/30 tirages, ce que $\chi$ = 0,6 interdit. [VÉRIFIÉ : `STATS_TMIN06.txt`, `ANALYSE_DFUEL.txt`.] L'interprétation, selon laquelle les dispersions d'allumage se corrigent par des arcs quasi balistiques que $T_{\min}$ supprime, est [SUPPOSÉ].
A11. Nominal : 217,532 kg à $\chi$ = 0,6 contre 216,774 kg à 0 (+0,758 kg). $\max\varsigma$ = 5,7e-6 et 1,0e-6, aucun nœud > 1e-4. [VÉRIFIÉ : `NOMINAL_GAP.txt`.]

## (3) Résultats (pertinence Encelade 1–5)
**Implémentation** (`garde.diff`, 160 lignes, par rapport à `2026-11-18/cycle3/ingenieur/`) :
- `mc_term_TR.py` :
  - `GTR` enregistre (contexte = nœud de replanification, rang du sous-problème, $\max_k\varsigma_k$) **à chaque** appel de `sub`, quel que soit tmin ;
  - `gap_win`, `project`, `tfloor` sont ajoutés ;
  - options `guard` (défaut 1), `gthr` (1e-4), `gextra` (10), `tterm` (défaut = tmin).
- `mc_final.py` : fonction `guard` appliquée au plan d'allumage et à chaque replanification, **avant exécution**, sur la fenêtre $n_w$. Les replis, dans l'ordre :
  - (a) prolonger le SCvx (allumage) ou les itérations RTI, au même $\Delta_j$, jusqu'à 10 sous-problèmes. Justification : les itérés inexacts sont ceux où pénalités et non-unicité dominent, et l'itération suivante les rend exacts (A3, A4) ;
  - (b) reprendre le plan précédent décalé, s'il est exact sur la nouvelle fenêtre (même logique que le repli R2) ;
  - (c) projeter, solution déclarée et comptée : $\sigma_k:=\lVert u_k\rVert$ si $\lVert u_k\rVert\ge\chi\bar a_k$ (on ne brûle que ce qu'on pousse), sinon $u_k:=\sigma_k u_k/\lVert u_k\rVert$ (on pousse ce qu'on brûle, ce qui garde $T_{\min}$).
- Le garde-fou ne s'applique pas si le filet se déclenche, puisque le plan n'est alors pas exécuté. Champs de sortie ajoutés : `gd`, `gplan`, `gtr`, `gap_*`, `thr_exe_min`, `thr_term` (min, max, n_floor, série toutes les 2 s).
- `tfloor` : la composante verticale (repère du site) est bornée à ≥ 0, puis relevée pour atteindre $\lVert T\rVert=\chi T_{\max}$, la composante horizontale étant conservée. Ce plancher est appliqué dans `M.terminal` (< 50 m) et dans `terminal_pv` (filet fb38).

**MC** (plan `PLAN.txt`, sha256 f7f20d21… après l'amendement 1 ; initial c286440e…) :

| | T06 ($\chi$ = 0,6) | T00 ($\chi$ = 0) |
|---|---|---|
| principal (contact ∧ $h_{\min}$>10 m ∧ rh_carte<100 m) | 30/30 (CP 90 % ≥ 0,926) | 30/30 (≥ 0,926) |
| site vrai < 100 m | 28/30 | 27/30 |
| crash | 0 | 0 |
| plans refusés / contrôlés | 1/330 (repli a) | 1/330 (repli a) |
| max $\varsigma$ exécuté | 5,98e-6 | 3,66e-5 |
| max $\varsigma$, 1er itéré allumage | 0,841–0,878 | 0,563–0,908 |
| $\lVert T\rVert/T_{\max}$ min exécuté (freinage / terminal) | 0,6000 / 0,6000 | 0,0000 / 0,368 |
| $v_z$ contact | −1,027…−0,970 | −1,042…−0,950 |
| ergols moyens | 225,94 kg | 221,94 kg |

Échecs au site vrai : 1065 et 1085 (et 1072 en T00). Biais de carte horizontal de 121, 89 et 89 m (déjà connu le 18 : biais quasi inobservable).

Prévisions :
- P1 : vraie pour le critère du projet ; ma définition du PLAN, qui inclut rh vrai, donne 28/30 et 27/30 (voir (4)) ;
- P2 : **fausse** pour T00 (1 refus, prévu 0), vraie pour T06 ;
- P3 : vraie ;
- P4 : **fausse** (+4,0 au lieu de [0,3 ; 1,5]) ;
- P5 : vraie (4/30 ; le volet filet est sans objet, filet jamais déclenché) ;
- P6 : vraie.

Pertinence Encelade :
- **5** pour le garde-fou : il touche la configuration A elle-même et doit être écrit dans le papier (« plan exécuté exact par construction ») ;
- **4** pour $T_{\min}$ terminal et la limite $\chi$ < 0,62 ;
- **4** pour le coût de 4 kg à 0,6 : 1,5 % des 274 kg, utile pour la question à la TUM (Q70).

## (4) Ce qui n'a pas marché, et pourquoi
- **Défaut de `tfloor` dans la v1**, trouvé par le test jouet après le lancement (02:24) : quand la loi terminale demande une accélération vers le bas supérieure à $g$ ($v_z$ plus lent qu'environ −0,62 m/s), $u$ pointe vers le sol, et le plancher allongeait $u$ dans cette direction, ce qui revient à retourner le véhicule. J'ai arrêté le MC après 11 tirages T06 (gardés dans `TMIN06_T06_v1_ABANDON.jsonl`, non analysés ; les 4 premiers ont été vus, 4/4 ok), corrigé, puis écrit l'**amendement 1** dans PLAN.txt et refait le hachage avant de relancer. L'amendement est horodaté « 02:31 » par erreur : il a été écrit vers 02:28, la relance date de 02:28:45 (`progress.txt`). Le même défaut existe sans plancher dans le code d'origine : à $T_{\min}=0$, la loi peut pousser vers le bas avec une poussée faible (0,02 $T_{\max}$ dans le cas jouet). C'est à garder en tête pour la loi P66.
- **Définition du critère dans PLAN.txt** : j'ai écrit « ok ET … », or `ok` inclut le site vrai (rh < 100 m). Le critère principal du projet (`stats_k.prim`) ne l'inclut pas. `stats_garde.py` donne les trois définitions ; c'est un écart de rédaction, déclaré.
- Prévision P4 fausse d'un facteur 3 à 5 : j'avais extrapolé depuis le nominal et le MC à 0,4. Le coût de $T_{\min}$ en dispersion n'est pas linéaire en $\chi$.
- Filet jamais déclenché sur 60 tirages : le plancher dans le filet n'est testé que par un cas jouet.
- Le mécanisme de l'inexactitude à $\nu\approx0$ (A4) n'a pas été isolé nœud par nœud (rang du nœud, primer).

## (5) Livrables (chemins absolus)
- Patch : `/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur/garde.diff`
- Scripts patchés : `/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur/work/mc_final.py`, `.../ingenieur/work/mc_term_TR.py`, `.../ingenieur/work/seq.py` (inchangé), `.../ingenieur/work/bstar.json`. Copies du 18 : `.../ingenieur/base/`.
- Test : `/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur/test_garde.py` ; sorties avant/après : `/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur/TEST_GARDE_SORTIES.txt`
- Plan : `/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur/PLAN.txt`, `/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur/SHA_PLAN.txt`, `/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur/run_mc.sh`
- Résultats : `/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur/TMIN06_T06_1060_1089.jsonl`, `/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur/TMIN06_T00_1060_1089.jsonl`, `/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur/STATS_TMIN06.txt`, `/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur/stats_garde.py`, `/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur/SHA_RESULTATS.txt`
- Annexes : `/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/ingenieur/CHK1060_cmp.txt`, `.../ingenieur/GUARD_OFF_CMP.txt`, `.../ingenieur/ANALYSE_DFUEL.txt`, `.../ingenieur/NOMINAL_GAP.txt`, `.../ingenieur/TMIN06_T06_v1_ABANDON.jsonl`

## (6) Papiers inaccessibles
Aucun : je n'en ai pas consulté. Les références de la LCvx sont celles de LCVX_TMIN.md (Théoricien, 18 nov.).

## (7) Questions pour Aug
1. Le garde-fou montre qu'environ 1 tirage sur 30 de la configuration A aurait exécuté un plan inexact (jusqu'à 3,9 kg brûlés sans poussée dans le simulateur). Faut-il rejouer le cumul confirmatoire (350 L2 + 230 P3) avec `guard=1` pour en donner la fréquence et l'effet, ou suffit-il de déclarer le garde-fou dans la méthode du papier ?
2. $T_{\min}$ d'ENCORE (Q70) : avec un poids de fin de descente à 0,62–0,63 $T_{\max}$, $\chi$ = 0,6 laisse 0,005 m/s² d'autorité vers le bas, et $\chi$ ≥ 0,62 rend la descente à −1 m/s impossible. La TUM peut-elle donner la plage de manette réelle ? Faut-il prévoir une coupure et un rallumage, ou une loi terminale à poussée minimale et attitude inclinée ?
3. Le coût de 4 kg à $\chi$ = 0,6 (contre 0,85 kg à 0,4) mérite-t-il un balayage MC $\chi\in\{0{,}4 ; 0{,}5 ; 0{,}6\}$ sur 1090–1099 au prochain cycle ?
