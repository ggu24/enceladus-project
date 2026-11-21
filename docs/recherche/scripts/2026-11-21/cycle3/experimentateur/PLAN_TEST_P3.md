# Test hors échantillon sur P3 du diagnostic des filets (Expérimentateur, cycle 3, 21 nov.) — écrit AVANT toute lecture des filets de P3

Hypothèse testée (cycle 2, `cycle2/experimentateur/DIAG_FILET.md`, haché à 02:58:59, avant toute lecture de P3) : les filets de A″ sous IMU 100 µg sont associés au biais vrai vertical $b_z$ > 0 et à un $\hat\delta$ sous-estimé avant la TRN.

Données : `docs/recherche/scripts/2026-11-21/confirmatoire/res_all/CONF_P3.jsonl` (230 tirages, 1500–1729). Unité : filet = `fb38` non nul.

**Prédicteurs** : exactement ceux du cycle 2, script `feat_filet.py` inchangé (copié, même sha), avec `sb=9.80665e-4` et `seed=1`.
- **P-a** : $b_z$ > 0, avec $b_z$ = UH·b, UH = (0,0,−1). Le biais $b$ est recalculé depuis le flux `rn` : `default_rng(7000000+1000+i)`, $b = s_b\,z[6{:}9]$.
- **P-b** : $b_z$ > 50 µg. C'est le seuil choisi après lecture au cycle 2 ; il est gelé ici.
- **P-c** : erreur de $\hat\delta$ au nœud 16, $e_{\hat\delta,16}$ = `dh_plan` au nœud 16 moins δ, inférieure à −0,004.
- **P-d** : ν persistant, c'est-à-dire $\nu_{24}$ > 1e-3 ET $\nu_{28}$ > 1e-3 (`trace[].nu`).

**Tests** :
- Pour chaque prédicteur, table 2×2 et test exact de Fisher **unilatéral**, dans le sens « le prédicteur augmente le taux de filet » (`alternative='greater'`), au seuil α = 0,05.
- En complément, Mann-Whitney unilatéral sur $b_z$ (filets plus grands) et sur $e_{\hat\delta,16}$ (filets plus petits).
- Forme forte de l'hypothèse (descriptive) : la proportion de filets avec $b_z$ > 0 (9/9 en L2).

**Contrôle préalable du recalcul**, avant les tests : `check_replay.py` inchangé sur CONF_P3. Il compare $\lVert e_0[0{:}3]\rVert$ et $\lVert e_0[3{:}6]\rVert$ à `e_ign_r_m` et `e_ign_v`.
- Ce contrôle s'applique à P3 si P3 utilise les mêmes `ser0n`/`sev0n` (défauts 491,1 m / 0,2291 m/s) et le même flux `rn`, qui ne dépend pas de l'orbite (`mc_final_vert2.py` l. 30, 263, 283).
- Écart max > 0,1 m ou > 1e-3 m/s : le recalcul de $b$ n'est **pas** validé pour P3. Les prédicteurs P-a et P-b sont alors déclarés non testables (P-c et P-d restent).
- Le site est le même (pôle Sud), donc UH est inchangé.

**Applicabilité des nœuds** : si la trace de P3 n'a pas les nœuds 16, 24 et 28 (N différent), P-c et P-d sont déclarés non applicables. Pas de redéfinition.

**Prévisions** :
- P-a et P-b significatifs (p < 0,05) ; ≥ 80 % des filets avec $b_z$ > 0.
- P-c et P-d significatifs, mais ils sont plus proches du filet dans la chaîne causale : c'est un contrôle de mécanisme, pas un prédicteur amont.

Rien d'autre ne sera regardé sans l'étiqueter « regardé après ».
