# Rapport Reviewer / expérimentateur — nuit du 16 nov. 2026, cycle 1 (faisabilité : V1 + biais de carte, 2e orbite)

Dossier : `/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle1/reviewer/` (noté `R/`). Repo non modifié. Commandes exactes : `R/CMDS.txt` (= `R/run.sh`, lancé depuis la racine du repo, `nice -n 10`, un seul MC à la fois).

Sigles : MC (Monte Carlo), EKF (filtre de Kalman étendu), TRN (Terrain-Relative Navigation), NRHO (Near-Rectilinear Halo Orbit), RTI (Real-Time Iteration), IAU (repère cartographique de l'Union astronomique internationale). $r_h$ = écart horizontal au contact ; $b$ = biais de carte ; $h_{\min}$ = hauteur vraie minimale pendant le freinage ; $\nu$ = commande virtuelle.

## (1) Résumé en 5 lignes

1. **V1 + biais de carte (40 m horiz., 60 m vert.), NRHO L2, graines 40–119 (n = 80)** : succès au site vrai **73/80 = 91,2 % [Wilson 83,0 ; 95,7]** ; succès dans le repère de la carte **80/80 = 100 % [95,4 ; 100]**. Les 7 échecs sont tous `rh` (posé à 102–129 m du site vrai, à 2–43 m du site de la carte).
2. **Contrôle apparié sans biais (mêmes graines 40–98, n = 59)** : 59/59 [93,9 ; 100] ; le biais fait perdre 6 cas, n'en fait gagner aucun (McNemar exact p = 0,031). Il ne touche ni le guidage ($r_h$ carte avec biais − $r_h$ sans biais : médiane −0,04 m) ni les ergols (+0,32 kg).
3. **Le critère du cycle (≥ 95 % au site vrai, Wilson ≥ 88 %) est inatteignable par construction avec σ_carte = 40 m** : biais seul → 95,6 % ; biais + erreur GNC mesurée → **93,0 %** prédit (91,2 % observé). Il faut σ_carte ≲ 30 m (98,6 %) ou écrire le critère dans le repère de la carte. Dans ce repère, le critère est atteint (borne de Wilson 95,4 %).
4. **2e orbite (NRHO L1, graines 40–59, n = 20)** : 18/20 au site vrai [69,9 ; 97,2], 20/20 dans le repère de la carte [83,9 ; 100]. Les deux échecs sont les mêmes graines (42, 57) que sur L2 (gros biais) ; appariement L1/L2 : 0/0. **Mais L1 et L2 sont deux NRHO quasi symétriques** (Δv de désorbitation 6,50 contre 6,58 m/s) : ce test n'est pas « une orbite différente » aux yeux d'un relecteur. Halo P3 L1 et Butterfly ne sont pas testées (cf. §4).
5. **Nouveau signal de sûreté, indépendant de la carte** : sur les graines 40+, V1 passe à **3,3 m** (sans biais) et **0,87 m** (avec biais) du sol pendant le freinage, contre ≥ 18 m sur les graines 0–39 d'hier. Ce n'est pas compté comme échec (critère : $h_{\min}$ > 0). Un relecteur le verra.

## (2) Affirmations numérotées

1. [VÉRIFIÉ : `R/stats_V1map_L2.txt`, sortie de `stats_map.py`] V1/L2 avec biais, n = 80 : 73/80 au vrai, 80/80 carte. $r_h$ vrai médiane / p95 / max = 55,5 / 107,7 / 129,2 m ; $r_h$ carte 20,4 / 40,8 / 44,0 m. Ergols 220,8 / 225,6 / 230,7 kg. $\nu$ > 1e-3 : {36 : 17, 38 : 3} replanifications. $|v_z|$ max 1,31 m/s, $v_h$ max 0,43 m/s.
2. [VÉRIFIÉ : même sortie] Les 7 échecs ont $\lVert b_h\rVert$ = 131,6 / 83,4 / 122,1 / 112,4 / 98,6 / 82,9 / 90,4 m et $r_h$ carte = 2,4 à 43,0 m. Le guidage pose bien sur le site de la carte ; c'est la carte qui est fausse.
3. [VÉRIFIÉ : `R/stats_pair_nomap.txt`] Contrôle sans biais (graines 40–98, n = 59, arrêté à 03:00 faute de temps) : 59/59. Contre le cas avec biais : perd 6, gagne 0 ; p = 0,031. $r_h$ 19,6 / 41,6 / 54,6 m.
4. [VÉRIFIÉ : calcul MC à 2·10⁵ tirages, commande dans l'historique, résultat cité au §1] Prédiction du succès au vrai : biais gaussien de 40 m par axe + erreur GNC tirée de la loi empirique de $r_h$ carte. On obtient 0,930, et 0,956 pour le biais seul ($1-e^{-100^2/(2\cdot40^2)}$ = 0,956). Avec σ = 30 m : 0,986 ; avec σ = 20 m : 0,9996. Observé : 0,912 [0,830 ; 0,957], compatible.
5. [VÉRIFIÉ : `R/stats_V1map_L1.txt`] V1/L1 avec biais, n = 20 : 18/20 et 20/20 ; $r_h$ carte 21,7 / 31,9 / 33,7 m ; $h_{\min}$ min 18,0 m ; $\nu$ > 1e-3 : {36 : 2}. Les graines (dispersion, navigation, carte) sont indexées par $i$ seul : L1 et L2 sont donc appariés. 0 gagné, 0 perdu ; ergols L2 − L1 = −0,65 kg en médiane.
6. [VÉRIFIÉ : `nominal_NRHO_L1.pkl` / `_L2.pkl`, comparés à `scripts/2026-11-13/cycle4/theoricien/o9_L1_res.jsonl` (ligne S1, hp = 2)] Le nominal L1 est régénéré par `mc_term_TR.nominal()` avec `orb="NRHO L1"`. Δv de désorbitation 6,503 m/s (o9 : 6,503) ; L2 : 6,584 m/s (o9 : 6,584). Régénération reproduite exactement.
7. [VÉRIFIÉ : sorties ci-dessus] $h_{\min}$ pendant le freinage, sur les graines 40+ :
   - sans biais : 3,25 m (graine 98) et 4,62 m (graine 66) ;
   - avec biais : 0,87 m (graine 40), 5,3 m (109), 7,2 m (66) et 7,4 m (98) ;
   - hier (graines 0–39, `scripts/2026-11-15/cycle3/reviewer/V1.jsonl`) : minimum 17,97 m.

   Dans ces cas, $t_{\text{term}}$ ≈ $h_{\min}$ / (1 m/s) : la porte « 50 m » estimée est atteinte quelques mètres au-dessus du sol vrai. La même graine 40 donne 52 m sur L1. Ce n'est donc pas systématique.
8. **[RÉFUTÉ par la suite, voir `CRITIQUE.md` §0 : l'erreur verticale à la porte reste ≤ 7 m ; 5 des 6 cas à $h_{\min}$ < 10 m ont $\nu_{36/38}$ > 1e-3, donc la cause est P25, et $\beta^\star$ remonte $h_{\min}$ sur les graines 40, 66 et 98.]** Hypothèse initiale : le mécanisme de l'affirmation 7 est une erreur verticale de navigation à la porte (EKF à 45 s, altimètre $\sigma$ = 1 m + 1 % $h$), et le plancher de 40 m n'est imposé que sur l'**estimé**. Le biais vertical de carte (60 m) aggrave sans doute le phénomène via la TRN, qui pèse autant que l'altimètre vers 2 km et plus au-dessus. Mais la corrélation $h_{\min}$–$b_z$ (+0,49) a un signe que je n'ai pas eu le temps d'expliquer. Je n'ai pas tracé l'erreur verticale seule.
9. [VÉRIFIÉ : `R/mc_ekf.py` l. 27–32, 69, 85–86, 179–181] Implémentation du biais de carte :
   - $b = \sigma_h P_h z_{1:3} + \sigma_z z_4\,\hat u$, où $P_h = I - \hat u \hat u^\top$ et $\hat u$ est la verticale du site ;
   - $b$ est constant par graine et tiré d'un flux séparé (`default_rng(9000000+1000·seed+i)`). Les autres flux sont donc identiques, et l'appariement avec smap = 0 est exact ;
   - il s'ajoute à la mesure TRN seule : coordonnée carte = vraie + $b$. L'altimètre reste non biaisé, et le site visé est l'origine de la carte.
   - $r_h$ carte $=\lVert P_h(r+b)\rVert$.

   Le biais n'est **pas** estimé par l'EKF. Le Théoricien l'avait aussi dans son KF (`scripts/2026-11-15/cycle2/theoricien/mc_kf.py` l. 172, 187, 229), en 3D isotrope, pas dans l'EKF du Reviewer.

## (3) Résultats (pertinence Encelade : 5/5 pour le biais de carte, qui est le vrai facteur limitant de la précision au pôle Sud ; 3/5 pour L1, trop proche de L2)

| Cas (V1 = porte molle br = 30 m, bv = 0,5 m/s, $w_g$ = 0,1, $k_p$ = 0 ; E_orb : EKF 45 s, TRN dès 30 km, ptrn 0,5 %) | n | Succès site vrai | Wilson 95 % | Succès repère carte | Wilson 95 % | Apparié | $r_h$ vrai méd/p95/max (m) | $r_h$ carte méd/p95/max (m) | Ergols méd/p95/max (kg) | $h_{\min}$ min (m) |
|---|---|---|---|---|---|---|---|---|---|---|
| L2, biais 40/60 m, graines 40–119 | 80 | 73 (91,2 %) | [83,0 ; 95,7] | 80 (100 %) | [95,4 ; 100] | −6/+0 contre le contrôle (p = 0,031) | 55,5 / 107,7 / 129,2 | 20,4 / 40,8 / 44,0 | 220,8 / 225,6 / 230,7 | 0,87 |
| L2, sans biais (contrôle), graines 40–98 | 59 | 59 (100 %) | [93,9 ; 100] | 59 | [93,9 ; 100] | — | 19,6 / 41,6 / 54,6 | identique | 220,4 / 225,3 / 229,3 | 3,25 |
| **L1**, biais 40/60 m, graines 40–59 | 20 | 18 (90 %) | [69,9 ; 97,2] | 20 (100 %) | [83,9 ; 100] | 0/0 contre L2 | 61,5 / 107,2 / 138,4 | 21,7 / 31,9 / 33,7 | 220,9 / 223,2 / 226,5 | 18,0 |
| Rappel V1 d'hier, L2, sans biais, graines 0–39 | 40 | 40 | [91,2 ; 100] | — | — | — | 13,8 / 37,8 / 46,2 | — | 220,8 / 223,3 / 223,5 | 17,97 |

**Verdict sur le critère de l'angle.**
- « V1 ≥ 95 % sur ≥ 80 graines avec biais 40 m, Wilson ≥ 88 % » : **non atteint au site vrai** (91,2 %, borne 83,0 %), **atteint dans le repère de la carte** (100 %, borne 95,4 %). L'échec au site vrai est imposé par la carte, non par le guidage.
- « 2e orbite ≥ 20 tirages » : atteint (L1, 20 tirages), avec la réserve de l'affirmation 5 et du §1, point 4.

## (4) Ce qui n'a pas marché et pourquoi

- Le contrôle sans biais s'est arrêté à 59/80 graines (heure limite). L'appariement porte donc sur 59 graines.
- Halo P3 L1 et Butterfly ne sont pas testées. Pour les tester, il faut :
  1. **remplacer `tmax = 9·3600` par une borne adaptée** dans `A.time_to_periapsis(x0, 9*3600)` (`R/mc_term_TR.py` l. 36). P3 a une période adimensionnée de 6,86 (`simulation/boone.py` l. 12), soit ~36 h [SUPPOSÉ : conversion avec $n_{\text{Enc}}$], contre 2,29 pour les NRHO. Le premier minimum de distance trouvé dans 9 h n'est pas forcément le périapse ;
  2. vérifier que l'arc passe au-dessus du pôle **Sud** : $z_0$ > 0 pour P3 et Butterfly, contre $z_0$ < 0 pour les NRHO (`boone.py` l. 10–13) ;
  3. re-régler $t_{\text{lead}}$ et $h_p$ (960 s / 2 km sont réglés pour la NRHO L2), puis vérifier la faisabilité du nominal (`brake`, 60 itérations).

  Le 13 nov., un SCvx joint a été mené à bien sur P3 (`scripts/2026-11-13/cycle4/theoricien/joint_P3.log` : 216,54 kg, 200 itérations), et un balayage `scan_p3.py` existe. Il faut donc ~1 h de mise au point avant de lancer le MC. La modification est triviale côté code : `orb=` existe déjà dans ma copie.
- Je n'ai pas isolé l'erreur verticale de navigation à la porte (affirmation 8) : il faudrait tracer $e_z$ par nœud. Le mécanisme reste [SUPPOSÉ].

## (5) Livrables (`R/` = `/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle1/reviewer/`)

- `R/mc_ekf.py` : copie d'hier, plus les options `smap`, `smapz` (biais de carte, m) et les sorties `bmap_h_m`, `bmap_z_m`, `rh_map_m`, `orb`.
- `R/mc_term_TR.py` : copie d'hier, plus l'option `orb=` (orbite de Boone) et un nominal par orbite (`nominal_<orb>.pkl`, régénéré automatiquement s'il est absent).
- `R/stats_map.py` : deux critères, Wilson, appariement McNemar.
- Résultats : `R/V1map_L2.jsonl` (80), `R/V1map_L1.jsonl` (20), `R/V1nomap_L2.jsonl` (59) ; `R/stats_V1map_L2.txt`, `R/stats_V1map_L1.txt`, `R/stats_pair_nomap.txt` ; nominaux `R/nominal_NRHO_L1.pkl`, `R/nominal_NRHO_L2.pkl`.
- `R/CMDS.txt` (= `R/run.sh`) ; logs `R/log_L2.txt`, `R/log_L1.txt`, `R/log_L2nomap.txt`.

## (6) Avocat du diable : ce qu'un relecteur JGCD attaquerait encore (par gravité)

**Candidat n° 1 (chaîne convexe + V1)**
1. **Sûreté non démontrée près du sol** : $h_{\min}$ = 0,87 m et 3,25 m pendant le freinage (affirmation 7). Le plancher de 40 m n'est garanti que sur l'estimé. Un relecteur demandera une contrainte de chance sur le plancher (marge $k\sigma_z$), ou un critère de succès $h_{\min}$ > marge. Avec un critère $h_{\min}$ > 10 m, V1/L2 avec biais perdrait 4/80 cas de plus. C'est le point le plus grave, parce qu'il touche la sécurité et non la précision.
2. **Critère de succès** : au site vrai, 91 % à σ_carte = 40 m, et le guidage n'y peut rien. Il faut assumer le repère de la carte (comme Mars 2020, restrepo2022lunamaps, Veille B d'hier) et publier les deux critères. Sinon « 100 % » paraîtra trompeur.
3. **Taille du MC** : n = 80 donne une borne de Wilson de 95,4 % au mieux. Les standards (orphee2023glass, Hanson & Beard 2012 d'après la Veille B) demandent 300 à 2000 tirages (Q41).
4. **« 4 orbites »** : L1 et L2 sont presque des miroirs. Sans P3 et Butterfly, l'étiquette « depuis les orbites de Boone » est surestimée.
5. **Navigation encore idéalisée** :
   - biais de carte non estimé mais non corrélé au relief ;
   - TRN = mesure de position directe sans appariements ratés ;
   - altimètre sans relief ;
   - EKF à 45 s sans source ;
   - attitude absente (3-DoF) ;
   - pas de bruit d'exécution de poussée ;
   - dispersion posée à l'allumage.
6. **Loi verticale ad hoc** ($k_p$ = 0) : pas de divert LCvx, ni de comparaison avec une loi publiée.
7. **Pas de référence IPOPT, pas de L4** (masse et T/W de la mission ESA).

**P25 (lemme de faisabilité)**
1. **Le lemme est très conservateur** : 5/739 replanifications garanties sur E_orb (`scripts/2026-11-15/cycle3/theoricien/lemme_P25.md`, « Remarques »). Un relecteur dira qu'il n'explique pas les 99 % de replanifications faisables.
2. **L'étape de Grönwall n'est qu'esquissée** (même fichier, étape 4). Une preuve incomplète en JGCD est rédhibitoire.
3. **Sauts gaussiens non bornés** : le lemme n'a qu'une version probabiliste (L3). Il n'y a pas de garantie de faisabilité récursive en boucle fermée.
4. **Antériorité** : le mécanisme est publié (jung2024rlvmpg, ROADMAP). La nouveauté se réduit à la constante, et à la règle « marge = Δβ entre replanifications ».
5. **Profil $\beta(t)$ optimisé non testé** contre V1 : c'est fait par le Théoricien ce cycle (`l4_alloc.py` vu dans `ps`), mais je n'en ai pas le résultat. Ce soir, $\nu$ > 1e-3 au nœud 36 reste fréquent (17/80 avec biais, 14/59 sans) et il est absorbé par la boîte. La boîte, et non le lemme, porte donc la faisabilité.
6. **Le nœud 38 n'est couvert par aucun Δβ réaliste** (9,6 % requis, RAPPORT d'hier, affirmation 6). Le lemme ne s'applique qu'avec la porte molle, qui n'a pas de garantie propre.

## (7) Papiers inaccessibles

Aucun papier lu ce cycle (rôle expérimental). Le proxy a refusé plusieurs domaines pendant la nuit (www.cs.columbia.edu, core.ac.uk, real.mtak.hu…, connexions d'un autre agent). Ces refus sont signalés pour la Veille.

## (8) Questions pour Aug

1. Critère principal dans le repère de la carte (V1 : 100 %, borne 95,4 %) et critère secondaire au site vrai (91 % à σ_carte = 40 m) : d'accord pour l'écrire ainsi ? Sinon, quel σ_carte supposer pour L4 (à demander à Tomohiro, Q39) ?
2. Faut-il ajouter une marge de plancher au critère de succès ($h_{\min}$ > 10 m par exemple) ? Elle ferait apparaître des échecs aujourd'hui masqués (affirmation 7).
3. Halo P3 L1 et Butterfly : avez-vous des $t_{\text{lead}}$ et $h_p$ de référence chez Boone pour ces orbites, ou bien les régler nous-mêmes ?
