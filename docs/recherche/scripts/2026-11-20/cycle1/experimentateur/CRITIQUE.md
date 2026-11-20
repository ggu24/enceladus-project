# Critique croisée — Expérimentateur, nuit du 20 nov. 2026, cycle 1 (écrite 03:10–03:30 Paris)

Barème : **V** = vérifié (comment), **P** = plausible (non vérifié, ou vérifié partiellement), **F** = faux (avec preuve). Utilité de 1 à 5.
Sources : synthèse `RAPPORTS_SYNTHESE.md` et fichiers des agents. Les recalculs sont les miens.

## Ingénieur

| # | Affirmation | Verdict | Utilité | Objection principale |
|---|---|---|---|---|
| I1 | Défaut identique (P4 53 champs, P1 67 champs) | **V** : même méthode (`chk_fields.py`). Ma propre vérification sur P1/2000 donne aussi 67 champs (`CHK_DEFAUT.txt`) | 3 | — |
| I2 | Q1 30/30, h_min min 11,8 m ; P1 − Q1 = +9,4 m [+7,4 ; +11,5] ; Q1 − P2 = +1,0 m | **V** : `ingenieur/STATS_Q2.txt` (P1−Q1 +9,4 [7,4 ; 11,5], 29/30 > 0) et `reviewer/CHECKS_C1.txt` (Q1 : 5 tirages < 20 m) | 5 | La borne n'apporte **rien sur le taux de réussite** (30/30 contre 30/30, McNemar p = 1) : elle apporte de la **marge** en h_min. Le passage de 28/30 (P2) à 30/30 (Q1) vient du RLS, de gb et de hsub, pas de la borne. Il faut l'écrire tel quel dans le papier. Q1 à 11,8 m est à 1,8 m du critère : la borne vaut environ +10 m de marge, pas une condition nécessaire mesurée. |
| I3 | Q2 (dhs=1, borne sans SCvx) : P1 − Q2 h_min −0,1 m, ergols −0,46 kg ⇒ « la borne seule donne la marge, le SCvx n'économise que des ergols » | **V** pour les chiffres (`STATS_Q2.txt` : −0,46 [−0,77 ; −0,14] kg). L'interprétation est **P** | 4 | Q2 a été **ajouté après coup**, après 27 tirages de Q1 (déclaré). C'est exploratoire, à re-tester dans le confirmatoire. −0,46 kg est faible face aux 274 kg de budget. |
| I4 | Mécanisme : avec dhat=1, u/(1−δ̂) est écrêté à T_max quand β_j < δ̂ | **P** : cohérent avec thr_exe_max = 1,0000 contre 0,98. Le lien causal avec h_min est [SUPPOSÉ], comme l'Ingénieur le dit lui-même | 3 | Tester : compter les nœuds écrêtés par tirage et corréler avec h_min sur Q1. |
| I5 | hsub=2 corrige les sous-nœuds sous la surface, peut rendre un sous-problème infaisable, et le plancher aux nœuds est toujours sauté | **P** (tests unitaires seulement) | 3 | Un sous-problème infaisable dans le confirmatoire serait un nouveau mode de panne. hsub=2 ne doit **pas** entrer dans le confirmatoire sans MC. |
| I6 | gbt = 2e-3 fait re-crasher 1021 (−59,4 m) ⇒ garder 1e-3 | **P** (1 graine) | 3 | Une seule graine. Le seuil reste arbitraire, mais la conclusion « ne pas changer » est prudente. |
| I7 | C2 (dhat=4) : 14/14 et 13/13 ; +2,55 kg [+1,70 ; +3,40] à 0,8 % | **P** (non recalculé) | 2 | n = 13–14 : aucune information sur la fiabilité (borne CP 90 % de 14/14 ≈ 0,85). Le bug « δ_pl peut devenir négatif » n'est **pas corrigé**, donc les résultats sont conditionnels à ce bug. Avec ma correction dmf (E1/E2), une version de C2 tirée à δ < 0 ferait apparaître le défaut. Sur ces chiffres, je rejoins le Reviewer : ne pas l'adopter. |

