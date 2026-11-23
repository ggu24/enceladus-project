# Prévisions — test de stress T/W (23 nov. 2026, cycle 1, Ingénieur) — écrit AVANT tout tirage MC

**Statut : EXPLORATOIRE, TEST DE STRESS.** $\beta^\star$ gelé (`bstar.json` du 21 nov. c4, calibré à 500 N), porte, filet, `nurel` gelés.
Aucun chiffre de ce test n'entre dans la conclusion confirmatoire (A‴ L2 390/390, P3 230/230). Rapporté tel quel, quel que soit le résultat.

## Configuration
- Code : `code_tw` = `docs/recherche/scripts/2026-11-21/cycle4/pilote/code/` + `DIFF_tw.diff` (22 nov. c2) ; SHA identiques à `SHA_TW.txt` pour les deux .py patchés.
- Rejeu d'identité (étape 0) passé AVANT ce fichier : graine 1129, 642 feuilles, 0 différence.
- Options A‴ (copiées de `run_confirmatoire_v3.sh`) :
  `C = scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60`,
  `F = beta=0.02995 bprof=bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=DELTAS_tw.csv sb=9.80665e-4`,
  `A2 = dhat=3 dhf=rls gb=1 hsub=1`, `N3 = nurel=1e-3`, + `tmax=1000` (tb, tlead par défaut 1800 / 960 s).
- Orbite : NRHO L2. Graines **4200–4219** (20), neuves : aucun `"i": 42xx` dans les jsonl du dépôt ; 4000–4029 évitées car réservées au pilote NL (`run_c2_nl.sh`, 22 nov.).
- Table δ : `gen_table_tw.py`, même loi que `gen_table_v3.py` (stratifiée sur $[-2\%, +2\%]$, permutée), **SeedSequence(20261129)** ; graines 4220–4229 réservées à 400 N.
- Si un nominal 400 N est faisable (ergols ≤ 274 kg) : 4220–4229 (au plus 10, selon le temps) avec la même configuration et le `tmax`/`tb`/`tlead` du premier nominal 400 N faisable.

## Mesures
Succès (`ok`), filets (`n_fallback`), $h_{\min}$ (`hmin_cont_m`), ergols (`fuel`, `fuel_brk`), `why` des échecs, dépassements de poussée vraie (`tov`).

## Règle de lecture (pré-déclarée)
- 1000 N, n = 20 : « pas de régression observée » si ≥ 19/20 ; « signal de régression à instruire » si ≤ 18/20 (un échec à 1000 N, plus de marge, serait un défaut de réglage, pas de physique). Aucune borne de CP (Clopper-Pearson) n'est revendiquée au-delà de l'exploratoire (20/20 donne CP90 unilatérale ≥ 89,1 %).
- 400 N : descriptif seulement.

## Prévisions
1. Nominal 1000 N (tb = 1800) faisable ; ergols de freinage du nominal **inférieurs** à ceux de 500 N (pertes par gravité plus faibles), de quelques kg.
2. Nominal 400 N, tb = 1800 : **infaisable ou à la limite** (burn quasi continu à pleine poussée : $\approx 200\,\text{kg}\times 3628\,\text{m/s}/400\,\text{N}\approx1800$ s) ; tb = 1950 / 2400 avec allumage avancé : faisable, ergols plus élevés qu'à 500 N mais < 274 kg [SUPPOSÉ].
3. MC 1000 N : 20/20 (au pire 19/20) ; filets ≤ ceux de A‴ à 500 N (réserve absolue doublée à $\beta$ égal) ; $h_{\min}$ du même ordre ; ergols moyens ≤ 500 N.
4. Risque identifié : gains et seuils (porte, filet, terminal) réglés à 500 N ; à 1000 N la phase terminale peut sur-corriger (pas observé, non testé).
