# Expérimentateur, cycle 3 (22 nov., 06:00) : Q99 hors échantillon, mini-pilote `htrn=5`, précurseur

Lecture seule des jsonl de `run_v3/` et de `cycle3/h5_{1,2}/` ; aucune simulation. Scripts et sorties de ce dossier :

| Script | Sortie | Contenu |
|---|---|---|
| `q99.py` | `q99_sortie.txt` | règle sur le v3 et précurseur |
| — | `h5_filets_regle.txt` | règle sur les filets du mini-pilote |
| `ana_h5.py` (haché 9f9e6f7e8166b195, conforme) | `h5_ana_sortie.txt` | analyse du mini-pilote |

## (1) Q99 : la règle « le filet échoue si $v_z \le -5{,}8$ m/s au nœud 38 », hors échantillon

**Confirmatoire v3, 20 filets.** A″ : 15 filets dont 7 échecs. A‴ : 2 filets en L2 et 3 en P3, sans aucun échec.

| | Prédit « ok » | Prédit « échec » |
|---|---|---|
| Issue OK (13) | 13 | 0 |
| Issue ÉCHEC (7) | **2** (3182 : $v_z$ = −5,78 ; 3187 : $v_z$ = −5,54, échoue sur $v_h$) | 5 |

Fisher unilatéral : p = 0,0014.

**Mini-pilote `htrn=5`** (autre configuration, exploratoire) : 19 filets, dont 7 échecs. La règle n'en repère que 2. Les 5 autres échouent avec $v_z$ entre −5,56 et −5,71 m/s (2940, 2951, 2963, 2982 en A″ et 2982 en A‴). Aucun faux positif sur 12 filets réussis.

**Bilan sur les deux jeux** :
- tous les filets avec $v_z \le -5{,}8$ m/s échouent (7/7) ;
- aucun filet réussi n'est classé « échec » (0 faux positif sur 25) ;
- en revanche, 7 échecs sur 14 se produisent au-dessus du seuil ;
- entre −5,8 et −5,4 m/s, les deux issues se mélangent : 3219 (−5,58) et 3166 (−5,57) réussissent, alors que 2940 (−5,56) et 3187 (−5,54) échouent.

**La marge d'arrêt vertical ne sépare plus non plus les issues.** 3187 échoue avec 155 m de marge, alors que 3176 (154 m), 3110 (148 m) et les filets d'A‴ (132–142 m) réussissent.

**Verdict : AFFAIBLIE.** Le sens de l'effet tient : un $|v_z|$ élevé au filet est très spécifique de l'échec (précision 7/7). Mais le seuil net à −5,8 m/s est réfuté comme règle de séparation : sa sensibilité n'est que de 50 % hors échantillon. Ce qu'on peut écrire : « au-delà d'environ 5,8 m/s de descente au nœud 38, le filet échoue toujours ; en dessous, l'issue dépend aussi de $v_h$ ».

Les filets d'A‴ (v3) se déclenchent plus bas (156–279 m) et plus lentement ($v_z$ de −1,4 à −4,4 m/s) que ceux d'A″ (≈ 360–410 m, −5 à −6,7 m/s). C'est un régime différent.

## (2) Mini-pilote `htrn=5` (2930–2989, 60 paires, β* gelé, exploratoire)

| Grandeur | Observé | Reviewer | Moi (haché à 03:23:50) |
|---|---|---|---|
| A‴, critère principal | **59/60** (échec : 2982) | 58–60 ✓ | 53 [42 ; 60] : point raté, intervalle tenu |
| Filets d'A‴ | **2** | 0–3 ✓ | 6 [1 ; 18] : intervalle tenu |
| Filets d'A″ | **17** | 6–14 ✗ | 14 [6 ; 28] ✓ |
| Échecs d'A″ | **6** (54/60) | 1–4 ✗ | 10 [1 ; 22] : intervalle tenu |
| Tirages où `nurel` se déclenche | **28** (53 déclenchements, dont 29 aux nœuds ≤ 24) | 22–35 ✓ | 36 [22 ; 52] ✓ |
| $h_{\min}$ minimal d'A‴ | **25,4 m** | 12–25 m ✗ (de peu) | 14 [0 ; 24] ✗ |
| Paires discordantes (A‴ seul / A″ seul) | **5 / 0** (McNemar indicatif p = 0,031) | — | 5 / 2 |
| Ergols A‴ − A″ sans filet (n = 43) | −0,08 [−0,14 ; −0,02] kg | [−0,3 ; +0,3] ✓ | — |

Qui a mieux prévu :
- le Reviewer, pour A‴ : j'avais P(≥ 59) = 0,25, lui environ 0,6 ;
- moi, pour la dégradation d'A″ : 17 filets et 6 échecs, au-dessus de sa fourchette ;
- personne, pour le $h_{\min}$.

**Règle de lecture du Reviewer** :
- cas 1 : non (A‴ = 59 > 57, 2 filets < 3, $h_{\min}$ = 25,4 m > 10 m) ;
- cas 2 : non (2 filets > 1) ;
- cas 3 : non (A‴ ≠ 58).

**Le résultat tombe exactement dans le trou signalé au cycle 2.** Avec la correction proposée (le cas 3 couvre tout ce qui n'est ni 1 ni 2), on est en **zone grise** : on rapporte « exploratory, TRN from 5 km: 59/60 (2 safety-net activations) », sans restreindre ni étendre la portée.

**Attribution appariée** :
- Le seul échec d'A‴ (2982) échoue **aussi** sous A″. `nurel` s'y est déclenché aux nœuds 28–38, mais rien n'indique qu'il ait fait pire qu'A″.
- Aucune paire « A″ seul réussi » (0). Les 5 discordances vont toutes dans le sens d'A‴.
- **Conclusion** : le risque P25 de `nurel` (Q95) n'est pas observé, malgré 29 déclenchements aux nœuds ≤ 24, avant la zone certifiée. Ce n'est pas une preuve : il y a 60 paires.
- La TRN tardive dégrade A″ : 7 filets sur 60 à 30 km (pilote du 21), contre 17 sur 60 à 5 km. A‴ tient : 60/60 contre 59/60.

## (3) Le précurseur $\hat\delta_{16}-\delta$ sur le v3

| Bras | Filets | Autres | Mann-Whitney | Lecture |
|---|---|---|---|---|
| A″ | 15 filets, médiane −0,59 % [−0,91 ; +0,30] | médiane +0,04 % (5e centile −0,53 %) | **p = 3,9e-8** | 10/15 filets sous le 5e centile des autres. Seuil ad hoc ≤ −0,4 %, fixé cette nuit : 13/15 filets contre 13/185 autres. **Le précurseur du 21 se reproduit hors échantillon** |
| A‴ L2 | 2 filets, erreur −0,57 et −0,82 % | — | — | même sens |
| A‴ P3 | 3 filets, erreur **+0,11 à +0,55 %** | — | — | **sens inverse** |

Les filets restants sous A‴ en P3 n'ont donc pas la cause du 21 : il y a un autre mécanisme, à examiner (n = 3).