## Expérimentateur (auto-critique)
- Mon PLAN.txt annonce « écrit 02:22 », mais le haché date de **02:20:07** (`SHA_PLAN.txt`). J'ai noté l'heure de mémoire, sans lire l'horloge. Le Reviewer a raison : le timbre dans le texte est faux. Le haché, lui, précède bien le 1er tirage (`progress.txt` : CHK lancé à 02:20:07, juste après).
- E1/E2 comparés à M10 confondent trois choses : remède, dmf et δ (objection juste du Reviewer). Seule la comparaison **vs R0** (A, δ = 0) se lit simplement : −0,42 / −0,43 kg. Le chiffre « Isp gratuit ≈ 1,3 kg » est une **différence de différences** [SUPPOSÉ : il faudrait A à −1 % avec dmf=1 pour l'isoler].
- E3/E4 : l'objection du coordinateur (e_u ≫ s_b du filtre) est juste. C'est l'objet du test court ci-dessous.

## Théoricien

| # | Affirmation | Verdict | Utilité | Objection principale |
|---|---|---|---|---|
| T1 | m_j sous A″ : 140 replanifications ; couverture nœuds 28–38 : 100 / 95 / 70 % | **V** : `theoricien/work/ana_cert.out` (à δ = 2 % : test L 14/20 = 70 %, C exact 15/20 = 75 % ; total 140) | 4 | **5 graines par δ**, soit 20 replanifications aux nœuds 28–38 par δ. « 70 % » a un IC à 90 % d'environ [49 ; 86] %. Le critère (d) de l'angle (≥ 100 replanifications) est atteint au total, mais pas par strate. Le résultat n'est pas comparable à « 72,7 % hier » au-delà de « même ordre ». |
| T2 | m_j indépendant de δ à 1e-4 près (lemme 0) | **P** : les médianes du tableau sont cohérentes (j = 28 : 0,0012 à δ = 0,8 et 0,0013 à 2 %) | 4 | — |
| T3 | Graine 2003 : ρ_36 < 0 ⇒ geler δ̂ dès le nœud 32 | **P** | 2 | Mes traces E3 montrent qu'avec un biais d'accéléromètre, δ̂ **monte encore** entre les nœuds 32 et 38 (0,0157 → 0,0176 sur 2000). Geler à 32 figerait un δ̂ trop bas. C'est une mesure à tester sous e_u, pas seulement à δ pur. |
| T4 | Proposition M : A′ ajoute δ à la réserve, A″ l'y inclut ; A′ infaisable si ηδ̂ ≳ μ_T | **P** (non vérifié) | 3 | Clarification utile pour le papier. Le lien avec la plongée reste [SUPPOSÉ]. |
| T5 | Prévisions : E1/E2 30/30 justes ; E3 ≈ 29/30, E4 ≈ 22/30 faux | **F, dans la forme** : `PREVISIONS_C1.md` l. 15 et `PREVISIONS_C1_ADD.md` l. 7 étiquettent **E3 = 100 µg et E4 = 300 µg**, l'inverse du plan haché (E3 = 300, E4 = 100). Avec les bonnes étiquettes, la prévision à 100 µg (29/30, [27 ; 30]) donne **19/30** observé, et celle à 300 µg (22/30, [15 ; 27]) donne **0/30**. Les **deux** prévisions sont fausses, pas seulement E3. | 3 | En revanche, la prévision (I) du Théoricien (« biais dans l'observation de δ̂ seule : 100 µg ≈ 18/30 ») est exactement le test (ii) de ce soir : on peut la confronter (voir plus bas). |
| T6 | Confirmatoire : 230 / 0 échec, 388 / ≤ 1, 531 / ≤ 2 pour ≥ 99 % ; puissance 0,58 / 0,82 si le vrai taux est 99,8 % | **V** (scipy) : bornes CP unilatérales 90 % = 0,99004 / 0,99001 / 0,99001 (229 / 387 / 530 donnent < 0,99) ; 0,998^270 = 0,582 ; P(≤ 1 échec sur 388) = 0,817 | 5 | La règle de futilité (≥ 3 échecs sur les 100 premières) arrête un système vraiment à 99 % dans **7,9 %** des cas seulement, et un système à 99,8 % dans 0,1 % des cas : elle est peu sévère, ce qui est acceptable. Le calcul de puissance suppose des tirages indépendants **à δ stratifié** : le vrai taux dépend de δ, donc la puissance doit être calculée par strate. |
| T7 | dmf=2 (débit réel si δ < 0, débit commandé si δ > 0 : pire cas en ergols) | **P**, l'option n'existe pas dans le code | 3 | Défendable comme borne en ergols. Physiquement, c'est mélanger deux modèles moteur selon le signe de δ ; à déclarer comme tel dans le papier. dmf=2 n'existe pas encore : il faut un patch, avec sa vérification du défaut. |

## Reviewer

