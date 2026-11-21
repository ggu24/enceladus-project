# Plan du confirmatoire pré-enregistré de A″ — v2 (Reviewer, 20 nov. 2026, cycle 2, 04:33 Paris), TRANCHÉ

Ce plan remplace les v0 et v1. Les sha sont dans `SHA_PLAN_v2.txt`.

## 1. Décision sur $s_b$ (S1–S3 sont finis, d'après `cycle2/experimentateur/STATS_S.txt`)

**Résultats des séries de l'Expérimentateur :**
- **S2**, A″, IMU « classe 100 µg » cohérente (biais vrai ~N(0, (100 µg)²) et prior du filtre à 100 µg), $\delta$ = 0 : 30/30.
- **S3**, A dans les mêmes conditions : 30/30. Contre R0, la différence vaut −0,25 m de $h_{\min}$ et +0,10 kg.
- **S1**, A″ à $\delta$ = 2 % avec $e_u$ = 100 µg fixe, de signe défavorable, et un prior à 100 µg : 29/30. Seul échec : la graine 2015, avec $h_{\min}$ = 8,8 m.
- **S4**, même chose à 300 µg : 4/19.

**Règle.**
- **Branche H, RETENUE** : $s_b$ = 100 µg cohérent, option `sb=9.80665e-4`, dans les deux bras. Elle est plus conservatrice que 31 µg, et S2 et S3 montrent que la configuration A ne dépend pas de la classe d'IMU à $\delta$ = 0. Avec cette branche, le papier peut écrire « IMU residual bias 100 µg (1σ), filter-consistent ».
- **Branche L, non retenue, gardée pour mémoire** : $s_b$ = 31 µg (valeur par défaut). Elle n'aurait servi que si S2 ou S3 avaient fait moins de 29/30.

**Condition sur l'IMU déclarée dans le papier :** un résidu de biais au-delà de 3σ du prior n'est pas couvert (S4, E3).

## 2. Configuration

- **Code** : `cycle2/ingenieur/CODE_CONFIRMATOIRE/`, au sha de `SHA_CODE.txt` :
  - `mc_final_vert2.py` : `48a7df2b…f6e5` ;
  - `mc_term_TR.py` : `57cbdfc8…a1f7` ;
  - `seq.py` : `e3928d65…` ;
  - `bstar.json` : `2aaabc61…`.
- **Défaut identique** d'après l'Ingénieur (CHK_P1 et CHK_P4, graine 2000). **Je ne l'ai pas rejoué.**
- **Options** : C et F du 19, plus `dmf=1 tov=1 dtab=DELTAS_v2.csv sb=9.80665e-4`. A″ ajoute `dhat=3 dhf=rls gb=1 hsub=1`, avec `gbt` = 1e-3 et `dhs` = 0,005, les valeurs par défaut. A n'a rien de plus.
- **Commande** : `run_confirmatoire.sh`, 2 processus (sha dans `SHA_PLAN_v2.txt`).
- **Débit : `dmf=1` partout**, comme le coordinateur l'a choisi. Les ergols sont interprétables des deux côtés de $\delta$ = 0. Le pire cas `dmf=0` à $\delta$ > 0 est déclaré comme écart ; il ne vaut qu'environ 1 % d'Isp.

## 3. Graines, $\delta$ et blocs

**Table `DELTAS_v2.csv`**, produite par `gen_table_v2.py` avec `SeedSequence(20261121)`. La loi est uniforme stratifiée sur [−2 ; +2] %, une strate par bloc, permutée.

| Bloc | Graines | Contenu | Processus |
|---|---|---|---|
| L2 | 1100–1489 | 390 tirages, dont 146 avec $\delta$ ≥ 0,5 % | 1 |
| A | 1100–1199 | 100 tirages, avec les $\delta$ de L2 ; 34 dépassent 0,7 % | 2 |
| P3 | 1500–1729 | 230 tirages | 2, après A |

Ces chiffres sont [VÉRIFIÉ : comptage dans le CSV].

## 4. Hypothèses et règles

- **H1, L2** : au plus 1 échec sur 390, soit ≥ 99,0 % (CP unilatérale à 90 %).
- **H1′, P3** : 0 échec sur 230, soit ≥ 99,0 %.
- **H2** : McNemar exact unilatéral, A″ contre A, sur 1100–1199.
- **Critère principal et co-critères** : ceux de la v0, §4. Le co-critère $h_{\min}$ ≥ 20 m est rapporté par strate.
- **Futilité** : arrêt de L2 si ≥ 3 échecs sur les 100 premiers tirages. Le comptage est le seul regard autorisé en cours de route.
- **Arrêt dur** : à $H_{\text{stop}}$ = heure du rapport moins 25 min. Le n analysé est celui des tirages contigus terminés. Aucun tirage n'est refait et aucune exclusion n'est permise. Une erreur systématique donne lieu à un amendement daté en bas du plan.

## 5. Budget

- Mesuré : environ 16 s par tirage, avec 2 processus (cycle 1).
- Prévu : 720 tirages, dont 390 sur le processus 1 et 330 sur le processus 2.
- À 25 s par tirage : 2,7 h pour le processus 1 et 2,3 h pour le processus 2. Cela tient dans 5 h.

## 6. Prévisions (Reviewer)

- **L2** : P(au plus 1 échec) ≈ 0,6. Le risque vient de S1 (1 échec sur 30 à 2 % sous 100 µg) : les échecs éventuels seraient dans le haut de la strate de déficit, avec $h_{\min}$ < 10 m.
- **A** : environ 35 échecs sur 100.
- **H2** : p < 1e-8.

## 7. Écarts et réserves déclarés

- Le contrôle de défaut du code fusionné n'a pas été rejoué par le Reviewer.
- `dmf=1` à $\delta$ > 0 est l'option optimiste pour les ergols (écart d'environ 1 %).
- La table de $\delta$ ne contient pas de $e_u$ fixe : le biais est tiré dans la loi de l'IMU à 100 µg.
