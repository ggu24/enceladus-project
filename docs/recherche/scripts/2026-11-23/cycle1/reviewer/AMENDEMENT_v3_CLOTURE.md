# Amendement de clôture du confirmatoire v3 (A‴ = A″ + `nurel=1e-3`)

Reviewer, 23 nov. 2026, cycle 1 (≈ 02:30 Paris). Écrit **après** le résultat ; il ne change ni hypothèse, ni critère, ni seuil, ni décision. Il clôt les écarts E1–E4 et fixe la lecture du co-critère (c) par strate.

Sigles : CP (Clopper–Pearson), IC (intervalle de confiance), TRN (navigation relative au terrain), IMU (centrale inertielle).

**Documents clos par cet amendement** (sha256, 12 premiers caractères, [VÉRIFIÉ : `sha256sum` ce cycle]) :
- plan : `scripts/2026-11-21/cycle4/reviewer/PLAN_CONFIRMATOIRE_A3P_v3.md` (`b6c4f31b…`, `AMENDEMENT_v3_LANCEMENT.md` l. 3) ;
- amendement de lancement : `confirmatoire/AMENDEMENT_v3_LANCEMENT.md` (`a9f999361f10`) ;
- gabarit : `confirmatoire/GABARIT_RESULTATS_v3.md` (`aeaca87b27aa`) ;
- résultats : `cycle3/reviewer/RESULTATS_v3.md` (`b4be36669d80`) ;
- données : `confirmatoire/res/CONF3_L2.jsonl` (`54faab3f…`), `CONF3_A2.jsonl` (`ffc49260…`), `CONF3_P3.jsonl` (`71e552dd…`).

(Chemins relatifs à `docs/recherche/scripts/2026-11-22/`, sauf mention contraire.)

## 1. Décisions (inchangées)

| Point | Décision | Source |
|---|---|---|
| H1 (L2) | ACCEPTÉE : 0/390 échec, borne CP 90 % 99,41 % | `res/STATS_conf3.txt` ; `cycle3/reviewer/recalc_moi.txt` l. 6 |
| H1′ (P3) | ACCEPTÉE : 0/230, borne 99,004 % | `recalc_moi.txt` l. 16 |
| H2′ | SOUTENUE : 7 contre 0, McNemar exact unilatéral p = 0,0078 | `RESULTATS_v3.md` l. 69 |
| Futilité | non déclenchée, $k_f$ = 0 | `RESULTATS_v3.md` l. 10 |
| n analysés | 390 / 200 / 230, contigus, coupés à $H_{\text{stop}}$ = 06:35 | `res/RECALC_REV.txt` l. 1–3 |

## 2. Écarts : état à la clôture

