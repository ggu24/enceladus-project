# Audit du pré-enregistrement du confirmatoire A″ (Reviewer, nuit du 21 nov. 2026, cycle 1, 02:20–02:27 Paris)

Écrit **sans avoir vu aucun résultat** : ni `progress.txt`, ni les jsonl, ni les logs de `$SCRATCH/conf/run_conf/`. Seuls ont été lus dans ce dossier les sha des fichiers de code (pas les sorties) et la ligne de commande des processus en cours (`/proc/<pid>/cmdline`).

Documents comparés :
- nuit du 21 : `docs/recherche/scripts/2026-11-21/confirmatoire/` (`AMENDEMENT_v2b.md`, `run_confirmatoire_v2b.sh`, `stats_conf.py`, `SHA_v2b.txt`, `chk/`) ;
- références : plan v2 (`2026-11-20/cycle2/reviewer/PLAN_CONFIRMATOIRE_A2P_v2.md`), amendement v2a (`cycle2/ingenieur/AMENDEMENT_v2a.md`), addendum (`cycle2/reviewer/ADDENDUM_PREVISION_v2.md`), plan v0 §4–5 (`cycle1/reviewer/PLAN_CONFIRMATOIRE_A2P_v0.md`), checklist (`cycle3/reviewer/CHECKLIST_21.md`).

Symboles nouveaux (signalés) : $k_f$, le nombre d'échecs du critère principal dans un bloc ($k$ est déjà pris par le blow-down, ROADMAP) ; $\underline p_{90}(s,n)$, la borne inférieure de Clopper–Pearson (CP) unilatérale à 90 % pour $s$ succès sur $n$.

## 1. Sha : tout est conforme

| Fichier | sha attendu (source) | sha recalculé | Verdict |
|---|---|---|---|
| plan v2 | `7932ab4a…63c` (`SHA_PLAN_v2.txt`) | `7932ab4a…63c` | OK |
| `DELTAS_v2.csv` (repo **et** `run_conf/`) | `d0b76ac6…68d9` | identique, deux copies | OK |
| `mc_final_vert2.py`, `mc_term_TR.py`, `seq.py`, `bstar.json` (repo `CODE_CONFIRMATOIRE/` **et** `run_conf/`) | `SHA_CODE.txt` | identiques, deux copies | OK |
| `nominal_NRHO_L2.pkl` (`run_conf/`) | `29e25737…` (`SHA_v2b.txt`) | identique | OK |
| `run_confirmatoire_v2b.sh`, `stats_conf.py`, `AMENDEMENT_v2b.md`, `chk/*.jsonl` (repo **et** `$SCRATCH/conf/`) | `SHA_v2b.txt` | identiques | OK |
| `run_confirmatoire.sh` (base du v2b) | `00e9edcc…` | identique | OK |
| addendum, v2a | `20d93b41…` (addendum, `SHA_PLAN_v2.txt`) ; v2a non haché | `20d93b41…` ; v2a `0a842912…` | OK ; v2a : sha noté ici |

[VÉRIFIÉ : `sha256sum` sur chaque fichier, 02:21 Paris.]

## 2. Ce qui est conforme

