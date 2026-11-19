# Rapport Reviewer, cycle 2, nuit du 19 nov. 2026 (03:38–04:25 CET)

Sigles : MC (Monte Carlo), EKF (filtre de Kalman étendu), SCvx (convexification successive), RTI (une itération par replanification), CP (Clopper-Pearson), IC (intervalle de confiance), JGCD (*Journal of Guidance, Control, and Dynamics*), IAC (International Astronautical Congress).

Notations :
- $\delta_T$ : déficit de poussée (option `dthr`) ;
- $\hat\delta_T$ : son estimée par l'accéléromètre ;
- $\varepsilon=\delta_T-\hat\delta_T$ ;
- $e_u$ : biais d'accéléromètre résiduel le long de la poussée (Théoricien, DIM_DHAT) ;
- $\beta_j$ : la réserve ;
- A′ = `dhat=2` (borne $(1-\beta_j)(1-\hat\delta_T)T_{\max}$) ; `dhat=1` = commande compensée seule ;
- **A″ (nouveau symbole, proposé)** : borne réelle $\min(1-\beta_j,\,1-\hat\delta_T)\,T_{\max}$.

## (1) Résumé (6 points)

1. **Seuil sans remède** (1030–1059, recalculé) : 30/30, 26/30, 9/30 et 0/30 à 0, 0,5, 1 et 1,5 %. Le seuil à 50 % est ≈ 0,8 %. Sans le filet, il est ≈ 0,6 %, soit exactement le $\delta_{\max}$ du Théoricien. Dès 0,5 %, le filet se déclenche dans 10/30 tirages.
2. **A′ (estimée dans la borne de planification), à 2 %** : 25/30. Le critère de l'ANGLE est atteint à la lettre, mais **17/30 passent par le filet**, pour +14,7 kg [+10,4 ; +19,0]. Les prévisions (29/30 et 28/30, filet ≤ 3) sont fausses sur le mécanisme.
   - Cause : $\hat\delta_T$ converge (nœud 8) après l'arc balistique des nœuds 3–8, la seule marge du plan.
   - Avec $\hat\delta_T$ connu dès l'allumage (R4′, oracle) : 26/27, partiel.
3. **Le remède qui marche à ce jour est la commande compensée seule**, qui dépense la réserve (R3) : 10/10 à 2 %, +4,5 kg, mais h_min min 13 m. À $\delta_T=0$, A′ coûte +0,01 kg [−0,20 ; +0,22] (critère ≤ 1 kg atteint).
4. **Fait nouveau : le repli (b) du garde-fou a causé un crash** (R4′, graine 1021 ; rejouée sans garde-fou, elle réussit).
5. **Contrôles** :
   - défaut du script A′ = configuration A (464/464 feuilles, mon rejeu) ;
   - aprime.diff reproduit le code à l'octet ;
   - R3 reproduit le `dhat=1` du cycle 1 à l'identique (5/5 graines) ;
   - chronologie conforme, avec deux réserves : la prévision R1 du Théoricien est postérieure de 48 s au début de R1, et une heure est mal écrite dans le plan de l'Expérimentateur.
6. **Abstract IAC v1.4** écrit (314 mots, nouveauté v2 avec Ridderhof & Tsiotras et Leung & Kolmanovsky, garde-fou, déficit de poussée comme principale faiblesse avec remède exploratoire), plus une version française. Avocat du diable : $\hat\delta_T$ n'est réaliste qu'avec un biais d'accéléromètre ≲ 100 µg le long de la poussée. Un relecteur n'accepterait pas « 350/350 + confirmatoire de A′ » en l'état.

## (2) Affirmations numérotées

