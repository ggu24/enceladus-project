# Pilote pré-enregistré de `nurel` (coordinateur, 21 nov. 2026, écrit et haché avant tout tirage)

But : décider si `nurel` mérite un confirmatoire A‴ (règles du Reviewer, `scripts/2026-11-21/cycle2/reviewer/REGLES_SUITE_ET_PREVISIONS.md`). Ce n'est pas un confirmatoire.

- **Code** : `code/` = code confirmatoire + `diag_nurel.diff` (Ingénieur, cycle 3) ; sha dans `SHA_PILOTE.txt`. Défaut inchangé sans `nurel` : vérifié champ par champ sur 1129 (A″) et 1105 (bras A) contre le confirmatoire (`cycle4/chk/`).
- **Options** : exactement celles du confirmatoire (C, F, A2 : `dmf=1 tov=1 sb=9.80665e-4`, IMU 100 µg, `dhat=3 dhf=rls gb=1 hsub=1`) + `diag=1`. Bras N : `nurel=1e-3`. Bras 0 : sans `nurel` (A″), apparié.
- **Graines** : 2800–2859 (réservées au pilote par le Reviewer, absentes de tout jsonl), NRHO L2. δ : uniforme stratifié sur [−2 ; +2] %, `DELTAS_PIL.csv`, SeedSequence(20261123).
- **Critère du pilote (Reviewer, cycle 2)** : bras N ≥ 59/60 au critère principal ET ≤ 1 filet en strate D (δ ≥ 0,5 %). Sinon : pas de confirmatoire A‴ avec `nurel`.
- **Rapportés** : filets par bras, McNemar exact unilatéral N contre 0, ergols appariés (paires avec contact des deux), $h_{\min}$ min et 1er centile, nombre de déclenchements de `nurel`, site vrai.
- **Prévisions (coordinateur)** : bras N 60/60, 0–1 filet ; bras 0 : 3–7 filets, 1–3 échecs ; ergols N − 0 : 0 ± 0,3 kg en moyenne ; $h_{\min}$ min bras N ≥ 18 m.
- **Arrêt** : 06:45 au plus tard ; n analysé = paires terminées contiguës.
