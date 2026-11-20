# Rapports du cycle 1 (20 nov.) — synthèse fidèle pour la critique croisée (03:06)
Livrables complets : .../scratchpad/cycle1/<rôle>/ (voir chemins ci-dessous). Lis les fichiers sources si tu veux vérifier un chiffre.

## Ingénieur (ingenieur/ : STATS_Q1.txt, STATS_Q2.txt, STATS_C2b.txt, MECANISME.txt, patch_20nov_c1.diff, tests/)
- Défaut identique (P4 53 champs, P1 67 champs, graine 2000).
- Ablation δ = 2 %, 2000–2029 : Q1 = dhat=1 dhf=rls gb=1 hsub=1 : 30/30, h_min min 11,8 m (5 tirages < 20 m). P1 − Q1 : h_min +9,4 m [+7,4 ; +11,5] ; Q1 − P2 : +1,0 m [−0,8 ; +2,8]. Q2 = dhat=3 + dhs=1 (sans SCvx de replanification déclenché par le saut de δ̂ ; ajout post hoc déclaré après 27 tirages de Q1) : 30/30, h_min min 22,6 m ; Q2 − Q1 +9,6 m ; P1 − Q2 −0,1 m, ergols −0,46 kg. ⇒ la borne seule donne la marge ; le SCvx n'économise que des ergols. Mécanisme : avec dhat=1, u/(1−δ̂) écrêté à T_max quand β_j < δ̂ (thr_exe_max = 1,0000 vs 0,98) ; lien causal avec h_min [SUPPOSÉ].
- hsub=2 corrige les sous-nœuds sous la surface (test échoue avant / passe après) ; sans effet sur 1021 ; peut rendre un sous-problème infaisable (bosse 150 m). Plancher aux NŒUDS toujours sauté sous la surface.
- gbt=2e-3 : 1021 en R4′ re-crashe (−59,4 m) ⇒ garder 1e-3.
- C2 (dhat=4, δ_prior = 0,8 %), après correction d'un verrou : 14/14 et 13/13 ; vs A″ apparié : +2,55 kg [+1,70 ; +3,40] à δ = 0,8 % ; +0,68 kg [−0,70 ; +2,06] à δ = 0 ; h_min +1,9 m. Règle de PROP_C : δ_pl peut devenir négatif (max(·,0) manquant), non corrigé.

## Expérimentateur (experimentateur/ : STATS_E.txt, PLAN.txt, ECARTS.txt, eu_tov.diff, fig_env.png)
- dmf existait déjà (débit ∝ poussée réelle, Isp constant). Défaut identique (611 feuilles).
- E1 A″ δ = −2 %, dmf=1, 2060–2089 : 30/30, h_min min 33,5 m, ergols vs A δ=0 −0,42 kg [−0,72 ; −0,12] ; E2 −1 % : 30/30, −0,43 kg. Le −1,34 kg d'hier (A, −1 %, dmf=0) était surtout un Isp gratuit. Poussée vraie > T_max sur 13–15 nœuds, ≤ +0,08 %.
- e_u = biais VRAI d'accéléromètre le long de la poussée réelle, non modélisé, signe « surestime la poussée » ; entre dans la mécanisation de l'EKF ET dans l'observation de δ̂. Le prior du biais de l'EKF : s_b = 3e-4 m/s² ≈ 31 µg (le biais vrai du simulateur est déjà tiré ~N(0, s_b²)).
  E3 300 µg, δ = 2 % : 0/30, 30 crashs, filet au nœud 38 partout ; δ̂ final 0,0175 ; NEES9 médian 240–270 ; erreur vitesse 0,9–1,2 m/s au nœud 8. E4 100 µg : 19/30, 10 crashs, h_min min 5,3 m. Seuil < 100 µg. ν atteint 3e-3 dès le nœud 16 ; le garde-fou (écart de relaxation) ne refuse rien.
- Écarts au plan déclarés (ordre des blocs E2/E4 modifié, séries complètes).

