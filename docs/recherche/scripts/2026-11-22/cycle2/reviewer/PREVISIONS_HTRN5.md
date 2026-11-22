# Prévisions et règle de lecture du mini-pilote `htrn=5` (cycle 3, 22 nov. 2026)

Reviewer, cycle 2, écrit à 03:30 (heure de Paris), **avant tout tirage** de ce mini-pilote et sans avoir lu le confirmatoire v3. Haché dans `SHA_REVIEWER_C2.txt`.

Sigles : TRN (navigation relative au terrain), CP (Clopper–Pearson).

## Protocole

- **Statut** : exploratoire. Résultat hors abstract, cité en section 8.6 du papier (« exploratory »).
- **Configuration** : `run_confirmatoire_v3.sh`, avec `htrn=30` remplacé par `htrn=5` (TRN active sous 5 km au lieu de 30 km). Tout le reste est inchangé : C, F, A2, `nurel=1e-3` sur A‴, `dmf=1`, IMU 100 µg, β\* **gelé**, même filet et même porte.
- **Tirages** : L2, graines **2930–2989**, soit 60 paires A‴/A″ (graines libres, balayage du 22 à 02:28 et au cycle 1).
- **Table de δ** : `DELTAS_c2.csv` de l'Ingénieur, à hacher avant le run, en vérifiant qu'elle couvre bien 2930–2989.
- **Critère principal** : celui du 17, inchangé.

## Prévisions (écrites avant)

| Grandeur | Prévision | Raison |
|---|---|---|
| A‴, critère principal | 58–60/60 ; P(≥ 59/60) ≈ 0,6 | Pilote à 30 km : 60/60. Avec `htrn=5`, σ(δ̂) au nœud 16 est ≈ 1,7 fois plus grand (jouet du Théoricien, prior 3 % : 0,26 % contre 0,44 %). |
| A‴, filets | 0–3 | `nurel` libère la réserve plus souvent, mais plus tôt. |
| A″, filets | 6–14/60 (7/60 à 30 km) | δ̂ reste faux plus longtemps sans TRN. |
| A″, échecs | 1–4/60 | — |
| `nurel` déclenché (A‴) | 22–35 graines sur 60 (pilote : 20/60) | — |
| $h_{\min}$ minimal d'A‴ | 12–25 m (pilote : 24,2 m) | La réserve est consommée avant l'arrivée de la TRN : c'est le risque P25 (Q95). |
| Ergols A‴ − A″, paires sans filet | moyenne dans [−0,3 ; +0,3] kg | — |

## Règle de lecture : ce qui changerait la portée du papier

Les trois cas ci-dessous s'excluent. On les évalue dans l'ordre : la première ligne vraie s'applique.

1. **Restriction.** A‴ ≤ 57/60, ou au moins 3 filets d'A‴, ou un $h_{\min}$ d'A‴ ≤ 10 m.
   - La portée R.7 devient : « The results require terrain-relative navigation from ≈ 30 km; with a 5 km start, exploratory runs gave [ ]/60. »
   - Le risque P25 de `nurel` est déclaré **réel**, et Q95 devient une exigence de mission.
   - La sous-section P25 sous `nurel` doit le dire.
2. **Extension, à titre exploratoire seulement.** A‴ ≥ 59/60 et au plus 1 filet d'A‴.
   - On ajoute : « An exploratory check with terrain-relative navigation starting at 5 km gave [ ]/60 ([ ] safety-net activations). »
   - On n'écrit pas « robust to the TRN start ». 60 tirages sans échec donnent une borne CP unilatérale à 90 % de 96,2 % : cela ne démontre pas 99 %.
3. **Zone grise.** A‴ = 58/60 avec au plus 2 filets.
   - On rapporte le chiffre, sans changer ni étendre la portée.

Dans les trois cas :
- la comparaison A‴/A″ reste descriptive : pas de p-valeur dans l'abstract, et on rapporte les paires discordantes ;
- aucune graine n'est refaite ;
- β\* n'est pas réalloué dans ce pilote.

Une réallocation de β\* pour `htrn=5` serait une **nouvelle** configuration, avec son propre plan.
