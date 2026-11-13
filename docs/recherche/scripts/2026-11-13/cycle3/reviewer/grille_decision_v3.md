# Grille du Reviewer pour DECISION.md, v3 (cycle 3, 13 nov. 2026)

Tests durs (inchangés depuis la v1) : (R) réel, avec preuves ; (O) ouvert, antériorité qui le tuerait cherchée ; (E) pertinent pour Encelade ; (F) faisable en 10 nuits, puis pour l'IAC 2027, aux goûts d'Aug ; (D) décision centrale multidimensionnelle ou non monotone ; (S) un MPC+RL/BO y est-il justifié face à une grille ou une bissection ?

Sigles : SCvx, LCvx, CR3BP, NRHO, RTI, MC, HDA, FDIR, KKT, IPOPT, T/W, TCM (définis dans `plan_papier.md`).

## 0. Ce qui change depuis la v2

1. **P19 est classé** (section, cycle 2) ; la v2 le gardait comme candidat A. La v3 suit le classement de la `ROADMAP.md` : (1) papier d'ingénierie de bout en bout, (2) le même avec contenu théorique, (3) P19 en méthode.
2. **Deux chiffres de la chaîne revérifiés cette nuit** (§3) : le nominal NRHO L2 se reproduit **à 0,01 kg près et à l'itération près** (219,62 kg, 124 itérations) **avec les bons arguments** ; le $J_2$ de Cassini change le coût de −0,37 kg (−0,17 %). La commande « par défaut » citée dans les contextes ne reproduit pas le chiffre (objection O6).
3. **Plan du papier et relecture** : `plan_papier.md`. Cinq objections principales + trois ; répondre à toutes demande ≈ 10 nuits, sans marge. L'objection la plus dangereuse est l'**antériorité de la chaîne** (O5 (iv)), qui dépend des Veilles du cycle 3.

## 1. Les trois candidats côte à côte