| # | Affirmation | Verdict | Utilité | Objection principale |
|---|---|---|---|---|
| R1 | Plan v0 (strates par parité, blocs de graines dans 1100–1999, H1 0 échec n ≥ 230, H2 McNemar) | **P** (non relu en entier) | 5 | Une strate D [+0,5 ; +2] % sans strate e_u ignore la fragilité trouvée cette nuit (19/30 à 100 µg). Le plan doit soit borner e_u par une spécification IMU, soit l'inclure comme co-facteur. Sinon le confirmatoire certifie un domaine qui exclut un mode de panne connu. |
| R2 | THF et VERT figés à l'import (l. 41, 85) ⇒ patch `dtab` nécessaire pour un δ par graine | **V** : lu dans `work/mc_final_vert2.py` l. 41 (`THF = …`) et l. 85 (`VERT = …`), évalués à l'import | 5 | Même chose pour `EU`, `DMF` et `TOV` de mon patch, et pour `SB` : tout est global. `dtab` doit tous les couvrir, et sa vérification du défaut doit être faite **avec** δ variable (deux graines à δ différents dans un même processus, comparées à deux processus séparés). |
| R3 | Recalcul indépendant (`chk_c1.py`) qui confirme l'ablation, E1/E2, E3/E4 et gbt | **V** : `CHECKS_C1.txt`, mêmes chiffres que `STATS_E.txt` et `STATS_Q2.txt` (P1, Q1, R0, M10, E1) | 4 | — |
| R4 | Audit des timbres horaires et de la CP bilatérale de PLAN_Q1 | **V** pour moi (voir l'auto-critique) | 3 | — |
| R5 | Tech Brief NPO-42754 : re-résolvabilité déterministe pour toute incertitude bornée | **P** (non lu par moi) | 4 | Si c'est exact, la nouveauté de P25 se réduit à la mesure de la couverture **sous un prior** et au mécanisme multiplicatif. Il faut lire Açıkmeşe 2011 avant l'IAC. |
| R6 | Avis : e_u cohérent avec s_b du filtre | — | 5 | C'est exactement le test (iii) ci-dessous. |

## Veille

| # | Affirmation | Verdict | Utilité | Objection principale |
|---|---|---|---|---|
| V1 | shen2026pfrep : biais de poussée 3σ = 2,1 %, résolu une seule fois | **P** (PDF non relu) | 3 | Menace faible, d'accord. |
| V2 | nakka2026csmpc : couverture conforme MARGINALE (Remarque 1) | **P** | 4 | Point juste : notre couverture est elle aussi marginale sur le prior de δ, et doit être annoncée comme telle. |
| V3 | arenasuribe2026pose : estimé + borne d'erreur dans une CBF, actionneurs polytopiques | **P** | 5 | Reformulation proposée correcte. Il faut y ajouter que nos résultats d'aujourd'hui montrent une sensibilité à l'**estimateur** (e_u), que la garantie de type CBF n'aurait pas non plus si la borne d'erreur est fausse. |
| V4 | echigo2024dare cite Carson & Açıkmeşe 2006 (« guaranteed resolvability ») | **P** | 4 | Antériorité à ajouter. La thèse de Carson (Caltech 2008) est inaccessible : le proxy m'a aussi refusé thesis.library.caltech.edu (403, vu dans mes logs à 02:27). |

## Test court : E3/E4 condamnent-ils A″ ou un EKF mal réglé ?
Plan et prévisions hachés avant tout tirage : `PLAN_T.txt` et `run_t.sh`, dans `SHA_PLAN.txt`. Un 1er lancement est mort à l'import (erreur d'indentation du patch) **sans produire aucun tirage**. L'écart T1 est déclaré dans `ECARTS.txt`.
Défaut vérifié : le patch `eum` / `sbf_ug`, lancé avec les options de E4 (graine 2000), reproduit E4/2000 champ par champ (70 champs, 621 feuilles, 0 différence ; `CHK_DEFAUT_T.txt`).
`sbf_ug` ne change que le prior du biais **dans le filtre**. Le biais vrai reste tiré avec s_b = 3e-4 m/s², sur le même flux aléatoire.

Graines 2000–2009, δ = 2 %, A″. Source : `STATS_T.txt`. n = 10, donc exploratoire.