1. Défaut du script de l'Ingénieur (`dhat=0 guard=0`) = configuration A : 464 feuilles communes avec VERT_iv, 0 différence, graine 1000. [VÉRIFIÉ : rejeu `reviewer/chk/w/D0.jsonl` + `cmp.py` récursif]
2. `aprime.diff` appliqué sur `work/orig/` reproduit `work/*.py` octet pour octet ; `orig` = scripts du cycle 1 (b06b13a9, 2b00f715). [VÉRIFIÉ : git apply + cmp]
3. Le CHK_DEFAUT de l'Ingénieur a été écrit 2,9 s après la dernière sauvegarde du script, alors qu'un tirage dure 15 à 30 s : il porte probablement sur une version antérieure. [VÉRIFIÉ : mtimes ; SUPPOSÉ : interprétation] Le point 1 lève le doute.
4. Scripts de l'Expérimentateur identiques au cycle 1 et au repo. [VÉRIFIÉ : sha256sum]
5. Chronologie :
   - plans hachés avant le premier tirage, dans la même seconde (Exp. 03:39:34, Ing. 03:42:45) ;
   - amendements 1 (03:47:39) et 2 (04:00:16) de l'Ingénieur écrits avant les tirages qu'ils modifient, et déclarés ;
   - le plan de l'Expérimentateur dit « vers 03:42 » mais il est daté de 03:39:34 ;
   - les prévisions du Théoricien (03:43:33) sont antérieures aux tirages à $\delta_T>0$ de l'Expérimentateur, mais **postérieures de 48 s au début de R1**.

   [VÉRIFIÉ : stat, sha256sum, progress.txt]
6. Seuil sans remède : 30/30, 26/30, 9/30 et 0/30 aux quatre points.
   - Filet : 0, 10, 30 et 30 tirages.
   - Réussite sans filet : 30, 19, 0 et 0.
   - Crashs : 0, 3, 21 et 29.
   - Ergols appariés : +2,6 [+0,3 ; +4,8], +6,6 [+1,5 ; +11,7] et −5,0 [−5,6 ; −4,3] kg.

   [VÉRIFIÉ : `chk2.py`, CHECKS_C2 K5]
7. Le seuil à 50 % est ≈ 0,82 % ; celui sans filet ≈ 0,6 %. [VÉRIFIÉ : interpolation linéaire ; SUPPOSÉ : linéarité entre deux points]
8. A′ à 2 % (R1) : 25/30, filet 17/30, crash 4, +14,69 kg [+10,43 ; +18,95] contre VERT_iv, $\nu>10^{-4}$ dès le nœud 8 sur 25/30, $\hat\delta_T$ final 0,0195–0,0212. [VÉRIFIÉ : `chk2.py`]
9. A′ à 0 (R2) : 30/30, 0 discordance, +0,01 kg [−0,20 ; +0,22].
   - Le garde-fou ne s'est déclenché que sur la graine 1015 (−3,3 kg, effet du garde-fou).
   - $\hat\delta_T$ moyen 1,5e-4, max 1,1e-3.

   [VÉRIFIÉ]