1. **Script.** Le `diff` entre `run_confirmatoire.sh` et `run_confirmatoire_v2b.sh` ne touche que les chemins `W`/`T`, A1 (`orb="Halo P3 L1"`), A2 (`|| { echo ERREUR …; exit 1; }` et contrôle « +10 lignes ») et B1 (commande en tête de `progress.txt`) [VÉRIFIÉ : `diff`].
2. **Options effectives.** Ligne de commande des 2 processus en cours, lue dans `/proc/<pid>/cmdline` à 02:21 : le bras A (`out=CONF_A.jsonl`) a C + F + `dmf=1 tov=1 dtab=… sb=9.80665e-4`, sans les options A″ ; L2 (`out=CONF_L2.jsonl`) a en plus `dhat=3 dhf=rls gb=1 hsub=1`. Ni `bframe`, ni `eu_ug`, ni C2 [VÉRIFIÉ]. C est identique au `run_mc.sh` du 19 ; F du 19 plus les 4 options du plan [VÉRIFIÉ : `2026-11-19/cycle3/ingenieur/run_mc.sh` l. 5–6]. $s_b$ = 9,806 65e-4 m/s² = 100 µg × $g_0$, alors que la valeur par défaut est `sb` = 3e-4 (≈ 31 µg) [VÉRIFIÉ : `mc_final_vert2.py` l. 31].
3. **Rejeu du défaut (A3), refait par moi.** `chk/CHK_P1_2000.jsonl` contre la graine 2000 de `2026-11-19/cycle3/ingenieur/work/A2P_P1.jsonl` : 613 feuilles de chaque côté (mon aplatissement ; le coordinateur en compte 611), seules `cpu` et `t_replan_med_s` diffèrent. Même résultat pour P4 : 518 feuilles, mêmes 2 différences [VÉRIFIÉ : script de comparaison, sortie dans ce rapport]. Le temps mural n'entre que dans ces champs de rapport : `time.time()` n'est utilisé qu'aux l. 293, 360, 374 et 440 de `mc_final_vert2.py`, pas dans une décision [VÉRIFIÉ : `grep`]. La charge des 2 cœurs ne peut donc pas changer un tirage.
4. **Graines.** Les flux aléatoires ne dépendent que de `seed` et de `i` (`mc_final_vert2.py` l. 258–265) : l'appariement A″ / A sur 1100–1199 est exact. **Aucun jsonl du repo** (2026-11-17 à 20) ne contient de graine dans 1100–1729 [VÉRIFIÉ : balayage de tous les `*.jsonl`, 0 fichier]. Je n'ai pas pu vérifier les scratchpads des nuits précédentes, qui ont été effacés [SUPPOSÉ].
5. **Table de δ** [VÉRIFIÉ : comptage dans le CSV] :
   - L2 : 390 tirages, dont 146 en strate D, 244 en B et 97 en N ; 127 dépassent 0,7 % et 49 dépassent 1,5 %.
   - Bras A et 100 premiers tirages de L2 : 39 en D, 61 en B, 29 en N ; 34 dépassent 0,7 %, comme l'annonce le plan v2 §3.
   - P3 : 86 en D, 144 en B, 58 en N.
6. **Définitions de `stats_conf.py`.** Contact, critère principal, site, crash, filet et CP unilatérale à 90 % sont ceux de `chk_c3.py` l. 23–28. McNemar est exact et unilatéral dans le bon sens, $P(X\ge n_{10})$ avec $n_{10}$ = « A″ seul » (l. 79–80). Les strates sont celles de la v2b A7. Le n analysé est le nombre de tirages contigus [VÉRIFIÉ : lecture ligne à ligne].
7. **$H_{\text{stop}}$ = 06:35, rapport à 07:00** : c'est bien « heure du rapport moins 25 min » (v2 §4). La futilité (≥ 3 échecs sur les 100 premiers tirages de L2) est reprise telle quelle de la v2 §4.
8. **Bornes.** $\underline p_{90}(389,390)$ = 99,010 % ; $\underline p_{90}(390,390)$ = 99,41 % ; $\underline p_{90}(230,230)$ = 99,004 % ; $\underline p_{90}(388,390)$ = 98,64 %. Pour atteindre 99,0 % il faut au moins n = 230 sans échec, ou n = 388 avec 1 échec [VÉRIFIÉ : `scipy.stats.beta.ppf` et bisection sur la binomiale, `chk_conf.py`].

## 3. Écarts relevés

