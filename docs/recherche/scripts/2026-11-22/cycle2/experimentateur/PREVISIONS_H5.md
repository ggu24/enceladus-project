# Prévisions de l'Expérimentateur pour le mini-pilote `htrn=5` (cycle 3)

*Écrit le 22 nov. 2026, avant tout résultat. Haché dans `SHA_PREVISIONS_H5.txt`.*

**Protocole** (`cycle2/ingenieur/h5/run_h5.sh`) :
- L2, 60 paires A‴ (A″ + `nurel=1e-3`) contre A″ ;
- graines 2930–2989, δ uniforme sur ±2 % (`DELTAS_h5.csv` : 23 tirages avec δ ≥ 0,5 %, 14 avec |δ| ≤ 0,5 %) ;
- β* gelé (`bstar.json` du v3) ; seul changement par rapport au v3 : TRN dès 5 km au lieu de 30 km.

Critère principal : celui de `stats_conf.py` (contact, $h_{\min}$ > 10 m, moins de 100 m du site de la carte).

| Grandeur | Prévision ponctuelle | Intervalle à 80 % |
|---|---|---|
| A‴ réussis (critère principal) | **53/60** | [42 ; 60] |
| A″ réussis | **50/60** | [38 ; 59] |
| Filets d'A″ (`fb38`) | **14/60** | [6 ; 28] |
| Filets d'A‴ | **6/60** | [1 ; 18] |
| Déclenchements de `nurel` (tirages avec `rel` non vide) | **36/60** | [22 ; 52] (38/100 avec la TRN à 30 km) |
| $h_{\min}$ min d'A‴ | **14 m** | [0 ; 24] |
| $h_{\min}$ min d'A″ | **8 m** | [0 ; 20] |
| Paires discordantes (A‴ seul / A″ seul) | **5 / 2** | — |

Probabilités :
- P(A‴ ≥ 59/60) = 0,25 ;
- P(au moins un crash dans A‴) = 0,45 ;
- P(A‴ fait mieux qu'A″ en nombre de réussites) = 0,7.

## Raisons

- **Effet sur $\hat\delta$** : avec la TRN à 5 km, la phase sans TRN dure plus longtemps. Le jouet du Théoricien donne $\sigma_{\hat\delta}$ ≈ 0,41–0,44 % au nœud 16 contre 0,26 % avec la TRN à 30 km (journal du 22). Cela augmente les sous-estimations de $\hat\delta$, qui sont le précurseur des filets : on en mesure −0,67 % en médiane au nœud 16 dans les 23 filets du 21.
- **Saut de navigation tardif** : le premier saut TRN tombe vers le nœud 25, juste avant la libération de β* au nœud 28. C'est le risque P25 de `nurel` (Q95). La condition (C) peut être violée.
- **Ce qui modère la prévision** : l'autorité latérale n'est pas le facteur limitant. Corriger 1 km en environ 585 s (13 nœuds) demande environ 0,006 m/s², à comparer à environ 0,12 m/s² de marge latérale à pleine poussée. Le 50 % du 15 nov. (10/20 avec la TRN sous 5 km) a été obtenu avec un guidage plus fragile (porte en égalité), qui ne se transpose pas tel quel.
- **Aucune donnée directe** : on n'a aucun tirage du guidage actuel avec `htrn=5`. Les intervalles sont donc larges.