10. `dhat=1` à 2 % (R3, 1000–1009) : 10/10, filet 1, +4,48 kg [+1,13 ; +7,83], h_min médiane 26 m, min 13,1 m. Il reproduit DHAT_1000_1004 du cycle 1 à l'identique (480 feuilles, 0 différence ×5). [VÉRIFIÉ]
11. Sur les graines 1000–1009 : `dhat=1` 10/10 contre A′ 7/10 (McNemar p = 0,25, non significatif à n = 10). [VÉRIFIÉ]
12. Le plan nominal a un arc balistique aux nœuds 3–8, et le freinage à durée fixe reste faisable à la borne $(1-\beta)(1-0{,}02)T_{\max}$ depuis l'allumage (+6,7 kg planifiés). [VÉRIFIÉ : lecture de CHK_FEAS.txt de l'Ingénieur ; non rejoué par moi]
13. $\hat\delta_T$ vaut 0,008 à j = 4 et 0,017 à j = 8 (graine 1000) : l'estimée arrive après la marge. [VÉRIFIÉ : `dh_plan`] Avec $\hat\delta_T$ juste dès l'allumage (R4′, partiel) : 21/21 à 04:13, puis 26/27 à 04:15, avec 3 filets et le crash de 1021 décrit au point 19 ; +11,58 kg [+8,48 ; +14,67] ; h_min médiane 49 m. [VÉRIFIÉ : `chk2.py`]
14. Erreur sur $\hat\delta_T$ ≈ $e_u/\bar a$ : 0,06 % à 10 µg, 0,18 % à 31 µg (l'a priori du code), 0,6 % à 100 µg, 1,8 % à 300 µg, ≈ 6 % à 1 mg. [VÉRIFIÉ : calcul, $T$ = 485 N, $m$ = 3000–2780 kg] Le biais a priori du code, 3e-4 m/s², est lui-même [SUPPOSÉ] (`mc_final_vert2.py` l. 31).
15. La masse est connue exactement de l'EKF dans la simulation. [VÉRIFIÉ : `mc_final_vert2.py` l. 346, « masse connue »]
16. Un désalignement de 0,5° biaise $\hat\delta_T$ de 3,8e-5 seulement, mais il crée 1,5e-3 m/s² latéraux non modélisés par le guidage. [VÉRIFIÉ : calcul ; effet en boucle SUPPOSÉ absorbé]
17. Avec 0 échec, la borne CP unilatérale à 90 % vaut 96,2 % sur 60 tirages, 97,7 % sur 100 et 99,0 % sur 230. [VÉRIFIÉ : $0{,}1^{1/n}$]
18. Le marqueur « 1er nœud $\nu>10^{-4}$ » n'a qu'une résolution de 4 nœuds (la trace ne garde que j = 4, 8, …, 36, 38). Son taux de base sans déficit est de 10 à 17 % (3/30 et 5/30). [VÉRIFIÉ]
19. **Garde-fou nocif (fait nouveau, 04:16).** R4′ à 27/30 : 26/27, 1 crash (graine 1021, sous la surface pendant le freinage, h_min −53,6 m, 273 kg), +11,6 kg [+8,5 ; +14,7].
    - Sur 1021, le garde-fou a pris deux fois le repli (b), le plan précédent décalé.
    - **Rejoué avec `guard=0`, le même tirage réussit** : h_min 55 m, 236 kg, pas de filet, $\varsigma$ exécuté 0,037.
    - Le repli (b) a donc transformé un succès en crash : sous déficit, le plan précédent est périmé.

    [VÉRIFIÉ : rejeu `reviewer/chk/w/G0_1021.jsonl`, < 1 min]

## (3) Résultats

**Seuil sans remède**
- **Pertinence Encelade : 5.** Pour T/W 1,47 et $\beta^\star$ = 3 %, le freinage planifié ne tolère qu'environ 0,6 % de déficit, et le filet porte la chaîne jusqu'à environ 0,8 %. Le modèle de budget de Δv du Théoricien prédit le seuil sans filet. C'est un résultat de dimensionnement à mettre dans le papier.
- Phrase proposée, [À CONSOLIDER] car exploratoire : *"without on-line thrust estimation the planned braking tolerates ≈ 0.6 % of thrust deficit; the fallback extends this to ≈ 0.8 %"*.

**A′ (pertinence 4)**
- Le critère de l'ANGLE est atteint à la lettre (25/30 ; +0,01 kg à 0), mais **je ne le tiens pas pour un remède publiable** : 17/30 passent par le filet, pour +14,7 kg.
- Le diagnostic est net : c'est la latence de l'estimée, puisque l'oracle R4′ donne 26/27, et que son seul échec vient du garde-fou.
- **Remèdes candidats** pour la suite, à tester sur 1090–1099 puis sur une nuit :
  - (i) calibration de $\hat\delta_T$ pendant la désorbitation (≈ 40 s de poussée à 500 N), avec une erreur réaliste $\hat\delta_{T,0}=\delta_T+\mathcal N(0,\sigma_\varepsilon\approx8\cdot10^{-4})$ plus la non-répétabilité d'un rallumage, et non la valeur vraie ;
  - (ii) A″ : $\min(1-\beta_j,1-\hat\delta_T)T_{\max}$, qui paie le déficit avec la réserve au moment où il apparaît, et à laquelle P25 s'applique avec la réserve réduite $\max(\beta_j-\hat\delta_T,0)$ ;
  - (iii) un gain de type moindres carrés récursifs, $g_k=\max(1/k,0{,}3)$ (DIM_DHAT), qui réduit la latence de 4 nœuds à 1.
- **Arbitrage observé** : `dhat=1` coûte 4,5 kg mais abaisse h_min à 13 m, puisque la réserve est dépensée. L'oracle coûte 11,6 kg et garde h_min à 49 m en médiane.

**Abstract IAC v1.4 (pertinence 4)**
- Fichier `ABSTRACT_IAC_v1_4.md`, 314 mots.
- Statut de chaque chiffre :
  - A6–A7 (350/350, 230/230, +23,6 kg) : [VÉRIFIÉ] ;
  - A9–A11 (déficit, remède) : [VÉRIFIÉ] et explicitement « exploratory » ;
  - A2 (2/660 plans) : [À CONSOLIDER].
- Le 350/350 est qualifié « at nominal thrust ». « Guarantees », « novel reserve » et « first » ne sont plus appliqués à la réserve.

**Avocat du diable** (détail dans `AVOCAT_DIABLE.md`)
- (a) **Réalisme de $\hat\delta_T$.** La précision est fixée par le biais d'accéléromètre le long de la poussée, pas par le bruit. Il faut un capteur de classe navigation, calé en vol balistique, et chiffrer le décalage sous vibration. À ≥ 100 µg, l'erreur dépasse $\delta_{\max}$. Mettre un état $\delta_T$ dans l'EKF le rendrait inséparable du biais sur l'arc saturé (accord avec DIM_DHAT §4).
- (b) **Masse connue exactement** dans la simulation : optimiste.
- (c) **Désalignement** : invisible pour un estimateur scalaire. Il faut un estimateur vectoriel (échelle plus deux angles).
- (d) **Dispersion bilatérale** : la borne $[0\ ;0{,}2]$ ignore les sur-poussées.
- (e) **« 350/350 + confirmatoire de A′ » : non en l'état.** Le 350/350 est celui de A, sans dispersion de poussée, et A′ est dominé par `dhat=1`. **Oui à trois conditions** :
  - la configuration finale (garde-fou + remède retenu) passe un confirmatoire d'au moins 230 tirages (1100+) avec $\delta_T$ tiré dans une dispersion bilatérale, plus des points de stress ;
  - le taux de filet devient un co-critère ;
  - le 350/350 est présenté comme fiabilité à poussée nominale.

  Sinon, le déficit de poussée doit être présenté comme une limite, avec le seuil mesuré.

## (4) Ce qui n'a pas marché

- Ma première objection écrite (I4a, 03:50 : « A′ est infaisable, même plafond physique ») **était fausse sur la cause**. Je l'ai corrigée à 03:58 (C1 de REVIEW_PLANS_C2) après lecture de CHK_FEAS : c'est la latence, pas l'infaisabilité.
- Mes prévisions E5 étaient fausses sur le mode d'échec à 0,5 % (j'attendais h_min, c'est le filet) et sur la fréquence du filet. Le seuil, lui, était juste.
- Je n'ai pas rejoué CHK_FEAS, et je n'ai pas fait de test d'A″ : aucun calcul de plus de 2 minutes n'est permis pour ce rôle.
- R4′ était partiel (27/30) à 04:15 ; je le laisse tourner chez l'Ingénieur.
- Ma prévision n'a pas été hachée séparément : elle est dans REVIEW_PLANS_C2, haché à 03:49:55, avant la fin de S05.

## (5) Livrables

- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/reviewer/REVIEW_PLANS_C2.txt (+ SHA_REVIEW_PLANS_C2.txt)
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/reviewer/CHECKS_C2.txt
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/reviewer/ABSTRACT_IAC_v1_4.md
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/reviewer/AVOCAT_DIABLE.md
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/reviewer/RAPPORT.md
- Rejeu garde-fou : chk/w/G0_1021.jsonl. Scripts : /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/reviewer/chk2.py, chk2_lib.py, cmp.py, chk/run.sh (même dossier) ; sorties : out_R1.txt, out_R2_seuil.txt, out_R3.txt, out_final.txt ; rejeu de défaut : chk/w/D0.jsonl

## (6) Papiers inaccessibles

Aucun papier n'a été lu ce cycle. Ridderhof et Leung & Kolmanovsky sont cités d'après `cycle1/reviewer/NOUVEAUTE_v2.md`. Açıkmeşe, Carson & Bayard 2011 reste non lu (pour la Veille).

## (7) Questions pour Aug

1. **Quel remède au déficit de poussée** veux-tu dans le papier ?
   - `dhat=1` : simple, +4,5 kg, mais la marge au sol tombe à 13 m ;
   - calibration à la désorbitation plus borne : +11,6 kg à l'oracle ;
   - A″, non testé.

   Et accepterais-tu une nuit de choix exploratoire avant le confirmatoire ?
2. **Le confirmatoire final** doit-il tirer $\delta_T$ dans une dispersion bilatérale (par exemple ±2 %), avec le taux de filet en co-critère ? Ma recommandation est oui, avec au moins 230 tirages.
3. **Garde-fou** : faut-il garder le repli (b) (plan précédent) ? Il a causé le seul crash de R4′. Je propose de le conditionner à $\nu\approx0$, ou de passer directement à (a) prolongé puis (c).
4. **Quelle classe d'accéléromètre** pour ENCORE ? Le remède n'est démontré que pour un biais ≲ 30 µg (a priori du code).
