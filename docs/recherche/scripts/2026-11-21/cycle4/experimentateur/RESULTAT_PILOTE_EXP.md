# Pilote `nurel` : lecture de l'Expérimentateur (cycle 4)

Prévisions : `PREVISIONS_PILOTE.md` (sha ea4b229f…, 05:27:04), écrites **après** FIN mais **avant** lecture des résultats. Sorties : `ANA_PIL_sortie.txt` (`ana_pil.py`) et `ana_pil_exp.txt` (`ana_pil_exp.py`).

## Résultats

- **Critère du pilote** : bras N à 60/60 au critère principal, 0 filet, dont 0 en strate D (δ ≥ 0,5 %). Le critère est **rempli**.
- **Bras 0 (A″)** : 59/60 au critère principal, 7 filets (1 échec : 2807).
  - Filets par strate : D 1/22, « B » 2/16, « N » 4/22. Les bornes que j'ai prises pour B et N (δ ≤ −0,5 % pour N) sont [SUPPOSÉ].
- **McNemar unilatéral** : 1 paire discordante, p = 0,5. Sur les 60 paires, `nurel` supprime 7 filets et n'en crée aucun.
- **Ergols** sur les 53 paires sans filet en A″ : +0,03 kg en moyenne, médiane 0, écart maximal 1,5 kg. Sur les 7 paires où A″ fait un filet, le bras N économise 10 à 27 kg ; l'exception est 2807, à +6,6 kg.
- **$h_{\min}$** : minimum 24,2 m dans les deux bras ; 1er centile 25,8 m (N) contre 32,4 m (0).
- **Déclenchements de `nurel`** : 20 graines sur 60, 22 libérations.
  - Nœuds : 4 (×2), 12–24 (×12), 36–38 (×8).
  - ν avant/après : facteur médian 3,5e8.
  - 6 libérations ne règlent rien (ν reste > 1e-3 après) : nœud 4 pour 2810 et 2820, où ν reste à 4–6e-2 ; nœud 36 pour 2802, 2826, 2846 et 2854, où ν reste à ≈ 1e-3.
- **Risque P25 soulevé par le Théoricien** : **il ne se présente pas dans cette configuration**.
  - Avec `htrn=30`, la TRN est active dès h < 30 km, soit au plus tard au nœud 4, c'est-à-dire avant toutes les libérations, y compris les deux du nœud 4 [VÉRIFIÉ : `diag.replan` ; `mc_final_vert2.py` l. 32 et 209].
  - Après la 1re libération, l'innovation maximale du bras N est ≤ celle du bras 0 sur 19 graines sur 20 (2857 : 0,049 contre 0,041).
  - ν aux nœuds 28–36 est plus grand dans N que dans 0 pour 9 graines sur 20, mais uniquement au niveau du bruit (≤ 1e-9). On ne trouve aucun cas où la réserve consommée manque plus tard.
  - Réserve : le scénario « TRN après libération » n'est donc **pas testé** par ce pilote. Il le serait avec `htrn=5`, le défaut du code.
- **Diagnostic des filets du bras 0** : P-c (erreur de $\hat\delta$ au nœud 16 < −0,4 %) concerne 5 filets sur 7, contre 1 non-filet sur 53.
  - Les 2 autres filets (2802 et 2847, e16 = −0,16 % et −0,23 %) n'ont ν > 1e-3 qu'aux nœuds 36–38. Ce sont des filets tardifs d'un autre type, sans échec. `nurel` les traite au nœud 36.
  - $b_z$ > 0 pour 2 filets sur 7 seulement : cohérent avec la réfutation sur P3.

## Prévisions : bilan

| Prévision | Verdict |
|---|---|
| 1. Bras N 59–60/60, 0–1 filet | juste |
| 2. Bras 0 : 3–7 filets, 1–3 échecs | juste (7 filets, 1 échec) |
| 3. McNemar p entre 0,03 et 0,25 | faux (p = 0,5) |
| 4. Tous les filets ont e16 < −0,4 % | faux (5/7) |
| 5. Déclenchements ≥ 25 % des graines | juste (33 %) |
| 5. Premier déclenchement aux nœuds 12–24 | partiel (12 graines sur 20) |
| 5. ν divisé par ≥ 10 dans la majorité des cas | juste (16/22) |
| 6. Ergols et $h_{\min}$ | justes |
| 7. Saut TRN du même ordre | juste, mais test vide (TRN au nœud 4) |
| 7. ν plus élevé en N aux nœuds 28–36 | faux |
