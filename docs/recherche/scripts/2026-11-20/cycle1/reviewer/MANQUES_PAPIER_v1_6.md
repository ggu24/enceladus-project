# Ce qui manque au papier n° 1 — v1.6 (Reviewer, nuit du 20 nov. 2026, cycle 1) : seulement ce qui a bougé depuis v1.5

*La numérotation est celle de v1.5 (`scripts/2026-11-19/cycle3/reviewer/MANQUES_PAPIER_v1_5.md`).*
- *Tous les chiffres ci-dessous sont **exploratoires** (graines 2000–2089).*
- *Ils sont recalculés par moi avec `reviewer/chk/chk_c1.py`, un script indépendant qui reprend les définitions de `chk2_lib.py` du 19, avec CP unilatérale à 90 %.*
- *Ils sont arrêtés à l'heure notée dans `reviewer/CHECKS_C1.txt`.*

**Sigles.**
- CP : borne de Clopper-Pearson.
- EKF : filtre de Kalman étendu.
- SCvx : convexification successive.
- RLS : moindres carrés récursifs.
- IC : intervalle de confiance.
- MC : Monte Carlo.
- NEES : test de cohérence d'un filtre.

## 1. Ce qui a bougé

| # | Manque | v1.5 (19 nov., 05:30) | v1.6 (20 nov., cycle 1) | Preuve |
|---|---|---|---|---|
| 3e-a | **Effet propre de la borne de A″** | non isolé | **ISOLÉ** (exploratoire, 2000–2029, 30 paires, $\delta$ = 2 %). **Q1** = `dhat=1` + RLS + gb + hsub : 30/30, $h_{\min}$ min 11,8 m, 5 tirages < 20 m. **Q2** = `dhat=3` sans SCvx de replanification (`dhs=1`, 0 SCvx sur 30 [VÉRIFIÉ]) : 30/30, $h_{\min}$ min 22,6 m, 0 tirage < 20 m. Q2 − Q1 (**la borne seule**, active aux nœuds 32, 36, 38 dans 30/30 tirages) : $h_{\min}$ **+9,6 m [+7,4 ; +11,7]**, ergols +0,71 kg [+0,34 ; +1,08]. P1 − Q2 (SCvx déclenché par le saut de $\hat\delta$, nœud 4 ou 8) : $h_{\min}$ −0,1 m [−0,5 ; +0,3], ergols −0,46 kg [−0,77 ; −0,14]. Q1 − P2 (RLS + gb + hsub) : $h_{\min}$ +1,0 m [−0,8 ; +2,8]. **Énoncé causal (exploratoire)** : le gain de $h_{\min}$ de A″ sur `dhat=1` vient de la borne en fin de freinage ; le SCvx déclenché économise ≈ 0,5 kg ; le filtre n'a pas d'effet mesurable. Mes deux prévisions (et celle de l'Ingénieur, PLAN_Q2) attribuaient le gain au SCvx : **fausses**. Reste confondu avec la borne : $T_{\min}\times(1-\hat\delta)$, sans effet puisque $T_{\min}$ = 0 [SUPPOSÉ : PLAN_Q2 de l'Ingénieur] | `chk_c1.py` ; champs `dh_plan`, `n_scvx_replan` |
| 3e-b | **Biais d'accéléromètre $e_u$** | non testé | **E3** ($e_u$ = 300 µg à $\delta$ = 2 %) : **0/30, 30 crashs, filet 30/30** ; **E4** (100 µg) : **15/24, 9 crashs, filet 17/24** (à 03:03). Le filet se déclenche à 255–317 m avec $v_h$ ≈ 8 m/s ; pose à 0,9–2,1 km ; NEES12 ≈ 1e4 contre 5–27 pour P1. Ce n'est **pas** un échec de $\hat\delta$, qui n'est biaisé que de −0,24 % (médiane 1,76 %). C'est une **divergence de la navigation** : l'EKF suppose un biais $b\sim\mathcal N(0, s_b^2)$ avec $s_b$ = 3e-4 m/s² ≈ 31 µg par axe (`mc_final_vert2.py:31`). 300 µg ≈ **10 σ**, 100 µg ≈ 3,3 σ. **Le test mesure le désaccord entre le filtre et la vérité, pas le remède.** **Seuil entre 31 µg (la loi du filtre, qui passe) et 100 µg (qui casse)** | `chk_c1.py` ; lecture de la l. 31 |
| 18 | Sur-poussée | −1 % sans remède : 30/30 (débit = commande) | **E1** (A″, $\delta$ = −2 %, `dmf=1`, débit honnête) : **30/30**, 0 crash, 0 filet, $h_{\min}$ min 33,5 m, $\hat\delta_{\text{final}}$ médiane −2,01 %. Contre A à $\delta$ = 0 (R0, appariées) : $h_{\min}$ −0,3 m [−0,8 ; +0,2], ergols −0,42 kg [−0,72 ; −0,12]. **E2** (−1 %) : **30/30**, ergols −0,43 kg [−0,72 ; −0,14] contre R0. **Poussée vraie > $T_{\max}$** (`tov`, le modèle ne la plafonne pas) dans 5 tirages sur 30, sur 1–2 nœuds, au plus +0,07 % : négligeable, mais à plafonner ou à déclarer (χ10). Les paires E–M10 confondent le remède, `dmf` et $\delta$ : ne pas les présenter comme un effet du remède | `chk_c1.py`, `CHECKS_C1.txt` |
| 2 | Antériorité Açıkmeşe 2011 | introuvable | **Toujours non lu.** Lu en entier : la *NASA Tech Brief* NPO-42754 (mai 2007, ½ page, NTRS 20090041645). Lus : les abstracts NTRS 20060044308 (ACC 2006) et 20080036075 (rapport JPL 2005). Ridderhof §1.1.1 (thèse, p. 5) ne cite le papier que pour l'idée que les marges de commande améliorent la robustesse même en re-résolvant. La thèse de Carson (Caltech, 2008) est bloquée par le proxy (403). Énoncé v2 : §2 | §2 |
| 20 (nouveau) | Plan du confirmatoire | esquissé (v1.5 §4) | `PLAN_CONFIRMATOIRE_A2P_v0.md` : table de $\delta$ pré-tirée et hachée, strates D/B, 5 blocs par priorité, 10 choix χ à trancher. **Piège du code trouvé** : `THF` et `VERT` sont figés à l'import (l. 41, 85), donc un $\delta$ par graine demande un patch qui les recalcule | plan v0 |
| 3e-c | C2 (réserve « actionneur », $\delta_{\text{prior}}$ = 0,8 %) | pas de MC | **partiel**, 2120–2129, 10 paires (Ingénieur) : à 0,8 %, 10/10 contre 10/10 ; C2 − A″ : ergols **+2,14 kg [+1,02 ; +3,26]**, plus du double du majorant déterministe de +0,9 kg ; $h_{\min}$ +1,9 m [−0,7 ; +4,5] ; 1 déclenchement du garde-fou. À $\delta$ = 0 (10 paires) : C2 − A″ = −0,05 kg [−1,68 ; +1,57], $h_{\min}$ −0,2 m. **Tendance : C2 ne passe pas le critère de Q83** | `chk_c1.py` |
| 13 | Repli (b), seuil | 1e-3, arbitraire | **Test 1021 (oracle R4′) à `gbt` = 2e-3 : crash** ($h_{\min}$ −59,4 m, 255,8 kg). Le repli (b) est accepté 2 fois, alors qu'il est refusé à 1e-3, ce qui donne 55,4 m (`T_1021_gbt_AVANT`, identique au 19). **Le seuil 1e-3 n'a qu'une marge de 1,28× sur le seul cas critique connu : il reste fragile.** Garder 1e-3 ; le papier doit dire que (b) est désactivé dès que $\hat\delta$ bouge | `work2/T_1021_*.jsonl` [VÉRIFIÉ : lecture] |
| 17 | hsub sous la surface | défaut connu | `hsub=2` implémenté (patch de l'Ingénieur). Sur 1021 : 55,43 m, identique à `hsub=1`, ce qui était attendu puisque la plongée venait de (b). **Pas de cas où `hsub=2` change quelque chose : son effet n'est pas démontré.** Défaut du patch identique à l'original (graine 2000, P4 et P1 : 516 et 611 feuilles, 0 différence) | `CHK2_*.txt` de l'Ingénieur [VÉRIFIÉ : lecture] |

**Conséquences pour le confirmatoire du 21.**
1. **$e_u$** : on ne peut pas tirer $e_u$ au-delà du $s_b$ de l'EKF sans le dire. Il y a deux choix honnêtes :
   - (a) $e_u$ dans la loi du filtre, et le papier écrit « IMU bias consistent with the filter prior » ;
   - (b) régler $s_b$ sur la classe d'IMU d'ENCORE (Q76), puis tirer $e_u$ selon cette classe.

   Ce que le papier ne peut pas faire : tirer 100 à 300 µg avec un filtre réglé à 31 µg.
2. **Bloc de sur-poussée** : il peut rester bilatéral (χ1 (a)) si E1 et E2 finissent ≥ 29/30.
3. **Ablation** : la phrase « the authority bound min(1−β_j, 1−δ̂)T_max, active only on the last three re-plans, raises the minimum altitude by ≈ 10 m at δ = 2 % (paired, n = 30, exploratory) » est soutenable. **Le confirmatoire garde `dhat=3` avec le SCvx déclenché** (χ2), qui est gratuit en $h_{\min}$ et fait gagner 0,5 kg.

## 2. Énoncé de nouveauté v2 : ce qu'on peut écrire sans avoir lu Açıkmeşe, Carson & Bayard 2011

**Ce qui est sourcé :**
- **Résolvabilité** : la réalisabilité initiale du problème à horizon fini entraîne la réalisabilité aux instants suivants, en horizon fuyant (abstract NTRS 20060044308 ; Tech Brief NPO-42754, lue en entier).
- **Structure** : la commande y est composée :
  - d'une **anticipation**, problème nominal résolu en ligne avec relâchement de la contrainte d'état initial ;
  - d'une **rétroaction conçue hors ligne** à partir d'une **borne** sur l'incertitude.

  La garantie est **déterministe pour toute incertitude dans la borne**, avec une stabilité robuste [SUPPOSÉ : abstracts et Tech Brief seulement, pas de théorème lu].
- **Classe** : la classe « incrementally conic » est celle de l'article IJRNC 21(5), 2011 ; elle est rappelée dans l'abstract d'Automatica 2013 (Carson, Açıkmeşe, Murray, MacMartin) [SUPPOSÉ : abstract].
- **Ridderhof 2021** :
  - §1.1.1 (p. 5) : il range Açıkmeşe 2011 parmi les travaux où les marges de commande améliorent la robustesse en re-résolution ;
  - §2.1 (p. 23) : il présente sa propre marge comme une **garantie probabiliste de résolvabilité** [VÉRIFIÉ : pdftotext, `ridd.txt` l. 720–735 et 1313–1322].

**Comparaison qu'on peut écrire honnêtement**, sans numéro de théorème d'Açıkmeşe :

| | Açıkmeşe et al. (2006/2011), d'après les abstracts | Ridderhof (2021) | P25 + A″ (nous) |
|---|---|---|---|
| Garantie | re-résolvabilité **déterministe**, pour toute incertitude bornée | **probabiliste** (marge sur la commande nominale, rétroaction de covariance) | **condition suffisante évaluée** par saut de navigation : un certificat **conservateur**, jamais faux, qui couvre 72,7–97,5 % des sauts des nœuds 28–38 ; **rien avant le nœud 28** |
| Mécanisme | resserrement des contraintes, rétroaction ancillaire hors ligne | marge de manette dimensionnée par la covariance | réserve $\beta^\star_j$ dimensionnée sur l'écart de navigation ; **pas de loi ancillaire** (c'est la re-planification qui sert de rétroaction) ; étendue au déficit estimé, $\beta_{\text{eff}}=\max(\beta_j,\hat\delta)$ |
| Domaine | systèmes non linéaires incertains « incrementally conic » | descente propulsée linéarisée, bruit gaussien | chaîne SCvx séquentielle, CR3BP + Encelade, EKF dans la boucle |

