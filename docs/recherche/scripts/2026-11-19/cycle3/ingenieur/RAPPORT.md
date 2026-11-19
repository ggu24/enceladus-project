# Rapport Ingénieur — cycle 3, nuit du 19 nov. 2026 — A″ et les deux défauts du garde-fou

Sigles : MC (Monte-Carlo), EKF (filtre de Kalman étendu), SCvx (convexification séquentielle), RTI (itération temps réel), RLS (moindres carrés récursifs), CP (Clopper-Pearson), IC (intervalle de confiance), TOF (durée de vol).
Nouveaux symboles et options (à reporter dans la table de ROADMAP) :
- `dhat=3` = A″ : borne de planification $\min(1-\beta_j,\,1-\hat\delta)\,T_{\max}$ et commande $u/(1-\hat\delta)$ plafonnée à $T_{\max}$ ;
- `dhf=rls` : filtre de $\hat\delta$ RLS pondéré par $w_k=(\lVert u_k\rVert/u_{\max})^2$, gain $g_k=\max(w_k/\sum_{i\le k}w_i,\;0{,}3\min(1,w_k/0{,}25))$, bornes $[-0{,}05\,;\,0{,}10]$ (DIM_DHAT.md) ;
- `gb=1` : repli (b) conditionné ;
- `hsub=1` : plancher `hfloor` aux sous-nœuds $s\in\{1/4,1/2,3/4\}$ de chaque intervalle dont la référence passe sous `hsubh` = 1,5 km.
Le gain plancher est réduit en proportion de $w_k$ sous 50 % de poussée : c'est mon choix, déclaré, pour que les nœuds peu poussés (seuil d'activation abaissé à 0,01 $u_{\max}$) n'injectent pas leur bruit en $1/\lVert u\rVert$.

## (1) Résumé
1. **A″** (`dhat=3 dhf=rls gb=1 hsub=1`) à δ = 2 % sur les graines 2000–2029 : **30/30 au critère principal** (CP 90 % [0,905 ; 1]), 0 crash, 1 filet. Le critère de l'angle (≥ 29/30 sans crash) est **atteint**. Sur les mêmes graines, `dhat=1` fait **28/30** : les graines 2010 et 2019 arrivent avec h_min = 7,9 et 8,9 m, sous le seuil de 10 m.
2. À δ = 0, A″ coûte **−0,01 kg [−0,10 ; +0,07]**, apparié à la configuration A. Le critère ≤ +1 kg est **atteint**.
3. À δ = 2 %, A″ coûte **+0,46 kg [+0,06 ; +0,86]** de plus que `dhat=1`, mais remonte h_min de +10,4 m en moyenne (29/30 graines). Le filtre RLS converge dès le 1er nœud poussé (médiane), contre le 3e–4e pour le filtre du 1er ordre.
4. Les deux défauts sont corrigés et testés. Le repli (b) conditionné sauve 1021 en R4′ : crash à h = −53,6 m avant, contact à h_min 55,4 m après. Le plancher aux sous-nœuds (`hsub`) ne change presque rien sur ces cas. C'est A″ qui supprime la plongée : altitude aux nœuds 12–28 de 1,4–1,9 km contre −19 / 28 m en R4′.
5. Le défaut est identique à l'original sur la graine 2000 (516 feuilles, 0 différence). A″ à δ = 0,8 % (P5) tourne encore à l'heure du rapport (résultat partiel en (3)).

## (2) Affirmations
1. **Défaut identique à l'original.** Avec `dhat=0` et les nouvelles options coupées, la graine 2000 (δ = 0) du nouveau script reproduit le script du cycle 2 (`cycle2/ingenieur/work/mc_final_vert2.py`, inchangé) : 53 champs, 516 feuilles, **0 différence** hors `cpu` et `t_replan_med_s`, 0 champ ajouté ou manquant. Ce tirage est la 1re ligne de P4, lancée à 04:55:56, **après** la dernière modification des deux scripts (04:38 et 04:44 Paris). [VÉRIFIÉ : `CHK_DEFAUT.txt` (cmp_default.py du cycle 2 + comparaison feuille à feuille) ; `defaut/ORIG_2000.jsonl`, `defaut/NEW_2000.jsonl`]
2. **A″ ne plafonne aucune commande sur le cas jouet.** Cas : nœud 32, $\beta_{32}$ = 1,6 %, $\hat\delta=\delta$ = 2 %.
   - A″ : borne 0,98 ; 0 nœud plafonné ; $\nu$ = 0,0108.
   - A′ : borne 0,9643 ; $\nu$ = 0,0187.
   - `dhat=1` (cycle 2) : 7 nœuds plafonnés sur 8 ; $\nu$ = 0,009.
   - A″ est donc exact (poussée réelle = poussée planifiée) tout en restant presque aussi faisable que `dhat=1`. [VÉRIFIÉ : `tests/toy_dhat3.txt`, `tests/toy_dhat2.txt` ; cycle2 `TEST_APRIME_SORTIES.txt` pour `dhat=1`]
