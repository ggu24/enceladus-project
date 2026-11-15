# Rapport Reviewer — nuit du 15 nov. 2026, cycle 1 (FAISABILITÉ)

Dossier : `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle1/reviewer/` (noté `R/` ci-dessous). Repo non modifié.

## (1) Résumé en 5 lignes

1. J'ai remplacé le Gauss–Markov prescrit de `mc_term_TR.py` par un **EKF en boucle à 9 états** (position, vitesse, biais d'accéléromètre). La mécanisation inertielle est propagée dans le modèle complet. Les mesures sont simulées sur la trajectoire vraie dispersée : altimètre sous 20 km, TRN en position. Le filtre est **cohérent** : NEES moyen 9,40 pour 9 attendus, aucun nœud hors de la bande à 95 % (n = 20).
2. **Lecture littérale du cas principal**, avec une TRN qui ne mesure qu'à partir de 5 km : **10/20 = 50 % [Wilson 29,9–70,1]**. Sur les mêmes graines, le Gauss–Markov donnait 20/20 : 10 tirages perdus, 0 gagné, McNemar p = 0,002. **Le 98/100 du 14 tenait au profil prescrit**, une décroissance linéaire en indice de nœud, qui donne en pratique une information horizontale bien avant 5 km.
3. **TRN façon Orbilander** (acquisition à 30 km, σ = max(20 m ; 0,5 % de h), soit < 25 m à 5 km) : **72/91 = 79,1 % [Wilson 69,7–86,2]**, contre 89/91 en Gauss–Markov sur les mêmes graines (McNemar p = 2e-4). Les 19 échecs ont une bonne navigation (≈ 15 m à la porte). Ils viennent de la **fin d'horizon du guidage** (commande virtuelle > 1e-3 aux replanifications des nœuds 36 et 38), mode que le Gauss–Markov masquait presque toujours.
4. Les 2 « fins de RTI » du 14 (graines 55 et 67), rejouées avec traces, ne sont **pas des sauts d'estimé**. À 650–290 m d'altitude, l'erreur prescrite vaut encore 80–130 m en 3D : la dernière replanification (2 nœuds) ne peut plus être faisable, la commande virtuelle monte à 1e-3–2e-2 et la porte est manquée de 82–143 m. Avec l'EKF, ce même mode explique les 19 échecs de la variante Orbilander (navigation à ≈ 15 m à la porte). Les graines 55 et 67 réussissent avec l'EKF.
5. **Conclusion de travail** : avec un vrai filtre, le cas principal vaut **79 % [70–86]**, et non 98 %. La priorité de la prochaine nuit est la fin d'horizon du guidage (porte molle ou SCvx convergé aux 2 dernières replanifications), puis un MC de ≥ 150 tirages. Avocat du diable : le candidat 1 ne survit à JGCD qu'avec la variable « altitude d'acquisition de la TRN » au centre. Le **candidat 2 devient le cœur de la section résultats du 1**, pas un papier distinct. Le **candidat 3 n'est pas défendable pour l'IAC 2027**.

## (2) Affirmations numérotées

