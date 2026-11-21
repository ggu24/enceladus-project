# Plan du confirmatoire pré-enregistré de A‴ — v3 (Reviewer, 21 nov. 2026, cycle 4, 05:00 Paris), prêt à hacher

Ce plan est écrit **avant** le résultat du pilote 2800–2859. Il ne sera lancé que si le pilote **PASSE** selon son critère haché (≥ 59/60 ET ≤ 1 filet en strate D), recalculé par `chk_pil.py`.

Si le pilote échoue, on ne lance pas ce plan. On ne le modifie pas non plus pour « sauver » `nurel`.

**Symbole nouveau** : A‴ = A″ + `nurel=1e-3`. Quand le virtual control ν dépasse 1e-3 après les itérations, la réserve $\beta_j$ de la replanification en cours est libérée.

## 1. Ce qui est figé (rien n'a été choisi après les résultats de ce confirmatoire)

- **Code.** Le code du pilote, `cycle4/pilote/code/`, avec ses sha dans `SHA_PILOTE.txt` : `mc_final_vert2.py` `9c33d166…`, `mc_term_TR.py` `a3841b39…`, `seq.py` `e3928d65…`, `bstar.json` `2aaabc61…`. C'est le code du confirmatoire du 21, plus `diag_nurel.diff`. On n'y touche plus.
- **Options.** Celles du confirmatoire v2b, à l'identique : C, F, `dmf=1 tov=1 dtab=DELTAS_v3.csv sb=9.80665e-4`, A2 = `dhat=3 dhf=rls gb=1 hsub=1`. Le bras A‴ y ajoute `nurel=1e-3`. Le bras A″ n'ajoute rien. On n'utilise ni `bframe`, ni `eu_ug`, ni `diag`.
- **Table de δ.** `gen_table_v3.py` reprend la fonction `strat` de `gen_table_v2.py` (même loi, uniforme stratifiée sur [−2 ; +2] %) avec **`SeedSequence(20261124)`**. Cette valeur est distincte de 20261121 (v2), 20261122 (pré-pilote) et 20261123 (pilote). La table contient 390 tirages L2 (graines 3100–3489) et 230 tirages P3 (graines 3500–3729). Hacher la table avant le premier tirage.
- **Graines.** L2 : 3100–3489. P3 : 3500–3729. Ces plages étaient libres à 03:18, et il faut le revérifier par un balayage de tous les jsonl le jour J. Toutes les graines déjà vues sont exclues : 1100–1729, 2000–2329, 2400–2613, 2800–2899.

## 2. Blocs et processus

| Processus | Bloc | Graines | n |
|---|---|---|---|
| 1 | L2, A‴ | 3100–3489 | 390 |
| 2 | Bras apparié A″ (L2) | 3100–3299 | **200** |
| 2 (après) | P3, A‴ (`orb="Halo P3 L1"`) | 3500–3729 | 230 |

**Pourquoi un bras de 200 graines.**
- A″ échoue à environ 3 % (3/102 en L2, 6/230 en P3, confirmatoire du 21). On attend donc environ 6 échecs d'A″ sur 200.
- Si A‴ en compte 0 ou 1, le test de McNemar donne p ≈ 0,016–0,06.
- Avec 390 paires, il faudrait environ 30 min de plus sur le processus 2.

## 3. Hypothèses et règles

- **H1 (L2)**, test confirmatoire unique : $\underline p_{90}(n-k_f,\,n) \ge 0{,}990$ sur les n tirages contigus (règle v2c C1). Avec n = 390, cela revient à $k_f \le 1$.
- **H1′ (P3)** : 0 échec sur 230 (règle CP).
- **H2′ (secondaire)** : McNemar exact unilatéral, A‴ meilleur que A″, sur les paires 3100–3299. Avec l'IC de Newcombe apparié à 90 %.
- **Critère principal** : inchangé depuis le 17 (contact |v_z| ≤ 1,5, v_h ≤ 0,5, ergols ≤ 274 kg, $h_{\min}$ > 10 m, $r_h$ carte < 100 m). Le filet compte comme succès.
- **Co-critères** : (a)–(i) de la v0 §4, avec les mêmes seuils, plus deux changements :
  - (c) filet ≤ 2 % **toutes strates** sur A‴, et rapporté par strate ;
  - (j) nombre de déclenchements de `nurel`, et $h_{\min}$ apparié A‴ − A″ (minimum, 1er centile). C'est le coût de la réserve consommée.
