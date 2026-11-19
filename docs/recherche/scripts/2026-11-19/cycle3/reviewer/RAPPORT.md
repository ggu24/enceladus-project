# Rapport Reviewer, cycle 3, nuit du 19 nov. 2026 (04:36–05:30 CET)

**Sigles.** MC : Monte Carlo. EKF : filtre de Kalman étendu. RLS : moindres carrés récursifs. CP : Clopper-Pearson unilatéral à 90 %. IC : intervalle de confiance. IAC, JGCD.

**Notations.**
- $\delta_T$ : déficit de poussée (option `dthr`) ; $\delta_T<0$ désigne une sur-poussée.
- $\hat\delta_T$ : estimée de $\delta_T$.
- $\beta_j$ : réserve au nœud $j$.
- A″ (`dhat=3`) : borne $\min(1-\beta_j,1-\hat\delta_T)T_{\max}$ et commande $u/(1-\hat\delta_T)$.
- $\varsigma$ : écart de relaxation.
- gb : repli (b) conditionné.
- hsub : plancher d'altitude aux sous-nœuds.

## (1) Résumé

1. **A″ atteint le critère de l'ANGLE** (exploratoire, graines 2000–2029, recalculé par moi) :
   - à 2 % : 30/30, 0 crash, 1 filet, h_min min **24,4 m** ; +3,8 kg contre A à $\delta_T=0$ ;
   - à $\delta_T=0$ : −0,015 kg [−0,10 ; +0,07] contre A.
2. **`dhat=1` (le remède du cycle 2) tombe à 28/30 sur des graines neuves**, avec deux échecs h_min de 7,9 et 8,85 m. A″ gagne +10,4 m de h_min [+8,1 ; +12,8] pour +0,46 kg. Cette comparaison confond la borne avec le filtre RLS et hsub.
3. **Sans remède, sur des graines neuves (2060–2089)** :
   - sur-poussée de 1 % : 30/30, bénigne ;
   - +0,8 % : **9/30, filet 30/30, 19 crashs**. Le seuil à 50 % est ≈ 0,7 %, et les trois prévisions étaient trop optimistes.
4. **Défauts.**
   - Le repli (b) conditionné transforme le crash de 1021 en succès (55,4 m), mais **hsub n'y est pour rien** : la plongée venait du plan périmé.
   - Le défaut du script modifié est identique à l'original (517/517 feuilles, deux versions).
   - Le code a été modifié après le hachage du plan de l'Ingénieur, avant tout tirage, sans amendement.
5. **Rejeu $\varsigma$ des confirmatoires** (35 graines à 05:20) : critère inchangé sur 35/35, mais **2 commandes exécutées à $\varsigma>10^{-4}$** (max 0,313, graine 752) ; critère (b) de l ANGLE atteint.
6. **Livrables** : MANQUES v1.5 avec le plan des nuits 20–25 et le contenu du confirmatoire du 21 ; abstract v1.5 de 299 mots.

## (2) Affirmations numérotées

**Contrôles de chronologie et de code**

1. **Chronologie.**
   - Prévisions du Théoricien : hachées à 04:37:56, avant tout tirage.
   - Plan de l'Expérimentateur : haché à 04:38:14. Le hachage d'origine est retrouvé sur les 29 premières lignes du fichier actuel. L'amendement A1 (04:39:13) est déclaré : il suit un échec d'écriture qui n'a produit aucune ligne.
   - Plan de l'Ingénieur : haché à 04:39:44.
   - Les deux en-têtes annoncent une heure d'écriture postérieure au hachage (« vers 04:46 », « 04:42 ») : réserve mineure.

   [VÉRIFIÉ : sha256sum, stat, head -n 29 | sha256sum]
2. **Code de l'Ingénieur modifié après le hachage de son plan.**
   - mc_term_TR.py est passé de 37eaae5e à 0363b354 à 04:44:28 (hsub vectorisé, restreint sous 1,5 km par la nouvelle option `hsubh`).
   - C'est avant le premier tirage MC (04:47:38), mais **aucun amendement n'était écrit dans PLAN.txt à 05:17**.

   [VÉRIFIÉ : diff, sha, progress.txt ; REVIEW_PLANS_C3_ADD I10]
