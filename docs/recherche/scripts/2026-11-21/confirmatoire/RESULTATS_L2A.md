# Confirmatoire de A″, blocs L2 et A (21 nov. 2026) — résultats pré-enregistrés

Calculés par `stats_conf.py` (haché 02:17:57) et recalculés par `chk_conf.py` (Reviewer, haché 02:24:37) : **identiques** (`res_L2A/STATS_L2A.txt`, `res_L2A/CHK_L2A.txt`). Le bloc P3 tourne encore, en aveugle.

- **Futilité déclenchée** (v2c C2, comptage unique à « L2 1190 fin », 02:46:25) : $k_f$ = 3 échecs sur 1100–1199 ⇒ L2 arrêté à 02:46:42 (`FUTILITE.txt`). n analysé = 102 tirages contigus (1100–1201).
- **H1 (L2) : REJETÉE.** 99/102, $\underline p_{90}$ = 93,6 %. Échecs : 1129 ($\delta$ = +1,47 %), 1169 (+1,41 %), 1173 (**−1,12 %**). Les trois par le même mécanisme : **le filet du nœud 38 se déclenche** à $h$ ≈ 380–400 m avec $v_h$ ≈ 6,3–6,8 m/s, et l'atterrissage se fait à $\lvert v_z\rvert$ = 1,6–3,2 m/s, $v_h$ = 0,9–2,4 m/s. Ce n'est pas un problème de $h_{\min}$ (≥ 380 m au filet).
- **Co-critères L2** : (a) site vrai 91,2 % [85,1 ; 95,3] ; (b) $h_{\min}\ge$ 20 m 102/102 (min 23,3 m) **tenu**, contrairement à la prévision ; (c) **filet 9/102 = 8,8 % [4,7 ; 14,9], seuil 2 % non tenu** ; (d) 3 crashs ; (e) 5 replis (a) ; (f) $\lvert\hat\delta_{\text{final}}-\delta\rvert$ médiane 0,03 %, max 0,09 % ; (g) ergols sans pente avec $\delta$ ; (h) 11 tirages avec dépassement de $T_{\max}$ (≤ 1,8 %).
- Les 9 filets ont tous une erreur vraie à la porte de 8,1–9,4 m/s et 336–669 m (médiane de L2 : 0,11 m/s), alors que la navigation à la porte est bonne (erreur 28–78 m, 0,02–0,14 m/s) : **c'est le guidage qui n'atteint pas la porte**, pas la navigation.
- **Bras A** : 68/100 ; strate D (δ ≥ 0,5 %) 7/39, strate B 61/61.
- **H2 : confirmée.** 100 paires, A″ seul 30, A seul 1, McNemar exact unilatéral p = 1,5e-8 (prévision du plan : p < 1e-8). Ergols A″ − A : −1,93 kg [−3,52 ; −0,33] (paires avec contact des deux) ; strate N : −0,41 [−1,95 ; +1,12].
- **Prévisions** : Reviewer P(≤ 1 échec en L2) ≈ 0,6 — fausse ; échec attendu du co-critère $h_{\min}$ — faux (tenu) ; A ≈ 35 échecs — 32 (juste).
- Lecture (non pré-enregistrée, à vérifier) : la panne n'est ni la borne ni l'estimé $\hat\delta$ (précis à 0,1 %) ; elle apparaît aussi en sur-poussée (1173). Le 20, les mêmes options sans `dtab`/`sb=100 µg` faisaient 30/30 : le suspect est l'interaction avec l'IMU 100 µg (prior plus large) ou `dmf=1`.