| # | Écart | Gravité | Ce qu'il faut faire |
|---|---|---|---|
| E1 | **H1 n'est pas décidable si n < 390.** Les cas sont un arrêt à $H_{\text{stop}}$ ou une ligne ERREUR suivie d'un arrêt. La v2 §4 dit seulement « le n analysé est celui des tirages contigus » ; `stats_conf.py` l. 75 répond alors « n incomplet ». La v0 §5 avait une règle, « k = n et n ≥ 230 », mais la v2 l'a remplacée. | **Moyenne.** La validité n'est pas menacée, mais un choix fait après coup le serait. Le budget prévu (fin vers 04:30–05:15) rend le cas peu probable. | Règle fixée **maintenant** par l'amendement v2c (§4). |
| E2 | **Co-critère (a), site vrai : deux définitions.** La v0 §4 dit « critère principal avec `td.rh` < 100 m », donc avec aussi `rh_map` < 100. `chk_c3.py` et `stats_conf.py` utilisent « contact ET `td.rh` < 100 ET $h_{\min}$ > 10 », sans `rh_map`. | Faible : descriptif. Les deux ne diffèrent que si `rh_map` ≥ 100 m et `td.rh` < 100 m. | v2c : la version de `stats_conf` fait foi ; la variante v0 est imprimée par `chk_conf.py`. |
| E3 | **Nominal P3 recalculé pendant le confirmatoire.** Le fichier n'a été ni copié, ni haché, ni rejoué contre P3. Le rejeu du défaut ne couvre que L2 (P1, P4). | Faible. Le calcul est déterministe : 6,417 349 m/s à blanc le 20 (v2a A1), 6,417 m/s le 17 (`CMD_FINAL.txt` l. 3). Le nominal fait partie de la chaîne testée. | v2c : à la fin, hacher `nominal_Halo_P3_L1.pkl` et relever le $\Delta V$ du nominal. Un écart de plus de 1e-4 m/s à 6,417 349 est déclaré, sans exclusion. |
| E4 | **Newcombe absent.** La v0 §5 demande, pour H2, la différence de taux avec un IC de Newcombe apparié, et la réduction d'échecs par strate. `stats_conf.py` ne calcule pas cet IC. | Faible : descriptif. | Calculé par `chk_conf.py` (méthode 10, IC à 90 %) ; v2c le déclare. |
| E5 | **Co-critère (f) « contre δ ».** La v0 §4 le demande ; `stats_conf.py` ne donne que la médiane et le max. | Négligeable | `chk_conf.py` ajoute le Spearman de l'erreur contre δ. |
| E6 | **Seuils des co-critères non comparés.** Ni le seuil (b), $h_{\min}$ ≥ 20 m sur ≥ 99 %, ni le seuil (c), filet ≤ 2 % sur A″, ne sont comparés par `stats_conf.py`. | Négligeable : les chiffres sont imprimés. | `chk_conf.py` imprime TENU / NON TENU. |
| E7 | **Futilité non scriptée.** Le comptage est laissé au coordinateur, sans dire avec quel script ni à quel moment. | Faible | v2c : compter avec `stats_conf.py` (ou `chk_conf.py`) dès « L2 1190 fin », et une seule fois. |
| E8 | **v0 §4 (i) obsolète.** « 175/175 → ≥ 98,69 % » supposait les strates par parité de la v0 (195 et 195). Avec la table v2, D compte 146 tirages en L2 : 146/146 donne 98,44 %. | Cosmétique | Citer 98,44 % dans le papier. |
| E9 | **Checklist, préambule.** Le plan, v2a, l'addendum et la table devaient être copiés dans `2026-11-21/confirmatoire/`. Ils n'y sont pas, mais sont dans `2026-11-20/` au même sha. | Cosmétique | Aucun ; v2c les cite par leur sha. |
| E10 | **Coquille dans v2b A6.** « {\text{stop}}$ = 06:35 » : il manque $H_ en tête. Le fichier est haché, on ne le corrige pas. | Cosmétique | v2c : lire « $H_{\text{stop}}$ = 06:35 ». |
| E11 | **Robustesse de `stats_conf.py`.** L. 31 : `crash` lit `r['hmin_cont_m']` sans garde (ce n'est un problème que si `td` existe et `hmin` vaut `None`). L. 53 : `h.min()` plante si tous les tirages d'un bloc sont des exceptions. | Négligeable, sauf panne | `chk_conf.py` traite ces cas : exception → $h_{\min}$ = −∞. |
| E12 | **CPU libéré par une futilité.** Si L2 s'arrête, le processus 1 est libre, et le plan ne dit pas quoi en faire. | Faible | v2c : rien ne tourne à sa place, conformément à la checklist (« rien d'autre ne tourne »). |
| E13 | **Prévisions.** Le bras A était prévu à ≈ 50 échecs dans la v0, à ≈ 35 dans la v2 §6. P(≤ 1 échec en L2) ≈ 0,6 [0,4 ; 0,8], et le co-critère (b) est prévu en échec (addendum). | — | Ce sont les prévisions de la v2 et de l'addendum qui font foi. |

**Bilan : aucun écart ne menace la validité du test de H1.**
- Le code, la table, les options et les graines sont ceux du plan haché, et je les ai vérifiés moi-même.
- E1 est le seul écart qui laisse une décision à prendre après coup. Il est fermé par l'amendement v2c, daté avant tout regard.

## 4. Amendement v2c (proposé par le Reviewer). Voir `AMENDEMENT_v2c_PROPOSE.md`

Il est rédigé à 02:26 Paris, sans regard sur les résultats. Le coordinateur doit l'adopter, et le hacher, **avant** de lire `progress.txt` pour la futilité ou à la fin.
