# Critique croisée, cycle 1 — Ingénieur (22 nov. 2026, 02:36–02:42 Paris)

Fait sans lire `run_v3` (seule exception : copie et sha des `nominal_*.pkl`, et lecture de `r` dans le cache nominal L2) et sans lancer de simulation. Les livrables sont dans `cycle1/ingenieur/critique/`.

## Verdicts

| Id | Verdict | Utilité | Objection principale / preuve |
|---|---|---|---|
| R-a | plausible (non refait par moi) | 4 | Les sha du code sont identiques à `SHA_v3` [VÉRIFIÉ par moi] |
| R-b | **vérifié** pour R1, R3, R4, R6 | 5 | R4 démontré sur `fake3` : `stats_conf3.py` garde le DERNIER doublon (échec factice 3130), `chk_conf3.py` le premier. R6 : le selftest écrit `DELTAS_v2.csv` (l. 210, 235) dans un `mkdtemp` situé dans le dossier du script, donc dans le dépôt (l. 205, 227) |
| R-c | non vérifié | 3 | — |
| R-d | **vérifié** (arithmétique) | 5 | $0{,}5^5$ = 0,031 < 0,05 ≤ $0{,}5^4$ = 0,062. Puissance : P(≥ 5) = 0,56 si 5 échecs de A″ sont attendus sur 200 paires, 0,71 si 6 (Poisson) ⇒ « 0,5–0,6 » est plutôt prudent |
| R-e | plausible | 4 | **D'accord pour retirer mon mini-pilote P3** : le bloc P3 du v3 couvre A3. Objection : les plages 3800/3900 sortent de la convention Q80 (exploration 2000–2999) ; elles sont libres [VÉRIFIÉ : scan], 2900–2999 l'est aussi. Le « temps de calcul instrumenté » exige un changement de code (écrire `TREP` en entier) |
| T-a | non vérifié | 4 | — |
| T-b | patch **correct par lecture, défaut inchangé** (voir (a)) ; jouet non refait | 5 | Défaut : le garde-fou s'exécute avec la libération GLOBALE |
| T-c | plausible (jouet) | 4 | Les chiffres viennent d'un jouet ; à refaire sur la chaîne si la TRN commence à 5 km |
| T-d | plausible | 3 | — |
| I-a/b/c | (moi) | — | I-c (P3) à retirer d'après R-e |
| E-a | plausible ; « +0,03 kg sans filet » **vérifié** (+0,033 dans `fig_conf3`, test) | 5 | 98/100 : le pilote donne 59/60 [VÉRIFIÉ] ; je n'ai pas relu le pré-pilote |
| E-b | **vérifié** | 5 | 500 / (3000 × 0,1135) = 1,469 (GM = 7,211e9 m³/s² [SUPPOSÉ], R = 252,1 km) |
| E-c | voir (c) | 4 | 400 N n'est pas faisable sans changer `TB` |
| E-d | non vérifié | 3 | — |
| V-a/b/c | non vérifié | 3 | V-b est une affirmation d'absence, donc faible par nature |

## (a) `nurl_local.diff`
- **Base** : `patch/a` est identique octet par octet au code figé, et `patch/b` compile [VÉRIFIÉ : cmp, py_compile].
- **Défaut `nurl=0` inchangé, par lecture** :
  - `TFV[0]` reste `None` ;
  - la borne `(TF[0] if TFV[0] is None else …)` vaut alors `TF[0]`, aussi dans le bloc DIAG ;
  - `TFA` et la remise à `None` n'ont aucun effet ;
  - `nurl` n'est lu que dans la branche `nurel` déclenchée.
- **`nurl=1`** : `TFV_` a la longueur N − j, qui est le nombre d'intervalles de `t[j:]`, et le prochain nœud de replanification `jn` est correct (36 → 38, puis N).
- **Défaut trouvé** : `M.TFV[0] = None` est exécuté AVANT `guard()`. Les itérations de secours du garde-fou (a, a2, l. 342–359) résolvent donc avec `TF[0]` = borne libérée **partout**, c'est-à-dire en `nurel` global.
- **Correctif** : `code_b2` déplace la remise à zéro juste après `guard()` (diff `nl/DIFF_b_to_b2.diff`, 1 ligne).
- **Autres remarques mineures** :
  - le champ `TF` du trace (l. 108, 118) enregistre la valeur scalaire libérée ;
  - `nurl=1` sans `nurel` ne fait rien.
- **Pilote NL prêt, non lancé** : `nl/run_c2_nl.sh 1|2`.
  - Configuration : L2, `htrn=30`, graines 4000–4029 (libres), table `SeedSequence(20261126)`.
  - Bras : A3 (`nurel=1e-3`) contre NL (`+ nurl=1`), tous deux sur le code `b2`.
  - Contrôles : `sha256sum -c SHA_NL.txt`, contrôle « +5 lignes », arrêt sur erreur. L'essai à blanc est passé sur les 2 cœurs, avec les bons arguments.
  - Durée : 60 tirages sur 2 cœurs ≈ 8–9 min.

## (b) R1/R3/R4 : copies `stats_conf3b.py` et `chk_conf3b.py`
Les fichiers hachés sont intacts (`sha256sum -c` OK). Diffs : `DIFF_stats_conf3b.diff` (52 lignes) et `DIFF_chk_conf3b.diff` (34 lignes).

| Écart | Correction |
|---|---|
| R1 | Libellés A3 / A″ au lieu de A″ / A |
| R3 | `stats` imprime la règle CP ≥ 99,0 % (v2c C1) à côté de la règle littérale |
| R4 | `stats` garde le premier doublon |

Tests :
- **`fake1`, `fake2` (Reviewer)** : les sorties d'origine et corrigées ne diffèrent que par ces lignes ; les chiffres sont identiques.
- **`fake3`** (doublon contradictoire) : le script d'origine voit l'échec 3130, la copie corrigée ne le voit pas, comme `chk`.

J'ai aussi précisé les lignes d'ergols (« filets COMPRIS »), ce qui touche le point R11.

## (c) Balayage T/W 400 / 1000 N
- **Impossible avec le code figé.** $T_{\max}$ vient de `simulation/descent.py` (`Lander`, l. 32–38) et aucun mot-clé ne le surcharge. Il faut un patch : un mot-clé `tmax=` qui fixe `seq.ld.T_max` avant `nominal()`, plus un `nomcache` propre à chaque T/W.
- **Recalcul du nominal** (`mc_term_TR.py`, `nominal()`) :
  - ciblage par homotopie, indépendant de $T_{\max}$ ;
  - `seq.ball` ;
  - SCvx de freinage `seq.brake` (60 itérations au plus, N = 40, TB = 1800 s, TLEAD = 960 s, constantes en dur).

  Le cache L2 actuel a demandé **10 itérations et 9,3 s**, d'où ≈ 10–30 s par T/W et par orbite [VÉRIFIÉ : `r` du pkl].
- **β\* gelé** : `bstar.json` est une fraction de $T_{\max}$ par nœud, donc applicable tel quel. Ce n'est pas un optimum pour un autre T/W, et il faut le déclarer.
- **1000 N** : faisable avec β\* gelé.
- **400 N** : probablement infaisable à TB = 1800 s. −20 % de $T_{\max}$ demande +150 s et +11,3 kg (`QUESTIONS.md` l. 108). Il faut alors aussi des mots-clés `tb=` et `tlead=` (pas de nœud 48,75 s), ce qui change la chronologie des replanifications et de la TRN.
- **Coût total** : patch de 3 lignes ≈ 15 min avec contrôle du défaut (rejeu CHK), puis 2 × 30 tirages ≈ 8–15 min.
