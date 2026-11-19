# Rapport Ingénieur — cycle 2, nuit du 19 nov. 2026 — configuration A′ (δ̂ dans la borne de planification)

Sigles : MC (Monte-Carlo), EKF (filtre de Kalman étendu), SCvx (convexification séquentielle), RTI (itération temps réel, 3 sous-problèmes), CP (Clopper-Pearson), IC (intervalle de confiance), TOF (durée de vol).
Nouveaux symboles : $\hat\delta_0$ (initialisation de $\hat\delta$, option `dh0`) ; $\hat\delta(4)$ ($\hat\delta$ utilisé par la borne à la 1re replanification, nœud 4). $g$ = gain du filtre (`dhg`), comme dans DIM_DHAT.md du Théoricien.

## (1) Résumé
1. A′ (`dhat=2` : borne $(1-\beta_j)(1-\hat\delta)T_{\max}$ + commande $u/(1-\hat\delta)$ + garde-fou, $\hat\delta_0=0$) à δ = 2 % donne **25/30** (critère de l'angle ≥ 25/30 tout juste atteint), mais avec **17 filets, 4 crashs et +14,7 kg** : c'est pire que la compensation seule (`dhat=1`), qui donne **30/30** sur les mêmes graines, avec 2 filets, 0 crash et +4,0 kg [+2,4 ; +5,6].
2. À δ = 0, A′ ne coûte rien : 30/30, **+0,01 kg [−0,20 ; +0,22]** apparié à VERT_iv (critère ≤ +1 kg atteint).
3. Mécanisme : quand $\hat\delta$ arrive après la phase de vol libre (16/30 graines n'ont aucune mesure motorisée avant le nœud 4), garder la réserve β intacte rend la porte inatteignable à TOF fixe ($\nu$ ≈ 0,01–0,15), d'où le filet au nœud 38 (16/16 dans ce groupe, contre 1/14 quand $\hat\delta(4)>0$). C'est le corollaire B du Théoricien, observé.
4. Avec $\hat\delta_0$ = δ (calibration supposée pendant la désorbitation, R4′) : 29/30, 4 filets, +12,5 kg. Mais la trajectoire passe **plus bas** (altitude minimale médiane aux nœuds 12–28 : 1 197 m contre 2 620 m), et la graine 1021 **traverse la surface au nœud 24** (h_min −53,6 m).
5. Conclusion d'ingénieur : la borne « exacte » $(1-\beta_j)(1-\hat\delta)$ est plus sûre au sens de P25 mais pas en pratique à TOF fixe, parce que β* a été dimensionné sans δ. Le remède opérationnel reste `dhat=1` : il dépense la réserve β pour compenser δ. A′ demande de redimensionner β* (ou de libérer le TOF) et d'utiliser un filtre RLS pondéré par $\lVert u\rVert^2$.

## (2) Affirmations
1. Le défaut (`dhat=0`, `guard=0`) est identique à l'original du cycle 1, champ par champ, sur la graine 1000 à δ = 2 % : 40 champs communs, 0 différent hors `cpu` et `t_replan_med_s` ; 14 champs du garde-fou ajoutés. [VÉRIFIÉ : `cmp_default.py` → `CHK_DEFAUT.txt`, comparaison à `cycle1/experimentateur/final/VERT_vii.jsonl` (graine 1000)]
   - Écart déclaré : le contrôle a été fait avant la factorisation de `plan_bound`. Pour `dhat≠2`, `plan_bound` renvoie (1−β, 1, 0), ce qui est équivalent par lecture du code. [VÉRIFIÉ : lecture `work/mc_final_vert2.py`, fonction `plan_bound`] Le contrôle n'a pas été rejoué. [SUPPOSÉ : identique]
2. Le test jouet `test_aprime.py` échoue avant et passe après. Cas : replanification au nœud 32 depuis le nominal, $\beta_{32}$ = 1,6 %, $\hat\delta=\delta$ = 2 %.
   - `dhat=1` : la commande compensée est plafonnée sur 7 nœuds sur 8 ; poussée réelle < planifiée de 0,40 % de $T_{\max}$ ; FAIL.
   - `dhat=2` : 0 nœud plafonné, perte 1e-16 ; PASS.
   - Le même cas montre que $\nu$ passe de 0,009 à 0,019 : la borne exacte rend ce sous-problème moins faisable.
   - [VÉRIFIÉ : `TEST_APRIME_SORTIES.txt`]
3. Depuis l'état d'allumage **nominal**, la porte reste atteignable à TOF fixe avec $(1-\beta)(1-d)T_{\max}$ pour d ≤ 3 % : $\nu$ ≤ 4e-11. Les ergols planifiés valent 216,4 / 218,0 / 223,1 / 232,6 kg pour d = 0 / 1 / 2 / 3 %. [VÉRIFIÉ : `chk_feas.py` → `CHK_FEAS.txt`]
4. Le nominal est à poussée max sur les nœuds 0–2 et 9–39, avec un vol libre (≤ 0,13 $T_{\max}$) sur les nœuds 3–8. [VÉRIFIÉ : `CHK_FEAS.txt`, 1re ligne]
5. R1 (A′, δ = 2 %) : 25/30 au critère principal (CP 90 % bilatéral [0,681 ; 0,932]) ; site vrai 23/30 ; crash 4 ; filet 17/30 ; +14,69 kg [+10,43 ; +18,95] contre VERT_iv. [VÉRIFIÉ : `STATS_APRIME.txt`]
6. [post hoc, déclaré] Dans R1, $\hat\delta(4)=0$ sur 16 graines : 11/16 au principal, 16/16 filets. Sur les 14 autres ($\hat\delta(4)$ entre 0,0066 et 0,027) : 14/14, 1 filet. [VÉRIFIÉ : `STATS_APRIME.txt`, ligne « post hoc »]
   - Qu'aucune mesure ne soit faite avant le nœud 4 vient du seuil d'activation (‖u‖ ≥ 0,05 $T_{\max}$) : le plan d'allumage dispersé n'a pas de nœud poussé avant le nœud 4. [SUPPOSÉ : non tracé nœud par nœud]
7. R2 (A′, δ = 0) : 30/30 ([0,905 ; 1]) ; site vrai 28/30 (mêmes échecs 1000 et 1016 que VERT_iv : biais de carte connu) ; 0 filet ; ν_max médian 4e-9 ; +0,01 kg [−0,20 ; +0,22].
   - $\hat\delta$ final ≤ 0,0011.
   - Mais $\hat\delta(4)$ atteint 0,0099 (graine 1023) : nœuds peu poussés, bruit et biais amplifiés en $1/\lVert u\rVert$. Cela déclenche 2 SCvx de replanification, sans effet sur les ergols.
   - [VÉRIFIÉ : `STATS_APRIME.txt`]
8. R3 (`dhat=1`, δ = 2 %, 30 graines : R3 + R3b) : 30/30 ([0,905 ; 1]) ; site vrai 28/30 ; 0 crash ; 2 filets ; h_min min 10,2 m (juste au-dessus du seuil de 10 m) ; +4,03 kg [+2,43 ; +5,63] contre VERT_iv. Apparié à R1 : −10,66 kg [−15,61 ; −5,71]. [VÉRIFIÉ : `STATS_APRIME.txt`]
9. R4′ (A′ avec $\hat\delta_0$ = 0,02, δ = 2 %) : 29/30 ([0,851 ; 0,998]) ; 1 crash (1021, surface traversée pendant le freinage) ; 4 filets ; +12,48 kg [+9,30 ; +15,65] (+9,23 kg hors filet). [VÉRIFIÉ : `STATS_APRIME.txt`]
10. Dans R4′, les trajectoires passent plus bas : altitude minimale aux nœuds de replanification 12–28, médiane 1 197 m contre 2 620 m pour VERT_iv. Graines 1015 / 1021 / 1027 : 28 / −19 / 148 m, contre 1 503 / 1 785 / 2 483 m. [VÉRIFIÉ : `HMID.txt`]
    - Cause probable : avec moins de poussée et un TOF fixe, l'optimum en ergols fait plonger la trajectoire, et le plancher `hfloor` = 40 m n'est imposé qu'aux nœuds, linéarisé. [SUPPOSÉ]
11. Le garde-fou a refusé 1 plan sur 313 (R1), 1 sur 330 (R2), 1 sur 328 (R3, graine 1015, repli a) et 9 sur 326 (R4′, repli b sur les graines 1015, 1021, 1028). Le ς exécuté maximal est ≤ 4,6e-5 partout. [VÉRIFIÉ : `STATS_APRIME.txt`]
12. Estimation de δ : $\lvert\hat\delta_{\text{final}}-\delta\rvert$ ≤ 0,0012 dans toutes les séries.
    - Il faut 6 à 8 mesures motorisées (médiane) pour rester à moins de 0,002 de δ, et jusqu'à 27.
    - L'écart résiduel est dominé par le biais d'accéléromètre, conformément à DIM_DHAT.md §3 (σ_ε ≈ 8e-4).
    - [VÉRIFIÉ : `STATS_APRIME.txt` ; Théoricien `cycle2/theoricien/DIM_DHAT.md` §3]
13. Le filtre du 1er ordre à gain constant efface l'initialisation : dans R4′, graine 1000, $\hat\delta$ part de 0,02 puis tombe à 0,0006 à la 3e mesure, sur un nœud faiblement poussé. [VÉRIFIÉ : `work/APRIME_R4p.jsonl`, `dh_all`] Une pondération par $\lVert u\rVert^2$ (moindres carrés) éviterait ce défaut. [SUPPOSÉ]

## (3) Résultats (graines 1000–1029, appariées ; n = 30 partout)

| Série | δ | principal | site vrai | crash | filet | h_min min / méd. (m) | v_z contact (min) | ν_max méd. | ergols vs VERT_iv (IC t 90 %) | refus garde-fou |
|---|---|---|---|---|---|---|---|---|---|---|
| VERT_vii (cycle 1, sans remède) | 2 % | 0/30 | – | 30 | – | – | – | 0,40 | – | – |
| VERT_iv (référence) | 0 | 30/30 | 28/30 | 0 | 0 | – | – | – | 0 | – |
| **R1 A′** ($\hat\delta_0$=0) | 2 % | **25/30** | 23/30 | 4 | 17 | 46 / 254 | −3,28 | 0,021 | **+14,7 [+10,4 ; +19,0]** | 1/313 |
| **R2 A′** | 0 | **30/30** | 28/30 | 0 | 0 | 31 / 48,5 | −1,05 | 4e-9 | **+0,01 [−0,20 ; +0,22]** | 1/330 |
| **R3 `dhat=1`** (compensation seule) | 2 % | **30/30** | 28/30 | 0 | 2 | 10,2 / 38,9 | −1,05 | 6e-9 | +4,0 [+2,4 ; +5,6] | 1/328 |
| R4′ A′ $\hat\delta_0$=δ | 2 % | 29/30 | 29/30 | 1 | 4 | −53,6 / 49 | −1,05 | 8e-9 | +12,5 [+9,3 ; +15,7] | 9/326 |

R3 complet (R3 1000–1009 + R3b 1010–1029, fin 04:21) : +2,71 kg [+2,35 ; +3,06] hors filet. Sur ces 30 graines, R1 a 17 filets et R3 en a 2.

Filtre de $\hat\delta$ (justification, avec le dimensionnement du Théoricien, DIM_DHAT.md §2) :
- gain $g$ = 0,5 par nœud de 45 s : 95 % du transitoire en 4,3 nœuds poussés, bruit blanc en régime 2,5e-4 ;
- $\hat\delta_0$ = 0, faute de connaissance a priori (R1, R2), ou δ (R4′, calibration supposée) ;
- bornes [0 ; 0,2], comme au cycle 1, pour garder l'appariement : biais de +2e-4 à δ = 0, effet ≈ 0,05 kg selon le Théoricien, mesuré +0,01 kg ;
- gel en phase terminale ;
- SCvx complet (12 itérations) quand la borne saute de plus de 0,005, au lieu des 3 itérations RTI.

Le RLS $g_k=\max(1/k ; 0{,}3)$ recommandé par le Théoricien n'a pas été implémenté, faute de temps ; le défaut de l'affirmation 13 plaide pour lui, pondéré par $\lVert u\rVert^2$.

Confrontation aux prévisions (PLAN.txt, sha256 initial aac3474f…, amendements 1 et 2 : b688b8a6…, fb68e5f7…) :
- **P1 fausse** en partie : 25/30 est dans l'intervalle [25 ; 30] mais en dessous de 28 ; crash 4 (prévu ≤ 1) ; filet 17 (prévu ≤ 3). Le δ̂ final [0,017 ; 0,023] est vrai pour 30/30 ;
- **P2 fausse** : +14,7 kg au lieu de [+3 ; +6] ;
- **P3 vraie** : 30/30, +0,01 kg ;
- **P4 vraie pour le score, fausse sur le filet** : 30/30 ∈ [24 ; 30] ; filet 2 contre 17 pour R1, donc R1 en a plus, pas R3 (l'opposé de ce que j'avais prévu) ;
- P5 (δ = 3 %) remplacée par P7 : 29/30 ≥ 28/30 vraie ; « aucun filet » faux (4) ; ergols +12,5 hors de [+4 ; +9] ;
- **P6 vraie** pour R1 à R3 (≤ 2), **fausse** pour R4′ (9 refus).

Les prévisions du Théoricien (PREVISIONS_C2.md, (b)) se trompent aussi pour R1 (29/30 et 0 filet prévus) et se vérifient pour R2 (+0,1 kg prévu).

Pertinence pour Encelade :
- **5** pour le constat « borne exacte + réserve dimensionnée sans δ = moins sûr que la compensation » : il touche directement la sous-section P25 du papier ;
- **4** pour le coût nul à δ = 0 ;
- **4** pour la plongée de trajectoire en R4′ (risque terrain réel au pôle Sud, relief non modélisé ici) ;
- **3** pour le filtre.

## (4) Ce qui n'a pas marché, et pourquoi
- **A′ tel que spécifié n'est pas le bon remède à TOF fixe.** La borne $(1-\beta_j)(1-\hat\delta)$ garde toute la réserve β pour la navigation et retire δ de l'autorité. Quand $\hat\delta$ arrive tard (après le vol libre 3–8), le plan devient infaisable et la commande virtuelle ν > 0 jusqu'au filet. La compensation seule (`dhat=1`) consomme β pour couvrir δ, et c'est ce qui la fait marcher, tant que $\beta_j\ge\hat\delta$ (jusqu'au nœud 28).
- **R4′ corrige la faisabilité mais fait plonger la trajectoire**, et le crash 1021 vient d'un passage sous la surface en freinage. Il faut un plancher d'altitude continu (ou plus haut) si l'on réduit l'autorité.
- **Écarts au plan, déclarés et hachés avant les tirages concernés** :
  - amendement 1 (03:48, après 8 tirages R1 vus) : R3 réduit, R4 (δ = 3 %) remplacé par R4′ ;
  - amendement 2 (04:01) : R4′ porté à 30 graines, R3 complété par R3b.
  - La série à δ = 3 % n'a donc **pas** été faite.
  - R3b s'est terminé à 04:21 (30 graines au total).
- Le choix de remplacer δ = 3 % par R4′ a été fait après avoir vu une partie de R1 : il est diagnostique, pas confirmatoire.
- Les SCvx de replanification sur `t[j:]` utilisent le coût et la cible de l'allumage. Le repli (a) du garde-fou en mode SCvx utilise `t` complet : il n'est appelé qu'à j = 0, comme au cycle 1.
- Le temps de convergence est compté en mesures motorisées, pas en nœuds, car l'indice de nœud n'est pas enregistré par mesure.

## (5) Livrables (chemins absolus)
- Patch : /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/aprime.diff. Il est calculé par rapport à `cycle1/experimentateur/final/mc_final_vert2.py` et `cycle1/ingenieur/work/mc_term_TR.py`, et inclut dhat.diff, le portage du garde-fou dans vert2 et A′.
- Scripts : /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/work/mc_final_vert2.py, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/work/mc_term_TR.py, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/work/seq.py, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/work/bstar.json, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/apply_edits.py
- Test : /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/test_aprime.py ; sorties : /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/TEST_APRIME_SORTIES.txt
- Contrôle du défaut : /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/CHK_DEFAUT.txt, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/cmp_default.py, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/work/CHK1000_d0g0.jsonl
- Plan : /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/PLAN.txt, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/SHA_PLAN.txt, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/run_mc.sh, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/run_mc2.sh, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/run_mc3.sh, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/progress.txt
- Résultats : /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/work/APRIME_R1.jsonl, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/work/APRIME_R2.jsonl, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/work/APRIME_R3.jsonl, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/work/APRIME_R3b.jsonl, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/work/APRIME_R4p.jsonl
- Statistiques : /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/STATS_APRIME.txt, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/stats_aprime.py, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/HMID.txt, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/CHK_FEAS.txt, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/ingenieur/chk_feas.py

## (6) Papiers inaccessibles
Aucun : je n'en ai consulté aucun. Les références théoriques sont celles du Théoricien (LEMME_P25_DHAT.md, DIM_DHAT.md).

## (7) Questions pour Aug
1. Pour le papier, faut-il présenter le remède au déficit de poussée comme « compensation de commande + réserve β* partagée » (`dhat=1`, qui marche ici) plutôt que la borne P25 exacte (A′, qui échoue à TOF fixe) ? Ou faut-il redimensionner β* en $\beta_0+\delta_{\text{prior}}$ (proposition C du Théoricien), ce qui coûte ≥ +9 kg ?
2. ENCORE peut-il calibrer la poussée pendant la manœuvre de désorbitation (accéléromètre) ? C'est l'hypothèse de R4′.
3. La plongée de trajectoire de R4′ (−19 m au nœud 24 sur une graine) indique-t-elle qu'il faut un plancher d'altitude continu (contrainte inter-nœuds) dans le papier, même sans déficit ?