3. **Le patch reproduit le code.** adoublep.diff, appliqué sur cycle2/ingenieur/work, reproduit la 1re version octet pour octet. Attention : work/orig/ du cycle 3 contient les scripts du **cycle 1**, pas la base du diff. [VÉRIFIÉ : patch + cmp]
4. **Défaut identique.** Avec `dhat=0 guard=0`, graine 1000, les deux versions du code donnent 517 feuilles identiques à D0 (cycle 2), et D0 est lui-même identique à la configuration A. [VÉRIFIÉ : mes rejeux, cmp.py]

**Tests de l'Ingénieur sur les graines 1021, 1015 et 1072**

5. **Graine 1021** (oracle R4′).
   - Avant : crash, h_min −53,6 m, repli (b) aux nœuds 16 et 20.
   - Avec gb=1 : succès, 55,37 m. Le repli (b) est refusé ($\lvert\Delta\hat\delta_T\rvert$ = 1,28e-3 > 1e-3), puis vient le repli (c).
   - Avec gb + hsub : 55,43 m.

   Le seuil de 1e-3 est franchi de justesse. [VÉRIFIÉ : jsonl]
6. **Graine 1015.** h_min passe de 26,2 à 40,1 m avec gb + hsub. gb et hsub n'ont pas été testés séparément. [VÉRIFIÉ]
7. **Graine 1072.** Avec gb + hsub à `dhat=0`, le repli (a) intervient au nœud 4 comme au cycle 1 : rien n'est cassé. Sous A″ complet, le cas n'apparaît plus, donc ce n'est pas un test du garde-fou. [VÉRIFIÉ]
8. **A″ avec l'oracle (graines 1021 et 1015).** Il ne plonge pas : h ≥ 1,36 km aux nœuds 12–28, contre 28 m et −19 m pour A′. Il consomme environ 10 kg de moins que A′. [VÉRIFIÉ : TESTS_SORTIES, jsonl]
9. **Le champ `hmin_nodes_m` est inutile.** Il est égal à `hmin_cont_m` à 0,01 m près sur tous les tirages, parce que le minimum est atteint à un nœud en fin de freinage. [VÉRIFIÉ : chk3.py]
10. **La contrainte hsub est sautée quand la référence est sous la surface** (`hh >= 0`). [VÉRIFIÉ : lecture du code ; effet SUPPOSÉ nul ce soir]

**MC de l'Ingénieur (A″, graines 2000–2029)**

11. **A″ à 2 % (P1)** : 30/30 (CP 92,6 %), site vrai 28/30, crash 0, filet 1, h_min min 24,4 m, 0 tirage sous 20 m. $\lvert\hat\delta_T-\delta_T\rvert<10^{-3}$ en fin de vol sur 30/30. $\nu>10^{-4}$ aux nœuds j ≥ 28 sur 6/30 tirages. [VÉRIFIÉ : chk2/chk3]
12. **`dhat=1` à 2 % (P2)** : 28/30. Échecs : 2010 (h_min 7,9 m) et 2019 (8,85 m) ; 6 tirages sous 20 m. [VÉRIFIÉ]
13. **P1 − P2** : +0,46 kg [+0,06 ; +0,86] ; h_min +10,4 m [+8,1 ; +12,8] ; McNemar p = 0,50. Le garde-fou ne s'est déclenché dans aucun des 120 tirages. [VÉRIFIÉ]
14. **Coût à $\delta_T=0$** : P3 − P4 = −0,015 kg [−0,100 ; +0,069] sur 29 paires. **Coût du déficit** : P1 − P4 = +3,78 kg [+2,88 ; +4,68]. [VÉRIFIÉ]

**MC de l'Expérimentateur (configuration A sans remède, graines 2060–2089)**

15. **Enveloppe.**
    - R0 ($\delta_T=0$) : 30/30, site vrai 28/30.
    - M10 ($\delta_T=-1\,\%$) : 30/30, site vrai 26/30 (McNemar p = 0,5), 0 filet ; −1,34 kg [−1,45 ; −1,23], **en partie un artefact** (Isp effectif +1 %) ; h_min +6,2 m.
    - P08 ($\delta_T=+0{,}8\,\%$) : 9/30, filet 30/30, 19 crashs, McNemar p < 1e-3.

    [VÉRIFIÉ : chk2]
16. **Seuil à 50 %** ≈ 0,7 %. [SUPPOSÉ : interpolation entre deux jeux de graines]
17. **Rejeu des graines 730–764 (05:20)** : critère identique sur 35/35 ; 2 commandes exécutées à $\varsigma>10^{-4}$ : graine 752 (0,313, ≈ 1,9 kg brûlés sans poussée au 1er ordre) et graine 764 (0,137). [VÉRIFIÉ : chk_rejeu.py, sur la base de FINAL_L2_730_789.jsonl du repo]