1. [VÉRIFIÉ : `R/mc_ekf.py`, `R/stats_E_main.txt`] Avec l'EKF et une TRN sous 5 km seulement (ignition RF τ = 0), on obtient 10/20 succès [29,9–70,1]. Médianes : erreur de porte 39,4 m, ergols 219,5 kg. Erreur de navigation à la porte : 21,1 m en 3D (σ du filtre 18,1 m).
2. [VÉRIFIÉ : `R/stats_E_main.txt`] Sur les mêmes 20 graines de vrai état (mêmes 6 premiers tirages que `TR_main.jsonl`), le Gauss–Markov donne 20/20 et l'EKF 10/20 : 10 discordants, tous dans le même sens, McNemar exact p = 0,002.
3. [VÉRIFIÉ : traces `R/E_main.jsonl`, graines 8 et 9] Mécanisme : l'erreur d'estimé reste à 600–1200 m en 3D de l'allumage jusqu'à 5 km, car l'altimètre n'observe que la verticale. Quand la TRN arrive, vers 4,1–4,5 km (nœud 24), l'innovation vaut 0,73–0,88 en unités de $S_x$ et l'erreur tombe à 13–23 m. La règle de trust region absorbe le saut ($\Delta_j$ = 1,1–1,3, commande virtuelle ≈ 1e-8). En revanche, les replanifications suivantes (nœuds 28–38) gardent une commande virtuelle de 3e-3 à 5e-2. C'est le manque d'autorité à T/W 1,47 déjà vu le 14 pour un saut de type SLIM à 2,7 km (DECISION.md §0bis, cycle 4).
4. [VÉRIFIÉ : `R/E_main.jsonl`] L'erreur avant la TRN ne sépare pas les succès des échecs : médiane au nœud 20 de 616 m pour les succès contre 491 m pour les échecs, innovation max de 0,55 dans les deux groupes. En revanche, l'erreur de porte (29,5 contre 92,9 m) et la commande virtuelle max (3,7e-3 contre 1,9e-2) les séparent. L'échec est un **défaut de faisabilité du guidage en fin d'horizon** après un recalage tardif, pas un défaut du filtre.
5. [VÉRIFIÉ : NEES, `R/stats_E_main.txt` et `R/s_orb.txt`] Le filtre est cohérent. NEES à 9 états moyenné sur les tirages : 9,40 (n = 20, bande à 95 % [7,24 ; 10,95], 0/39 nœuds hors bande). NEES à 6 états : 6,07 pour [4,58 ; 7,61]. Variante Orbilander : 8,96 (n = 91, bande [8,15 ; 9,89] ; 4/39 nœuds hors bande, tous un peu bas, entre 7,9 et 8,1 en fin de descente, donc un filtre légèrement prudent). Le modèle d'erreur du filtre (double intégrateur + gradient de gravité d'Encelade, sans marée de Saturne ni Coriolis) suffit donc sur 1800 s.
6. [VÉRIFIÉ : `R/G_trace.jsonl`] Graines 55 et 67 du 14, rejouées en Gauss–Markov avec traces : innovation max 0,155 et 0,169, aucun saut. La commande virtuelle reste ≈ 1e-10 jusqu'au nœud 32, puis monte à 1,3e-3 / 2,0e-2 (graine 55, nœuds 36/38) et 1,1e-3 (graine 67, nœud 38). L'erreur d'estimé prescrite vaut 81,5 m (h = 391 m) et 55 m (h = 100 m) pour la graine 55, 129 m (h = 652 m) et 80 m (h = 288 m) pour la graine 67. Résultats : la graine 55 passe sous la surface (−88 m), la graine 67 donne |v_z| et v_h hors critère, avec une porte manquée de 82 m.
7. [VÉRIFIÉ : `R/G_trace.jsonl` contre `TR_main.jsonl`] **Reproduction non exacte** : même dispersion (d0 = 2158,6 m, 1,887 m/s), même it0 = 7 et même plan initial (217,718 kg) pour la graine 55, mais une issue différente (porte à 143 m contre 384 m ; innovation max 0,155 contre 0,443). La ligne de commande exacte de `TR_main` n'est archivée nulle part (aucune trace dans `scripts/2026-11-14` ni dans le journal). La chaîne est donc soit sensible à un argument inconnu, soit au nominal recalculé (`nominal.pkl` absent du repo, recalculé dans `R/`). Les deux graines échouent dans les deux cas. **Il faut archiver les lignes de commande** (P-reproductibilité).
8. [VÉRIFIÉ : `tau_bias.jsonl`, ligne τ = 0, a = 1e-8, biais 10 m, cut 0] Connaissance à l'allumage utilisée : 0,491 km et 0,229 m/s par axe (σ_r 850 m en 3D). C'est plus que les 300 m / 0,3 m/s par axe du scénario B prescrit, en position.
9. [SUPPOSÉ] Valeurs de l'EKF : biais d'accéléromètre de 3e-4 m/s² (≈ 30 µg) par axe, résidu après calibration en croisière (classe navigation) ; VRW $q_a$ = 2,5e-7 m²/s³ (≈ 0,03 m/s/√h) ; altimètre σ = 1 m + 1 % h sous 20 km, hauteur sur la sphère, sans terrain ; TRN σ = 20 m par axe (cohérent avec « < 25 m en 3D à 5 km », orbilander2020report App. C.2.1, Exh. C-13, cité par `plan_section_nav.md` §N1, non relu) ; mesures à la cadence des nœuds (45 s, prudent) ; masse connue.
10. [VÉRIFIÉ : `R/s_orb.txt`] Variante Orbilander : 72/91 = 79,1 % [69,7–86,2] (n réel = 91, arrêt à 02:56 pour respecter l'heure limite). Apparié avec GM (mêmes 91 vrais états) : GM 89/91, 19 perdus et 2 gagnés (les graines 55 et 67 du 14 passent), McNemar exact p = 2e-4. Médianes : ergols 221,2 kg (max 250,0), erreur de porte 20,2 m (p95 97,1 m), erreur de nav à la porte 13,2 m (σ du filtre 16,8 m). Modes d'échec : 14 passages sous la surface pendant le freinage et 5 contacts hors critère (v_z ou v_h). Succès et échecs ont la même navigation (erreur à la porte 12,7 contre 14,7 m, innovation max 0,58 dans les deux cas). Ils diffèrent par la commande virtuelle au nœud 36 (2e-9 contre 2,8e-3) et par une arrivée un peu plus basse (h au nœud 38 : 243 contre 260 m) : c'est le mode (b), la fin d'horizon infaisable.

## (3) Résultats et pertinence

### 3.1 Tableau principal (NRHO L2, ENCORE, scénario B, porte 50 m, κ = 1,5, mêmes vrais états que TR_main)

| Navigation | n | Succès | Wilson 95 % | Apparié avec GM (même graine) | Erreur de porte méd. | Ergols méd. / max |
|---|---|---|---|---|---|---|
| Gauss–Markov prescrit (14 nov., `TR_main.jsonl`) | 100 | 98 | [93,0 ; 99,4] | — | ≈ 4–7 m | 221,2 kg |
| **EKF, TRN sous 5 km seulement** | 20 | **10** | [29,9 ; 70,1] | 10 perdus, 0 gagnés, p = 0,002 | 39,4 m | 219,5 / 243,2 kg |
| **EKF, TRN dès 30 km, σ ∝ h (Orbilander)** | 91 | **72 (79,1 %)** | [69,7 ; 86,2] | GM 89/91 ; 19 perdus, 2 gagnés, p = 2e-4 | 20,2 m | 221,2 / 250,0 kg |

Pertinence Encelade : 5/5. C'est exactement la question « avec quelle navigation le schéma convexe passe-t-il au pôle Sud ? ». Le critère du cycle (≥ 150 tirages) **n'est pas atteint** : la machine partagée tournait à ~20 s par tirage au lieu de 10, et j'ai préféré deux lectures du cas principal à 150 tirages d'une seule.

### 3.2 Diagnostic des échecs (les 3 modes)

- **(a) Recalage tardif de la TRN** (lecture littérale à 5 km) : un saut d'estimé de ~0,5–1,2 km vers 4,5 km est absorbé par la règle de trust region, mais l'autorité restante (T/W 1,47, 16 nœuds) ne suffit pas toujours à atteindre la porte. C'est le même résultat que le saut SLIM du 14. Ce n'est pas un problème de RTI : il faut acquérir la TRN plus haut.
- **(b) Fin d'horizon infaisable : c'est le mode DOMINANT avec un vrai filtre** (19/19 échecs de la variante Orbilander, environ 21 % des tirages) (c'est aussi la « fin de RTI » du 14) : aux deux dernières replanifications (nœuds 36 et 38, h ≈ 600 et 220 m), le sous-problème combine 6 égalités terminales, le plancher de 40 m, le cône de la porte et $\Delta_0$ = 0,5 sur 2 à 4 nœuds. La commande virtuelle reste > 1e-3 après kmax = 3 itérations. Remèdes à tester (non faits) : porte en contrainte molle avec le plancher prioritaire, ou SCvx convergé (et non RTI) aux 2 dernières replanifications, ou une replanification à chaque nœud sous 1 km.
- **(c) Phase verticale** : avec une porte manquée de 30–50 m, la loi verticale (kp = 0,02) arrive avec v_h > 0,5 m/s ou |v_z| > 1,5 m/s. C'est un défaut de la loi ad hoc, à remplacer par un divert LCvx à la porte.

### 3.3 Avocat du diable

**Le candidat 1 survit-il à un relecteur JGCD/IAC ?**
- IAC : oui, si le papier affiche la courbe « succès en fonction de l'altitude d'acquisition de la TRN » avec un vrai filtre, et non un chiffre unique de 98 %. Publier 98 % avec un Gauss–Markov linéaire serait réfuté par notre propre code (affirmation 2).
- JGCD : non en l'état. La contribution méthodologique reste mince (règle de trust region = réglage d'implémentation, DECISION.md §0bis) et le résultat dépend d'une hypothèse de capteur (altitude d'acquisition, σ(h) de la TRN) qui n'est pas sourcée au-delà d'une trajectoire lunaire simulée (`plan_section_nav.md`, trou 2).