- **Futilité** : comptage **une seule fois** à « L2 3190 fin ». Si au moins 3 échecs d'A‴ sur 3100–3199, on arrête le processus 1, et rien ne tourne à sa place.
- **$H_{\text{stop}}$** : heure du rapport moins 25 min, écrite dans l'amendement de lancement avant le premier tirage. Le n analysé est le nombre de tirages contigus. Aucun tirage n'est refait, aucun n'est exclu.
- **Analyse** : `stats_conf.py` et `chk_conf.py`, adaptés aux nouveaux noms de fichiers et de plages par un diff minimal, haché avant le premier tirage. Recalcul indépendant par le Reviewer.

## 4. Budget

Mesure : 16,4–16,5 s par tirage et par cœur sur 2 cœurs chargés (confirmatoire du 21 : 102 tirages L2 en 28 min ; 330 tirages A + P3 en 90 min).

| Processus | Tirages | Durée à 16,5 s | Durée à 24 s |
|---|---|---|---|
| 1 | 390 | 1,8 h | 2,6 h |
| 2 | 430 | 2,0 h | 2,9 h |

Il faut donc une **fenêtre d'au moins 3,5 h** entre le lancement et $H_{\text{stop}}$. Si la fenêtre est plus courte, on ne lance pas, plutôt que de tronquer.

## 5. Portée, à écrire dans H1

- Biais d'accéléromètre constant dans le repère de navigation, de classe 100 µg et cohérent avec le filtre (comme sur une plateforme stabilisée). Le biais lié au boîtier (IMU strapdown) n'est pas couvert.
- $\beta^\star$ est alloué sur le nominal L2 et réutilisé pour P3.
- `dmf=1`.

## 6. Prévisions, écrites avant le résultat du pilote

- P(H1 acceptée | pilote passé) ≈ 0,5 [0,3 ; 0,7].
  - Raisonnement : avec un taux vrai de 0,3 %, P(≤ 1 échec sur 390) ≈ 0,67 ; avec 0,5 %, ≈ 0,42.
- P(H1′ acceptée) ≈ 0,35. Il n'y a pas eu de pilote P3 sur graines neuves (P3 du pilote), et il faut 0 échec sur 230.
- Bras A″ : 3–10 échecs sur 200. H2′ : p < 0,05 avec une probabilité d'environ 0,75.
- Filet A‴ : 0–2 %. $h_{\min}$ minimal d'A‴ : 15–22 m. Le co-critère (b) est tenu avec une probabilité d'environ 0,6.

## 7. Check-list de la nuit du 22, dans l'ordre

1. [ ] Verdict du pilote = PASSE (`chk_pil.py` **et** `ana_pil.py`), sinon STOP.
2. [ ] Balayage des jsonl : 3100–3729 absents partout.
3. [ ] `gen_table_v3.py` lancé avec `SeedSequence(20261124)`, puis `DELTAS_v3.csv` haché. Contrôle des comptes par strate.
4. [ ] Copie du code du pilote dans un dossier neuf `run_v3/`, puis `sha256sum -c`.
5. [ ] Rejeu du défaut par un agent qui n'est **ni** l'Ingénieur ni le coordinateur, auteurs du patch : graine 2000 contre `A2P_P1` et `A2P_P4` sans `nurel`, plus 1129 contre `CONF_L2`, hors `cpu` et `t_replan_med_s`.
6. [ ] Script `run_confirmatoire_v3.sh` dérivé de v2b. Changements : graines, table, bras A″ (200), `nurel=1e-3` sur A‴ (L2 et P3), arrêt sur ERREUR et contrôle « +10 lignes », commande en tête de `progress.txt`. Hacher le script.
7. [ ] Nominaux `nominal_NRHO_L2.pkl` (`29e25737…`) et `nominal_Halo_P3_L1.pkl` (`11dcaaa3…`) copiés et vérifiés par leur sha.
8. [ ] Amendement de lancement daté : heure de lancement, $H_{\text{stop}}$, sha de tous les fichiers.
9. [ ] Pendant le run, regarder uniquement `progress.txt`, plus le comptage de futilité unique à « L2 3190 fin ».
10. [ ] À la fin : stats hachées, recalcul indépendant, rapport quel que soit le résultat. Le confirmatoire du 21 (H1 rejetée) est cité au même niveau.