| | **1. Papier d'ingénierie de bout en bout, deux landers** | **2. Le même + contenu théorique (P18 et carte de trivialité)** | **3. P19 comme papier de méthode** |
|---|---|---|---|
| **Énoncé** | Guidage convexe de l'apoapse des orbites de Boone (4 orbites, CR3BP Saturne–Encelade) jusqu'au repos au pôle Sud, pour ENCORE (3 t, T/W 1,47) et le lander L4 (~800 kg, T/W ~5,5, coupure + chute libre) ; sections de robustesse chiffrées | Idem, plus : lemme LCvx sans perte pour $\lVert T\rVert \le \rho(m)$, $\rho' \ge 0$ (P18) ; propositions « quand la décision de robustesse est scalaire » ($t_f$ libre, monotonie en $\beta$, $\Phi_{\text{cov}} \le 1$, quasi-affinité du freinage pour la RTI) ; sections P11, P17, P20, P21, P19 | Choisir ensemble relevés HDA et engagement (site, instant) sous divert LCvx et contrainte de chance |
| **Preuves (R)** | SCvx convergé sur 4 orbites (219,62 / 219,50 / 216,54 / 235,68 kg) ; balayage T/W (273 → 242 m/s) ; blow-down +8 kg ; $\beta$ +0,62 kg pour 2 % ; RTI ≤ 0,01 kg ; cône de coupure ; Konstantinidis 2020 (94,1 % < 99 %) comme manque de la littérature | Idem + `notes/preuve_P18.md` (relue, juste) ; deux bancs P19 indépendants ; mesures de monotonie (P11, P14 multi-tirs unimodal, P21) | Bancs du cycle 2 : gain ≤ 0,9 point ; 0 avec marge 4σ |
| **Déjà fait (O)** | Briques connues (LCvx, SCvx, RTI, Kamath 2025, Tomita/Lishkova) ; NRHO → sol lunaire **analysé** sans TCM (Woffinden 2022) ; la chaîne convexe complète halo/NRHO → sol n'est au registre pour aucun corps [SUPPOSÉ : registre seulement ; à confirmer par les Veilles du cycle 3, ≥ 3 papiers lus en entier] | P18 = corollaire d'Açıkmeşe & Ploen 2007 ; **à vérifier** : Kunhippurayil & Harris (bornes non convexes dépendant de l'état) et Malyuta et al. 2021 pourraient le couvrir (`preuve_P18.md` §8) ; les conditions de trivialité ne sont publiées nulle part sous cette forme [SUPPOSÉ] | **AS-DDTO** (L-CSS 2026), HALO/DDTO (ICRA 2023), Hayner 2025, Arora 2017 |
| **Nouveau** | Le cas Encelade de bout en bout, à deux échelles de lander, avec des chiffres sourcés et une décision sur la phase terminale | + un lemme et un résultat structurel honnête (« sur Encelade, le convexe suffit, et voici pourquoi ») | Conditions $\Pi$, $\Phi_{\text{cov}}$, loi en $p_h^n$ : un résultat négatif |
| **Première expérience** | MC non linéaire de 1000 tirages : TCM → RTI du freinage → terminal à $h_c$ fixé, pour les deux landers (le SCvx complet seulement pour le nominal) | Idem + lemme en temps discret (vérification sur nos 40 nœuds puis borne du nombre de nœuds lâches) | Aucune qui ait une chance : il faudrait une loi de détection sous Soleil rasant qui rende $\Phi_{\text{cov}} > 1$ |
| **Risque** | Faisabilité : faible. Acceptation IAC : faible à moyen (« étude de cas ») ; JGCD : élevé (O5). **Paramètres d'ENCORE sans source** (O1). Antériorité de la chaîne : inconnue tant que les Veilles du cycle 3 n'ont pas rendu | Idem, plus : le lemme est mince ; si Kunhippurayil & Harris le couvre, il tombe à « remarque » ; mais il ne fait **pas baisser** l'acceptabilité du papier 1, il ne peut que l'augmenter | Très élevé (gain nul, méthode prise) |
| **Faisable en 10 nuits (F)** | **Oui, juste** : indispensables O1, O2, O4, O6, O7 ≈ 6 nuits ; restent 4 nuits pour la phase terminale (enveloppe, P20) et l'écriture | **Oui si** le lemme discret est limité à 1 nuit (sinon le garder en temps continu) ; écrire les propositions de trivialité : 1 nuit | Non comme méthode |
| **(D) / (S)** | Toutes les décisions sont scalaires ; MPC+RL non justifié | Idem ; c'est justement le contenu de la contribution 3 | Énumération suffit ; RL non justifié |
| **Intérêt pour Aug — optimisation** | **Fort** : SCvx en CR3BP, LCvx, RTI, $t_f$ libre, IPOPT en référence | **Fort** | Moyen |
| **— théorie** | Faible | **Moyen** : un lemme PMP propre + des propositions courtes ; pas un théorème de fond | Moyen (résultat négatif) |
| **— incertitude** | Moyen : MC, réserve $\beta$, contrainte de chance de coupure (inactive), TCM | Moyen à fort : conditions sous lesquelles la robustesse se ramène à une marge scalaire | Fort sur le papier, nul en pratique |
| **— MPC + RL** | **Nul** (à dire franchement, Q22, Q24) ; seule trace : RTI = MPC à une itération | **Nul** ; la carte de trivialité **explique** pourquoi (c'est un argument que Tomohiro peut entendre) | Nul |
| **Intérêt pour l'IAC 2027** | **Fort** (C1 ou A3 ; L4 est d'actualité : atelier ESTEC 8–10 déc. 2026 ; ENCORE déjà présenté à l'IAC-26 A3.5) | **Le plus fort** : même socle, avec une contribution théorique affichable | Faible |

## 2. Avocat du diable sur le candidat n° 1 (résumé de `plan_papier.md` §B)

| Objection | Gravité | Réponse | Nuits |
|---|---|---|---|
| O1. Lander non sourcé (3 t / 500 N / 370 s / 274 kg, Q16) | Haute | T/W comme paramètre de conception, 1,47 cas de stress, L4 cas d'agence ; demander la source à la TUM (Q20) | 1 |
| O2. $J_2$ faux d'un facteur 2,2 (Q17) | Crédibilité haute, effet faible (**mesuré cette nuit : −0,37 kg sur NRHO L2, −0,88 kg sur NRHO L1**) | Corriger dans une branche d'Aug, relancer | 0,5 |
| O3. CR3BP sans excentricité ni éphéméride | Haute pour « de bout en bout » (5–33 km estimés, non validés) | Vérité excentrique ou éphéméride (SEMpy), guidage CR3BP inchangé, TCM + RTI absorbent | 1,5–2 |
| O4. Pas de MC non linéaire ni de référence IPOPT | **Très haute** | MC 1000 tirages par RTI (pas SCvx), IPOPT sur NRHO L2 | 3 |
| O5. Contribution méthodologique mince | Haute en JGCD, moyenne à l'IAC | Statut « étude de mission » assumé ; lemme discret ; propositions de trivialité ; **antériorité de la chaîne à vérifier** | 2 |
| O6. Non reproductible avec la commande documentée | Moyenne, **vérifiée cette nuit** | Valeurs par défaut, critère KKT, test de non-régression | 0,5 |
| O7. $t_f$ fixé à la main dans le nominal | Moyenne | Dilatation du temps | 1 |
| O8. 3-DoF, pôle exact | Faible à l'IAC | Périmètre déclaré, P12 en une phrase | 0,25 |

## 3. Deux chiffres revérifiés en relançant le code (cette nuit)

Commandes lancées depuis `/home/claude/enceladus-project` (repo non modifié, `git status` vide), 2 cœurs, deux runs en parallèle (d'où des temps CPU ~35 % plus longs que dans les journaux). Logs dans ce dossier.

| Run | Commande | Résultat | Référence (journal) | Verdict |
|---|---|---|---|---|
| a. Commande « par défaut » | `python -m autonomy.apoapsis_scvx "NRHO L2" apo` ($t_{\text{lead}}$ = 600 s, $t_b$ = 1500 s, 40 itérations par défaut, `apoapsis_scvx.py:87`) | **Non convergé** : 40 itérations (plafond), $\lvert\nu\rvert$ = 5,6·10⁻³, plan 255,4 kg, rejeu 213,7 kg, raté 66 m, écart au lossless 76 % (`run_nrho_l2_defauts.log`) | « ~2 min, 219,6 kg, 124 itérations » (`cycle1/CONTEXTE.md`) | **La commande citée ne reproduit pas le chiffre** [VÉRIFIÉ : log] |
| b. Nominal NRHO L2, arguments documentés | `... "NRHO L2" apo iters=200 tb=1800 t_lead=900` | **219,622 kg** (rejeu 219,622), **124 itérations**, $\lvert\nu\rvert$ = 2,9·10⁻⁸, raté 0,6 mm / 2,5·10⁻⁶ m/s, lossless 0,31 %, désorbitation 3,06 m/s, 178 s (`run_nrho_l2_doc.log`) | 219,62 kg, 124 it., 131 s, 0,6 mm, 0,3 %, 3,06 m/s (journal du 11, cycle 1, l. 63) | **Reproductible au dernier chiffre** (sauf le temps) [VÉRIFIÉ : log] |
| c. NRHO L2, $J_2$ Cassini | `run_j2cassini.py "NRHO L2" apo 5.56e-3 iters=200 tb=1800 t_lead=900` (remplace `A.model` par un `EnceladusDescent(J2=5.56e-3)`, sans toucher au repo) | **219,254 kg** (−0,37 kg), 97 itérations (arrêt sur effondrement de la trust region), $\lvert\nu\rvert$ = 3,5·10⁻⁸, raté 1,2 mm, lossless 1,4 %, désorbitation 3,00 m/s (`run_j2_nrho_l2.log`) | « re-résolution avec la bonne valeur : −0,4 kg » (Q17, journal du 12) | **Reproduit** (−0,37 contre −0,4 kg) [VÉRIFIÉ : log] |
| d. Nominal NRHO L1 (autre orbite de Boone) | `... "NRHO L1" apo iters=200 tb=1800 t_lead=900` | **219,505 kg** (rejeu 219,504), **113 itérations**, $\lvert\nu\rvert$ = 4,3·10⁻⁸, raté 0,4 mm, lossless 0,79 %, désorbitation 3,20 m/s, 238 s (`run_nrho_l1_doc.log`) | 219,50 kg, 113 it., 0,4 mm, 0,8 %, 3,20 m/s (journal du 11, cycle 2) | **Reproductible au dernier chiffre** [VÉRIFIÉ : log] |
| e. NRHO L1, $J_2$ Cassini | `run_j2cassini.py "NRHO L1" apo 5.56e-3 iters=200 tb=1800 t_lead=900` | **218,629 kg** (−0,88 kg, −0,40 %), 157 itérations, $\lvert\nu\rvert$ = 3,5·10⁻⁸, raté 0,8 mm, lossless 1,3 %, désorbitation 2,84 m/s ; durée totale 22 478 s contre 22 462 s (`run_j2_nrho_l1.log`) | aucune (nouveau) | Effet de $J_2$ sur le coût **2,4× plus grand que sur NRHO L2**, mais toujours < 0,5 % [VÉRIFIÉ : log] |

Remarques de relecteur sur ces runs :
- **Bilan** : les deux chiffres revérifiés (nominal NRHO L2 et NRHO L1, plus l'écart $J_2$ de Q17) sont **reproductibles** à 0,01 kg et à l'itération près, avec les arguments `iters=200 tb=1800 t_lead=900`. Seule la commande par défaut ne l'est pas.
- **$J_2$ change aussi la grille de temps** : $t_c = t_p - t_{\text{lead}}$ est calculé avec le modèle (`apoapsis_scvx.py:90-91`), donc le périapse naturel bouge (+16 s sur NRHO L1) et la désorbitation passe de 3,20 à 2,84 m/s. Comparer « à $J_2$ près » mélange l'effet de la gravité et celui de l'horaire ; avec $t_f$ libre (O7), cet artefact disparaît.
- L'arrêt se fait sur l'**effondrement de la trust region** ($\rho \approx -3\cdot10^{9}$, $\Delta$ = 1,2·10⁻⁴), pas sur un critère KKT : c'est du bruit d'intégration qui arrête l'algorithme (P4). Le run (c) s'arrête plus tôt (97 it.) et son écart au lossless est 4× plus grand (1,4 % contre 0,3 %) pour cette raison, pas à cause de $J_2$. Il faut un critère d'arrêt propre avant de comparer des écarts < 0,5 kg (O6).
- L'effet de $J_2$ sur le **coût** est négligeable (−0,17 %) ; sur la **précision en boucle ouverte**, il est de ~1 km (Q17). L'objection O2 est donc de crédibilité, pas de résultat : le papier survit, mais pas si on la laisse.

## 4. Recommandation (Reviewer)

**Candidat 2**, c'est-à-dire le papier 1 avec le lemme P18 et la carte de trivialité comme contribution affichée, pour trois raisons :

1. Les deux candidats ont **le même coût en nuits et le même socle** ; le contenu théorique ne retire rien à l'acceptabilité du papier 1, il ajoute la seule chose qui intéresse Aug côté théorie, et il répond en partie à O5.
2. La carte de trivialité (Tab. 3 du plan) transforme trois nuits de résultats « négatifs » en un résultat positif et vérifiable : **sur Encelade, toutes les décisions de robustesse se ramènent à un réglage scalaire, avec la condition qui le garantit**. C'est honnête, c'est neuf sous cette forme [SUPPOSÉ], et cela explique à Tomohiro pourquoi MPC+RL n'a pas sa place dans ce papier.
3. Le candidat 3 est mort (gain nul, méthode publiée).

**Conditions pour que la recommandation tienne** (à vérifier avant `DECISION.md`) :
- **Antériorité de la chaîne** (critère (1) du cycle 3) : si un papier récent fait déjà halo/NRHO → sol par convexe de bout en bout, la contribution 1 devient « application à Encelade » ; le papier reste soumissible à l'IAC, plus en JGCD.
- **Antériorité du lemme** : lire Kunhippurayil (thèse Utah State 2021, dir. M. W. Harris, ch. 6 : non-singularité avec contraintes mixtes ; `PAPIERS_A_TROUVER.md`, core.ac.uk refusé par le proxy, lecture partielle) ; s'il couvre $\rho(m)$, le lemme devient une remarque citée et la contribution 2 se réduit à la carte de trivialité.
- **Ordre des 10 nuits** (proposé) : nuit 1 : $J_2$ corrigé + valeurs par défaut + critère KKT + $t_f$ libre (O2, O6, O7) ; nuit 2 : 4 orbites + balayage T/W refaits (O1) ; nuits 3–4 : enveloppe terminale deux landers + P20 ; nuits 5–7 : MC non linéaire 1000 tirages + IPOPT (O4) ; nuit 8 : vérité excentrique (O3) ; nuit 9 : lemme discret ou remarque (O5) ; nuit 10 : écriture et figures. **Pas de marge** : si une nuit saute, c'est O3 qui tombe en « perspective ».

**À dire à Aug franchement** : ce papier est solide, chiffré, utile à l'ESA, et publiable à l'IAC ; il est **pauvre en théorie** et **ne contient pas de MPC+RL**. Si la théorie ou le RL sont prioritaires pour son 3A, il faut un second sujet, pas un habillage de celui-ci.

## 5. Après la critique croisée du cycle 3 (03:58)

**Ce qui change**
- **Antériorité de la chaîne** (Veille A, 20 requêtes arXiv ; Veille B, NASA) : rien trouvé sur arXiv ni à la NASA. Argonaut (arXiv:2609.03843) et Chandrayaan-3 (arXiv:2511.03594) partent du périsélène à 30 km et laissent la désorbitation hors de l'optimisation ; HLS passe par une orbite lunaire basse (LLO) avec 100 m (1σ) au début de la descente propulsée. La contribution 1 tient donc [PLAUSIBLE : JGCD et littérature chinoise non fouillés].
- **Nouvelle objection O9, qui remplace O5 (iv) comme la plus dangereuse** : « Joindre désorbitation et freinage dans un seul SCvx n'apporte rien, puisque le vol balistique n'a pas de commande. » Il faut mesurer le gain du SCvx joint sur une chaîne séquentielle : désorbitation par ciblage du point d'allumage, puis LCvx du freinage. Si ce gain est d'environ 0, la contribution 1 n'est plus qu'une commodité ; il faut alors la présenter comme « chaîne vérifiable » et non comme « optimum joint ». **1 nuit, à faire en premier.**
- **Appel d'offres ESA 1-13230** (« Guidance and Control Design for Enceladus Lander », séparation → contact, précision de 1 km TBC ; preuve faible, agrégateurs) :
  - c'est une **opportunité, pas une menace** : un contrat attribué en 2027 ne publiera pas avant l'IAC 2027 [SUPPOSÉ] ;
  - le besoin est validé par l'agence ;
  - 1-13409 (convexification temps réel, Mars) montre que l'ESA achète du convexe embarqué.
  - Effet sur le papier : se caler sur ses jalons (séparation → contact, divert, précision de 1 km). Avec 1 km de précision demandée, notre précision au site est inutile ; l'intérêt passe à la porte terminale, au divert et à la FDIR (P20).
- **L4 en lander principal** : oui. C'est le concept de référence de l'ESA (NRHO, ~800 kg, chute libre ; Bayon IAC-25) et la cible de l'appel d'offres. Mais ses paramètres de propulsion sont eux aussi supposés (700 kg, 500 N, Isp 320 s dans `theoricien/envelope.py`) : il faut les présenter comme une plage (600–800 kg, balayage du T/W). ENCORE reste le cas de stress à T/W faible, le seul où P11 et P14 coûtent quelque chose.

**Points du Théoricien relus dans ses logs**
- Divert de 60 m ≤ 0,93 kg : vérifié (`env_ENCORE.log` : 0,928 kg à 100 m).
- Budget d'ergols d'ENCORE : **pessimiste**. `envelope.py` prend $m$ = 3000 − 219,6 kg à la porte terminale, mais les 219,6 kg du SCvx incluent déjà la descente jusqu'au repos au sol. Les 54 kg restants sous-estiment ce qui reste à la porte. Il faut un SCvx arrêté à la porte terminale.
- $T_{\min}$ = 150 N pour ENCORE dans l'enveloppe, contre 0 dans le SCvx : à harmoniser.
- P20 : les seuils programmés en $k\sigma$ (k = 3 à 6, résultat plat) suppriment les fausses alarmes du seuil fixe, qui atteignaient 52 % sur le cas nominal de L4 à 6 m/s. C'est encore un réglage scalaire plat, qui entre dans la carte de trivialité. Avec N = 300 tirages, « 99–100 % » est connu à environ ±1 point.

**Recommandation finale pour `DECISION.md`** (elle remplace le §4 sur deux points : le lander principal et l'ordre des nuits) :
1. Retenir le candidat 2 : le papier IAC 2027 de bout en bout NRHO → sol d'Encelade, en C1.4, C1.5 ou C1.10, avec le lemme P18 et la carte de trivialité (P11, P14, P17, P19, P20, P21) comme contenu théorique ; MPC + RL en est exclu, et il faut le dire à Aug.
2. Prendre L4 (paramétré de 600 à 800 kg) comme lander principal, calé sur les jalons de l'appel d'offres ESA 1-13230, et ENCORE comme cas de stress à T/W faible.
3. Nuit 1 : O9 (gain du SCvx joint sur la chaîne séquentielle), puis O2, O6 et O7. Ensuite, le MC non linéaire et IPOPT (O4).