- **E1 (rejeu lancé par le coordinateur)** : **levé**. La comparaison feuille à feuille a été refaite par le Reviewer du cycle 1 (`cycle1/reviewer/cmp_rejeu.py`, sortie `cmp_rejeu_out.txt` : 4 verdicts « IDENTIQUE », dont 1129 L2 622/622 et 1500 P3 626/626 feuilles, hors `cpu` et `t_replan_med_s`) [VÉRIFIÉ : lecture de la fin de `cmp_rejeu_out.txt`]. Également noté levé dans `journal/2026-11-22.md` l. 40.
- **E2 (sha des nominaux différents)** : **clos sans effet**. Les 4 rejeux ci-dessus reproduisent feuille à feuille les tirages du 19 et du 21 avec les nominaux recalculés (`AMENDEMENT_v3_LANCEMENT.md` l. 19). Les nominaux recalculés ne sont pas conservés dans le dépôt [SUPPOSÉ : non retrouvés ce cycle] ; le papier dit « nominal trajectories recomputed deterministically by homotopy ».
- **E3 (scripts d'analyse dérivés)** : **clos**. Trois analyses concordent : `stats_conf3.py`, `chk_conf3.py` (sortie identique à mon rejeu, `diff` vide) et `recalc_v3_rev.py`, haché avant le run (`RESULTATS_v3.md` l. 5–8). Une seule divergence, de définition (§4 ci-dessous).
- **E4 (chevauchement des processus)** : **déclaré, gravité faible** (constat : `RESULTATS_v3.md` l. 104–116).
  - Fenêtre exacte : demi 1 de `htrn=5` lancée à 04:54:31 (`cycle3/h5/h5_1/progress.txt` l. 1) ; dernier bloc L2 3480 de 04:52:55 à 04:57:43 (`res/progress.txt`) ; bloc P3 3690 de 04:54:17 à 05:00:16 (même fichier). Trois processus sur deux cœurs de 04:54:31 à 04:57:43, soit 3 min 12 s.
  - Blocs touchés : **L2 3480–3489** et **P3 3690–3699** (le bloc P3 3680 a fini à 04:54:17, avant le chevauchement). Je précise ainsi la formule « blocs P3 qui ont tourné entre 04:54 et 04:58 » de `RESULTATS_v3.md` l. 114.
  - Effet sur les décisions : aucun (tous les `time.time()` n'alimentent que des champs de sortie ; solveur appelé sans limite de temps, `RESULTATS_v3.md` l. 109–110). Reste [SUPPOSÉ] : que CLARABEL n'ait pas de limite de temps par défaut (documentation non relue).
  - Effet sur les temps : les champs `cpu`, `t_replan_*` de ces 20 tirages sont exclus. Plus largement, **aucun champ de temps du v3 n'est utilisé** : les blocs restants ont tourné à deux processus sur deux cœurs ; le temps de calcul du papier vient du run `instr` (`cycle3/ingenieur/TEMPS_INSTR.txt`, un cœur).
  - Cause : boucle d'attente expirée (`journal/2026-11-22.md` l. 219). Correctif de protocole pour la suite : un exploratoire n'attend pas un délai, il attend la ligne `P1 TERMINE` ou `P3 TERMINE` dans `progress.txt`.

## 3. Lecture du co-critère (c) par strate (point principal de la clôture)

**Texte pré-enregistré** : « (c) filet ≤ 2 % **toutes strates** sur A‴, et rapporté par strate » (`scripts/2026-11-21/cycle4/reviewer/PLAN_CONFIRMATOIRE_A3P_v3.md` l. 36 ; gabarit l. 30 et l. 109). « Toutes strates » se lit au sens littéral : le seuil de 2 % s'applique **dans chaque strate**, et non à la seule moyenne. C'est la lecture la plus stricte, et la seule défendable devant un relecteur, puisque le plan a ajouté ces deux mots exprès.

**Observé** (`recalc_moi.txt` l. 6–9 et 16–19 ; IC CP bilatéraux à 90 % calculés ce cycle, `scipy.stats.beta`) :

| Bloc | Global | D | B | N (recoupe B) | (c) au sens littéral |
|---|---|---|---|---|---|
| L2, A‴ | 2/390 = 0,5 % | 2/146 = 1,4 % [0,2 ; 4,2] | 0/244 | 0/98 | **tenu** |
| P3, A‴ | 3/230 = 1,3 % [0,4 ; 3,3] | **3/86 = 3,5 %** [1,0 ; 8,8] | 0/144 | 0/57 | **non tenu** (strate D) |

**Décision de clôture** :
1. (c) est **tenu en L2** et **non tenu en P3**. La ligne « oui au global » du tableau R.6 (`RESULTATS_v3.md` l. 83) est remplacée par : « L2 : oui (toutes strates) ; P3 : non (strate D, 3/86 = 3,5 %) ».
2. Aucune décision ne change : (c) est un co-critère descriptif, il ne conditionne ni H1 ni H1′ (gabarit l. 30, colonne « descriptif »).
3. Le papier ajoute, après la phrase imposée (c) (`RESULTATS_v3.md` l. 94) : « In the Halo-P3 block, the safety net was triggered in 3 of 230 runs (1.3 %), all in the high-deficit stratum D (3 of 86, 3.5 %), which exceeds the pre-registered 2 % per-stratum threshold. »
4. Limite de conception à déclarer (faute du plan, pas des données) : avec 86 tirages, le seuil de 2 % par strate se franchit dès 2 filets (2/86 = 2,3 %) ; l'IC à 90 % de 3/86 contient 2 %. Le seuil par strate était donc peu discriminant en P3. On l'écrit, on ne le corrige pas a posteriori.
5. Ce qui n'est pas permis : invoquer la largeur de l'IC pour déclarer (c) « tenu » ; regrouper L2 et P3 (5/620 = 0,8 %) pour obtenir un « oui ».
6. Lien avec le mécanisme : les 3 filets d'A‴ en P3 ont $\hat\delta$ surestimé et se déclenchent plus bas (156–279 m), à l'inverse des filets d'A″ (`journal/2026-11-22.md` l. 244). Post hoc, sans conclusion causale ; à examiner (Q99).

## 4. Autres points de clôture

- **Divergence de définition du 1er centile** (règle 3 du gabarit) : le papier utilise `np.percentile` (interpolation), soit $h_{\min}$ 1er centile 27,40 m et (j) −3,61 m ; la statistique d'ordre donne 25,34 m et −4,37 m (`RESULTATS_v3.md` l. 12 ; `recalc_moi.txt` l. 29).
- **Coût en ergols, deux définitions** : sur les 185 paires sans filet, A‴ − A″ = +0,02 kg [−0,01 ; +0,06] (définition pré-enregistrée, gabarit l. 31) ; sur les 193 paires avec contact des deux bras, −0,73 kg [−1,21 ; −0,24], Wilcoxon bilatéral p = 0,16 (`res/STATS_conf3.txt` l. 61 ; `res/STATS_conf3b.txt` l. 61, qui précise « filets COMPRIS : relevées au filet » ; `recalc_moi.txt` l. 30). La seconde valeur est un **artefact** : sur une paire à filet, les ergols sont relevés au déclenchement du filet (artefact R11, `RESULTATS_v3.md` l. 63), donc avant la fin de la descente. Le papier ne donne que la première. Il ne faut pas écrire que A‴ économise des ergols. Note : IC excluant 0 et Wilcoxon p = 0,16 sont incohérents en apparence (distribution asymétrique tirée par les paires à filet), ce qui confirme qu'on ne doit pas l'utiliser.
- **Champ `ok` du code** : 370/390 en L2 ; ce n'est pas le critère principal (il code le site vrai, co-critère (a)) (`journal/2026-11-22.md` l. 249 ; `RESULTATS_v3.md` l. 81). Ne pas le citer comme taux de succès.
- **Portée R.7, phrase TRN** : la phrase « a later start was not tested » (`RESULTATS_v3.md` l. 100–102) est remplacée, selon la règle de lecture hachée (zone grise, `journal/2026-11-22.md` l. 230), par : « In exploratory runs with terrain-relative navigation starting at 5 km (60 paired seeds), chain A‴ succeeded in 59 of 60 runs (one-sided 90 % CP lower bound 93.7 %); this does not extend the scope. » [VÉRIFIÉ : borne de 59/60 calculée ce cycle, `beta.ppf(0.10, 59, 2)`.]
- **Le confirmatoire v3 est clos.** Aucun tirage supplémentaire sur 3100–3729 ; toute nouvelle analyse de ces jsonl est post hoc et étiquetée comme telle (exemple : (C) par le Théoricien, `journal/2026-11-22.md` l. 249).