## Théoricien (theoricien/ : THEORIE_C1.md, PREVISIONS_C1*.md hachées, work/ana_cert.out, cert_vert2.py)
- m_j recalculé SOUS A″ par hook non intrusif (sorties identiques aux jsonl) : 15 tirages (2000–2004 × δ ∈ {0 ; 0,8 ; 2} %), 140 replanifications (60 aux nœuds 28–38). m_j indépendant de δ à 1e-4 près (lemme 0 confirmé). Couverture nœuds 28–38 : 100 / 95 / 70 % (hier, supposé : 97,5 / 94,5 / 72,7). Perte à 2 % : nœud 36 (1/5), 38 (3/5) par la marge ρ̃. Graine 2003 : ρ_36 < 0 (référence viole la nouvelle borne) ⇒ proposer de geler δ̂ dès le nœud 32.
- Proposition M : A′ autorité (1−β_j)(1−δ̂), A″ 1−max(β_j, δ̂) ; « retire δ deux fois » est inexact : A′ AJOUTE δ à la réserve, A″ l'y inclut ; A′ infaisable à durée fixe si ηδ̂ ≳ μ_T (μ_T ∈ [1,4 ; 2,8] %, η ∈ [0,2 ; 1,5]). Lien avec la plongée [SUPPOSÉ].
- Prévisions hachées : E1/E2 30/30 (juste) ; E3 ≈ 29/30, E4 ≈ 22/30 (addendum après lecture du diff) ⇒ E3 faux.
- Confirmatoire : 230 graines/0 échec, 388/≤1 échec, 531/≤2 pour ≥ 99 % (CP 90 %). Puissance si vrai taux 99,8 % : 0,58 (0 échec à 270) vs 0,82 (≤1 à 388). Recommande 390/orbite, ≤ 1 échec, δ uniforme stratifié sur [−2 ; 2] % (146 graines dans [0,5 ; 2]), dmf=2 (réel si δ<0, commandé si δ>0 : pire cas ergols), futilité si ≥ 3 échecs sur 100 premières.

## Reviewer (reviewer/ : PLAN_CONFIRMATOIRE_A2P_v0.md, plan/DELTAS_1100_1999_v0.csv, CHECKS_C1.txt, MANQUES_PAPIER_v1_6.md avec énoncé de nouveauté v2)
- Plan v0 : strates par parité de graine (D : [+0,5 ; +2] %, B : [−2 ; +0,5] %), blocs L2-1 1100–1329, A-1 1100–1199 (bras A apparié), L2-2 1330–1449, P3-1 1700–1929, L2-3 1450–1679 ; H1 0 échec n ≥ 230, H2 McNemar A″ vs A ; ~16 s/tirage mesuré. 10 choix χ à trancher. Piège : THF et VERT figés à l'import (l. 41, 85) ⇒ patch `dtab` nécessaire pour un δ par graine.
- Recalcul indépendant (chk_c1.py) confirme ablation, E1/E2, E3/E4, gbt.
- Audit : plans hachés avant les 1ers tirages (timbres horaires du texte faux) ; PLAN_Q1 dit CP bilatérale ; Q2 post hoc déclaré ; E1/E2 vs M10 confondent remède, dmf et δ.
- Açıkmeşe 2011 toujours non lu ; Tech Brief NPO-42754 (NTRS 20090041645) lue en entier : re-résolvabilité DÉTERMINISTE pour toute incertitude bornée (anticipation nominale + relâchement de l'état initial + rétroaction conçue hors ligne). Ridderhof §1.1.1 ne cite Açıkmeşe 2011 que pour l'idée « marges ⇒ robustesse en re-résolvant ».
- Avis : χ1 bilatéral, garder dhat=3 avec SCvx, e_u cohérent avec s_b du filtre, ne pas adopter C2, gbt 1e-3.

## Veille (veille/dl/*/q.txt ; 4 papiers lus en entier, PDF arXiv)
- shen2026pfrep (arXiv:2610.02989) : replanification stochastique d'un lanceur après panne, biais de poussée persistant 3σ = 2,1 % (Table 2), SLS, résolu une seule fois, capacité post-panne supposée identifiée ; violations 0,2–1,6 % (Table 7), pas d'IC. Menace faible.
- nakka2026csmpc (arXiv:2611.18390) : MPPI à contraction certifiée + couche DCBF à région quantile conforme ; couverture MARGINALE et non conditionnelle (Remarque 1) ⇒ à dire pour P25 (notre couverture est sur le prior de δ). Bennu 0/50. Menace modérée sur « couverture mesurée ».
- arenasuribe2026pose (arXiv:2610.04816, version journal de arenasuribe2026acc) : estimé de gravité + borne d'erreur dans une CBF, actionneurs polytopiques garantis, faisabilité par variable d'écart, masse constante, 3 trajectoires. Menace la plus directe sur la formulation ⇒ préciser : estimé MULTIPLICATIF d'efficacité dans la BORNE D'AUTORITÉ d'un problème convexe À HORIZON re-résolu, re-résolvabilité MESURÉE.
- echigo2024dare (arXiv:2412.06816, JPL) : erreur de propulseur 10 % 1σ ; faisabilité non garantie (§VIII) ; cite Carson & Açıkmeşe AIAA GNC 2006 (« guaranteed resolvability », petits corps) — nouvelle antériorité.
- Inaccessibles : Açıkmeşe 2011 ; Carson thèse Caltech 2008 (lien ouvert, proxy 403 — Aug peut la télécharger) ; Carson & Açıkmeşe 2006 ; Carson et al. Automatica 2013 ; Kuran 2025 (METU, chute de poussée connue, WebFetch seulement) ; Li & Gong TAES 2025.
