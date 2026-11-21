# Pré-pilote exploratoire de `nurel` (coordinateur, 21 nov. 2026, écrit avant tout tirage)

Contexte : `nurel` (Ingénieur, cycle 3 : libère la réserve β_j pour la replanification en cours dès que ν > 1e-3) a supprimé 9 filets sur 9 et les 3 échecs de L2 sur des graines DÉJÀ VUES (post hoc). Ce pré-pilote teste sur des graines NEUVES. Il ne remplace ni le pilote A‴ (2800–2859) ni un confirmatoire.

- Code : `work_nurel/` (confirmatoire + `diag_nurel.diff`, sha dans `SHA_PREPILOTE.txt`) ; options exactes du confirmatoire (C, F, A2) + `diag=1`.
- Bloc PP-N : graines 2860–2899 (vérifiées absentes de tous les jsonl du dépôt), L2, δ uniforme stratifié sur [−2 ; +2] % (`DELTAS_PP.csv`, SeedSequence(20261122) ; 15 en strate D), **avec** `nurel=1e-3`.
- Bloc PP-0 : mêmes graines, **sans** `nurel` (A″ du confirmatoire), apparié.
- Bloc P3-N : les 14 graines de filet de P3 (déjà vues), avec `nurel=1e-3`.
- Critères (descriptifs) : critère principal du confirmatoire ; filet ; McNemar exact PP-N contre PP-0 ; ergols appariés ; $h_{\min}$ min.
- Prévisions : PP-0 : 2–5 filets sur 40, 0–2 échecs ; PP-N : 0–1 filet, 0 échec ; ergols PP-N − PP-0 sur les paires sans filet : 0 ± 0,3 kg ; P3-N : ≥ 12/14 filets supprimés ; risque : $h_{\min}$ plus bas (la réserve des sauts de navigation est consommée).

**Écart déclaré (04:24, avant tout résultat)** : le script ne rejoue en P3-N que les **6 graines d'échec** de P3 (1509, 1513, 1534, 1592, 1643, 1701), pas les 14 filets (budget) ; prévision ramenée à ≥ 5/6 échecs supprimés.