## (3) Résultats

- **A″ (pertinence Encelade : 5).** Le remède devient publiable comme résultat exploratoire.
  - Il est honnête (borne vraie, P25 avec $\beta_{\text{eff}}$), ne coûte rien sans déficit, garde la marge au sol (≥ 24 m) et coûte 3,8 kg à 2 %.
  - **Verdict : [À CONSOLIDER]**, en attendant le confirmatoire bilatéral et le balayage du biais d'accéléromètre.
- **`dhat=1` : [NON PUBLIABLE]** comme remède (h_min < 10 m, 2/30).
- **Enveloppe (pertinence 5).**
  - La sur-poussée est bénigne et le déficit est le côté dangereux : 9/30 à 0,8 %. **[PUBLIABLE]** comme mécanisme ; les chiffres restent **[À CONSOLIDER]** (exploratoires).
  - L'écart d'ergols à −1 % n'est **pas interprétable** (Isp gratuit).
- **Garde-fou, repli (b) conditionné : [À CONSOLIDER].** Le défaut est corrigé sur 1021, mais il n'a été exercé dans aucun tirage MC.
- **hsub : [NON PUBLIABLE] comme correctif démontré.** Il est sans effet mesurable, son effet n'est pas isolé, et il est sauté sous la surface. Il est **à garder dans la configuration**, avec un contrôle dense.
- **Rejeu $\varsigma$ : [PUBLIABLE] comme limite déclarée** du 350/350 : environ 1 tirage sur 30 a exécuté une commande inexacte, sans effet sur le critère.
- **Abstract v1.5 (pertinence 4)** : 299 mots. Les chiffres A″ sont marqués exploratoires ; le confirmatoire est entre crochets [X].

## (4) Ce qui n'a pas marché

- **Ma prévision P2 était juste sur le chiffre (29/30), fausse sur la cause** : j'attendais un échec venu du repli (b), alors que c'est h_min et que le garde-fou ne s'est jamais déclenché.
- **J'ai d'abord lu l'échec de 2061 (R0) comme un échec au critère principal** ; c'est un échec au site vrai. C'est déclaré dans l'ADDENDUM.
- **Mon estimation de calendrier (I8, E3) était pessimiste** : environ 14 s par tirage, pas 25.
- **Je n'ai rejoué aucun test de l'Ingénieur** (lecture des jsonl seulement) et je n'ai pas lu P5 (0,8 %, en cours).

## (5) Livrables

Tous dans /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/reviewer/ :

- **Revue des plans** :
  - REVIEW_PLANS_C3.txt et REVIEW_PLANS_C3_ADD.txt ;
  - SHA_REVIEW_PLANS_C3.txt (a6b04282 à 04:44:27 ; ff73ce01 à 04:46:37).
- **Contrôles** : CHECKS_C3.txt (K1–K6).
- **Documents** : MANQUES_PAPIER_v1_5.md, ABSTRACT_IAC_v1_5.md et ce RAPPORT.md.
- **Scripts** : chk2.py, chk2_lib.py, chk3.py, chk_rejeu.py, cmp.py, show_t.py.
- **Rejeux** : chk/run_d0.sh, chk/w/D0c3.jsonl, chk/w/D0c3b.jsonl.

## (6) Papiers inaccessibles

Aucun papier n'a été lu ce cycle (rôle de relecture).

## (7) Questions pour Aug

1. **Confirmatoire du 21.** Valides-tu la proposition suivante (MANQUES v1.5 §4) ?
   - A″ + RLS + gb + hsub ;
   - 350 graines dans 1100–1449 ;
   - $\delta_T\sim\mathcal U[-2\ ;+2]\,\%$ tiré dans chaque tirage ;
   - co-critères : filet ≤ 2 %, h_min ≥ 20 m, $\varsigma$ exécuté ≤ 1e-4 ;
   - bras A apparié sur 100 graines.
2. **Classe d'accéléromètre d'ENCORE** (à voir avec Tomohiro/TUM). Sans elle, le balayage de $e_u$ du 20 reste arbitraire.
3. **Faut-il redimensionner β\*** (proposition C), maintenant que A″ garde h_min ≥ 24 m sans le faire ? Mon avis : non, pas avant le confirmatoire.
4. **Sacrifices** : relief en boucle fermée, IPOPT et cône dans la boucle. Es-tu d'accord ? Butterfly reste prévu le 22.