**Phrase proposée** (anglais, papier) : *"Reserving control authority for future re-plans is the constraint-tightening principle behind the robust resolvability guarantees of Açıkmeşe et al. [2011] and the probabilistic throttle margins of Ridderhof [2021]; we do not claim the principle. Our contribution is a conservative, per-replan feasibility certificate evaluated inside a sequential convex guidance loop with navigation in the loop, its extension to an estimated thrust deficit, and its pre-registered Monte Carlo assessment."*

À ne pas écrire tant que le papier n'est pas lu :
- « unlike Açıkmeşe et al., we handle multiplicative actuator uncertainty » : on ne sait pas si leur classe la couvre ;
- toute comparaison des hypothèses ou du conservatisme.

## 3. Rang des manques (seuls les changements)

- **n° 19 ($e_u$) monte au rang 0 bis.** Sans réglage de $s_b$ ou sans loi de $e_u$ cohérente avec le filtre, le confirmatoire du 21 ne peut pas inclure $e_u$. Coût : ≈ 0 si l'on choisit (a), ½ nuit si l'on choisit (b) (re-réglage de P0 et 30 tirages).
- **n° 3e (ablation)** : **levé** en exploratoire (Q1/Q2). Il reste à le confirmer, éventuellement par un bras `dhat=1` sur 100 graines du 21 si le budget le permet (non recommandé : le bras A apparié est prioritaire).
- **n° 2 (nouveauté)** : texte prêt (§2) ; la lecture d'Açıkmeşe 2011 reste à faire si Aug y a accès (Wiley, ou bibliothèque ISAE-SUPAERO).
