# Prévisions et liste close : pilote `nurel` (Expérimentateur, cycle 4)

**Écart au mandat, déclaré.** Ce fichier est écrit après la ligne FIN de `progress.txt` (05:20:07) : je n'ai reçu la consigne qu'à 05:26. Il est en revanche écrit **avant toute lecture** de `PIL_N.jsonl`, de `PIL_0.jsonl` et de la sortie de `ana_pil.py`. Je n'ai lu que le plan, le code (lignes `nurel`) et `run_pil.sh`.

## Prévisions

1. **Bras N** : 59 ou 60 sur 60 au critère principal, 0 ou 1 filet au total.
2. **Bras 0 (A″)** : 3 à 7 filets (taux du confirmatoire : 8,8 %, donc ≈ 5), dont 1 à 3 échecs au critère principal.
3. **McNemar unilatéral N contre 0** : p entre 0,03 et 0,25. Ce n'est pas significatif si le bras 0 a moins de 3 échecs.
4. **Filets du bras 0** : tous ont une erreur de $\hat\delta$ au nœud 16 inférieure à −0,4 % (mon prédicteur P-c, validé sur P3), et ν > 1e-3 aux nœuds 24 et 28.
5. **Déclenchements de `nurel`** :
   - sur au moins 25 % des graines du bras N (ν > 1e-3 aux nœuds 16–24 : 31/102 dans le confirmatoire) ;
   - premier déclenchement aux nœuds 12–24 ;
   - ν nettement plus faible après libération (au moins un facteur 10 sur la majorité des déclenchements).
6. **Ergols N − 0** (paires sans filet en A″) : moyenne entre −0,5 et +0,5 kg. **$h_{\min}$** : minimum du bras N ≥ 18 m.
7. **Risque P25 (Théoricien)** : sur les tirages où `nurel` s'est déclenché, le saut d'estimé à l'arrivée de la TRN est du même ordre que sans déclenchement. Ce saut, je le prends comme le maximum de `innov` dans `trace` aux nœuds où la TRN entre en jeu, et je le comparerai au tirage apparié du bras 0.
   - Pourquoi je m'y attends : `nurel` ne change pas la navigation. En revanche, la réserve libérée manquera **après**, d'où une prévision supplémentaire : ν aux nœuds 28–36 plus élevé dans le bras N que dans le bras 0, sur les graines où `nurel` s'est déclenché, sur au moins la moitié de ces paires.
   - Je n'ai pas de prévision chiffrée sur le nombre d'échecs causés.

## Liste close de ce que je regarde

- Sortie de `ana_pil.py`.
- Par bras : critère principal, filets par strate D / B / N (strates du plan : D si δ ≥ 0,5 % ; je les recalcule depuis `DELTAS_PIL.csv`, sans colonne de strate), $h_{\min}$ min et 1er centile, ergols appariés.
- Déclenchements de `nurel` (champ `nurel.rel` : nœud, ν avant et après).
- Pour chaque graine où `nurel` se déclenche :
  - `trace[].innov` et `err_r_m`/`err_v` aux nœuds 4–38, bras N contre bras 0 ;
  - le champ `diag`, en n'y prenant que `j`, `nu`, `TF`, `dh`, `err_r_m`, `err_v`, `gate_pred_true` ;
  - ν aux nœuds 28–36 dans N et dans 0.
- Pour les filets (des deux bras) : erreur de $\hat\delta$ aux nœuds 16 et 20, ν aux nœuds 24 et 28, et le biais vrai recalculé ($b_z$, $b_h$), en lecture descriptive.

Tout autre regard sera étiqueté « regardé après ».