**Ce qui reste prescrit ou artificiel après ce cycle** :
1. L'état estimé à l'allumage est **tiré** de la covariance du filtre RF (diagonale, corrélations ignorées). Je n'ai pas fait tourner le filtre RF en boucle : faute de temps, et `tau_bias.py` n'exporte pas la matrice 6×6.
2. La TRN est une mesure directe de position avec un σ(h) choisi : pas de carte, pas de biais de carte corrélé, pas d'éclairage (Soleil à 0–3° en 2054, `plan_section_nav.md` §N5), pas d'échec d'appariement.
3. Altimètre sans terrain, cadence de 45 s, IMU [SUPPOSÉ], masse exacte, 3-DoF sans erreur de pointage de poussée.
4. Dispersion vraie posée à l'allumage (pas d'erreur d'exécution de la DOI propagée sur ~6 h).
5. Erreur de navigation tenue constante pendant la phase verticale.
6. Seuils de contact choisis à la main (Q38).

**Le candidat 2 mérite-t-il plus qu'une section ?** Oui, en importance, mais pas en papier distinct. Avec un vrai filtre, la variable qui fait passer le succès de 50 % à 79 % est l'altitude d'acquisition de la TRN, c'est-à-dire exactement la variable $h_{\text{TRN}}$ du candidat 2. Q35 penche donc vers la lecture « marche en $h_{\text{TRN}}$ » du Reviewer, mais par un autre mécanisme : l'autorité après recalage, et non la trust region (à confirmer avec ≥ 40 tirages par case, non fait). Je recommande de fusionner : le papier 1 devient « chaîne convexe + spécification de navigation (h_TRN, τ) avec filtre », et la carte τ × $h_{\text{TRN}}$ devient la figure centrale. C'est aussi ce qui donne à Aug sa part d'incertitude (contrainte de chance sur h_TRN).

