# Prévisions du Théoricien — nuit du 20 nov. 2026, cycle 1 (écrites AVANT tout résultat de l'Expérimentateur ; heure dans SHA_PREVISIONS_C1.txt)

Référence : A″ = `dhat=3 dhf=rls gb=1 hsub=1` + configuration A, graines appariées, L2. Bases : A2P_P3 (δ = 0) : fuel médian 222,03 kg, h_min médian 47,7 m, min 25,9 m ; δ̂ final : moyenne 7e-5, é.-t. 4,0e-4 (sortie de mon script de lecture, cycle1).
Code lu : `mc_final_vert2.py` l. 51-56 (plan_bound : min(tf, 1−δ̂)), l. 59-64 (wcmd : u/(1−δ̂) plafonnée à T_max commandée), l. 67-76 (RLS, bornes [−0,05 ; 0,10]), l. 39-41 (dmf : THF[3] = 1−δ si dmf=1).

## E1 (δ = −2 %), E2 (δ = −1 %), débit ∝ poussée réelle (`dmf=1`)
Mécanisme : δ̂ < 0 ⇒ borne min(1−β_j, 1−δ̂) = 1−β_j (inchangée, même à j = 38 où β = 0 : min(1, 1,02) = 1) ; commande u/(1+|δ̂|) ; poussée réelle (1−δ)u/(1−δ̂) ≈ u ; débit réel = débit commandé ×(1−δ)/(1−δ̂) ≈ débit du plan. A″ convergé ≡ vol nominal ; seul le 1er nœud poussé est non compensé (sur-poussée 2 % ≤ T_max car (1−β)(1,02) = 0,989).
- Critère principal : **30/30** pour E1 et E2 (probabilité subjective de ≥ 29/30 : 0,95) ; crash 0 ; filet : même nombre que A2P_P3 sur graines appariées (0) ± 1.
- h_min continu : médiane 47 ± 3 m, min ≥ 20 m ; différence appariée vs P3 : |moyenne| < 3 m.
- Ergols : différence appariée vs P3 : |moyenne| < 0,5 kg (avec dmf=1). Si dmf=0 était utilisé : ≈ −|δ|×(ergols poussés ≈ 220 kg)/(1+|δ|) ≈ −4,3 kg (E1), −2,2 kg (E2), artefact d'Isp.
- δ̂ final : −0,0200 ± 0,0004 (E1), −0,0100 ± 0,0004 (E2) (1σ inter-graines) ; borne de plan dh_plan[·][2] = 1−β_j à tous les nœuds ; un SCvx de replanification au nœud 8 (saut de δ̂ > dhs = 0,005) pour E1 et E2.
- thr_exe_max (commandé) ≤ 1/(1+|δ̂|) ≈ 0,981 (E1), 0,990 (E2) ; poussée vraie ≤ T_max partout sauf, peut-être, le 1er nœud poussé : le défaut « poussée vraie non plafonnée » est sans effet.
- Certificat P25 : identique à δ = 0 et même un peu meilleur au nœud 38 (β_eff = max(β_j, δ̂) = β_j, pas de bruit de δ̂ au-dessus de 0) : **97,5 %** des sauts 28–38 avec les m_j du 17 (38 : 20/20).

## E3 (e_u = 100 µg), E4 (300 µg), δ = 2 %
Lemme 0 / DIM_DHAT §1 : δ̂ = δ − e_u/‖u‖, ‖u‖ ≈ T_max/m ≈ 0,17 m/s² (0,167 à 3 000 kg → 0,18 en fin d'arc). 1 µg = 9,807e-6 m/s².
- **Erreur de δ̂** : e_u/‖u‖ = **0,58 %** (100 µg) et **1,73 %** (300 µg), à ±10 % près selon la masse ; constante (non filtrable) ; signe opposé à la projection du biais sur la poussée.
- Issue : dépend de la façon d'injecter le biais (à déclarer par l'Expérimentateur) :
  - (I) biais ajouté au SEUL canal d'observation de δ̂ (la navigation voit l'accélération vraie). Signe e_u > 0 (δ̂ sous-estimé : 1,42 % / 0,27 %) : déficit non compensé ε ≈ 0,58 % / 1,73 %, borne = 1−β_j (δ̂ < β_j) ⇒ A″ se comporte comme A sans remède à δ = ε. Prévision : **E3 ≈ 18/30 (intervalle 8–27), E4 ≈ 1/30 (0–6)** ; crashs E4 ≥ 20/30. Signe e_u < 0 (δ̂ = 2,58 % / 3,73 %) : sur-compensation = sur-poussée de 0,6 / 1,8 % ; borne min(·, 1−δ̂) = 0,974 / 0,963 aux nœuds ≥ 28 : 30/30, +1 / +3 kg (dmf=0).
  - (II) biais vrai de l'accéléromètre (navigation ET δ̂), non représenté dans l'a priori de l'EKF (sb = 3e-4 m/s² ≈ 31 µg) : d'après le lemme 0 la composante le long de u est « compensée » dans l'estimé, l'écart vrai − estimé est celui de A avec ce biais ; l'EKF l'apprend par TRN/altimètre (3,3 σ et 10 σ de l'a priori). Prévision : **E3 30/30, E4 ≥ 28/30** ; δ̂ − δ décroît de −0,58 / −1,73 % vers |·| < 0,2 % en fin d'arc à mesure que b̂ converge ; h_min médian 40–48 m ; NEES12 au-dessus de A (E4 : médiane > 2× P1).
- Probabilité subjective que l'implémentation soit (II) : 0,6.