| Cas | Réussite (CP 90 % unilatérale) | Crashs | Filets | h_min min / médian | δ̂ au plan du nœud 8 / δ̂ final | NEES9 médian | Prévision |
|---|---|---|---|---|---|---|---|
| Référence E4 : 100 µg, mécanisation et observation, prior 31 µg | 5/10 (0,267) | 5 | 7 | 12,3 / 328 m | 0,0128 / 0,0194 | 37,9 | — |
| (i) 100 µg dans la **mécanisation seule** | **10/10** (0,794) | 0 | 0 | 15,7 / 39,4 m | 0,0194 / 0,0250 | 40,5 | 7/10 [4 ; 10] : dans la fourchette |
| (ii) 100 µg dans l'**observation de δ̂ seule** | **5/10** (0,267) | 5 | 8 | 22,5 / 345 m | 0,0128 / **0,0147** | 7,5 | 5/10 [2 ; 9] : juste, δ̂ ≈ 0,014 prévu |
| (iii) 100 µg partout, **prior du filtre cohérent s_b = 100 µg** | **10/10** (0,794) | 0 | 1 | 12,9 / 29,3 m | 0,0130 / 0,0197 | 50,4 | 8/10 [5 ; 10] : dans la fourchette |
| (iv) **30 µg** partout (≈ 1σ du filtre) | **10/10** (0,794) | 0 | 0 | 19,6 / 39,7 m | 0,0173 / 0,0200 | 12,5 | 9/10 [7 ; 10] : dans la fourchette |
| P1 (sans biais) | 10/10 | 0 | 1 | 26,5 / 41,4 m | 0,0193 / 0,0202 | 7,4 | — |

Comparaisons appariées sur le critère principal :
- (iii) contre E4 : 5 paires discordantes, toutes en faveur de (iii). McNemar exact bilatéral p = 0,0625 ; unilatéral 0,031.
- (i) contre E4 : même résultat, 5 paires discordantes en faveur de (i).
- (ii) contre E4 : 2 paires discordantes, 1 dans chaque sens.

**Lecture** (selon la règle pré-enregistrée : (iii) ≥ 9/10 et (iv) ≥ 9/10 ⇒ « surtout un réglage de l'EKF ») :
1. **L'échec de E3/E4 ne vient pas de la navigation.** Le biais dans la seule mécanisation donne 10/10, avec δ̂ trop **haut** (0,025). Ce résultat est cohérent avec une absorption du biais par $\hat b$ de l'EKF, qui entre dans l'observation de δ̂ par le terme $b-\hat b$ et la fausse dans l'autre sens. Cela reste [SUPPOSÉ] : $\hat b$ n'est pas journalisé.
2. **L'échec vient de l'observation de δ̂.** Le biais seul dans ce canal reproduit exactement le taux de E4 (5/10). δ̂ final vaut 0,0147 ≈ δ − e_u/|a|. Le déficit non compensé d'environ 0,5 % se comporte comme A sans remède à δ ≈ 0,5 %, qui faisait 26/30 sur d'autres graines. Ici A″ fait 5/10. C'est la prévision (I) du Théoricien (≈ 18/30 à 100 µg) : même mécanisme, mais plus sévère qu'il ne le prévoyait.
3. **Avec un prior cohérent (s_b = 100 µg), A″ refait 10/10.** L'EKF apprend le biais assez tôt par TRN et altimètre, et δ̂ rattrape sa valeur (0,0197 en fin d'arc), alors qu'avec le prior de 31 µg il arrivait trop tard. À 30 µg, soit dans le prior, c'est aussi 10/10.
4. **Conclusion** : E3/E4 condamnent **la combinaison** « A″ + EKF dont le prior de biais sous-estime le biais réel ». Ils ne condamnent pas A″ seul. La condition à écrire dans le papier :
   - l'observation de δ̂ doit passer par le biais estimé par l'EKF ;
   - le prior du biais d'accéléromètre de l'EKF doit couvrir le biais réel le long de l'axe de poussée ;
   - δ et ce biais ne se séparent que grâce aux mesures de position (TRN, altimètre). Un canal δ̂ qui ne voit pas l'estimé du biais (cas ii) n'est pas robuste.
5. **Réserves** :
   - n = 10 : une borne CP 90 % de 0,794 ne certifie rien ;
   - h_min min 12,9 m en (iii) contre 26,5 m en P1 : la marge fond ;
   - NEES9 médian 50 en (iii) : le filtre reste incohérent, car un biais porté par l'axe de poussée tourne avec le véhicule et ne suit pas le modèle de biais constant dans le repère du site ;
   - 300 µg avec prior cohérent non testé ;
   - signe négatif de e_u non testé.
   - Pour le confirmatoire : tirer e_u dans la spécification IMU, avec un prior cohérent, et tester (iii) sur 30 graines à 300 µg.
