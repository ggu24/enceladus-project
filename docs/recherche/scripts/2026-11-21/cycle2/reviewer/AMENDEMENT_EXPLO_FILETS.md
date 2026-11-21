# Amendement EXPLORATOIRE « filets » (post hoc) : vérification des mécanismes du filet de A″

Reviewer, 21 nov. 2026, cycle 2. Daté de 03:18 Paris, **avant tout tirage de vérification** et **avant le résultat du bloc P3**, que je n'ai pas lu.

Statut : *[post hoc, exploratoire]*.
- Rien ici ne modifie le confirmatoire : H1 est rejetée à 99/102, borne 93,6 %, et H2 est acceptée.
- Les graines rejouées (1100–1201) sont brûlées pour toute confirmation.
- Les graines neuves utilisées ici (2400–2613) le sont aussi, dès leur premier tirage.

## 1. Graines et variantes : la liste est close, toute variante ajoutée demande un nouvel amendement daté

Base commune : options exactes de `run_confirmatoire_v2b.sh` (C, F, A2, `dmf=1 dtab sb=9.80665e-4`). Le code est `CODE_CONFIRMATOIRE` à son sha, sauf le patch `diag.diff`, qui instrumente sans changer le comportement.

| Bloc | Graines | Modification (une seule par bloc) | n | Source |
|---|---|---|---|---|
| D0 (Ingénieur) | 1129, 1169, 1173, 1148, 1159, 1104 | `diag=1`. La ligne doit reproduire celle du confirmatoire champ par champ ; seul ajout permis : `diag` | 6 | `run_diag.sh` (sha `fced5051…`) |
| R0 | 1173 | aucune (rejeu sur la copie `verif/code`) | 1 | `run_verif.sh` (sha `f39dba65…`) |
| F1 | 8 graines R (filets, échecs et témoins de `DIAG_FILET.md` §5) | `sb=3e-4` : biais vrai et prior à 31 µg | 8 | id. |
| F3 | id. | `sbf_ug=30.59` : prior à 31 µg, biais vrai à 100 µg | 8 | id. |
| F4 | 5 graines | `sb=3e-4 sbf_ug=100` : biais vrai à 31 µg, prior à 100 µg | 5 | id. |
| F5 | 8 graines | δ = 0 (`VERIF_DELTA0.csv`) | 8 | id. |
| F6 | 1129, 1169, 1115, 1148 | $\hat\delta$ oracle : `dhf=ema dhg=0 dh0=δ` | 4 | id. |
| N_H | 2403, 2439, 2444, 2524, 2545, 2550, 2597, 2608, 2610, 2613 | aucune. Graines neuves choisies **avant tirage** sur le biais rejoué : $b_z$ > 100 µg et $b_h$ > 150 µg | 10 | id. |
| N_L | 2400, 2401, 2404, 2405, 2406, 2408, 2410, 2415, 2417, 2418 | aucune. Graines neuves à $b_z$ < −50 µg | 10 | id. |
| **Total** | | | **60** | |

**Coupé : F2** (`dmf=0`, 5 tirages). Aucun mécanisme n'est proposé, et `dmf=1` fait partie de ce qu'on n'a pas le droit de changer. Il faut donc le retirer de `run_verif.sh` et rehacher, sinon le total fait 65 tirages.

**Non ajoutés cette nuit :**
- *T-oracle* (Théoricien) : il fait la même chose que F6. Son patch, du code nouveau non relu, n'apporte que la propreté.
- *T-k* (remède $\min(1-\beta_j,\,1-\hat\delta-k\sigma_{\hat\delta}(j))$) : c'est un **remède**, pas un diagnostic. Le régler sur les graines d'échec serait du sur-ajustement. Il ira au pilote d'A‴, sur des graines neuves (§4).

## 2. Grandeurs regardées (liste close)

Pour chaque tirage :
- critère principal, filet et nœud du filet, $h_{38}$ ;
- $\nu_{16}$, $\nu_{24}$, $\nu_{28}$, $\nu_{32}$ (champ `trace[].nu`) ;
- $e_{\hat\delta,j}=\hat\delta_j-\delta$ aux nœuds 12, 16 et 20 (`dh_plan`) ;
- poussée livrée sur poussée planifiée aux nœuds 12–28 (D0, `diag`) ;
- ergols, `tov` ;
- `gate_err_*`, **avec l'étiquette « mesuré au nœud du filet si filet »**.

Le Monte Carlo n'apporte aucune autre grandeur. Toute grandeur supplémentaire est rapportée comme « regardée après ».

## 3. Règles de lecture, fixées avant tirage

Les prévisions sont celles de `verif/PREVISIONS_VERIF.md` (sha `180887a1…`), plus le Théoricien : T-oracle ≈ F6 supprime au moins 7 filets sur 9. L'analyse est `ana_verif.py` (sha `01767d3a…`).

1. **Causalité de « b → $\hat\delta$ → filet ».** On ne peut l'écrire, sous la forme « est la cause dans ces graines », que si deux conditions sont réunies :
   - F1 et F6 suppriment chacun au moins 3 des 4 filets rejoués qu'ils contiennent, avec une inversion dans le sens prédit ;
   - F3 n'en supprime pas plus de 1 (la cause est le biais vrai, pas le prior).

   Sinon, on écrit « associé à ».
2. **Généralisation.** On considère l'association comme reproduite sur graines neuves seulement si N_H − N_L ≥ 3 filets, et si le test exact unilatéral de Fisher donne p < 0,05. Ce test est descriptif, n = 10 + 10.
3. **Voie hors $\hat\delta$ (H5).** Si F6 laisse au moins 2 filets sur 4, la voie hors $\hat\delta$ est retenue. Le remède A‴ ne peut alors pas se limiter à $\hat\delta$.
4. **Rejeu.** Si D0 ou R0 ne reproduit pas le confirmatoire, on arrête tout et on cherche la cause avant d'interpréter.

## 4. Conséquences déjà fixées pour la suite

- **Correction à faire dans `RESULTATS_L2A.md`, et dans mon `RESULTATS_ABSTRACT_v1_8_REMPLI.md`, « Pistes »** : la phrase « erreur vraie à la porte 8–9 m/s » est un artefact. `gate_err_*` est calculé au nœud 38 quand le filet se déclenche (`mc_final_vert2.py` l. 418–420, selon l'Expérimentateur) [PLAUSIBLE : je ne l'ai pas relu ligne à ligne].
- **Pilote A‴** (avec le remède T-k ou un état δ dans l'EKF) : graines **2800–2859**, et non 2600–2659 : 2608, 2610 et 2613 sont utilisées ici.
- **MC `bframe=2` du cycle 2** : graines **2700–2724**, et non 2400–2424, utilisées ici.
- **Confirmatoire A‴** : L2 3100–3489 et P3 3500–3729. Ces plages sont inchangées et libres [VÉRIFIÉ : balayage de 460 jsonl du repo et du scratchpad, hors `run_conf`, 03:18].