**Le candidat 3 est-il défendable pour l'IAC 2027 ?** Non. L'enjeu chiffré à Encelade est d'environ 1e-7 kg (DECISION.md §1). Le banc du 14 est entaché, et il n'existe aucune session IAC naturelle pour un résultat de LCvx en temps discret sans application. À garder comme note théorique (L-CSS/ACC) après le 26 nov.

**Notes (1–5)**

| | Réel | Ouvert | Pertinent Encelade | Faisable en 10 nuits | Goûts d'Aug |
|---|---|---|---|---|---|
| Cand. 1 (avec filtre) | 5 | 2 | 5 | 4 | 3 |
| Cand. 2 (h_TRN, τ) | 5 | 3 | 5 | 4 | 4 |
| Cand. 3 (P18 discret) | 3 | 3 | 1 | 2 | 4 |

## (4) Ce qui n'a pas marché

- **n < 150 pour chaque lecture** (20 + 91 = 111 tirages EKF au total) : de 13 à 30 s par tirage, le second cœur étant occupé par le Théoricien. J'ai arrêté volontairement la lecture littérale à n = 20, puisque la régression est déjà significative (p = 0,002), pour donner le temps à la variante Orbilander.
- **Pas de filtre RF en boucle** pendant le vol balistique : l'estimé à l'allumage est tiré de la covariance (affirmation 8).
- **Pas de variante avec 300 m / 0,3 m/s à l'allumage**, qui aurait séparé l'effet « filtre » de l'effet « connaissance RF plus large que le scénario B » (491 m contre 300 m par axe). À faire en premier au prochain cycle.
- La reproduction exacte des graines 55 et 67 a échoué (affirmation 7).