3. **Repli (b) conditionné, graine 1021 en R4′** (`dhat=2 dh0=0.02`, δ = 2 %).
   - Avant : (b) pris aux nœuds 16 et 20, altitude −18,8 m au nœud 24, h_min −53,6 m, crash.
   - Après `gb=1` : (b) refusé au nœud 16, car $\lvert\Delta\hat\delta\rvert$ = 1,28e-3 > 1e-3 (alors que $\nu$ = 9e-12 était bon). (a) prolongé de 10 itérations : échec. Puis (c) : projection d'un nœud.
   - Résultat après : altitude au nœud 24 de 224 m, contact, h_min 55,4 m, principal OK, 236,2 kg.
   - [VÉRIFIÉ : `TESTS_SORTIES.txt` ; `work/T_R4p_gb.jsonl` ; avant : `cycle2/ingenieur/work/APRIME_R4p.jsonl`]
4. **Graine 1015 en R4′.** Avant, elle **passait déjà** : h_min 26,2 m, altitude minimale 28,3 m au nœud 28 (la consigne la disait « crash avant » ; ce n'est vrai que pour 1021).
   - Après `gb=1 hsub=1` : altitude minimale 49,4 m au nœud 28.
   - Avec A″ en oracle : 1 364 m au nœud 28, 225,5 kg contre 238,2 kg.
   - [VÉRIFIÉ : `TESTS_SORTIES.txt`]
5. **A″ supprime la plongée** (oracle `dh0=0.02`, `dhat=3 dhf=rls gb=1 hsub=1`). Altitude minimale aux nœuds 12–28 : 1 896 m (1021) et 1 365 m (1015), contre −19 et 28 m en R4′. Ergols 226,5 et 225,5 kg, contre 273,3 et 238,2 kg. [VÉRIFIÉ : `TESTS_SORTIES.txt`]
   - Interprétation : la plongée de R4′ vient de la borne produit $(1-\beta_j)(1-\hat\delta)$, qui retire δ deux fois à TOF fixe. A″ ne le retire qu'une fois. [SUPPOSÉ : cohérent avec le corollaire B, non démontré ici]
6. **Garde-fou à $T_{\min}$ = 0, graine 1072.**
   - Avec `gb=1 hsub=1` (`dhat=0`) : le même plan est refusé au nœud 4 (ς = 0,274), et le repli (a) le rattrape (ς après = 4e-9). Avant (cycle 1) : même refus, même repli (a).
   - Ergols 222,15 kg contre 222,49 kg ; h_min 47,1 m contre 51,2 m. Ces petits écarts viennent de `hsub`, qui modifie les itérés du solveur [SUPPOSÉ].
   - Avec A″ complet à δ = 0, le refus ne se produit plus (n_bad = 0). Le bruit de $\hat\delta$ change le plan.
   - 1072 échoue au site vrai dans les trois cas (biais de carte, connu).
   - [VÉRIFIÉ : `TESTS_SORTIES.txt`, `work/T_1072_gb_hsub_dhat0.jsonl`, `work/T_1072_A2P_d0.jsonl`, `cycle1/ingenieur/work/TMIN06_T00_1060_1089.jsonl`]
7. **Vectorisation de `hsub` sans effet sur le résultat.** La version vectorisée finale donne sur 1021 le même résultat que la boucle et que la version sans seuil d'altitude : 236,177 kg, h_min 55,43 m. Le temps CPU passe de 52–58 s à 32 s, sur une machine chargée. [VÉRIFIÉ : `work/T_R4p_gb_hsub*.jsonl`]
8. **MC (PLAN.txt, sha256 b136efe1…, écrit avant le 1er tirage), graines 2000–2029, 30 graines par configuration, complet pour P1–P4.**
   - P1 (A″, δ = 2 %) : 30/30, site vrai 28/30, 0 crash, 1 filet (2000), h_min min 24,4 m, ν_max médian 4e-10, aucun plan refusé (0/329).
   - P2 (`dhat=1`, δ = 2 %) : 28/30 [0,805 ; 0,988], site vrai 26/30, 0 crash, 1 filet (2000), h_min min 7,9 m (2010 ; 2019 : 8,9 m ; 2001 : 13,3 m).
   - P3 (A″, δ = 0) : 30/30, 0 filet, h_min min 25,9 m.
   - P4 (A, δ = 0) : 30/30, 0 filet, h_min min 28,9 m.
   - Les échecs au site vrai sont les mêmes graines (2002, 2026) dans les 4 configurations : biais de carte.
   - [VÉRIFIÉ : `STATS_A2P.txt`, sha dans `SHA_RESULTATS.txt`]
9. **Ergols appariés (IC t 90 %).**
   - P1 − P2 : +0,46 kg [+0,06 ; +0,86] (hors filet, n = 29 : +0,58 kg).
   - P3 − P4 : −0,01 kg [−0,10 ; +0,07].
   - [VÉRIFIÉ : `STATS_A2P.txt`]
10. **Estimation de δ.**
    - $\hat\delta$ final : P1 0,02005 en moyenne [0,0191 ; 0,0208] ; P3 7e-5 en moyenne [−0,0009 ; +0,0007] ; 30/30 à moins de 0,002 de δ.
    - Rang médian de convergence ($\lvert\hat\delta-\delta\rvert$ < 0,003 durablement) : 1er nœud poussé avec RLS (P1, P3), contre 3,5e nœud avec le filtre du 1er ordre (P2).
    - [VÉRIFIÉ : `STATS_A2P.txt`]
11. **Où la borne $1-\hat\delta$ mord** (dans P1, c'est-à-dire là où $\beta_j<\hat\delta$) : nœuds 32, 36 et 38 seulement. Un SCvx de replanification se déclenche aux nœuds 4 ou 8 (saut de $\hat\delta$ > 0,005 à la 1re estimation) : 30 fois sur 30 dans P1, 1 fois dans P3. [VÉRIFIÉ : `STATS_A2P.txt`, lignes post hoc]
12. **Repli (b) inutilisé dans le MC.** Aucun plan n'a été refusé dans les 4 × 30 tirages (n_bad = 0 sur 1 318 contrôles). Le repli (b), conditionné ou non, n'a donc pas servi : son effet n'est testé que sur 1021 (affirmation 3). [VÉRIFIÉ : `STATS_A2P.txt`]
13. **La métrique « h_min aux nœuds » n'apporte rien** : elle est égale au h_min continu dans 100 % des tirages, parce que le minimum du freinage est toujours au dernier nœud (la porte). La vérification « entre les nœuds » repose donc sur le h_min continu, qui est la vérité densément échantillonnée (90 points par intervalle, `step_dense`), et sur l'altitude aux nœuds 12–28 : 0/30 sous 200 m dans P1–P4 (médianes 2,6–2,7 km). [VÉRIFIÉ : `STATS_A2P.txt`] C'est un écart de métrique, déclaré et post hoc. Le h_min par intervalle n'est pas journalisé.

## (3) Résultats
- **Critère de l'angle, partie Ingénieur** : A″ fait ≥ 29/30 à 2 % sans crash (**30/30**) et ≤ +1 kg à δ = 0 (**−0,01 kg**) ; les deux défauts sont corrigés avec un test (1021 : crash → contact ; plancher sous-nœuds testé sur 1021 et 1015, effet faible). **Atteint.** Pertinence Encelade : **5**, car c'est la version du remède couverte par P25 avec $\beta_{\rm eff}=\max(\beta_j,\hat\delta_j)$ du Théoricien, et elle tient à δ = 0.
- **Prévisions (PLAN.txt) contre résultats** :
  - P1 ≥ 29/30 : **juste** (30/30).
  - Écart P1 − P2 « +0,5 [−0,5 ; +2] » : **juste** (+0,46 [+0,06 ; +0,86]).
  - P2 30/30 : **faux** (28/30, deux h_min < 10 m).
  - P3 − P4 « +0,1, IC ⊂ [−0,3 ; +0,6] » : **juste** dans l'intervalle (−0,01).
  - $\hat\delta$ final à ±0,002 : **juste** (30/30).
  - h_min min ≥ 10 m : **juste** (24,4 m).
- **Lecture** :
  - A″ dépense la réserve β pour compenser δ, comme `dhat=1`, aux nœuds où $\beta_j\ge\hat\delta$. Il ne la tient (borne $1-\hat\delta$) qu'aux nœuds 32–38, là où `dhat=1` plafonnait la commande. Ce plafonnement (poussée réelle < planifiée) fait arriver `dhat=1` trop bas à la porte (2010, 2019 : contact après 6,5 et 8 s de phase verticale, contre ~ 40 s d'habitude).
  - Le surcoût de A″ (+0,46 kg) est le prix de cette marge.
  - Attention : P1 et P2 diffèrent par la borne ET par le filtre (RLS contre 1er ordre), ET par `gb`/`hsub`. La comparaison n'isole pas l'effet de la borne.
  - [SUPPOSÉ : mécanisme ; les deux échecs P2 sont observés, leur cause n'est pas tracée nœud par nœud]
- **P5 (A″, δ = 0,8 %)**, hors plan principal, « si le temps le permet » : **partiel, 28/30 graines (2000–2027) à 05:27**, les 2 dernières tournent encore.
  - **28/28** au principal (CP 90 % [0,899 ; 1]), 0 crash, 0 filet, h_min min 24,7 m, $\hat\delta$ final 0,0080 en moyenne [0,0071 ; 0,0087].
  - Ergols : +1,06 kg [+0,67 ; +1,45] contre A à δ = 0. Ce chiffre mêle le coût de δ (débit) et celui du remède.
  - [VÉRIFIÉ : `STATS_A2P_P5_partiel_0527.txt`]
- **Pour le confirmatoire** : A″ est prêt (défaut vérifié, patch, tests). Il reste à figer le plan des graines 1100+ et le seuil `hsubh`. Le plan peut aussi retirer `hsub`, qui n'a montré aucun effet utile ici, ce qui le rend plus simple.

## (4) Ce qui n'a pas marché, et pourquoi
- Le premier `hsub` (boucle Python, 3 sous-nœuds sur tous les intervalles) doublait le temps par tirage (52 s contre 27 s), à cause de la construction CVXPY et non du solveur. Je l'ai réécrit avant tout tirage MC : seuil de référence `hsubh` = 1,5 km et contraintes vectorisées. Le résultat est identique sur 1021 (affirmation 7). Le seuil `hsubh` n'était pas écrit dans PLAN.txt : c'est un écart déclaré, antérieur au 1er tirage.
- **Choix pour le plancher entre les nœuds.** J'ai choisi de contraindre des sous-nœuds plutôt que de rejeter ou re-résoudre :
  - c'est linéaire : position d'Hermite cubique en $(x_k,x_{k+1})$, linéarisée comme le plancher existant ;
  - il n'y a aucune boucle de rejet à régler ;
  - c'est exact pour une accélération constante par morceaux à l'ordre de l'interpolation ; c'est [SUPPOSÉ] suffisant à 45 s, et non vérifié contre le plan dense.
  - Ce plancher ne s'est jamais montré déterminant : la plongée de R4′ venait de la borne produit et du repli (b), pas de l'intervalle entre les nœuds.
- Sur 1072, A″ complet ne reproduit pas le refus du garde-fou : le test « toujours déclenché et rattrapé » n'est donc valable qu'avec `dhat=0` (affirmation 6).
- La métrique h_min aux nœuds n'est pas discriminante (affirmation 13).
- Le repli (b) conditionné n'a jamais été sollicité en MC : son gain n'est démontré que sur une graine.
- Le chemin (a) prolongé de `gb=1` (« a2 ») n'a réussi sur aucun cas testé. Sur 1021, c'est la projection (c) qui a servi : elle a été appliquée à 1 nœud, et le tirage a réussi.

## (5) Livrables (chemins absolus)
Dossier : /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/
- Patch : /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/adoublep.diff (git diff, de cycle2/ingenieur/work vers cycle3/ingenieur/work, pour mc_final_vert2.py et mc_term_TR.py)
- Scripts :
  - /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/work/mc_final_vert2.py
  - /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/work/mc_term_TR.py
  - /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/run_mc.sh
  - /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/stats_a2p.py
- Tests :
  - /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/tests/ (run_tests.sh, test_aprime.py, show.py, hmid.py, toy_dhat2.txt, toy_dhat3.txt)
  - /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/TESTS_SORTIES.txt (avant/après)
  - /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/work/T_*.jsonl
- Contrôle du défaut :
  - /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/CHK_DEFAUT.txt
  - /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/defaut/
- Plan :
  - /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/PLAN.txt
  - /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/SHA_PLAN.txt (b136efe13dc09047a3b6da02fbfc8764c35276a65498d6d4dca2565d8e626ab6)
- Résultats (P5 partiel : `STATS_A2P_P5_partiel_0527.txt`) :
  - /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/work/A2P_P1.jsonl … A2P_P5.jsonl
  - /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/STATS_A2P.txt
  - /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/ingenieur/SHA_RESULTATS.txt (P1–P4 figés à 05:19)

## (6) Papiers inaccessibles
Aucun : je n'ai lu aucun papier ce cycle, c'est un travail de code et de calcul.

## (7) Questions pour Aug
1. Pour le confirmatoire, on adopte A″ (`dhat=3 dhf=rls gb=1`) sans `hsub`, qui n'a montré aucun effet utile ? Ou avec `hsub`, par prudence, au prix d'un temps de calcul plus long (non mesuré proprement : 32 s contre 27 s sur 1021, machine chargée) ?
2. `dhat=1` passe à 28/30 sur 2000–2029 alors qu'il faisait 30/30 sur 1000–1029 : on le retire du papier comme remède ou on le garde comme ligne de base ?
3. Le gain plancher réduit sous 50 % de poussée ($0{,}3\min(1,w/0{,}25)$) est mon choix. Faut-il le soumettre au Théoricien pour P25, puisque la borne de σ_ε change ?
