# Test hors échantillon sur P3 (plan `PLAN_TEST_P3.md`, sha b9a329e2…, haché à 03:50:15 avant lecture des filets) — résultats

Sorties : `test_P3.py` → `test_P3.txt` ; `feat_filet.py` (inchangé, sha 0b7ac2c0…) → `feat_P3.csv`, `mw_P3.txt` ; contrôle du recalcul du biais : `check_replay_P3.txt`.

**Contrôle du recalcul** : sur les 230 tirages, l'écart maximal est de 0,050 m et 0,0005 m/s, c'est-à-dire l'arrondi. Le recalcul du biais vaut donc pour P3, et la trace contient bien les nœuds 4 à 38. [VÉRIFIÉ : script]

| Prédicteur (gelé au cycle 2) | Avec | Sans | Fisher unilatéral | Verdict |
|---|---|---|---|---|
| P-a : $b_z$ > 0 | 8/113 | 6/117 | p = 0,37 | **non reproduit** |
| P-b : $b_z$ > 50 µg | 7/70 | 7/160 | p = 0,093 | **non reproduit** (même sens, non significatif) |
| P-c : $e_{\hat\delta,16}$ < −0,4 % | 12/27 | 2/203 | p = 4e-11 | **reproduit** |
| P-d : $\nu_{24}$ et $\nu_{28}$ > 1e-3 | 13/23 | 1/207 | p = 3e-14 | **reproduit** |

- **Forme forte** : 8 filets sur 14 ont $b_z$ > 0, contre 9/9 en L2. Elle est **réfutée**.
- Mann-Whitney unilatéral sur $b_z$ : p = 0,12. Sur $e_{\hat\delta,16}$ : p = 3e-9.

**Lecture.**
- Le maillon aval tient hors échantillon. Le filet s'accompagne d'un $\hat\delta$ sous-estimé de 0,4 à 1,1 % au nœud 16, puis d'un sous-problème infaisable de façon persistante à partir des nœuds 24–28.
- Le maillon amont, tel que je l'avais défini (composante **verticale** du biais), ne tient pas. Le $b_z$ > 0 parfait de L2 tenait en partie au hasard des 9 événements ; il faut le retirer de toute rédaction.
- [Regardé après, non pré-enregistré] Dans P3, ce sont la norme du biais et sa composante horizontale qui distinguent les filets : $b_h$ médian 180 contre 116 µg, MW bilatéral p = 0,027 ; $\lVert b\rVert$ médian 192 contre 145 µg, p = 0,026. Corrélation entre $e_{\hat\delta,16}$ et $b_z$ : ρ = −0,14 seulement.
  - C'est cohérent avec la fuite du biais **le long de la poussée**, que je ne peux pas calculer (la direction de poussée manque). Sur l'arc Halo P3, cette direction n'est pas la même que sur NRHO L2 [SUPPOSÉ].
- **$\lvert\delta\rvert$ ne joue toujours pas** (MW p = 0,72).
- La règle de lecture N_H/N_L de la vérification sélectionne sur $b_z$ (avec $b_h$ > 150). Son pouvoir prédictif est donc affaibli par ce résultat.