## (5) Livrables (`R/`)

- `mc_ekf.py` : EKF en boucle (`nav=ekf`) ou Gauss–Markov d'origine (`nav=gm`), traces (`trace=1`), options `htrn`, `ptrn`, `strn`, `halt`, `palt`, `sb`, `qa`, `ser0n`, `sev0n`. Importe la copie locale `mc_term_TR.py` (non modifiée).
- `stats_ekf.py` : Wilson, ergols, NEES par nœud avec bande χ², McNemar apparié avec `TR_main.jsonl`, traces des échecs.
- `E_main.jsonl` (n = 20, TRN sous 5 km), `stats_E_main.txt` ; `E_orb.jsonl` (variante Orbilander), `s_orb.txt` ; `G_trace.jsonl` (graines 55 et 67 en Gauss–Markov, avec traces) ; `E_test.jsonl` ; `nominal.pkl` (recalculé).
- Commandes (depuis la racine du repo) : `python R/mc_ekf.py scen=B kappa=1.5 nav=ekf n=150 trace=1 out=E_main.jsonl` et la même commande avec `htrn=30 ptrn=0.005 out=E_orb.jsonl`.

## (6) Papiers inaccessibles

Aucun papier lu ce cycle (rôle d'expérimentation).

## (7) Questions pour Aug

1. Quelle altitude d'acquisition de la TRN veux-tu défendre dans le papier : 30 km (Orbilander), ou une valeur pilotée par l'éclairage (lidar) ? Le taux de succès en dépend au premier ordre.
2. Accepterais-tu que le papier 1 absorbe le candidat 2 (spécification h_TRN × τ avec filtre comme résultat central) ?
3. Peux-tu archiver les lignes de commande des MC de référence ? Sans elles, `TR_main` n'est pas reproductible à l'identique.
4. Quelles valeurs d'IMU (biais, VRW) prendre comme référence pour ENCORE ? Elles sont [SUPPOSÉ] ici.

## (8) Terrain : actus

Sans objet pour ce rôle.

---

## Critique croisée (cycle 1) — ajoutée à 03:12, heure de Paris

### C1. Réconciliation avec le Théoricien (`theoricien/mc_kf.py`, 42/42, 41/41, 40/40)

Deux expériences sur les **mêmes 20 graines** (i = 0–19 : mêmes vrais états que `TR_main` et que `E_main` / `E_orb`, même flux de bruit de navigation). J'ai ajouté une option `sub=9` à `R/mc_ekf.py` : propagation et mesures toutes les 5 s au lieu de 45 s. La version d'avant est conservée dans `R/mc_ekf_v1.py`. Dans les deux expériences, **mon EKF garde le biais d'accéléromètre (3e-4 m/s²) et la propagation non linéaire**.

| Variante (n = 20, graines 0–19) | Cadence | Altimètre | TRN | Succès | Nav à la porte (méd., 3D) | Erreur de porte (méd.) | Apparié |
|---|---|---|---|---|---|---|---|
| `E_main` (rapport principal) | 45 s | < 20 km, 1 m + 1 % h | < 5 km, 20 m | 10/20 | 21,1 m | 39,4 m | — |
| **(a)** `R_a` : paramètres du Théoricien | 5 s | dès l'allumage, max(1 m ; 0,2 % h) | < 5 km, max(5 m ; 0,5 % h) | **20/20** [83,9–100] | 1,9 m | 5,0 m | contre `E_main` : +10 / −0, **p = 0,002** |
| `E_orb` (rapport principal, 20 premiers des 91) | 45 s | < 20 km, 1 m + 1 % h | < 30 km, max(20 m ; 0,5 % h) | 17/20 (72/91 sur n = 91) | 13,2 m | 20,2 m | — |
| **(b)** `R_b` : Orbilander à 5 s seulement | 5 s | idem `E_orb` | idem `E_orb` | **20/20** [83,9–100] | 5,9 m | 12,5 m | contre `E_orb` : +3 / −0, p = 0,25 |

Le NEES reste cohérent : 9,45 en (a) et 9,29 en (b), pour 9 attendus, avec 0/39 nœuds hors bande pour le NEES à 9 états. [VÉRIFIÉ : `R/s_a.txt`, `R/s_b.txt`, `R/pair.py`]

**Verdict.** La différence vient de la **qualité de navigation en fin de descente, fixée par la cadence et le σ des mesures**. Elle ne vient ni d'une différence de modèle (KF linéaire contre EKF non linéaire), ni du biais IMU, ni de la propagation.
- Avec les paramètres du Théoricien, mon EKF retrouve ses 100 %, malgré le biais d'accéléromètre et la propagation non linéaire.
- Avec mes propres capteurs (σ TRN de 20 m en plancher) mais à 5 s, les 3 échecs de `E_orb` sur ces graines disparaissent.
- Le mode d'échec « fin d'horizon » (affirmations 3, 4 et 10 du rapport principal) n'apparaît donc que si la navigation reste à ≳ 10–20 m sous 1 km.
- Le passage de 45 s à 5 s divise ce niveau par ~3 et supprime aussi les à-coups d'estimé de 10–20 m juste avant les replanifications 36 et 38.
- **Hypothèse [SUPPOSÉ]** : c'est ce lissage, plus que le niveau d'erreur lui-même, qui compte. Dans `E_orb`, succès et échecs avaient la même erreur à la porte (12,7 contre 14,7 m).

**Conséquence pour le papier.** Mon 79 % est un résultat de **capteur lent** (une mesure par nœud de 45 s), pas un résultat de guidage. Il faut donc :
- mettre la **cadence de mesure et la qualité de navigation sous 1 km** dans la spécification ;
- montrer la sensibilité du dernier segment (2 replanifications sous 700 m) à une navigation de 10–20 m. C'est l'objection qu'un relecteur verra. Orbilander annonce < 25 m à 5 km ; GLASS (Veille B, aff. 7) a 38 m d'erreur de navigation en position au contact, à 99,73 %, sur la Lune.
- **Les 3 m du Théoricien sont optimistes** pour une TRN seule. La moitié haute de la plage (5–20 m sous 1 km) est celle d'un relecteur sceptique. Sans NDL ni lidar, il faut publier les deux.

**Failles de `mc_kf.py`** (lu en entier).
1. **Erreur de navigation simulée hors de la dynamique vraie** : $e$ suit un double intégrateur linéaire, et les vraies mesures ne sont jamais calculées sur la trajectoire. La cohérence du filtre (NEES) est donc **garantie par construction** et ne teste rien. Le gradient de gravité ($\omega^2T^2\approx1{,}5$ sur 1800 s) est absent de la vraie erreur. Mon EKF montre que ce n'est pas grave (NEES ≈ 9), mais `mc_kf` ne peut pas le montrer seul.
2. **Altimètre** : $H$ = verticale du **site** ($C^TU_H$), et non la radiale locale. À 28 km d'altitude, loin du site, il mesure une composante qu'un vrai altimètre ne voit pas directement. C'est un peu optimiste, d'importance mineure, et non quantifié.
3. **Pas de biais d'accéléromètre** (bruit blanc seul), et **pas de bruit d'exécution de poussée sur la vérité** : `QA` n'entre que dans l'erreur d'estimé. La vérité suit exactement la poussée commandée. Même défaut chez moi.
4. L'erreur d'estimé **agit bien sur la commande** : `est()` sert aux replanifications et la phase verticale tient $e$. La vérité est **bien dispersée** (1,5 km / 1,5 m/s par axe). Pas de faille sur ces deux points.
5. Paramètres des capteurs : TRN σ = 5 m en plancher à 0,2 Hz, altimètre à 0,2 % h. C'est optimiste face à Orbilander (< 25 m à 5 km) et à GLASS (38 m au contact), mais compatible avec un lidar (amzajerdian2026tsl, Tab. 1, via Veille B).
6. P0 RF avec coupure d'1 h (pire cas, 674 / 1985 / 668 m) : c'est le bon choix pessimiste ; le mien (τ = 0, RF continu, diagonale) est plus doux.

### C2. Jugement des affirmations des autres agents

**Théoricien**

| Affirmation | Jugement | Utilité (1–5) | Objection principale |
|---|---|---|---|
| A1, P0 RF 6×6 (τ = 0 et 2 h, coupure d'1 h) | **Vérifié** : il retrouve les normes de `tau_bias_synth.txt` (2200 / 648 m) | 4 | Coupure d'1 h [SUPPOSÉ] ; la matrice 6×6 devrait remplacer ma diagonale |
| A4–A5, 100 % dans les 3 cases, « la part navigation disparaît » | **Plausible, conditionnel** : reproduit par mon EKF avec ses capteurs (20/20). **Faux comme énoncé général** : avec des mesures à 45 s, 50 % (TRN < 5 km) et 79 % (n = 91) | 4 | Ce n'est vrai que si la navigation sous 1 km est de quelques mètres : la marche existe en cadence et σ, pas en $h_{\text{TRN}}$ ∈ [5, 20] km |
| A6, τ ne joue que sur les ergols (−0,4 kg en médiane) | Plausible (n = 40, apparié) | 3 | Non testé avec une navigation de 20 m à 45 s, où τ pourrait de nouveau compter |
| Q35 « tranché » | **Partiellement** | 3 | Tranché pour une navigation de quelques mètres ; à 45 s et 20 m, ma lecture littérale (TRN < 5 km) donne une marche (50 % contre 79 % à 30 km, n = 20 et 91) |
| B1, banc 1-D dégénéré | **Vérifié** (algèbre simple, contrôle numérique à 90,22 kg) | 4 | Aucune : elle invalide proprement les bancs du 14 |
| B3–B5, pas de contre-exemple propre à $\rho'<0$ | Plausible, numérique sur ~600 sous-problèmes, pas une preuve | 2 | L'hypothèse « exact faisable » du Th. 20 de Luo n'a pas été relue : peut-être déjà couvert |

**Veille A**

| Affirmation | Jugement | Utilité | Objection |
|---|---|---|---|
| Pas d'antériorité de la règle de trust region | Plausible (absence de preuve, API arXiv mal adaptée) | 3 | La règle compte peu maintenant : le mode dominant n'est plus le saut d'estimé |
| Buerger & Cannon 2025 : $\mathcal S$ fixe + recherche linéaire sur l'état initial | Vérifié (lu en entier, Alg. 1) | 3 | **L'ablation vaut un petit test** (20 tirages, pire cas RF + TRN à 5 km) pour défendre la règle face à un relecteur. Ce n'est pas prioritaire : la règle n'est plus le facteur limitant |
| York, Geller & Woffinden 2025, LinCov GAUSCOV | Vérifié (lu en entier) ; **aucun exemple numérique** et aucune contrainte d'inégalité (aff. 9 de Veille A) | 2 | **Ne vaut pas un test cette semaine** : nos échecs sont des changements d'ensemble actif et des infaisabilités en fin d'horizon, invisibles pour une LinCov linéarisée. Au mieux, une présélection de la grille, à valider par MC |
| Upadhyay et al. 2026 : ni antériorité ni contre-exemple de P18 | Plausible | 1 | Sans enjeu pour l'IAC |

**Veille B**

| Affirmation | Jugement | Utilité | Objection |
|---|---|---|---|
| **orphee2023glass**, succès en fonction de l'instant d'accrochage de la TRN (≈ 100 % si ≥ 6,5 km d'altitude, < 80 % sous ~3 km, T/W 1,54) | Vérifié (lu en entier, Fig. 20–21 lues graphiquement) | **5** | **C'est une antériorité qui tue le candidat 2 comme papier autonome** (« le succès dépend de l'altitude d'accrochage de la TRN » est publié pour un T/W voisin). **Elle ne tue pas le candidat 2 comme section** du 1 : notre apport est la CR3BP, le déphasage τ de l'orbiteur, le guidage convexe, Encelade et, d'après cette nuit, la **cadence**. Notons que GLASS trouve un seuil (~3–6 km) qui ressemble plus à mon `E_main` (TRN < 5 km, 50 %) qu'au 100 % du Théoricien. Leur TRN est à 1 Hz mais avec des erreurs réalistes de carte |
| Critère 99,73 % avec 10 % de risque consommateur, 2000 tirages (Hanson & Beard) | Vérifié | 5 | Notre n (20–100) est loin. Il faut ≥ 300 tirages sans échec pour une borne basse de 99 % : le budget de calcul des nuits restantes est le vrai frein |
| amzajerdian2026tsl, altimétrie lidar 60 km → 2 m à 20 Hz, TRN 20 → 5 km | Vérifié (Tab. 1) | 4 | Spécifications « projetées » d'un brassboard, pas de vol. Elles justifient des mesures ≤ 5 s et un altimètre dès l'allumage |
| NDL < 1 cm/s mais plafonné à 218 m/s de vitesse de visée | Vérifié (planches IM-1) | 4 | Important : sous 5 km, le NDL donnerait la vitesse au cm/s. C'est ce qui rendrait la navigation de quelques mètres du Théoricien crédible |

**Terrain**

| Affirmation | Jugement | Utilité | Objection |
|---|---|---|---|
| Altimètres L4 de l'ESA à 20–100 km TBC (1-13318, 1-13355) | Plausible (preuve faible : agrégateurs) | **4** | **Oui, cela change le scénario** : l'altimètre doit être actif dès l'allumage (~28 km), comme chez le Théoricien. Mon `halt` = 20 km était trop restrictif. Mais l'altimètre n'observe que la verticale : il ne règle pas l'erreur horizontale de 0,5–1 km avant la TRN (mon aff. 3), qui reste le levier |
| Créneau FDIR entre 1-13392 et 1-13409 | Plausible, preuve faible | 3 | 1-13409 demande des replis en cas d'infaisabilité : c'est exactement notre mode « fin d'horizon ». Bon argument d'actualité pour une porte molle ou un repli |
| Porte de 50 m « 20 fois plus stricte » que l'exigence ESA (1 km TBC) | Plausible | 3 | Publier les deux critères, d'accord |
| Date d'atterrissage de L4 non fixée (2052 à fin des années 2050) | Plausible | 3 | Rend l'hypothèse « TRN optique impossible » incertaine dans les deux sens |

### C3. Ce que je change dans mes conclusions
- Le « 79 % » de mon rapport principal **n'est pas le cas principal**. C'est la variante « capteurs lents à 45 s ». Avec des mesures à 5 s, on a 20/20 dans les deux variantes testées (n = 20 chacune, borne basse 83,9 %).
- Le candidat 1 survit, à condition de :
  1. annoncer la spécification de navigation (cadence ≤ 5 s, σ sous 1 km) ;
  2. montrer la courbe de dégradation : 45 s / 20 m donne 50–79 %, 5 s donne 100 % ;
  3. traiter la fin d'horizon (porte molle ou repli, ce qui sert aussi 1-13409).
- Candidat 2 : orphee2023glass interdit d'en faire un papier distinct. En section du 1, l'axe le plus neuf est **cadence × qualité TRN × $h_{\text{TRN}}$ × τ** en CR3BP. Il reste moins de 150 tirages par case : n = 20 ici.
- Livrables ajoutés : `R/R_a.jsonl`, `R/R_b.jsonl`, `R/s_a.txt`, `R/s_b.txt`, `R/pair.py`, `R/mc_ekf_v1.py` (version d'avant la cadence fine) ; `R/mc_ekf.py` avec les options `sub`, `altmax`, `ptrn`. La variante (c) (Orbilander à 5 s, σ TRN de 5 m) n'a pas été lancée, faute de temps.
