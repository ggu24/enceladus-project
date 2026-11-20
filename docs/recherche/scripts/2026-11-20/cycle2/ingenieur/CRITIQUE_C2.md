# CRITIQUE_C2 — Ingénieur, cycle 2, 20 nov. 2026 (04:47 Paris)

Légende : V = vérifié, P = plausible, F = faux. Utilité notée de 1 à 5.

## Expérimentateur (STATS_S.txt)
- **S1 : 29/30** (A″, δ = 2 %, e_u = 100 µg, a priori 100 µg). Verdict **V**, d'après la relecture de STATS_S.txt. Utilité **5**.
  - Le mot « cohérent » est trompeur. L'amplitude de l'a priori est bien appariée, mais le biais vrai est fixe le long de la poussée, ce que l'EKF ne modélise pas : le NEES9 médian vaut 52,6, contre environ 9 attendus.
  - La marge s'érode : 8 graines sur 30 passent sous 20 m. L'écart apparié S1 − P1 sur h_min est de −7,1 m, IC [−18,1 ; +3,9].
  - Conclusion : le seuil est proche. Ce n'est pas « A″ tient à 100 µg ».
- **S2 / S3 : 30/30**, NEES9 de 8,0 et 7,7. Verdict **V**. Utilité **5**.
  - C'est le résultat qui fonde la branche H.
  - S3 − R0 (effet de la classe d'IMU sur A) : h_min −0,25 m et ergols +0,10 kg, donc négligeable.
  - L'erreur de vitesse au nœud 8 double pourtant (0,33 → 0,62 m/s) sans conséquence. À citer comme marge de navigation.
- **S4 : 4/19** à 300 µg avec un a priori à 300 µg. Verdict **V** sur les chiffres. Utilité **4**.
  - Objection : ce n'est pas un test de l'a priori. Le NEES9 vaut 319 avec un a priori pourtant apparié en amplitude : l'incohérence vient du repère (biais fixé au corps, porté par la poussée), pas de l'amplitude.
  - S4 réfute donc le « si et seulement si » du lemme 0′ tel qu'il est énoncé (voir la section Théoricien).

## Reviewer (PLAN_CONFIRMATOIRE_A2P_v2.md, DELTAS_v2.csv, run_confirmatoire.sh)
- **`orb="halo P3"` : F.** Le script s'arrête sur `KeyError: 'halo P3'` [VÉRIFIÉ : essai à blanc, `dry/log_p2.txt`]. Correction : « Halo P3 L1 » (AMENDEMENT_v2a A1). Utilité de la correction : **5**.
- **Le script annonce « fin » même quand un bloc échoue.** C'est un défaut de sûreté (A2).
- **Comptages des graines : V.** L2 : 390 graines (1100–1489). P3 : 230 graines (1500–1729). Aucun doublon. δ est bien appliqué graine par graine, bras A compris [VÉRIFIÉ : script Python sur le CSV ; `vert.dthr` des jsonl de l'essai à blanc].
- **Branche H (s_b = 100 µg cohérent) : P.** Choix raisonnable, appuyé par S2 et S3. Objection : la portée doit être déclarée (biais constant dans le repère de navigation), car S1 et S4 montrent que le cas « biais le long de la poussée » n'est pas couvert (AMENDEMENT_v2a C1).
- **« Défaut identique non rejoué ».** Je l'ai fait sur le code fusionné : A (P4) et A″ (P1) sur la graine 2000, identiques champ par champ [VÉRIFIÉ : `cycle2/ingenieur/chk/CHK_FUSION.txt`].
- **Prévision P(au plus 1 échec) ≈ 0,6 : P.** Elle est cohérente avec la puissance calculée au cycle 1 (0,82 si le vrai taux vaut 99,8 %). S1 suggère un vrai taux plus bas dans la strate haute de δ.

## Théoricien (NOTE_C2.md)
- **Chiffres d'ablation de P25 v2 : V.** Ce sont les miens (STATS_Q1 et STATS_Q2) ; ils sont correctement repris. Utilité **5**.
- **Lemme 0′ (« pas de saut si et seulement si le biais est couvert par l'a priori ») : F tel qu'énoncé.** S4 a un a priori couvrant l'amplitude (300 µg) et échoue quand même 15 fois sur 19, avec un NEES9 de 319. Le domaine (H8) doit porter sur le **modèle** du biais (son repère et sa constance) et pas seulement sur son amplitude. Utilité **4** après correction.
- **Remède « état de biais dans le repère du corps » : P.** Utilité **4**. C'est la conséquence logique de S1 et S4. Il doit rester séparé de δ̂ : le Théoricien le note lui-même, un facteur d'échelle serait inséparable de δ.
- **Certificat élargi : non fait.** Les entrées sont prêtes : 500 replanifications, dont 474 hors mode scvx, dans `cycle2/ingenieur/run/cert_CERT_d*_*.npz`. Leur identité aux jsonl du 19 nov. est vérifiée sur 25/25 graines dans chaque strate.
