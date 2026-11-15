# Rapport Reviewer / expérimentateur — nuit du 15 nov. 2026, cycle 2 (P25 : remèdes de guidage)

Dossier : `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle2/reviewer/` (noté `R2/` ci-dessous). Repo non modifié. Lignes de commande exactes : `R2/CMDS.txt` (scripts `run_all.sh`, `run_nr.sh`).

**Sigles.** RTI (Real-Time Iteration), SCvx (Successive Convexification), EKF (filtre de Kalman étendu), TRN (Terrain-Relative Navigation), MC (Monte Carlo).

**Notations.** Nouveaux symboles, signalés :
- $B_r$, $B_v$ : demi-largeurs de la boîte terminale (30 m, 0,5 m/s par axe, repère du site) ;
- $w_g$ : poids de la pénalité ℓ1 sur l'écart à la porte, relatif à $\lambda$ = 1e3 ($w_g$ = 0,1) ;
- $\nu_{fb}$ : seuil de repli sur la commande virtuelle (1e-3) ;
- $k_{\max}^{L}$ : nombre d'itérations aux 2 dernières replanifications (10).

## (1) Résumé en 5 lignes

1. **R1 (porte molle)** sur le cas dégradé E_orb, graines 0–39 : **37/40 = 92,5 % [Wilson 80,1–97,4]**, contre 33/40 = 82,5 % [68,0–91,3]. 4 tirages gagnés, 0 perdu (McNemar exact p = 0,125). R1 supprime **tous les passages sous la surface** (6 → 0). Les 3 échecs restants sont tous des v_h > 0,5 m/s au contact, dus à la loi verticale ad hoc.
2. **R2 (R1 + repli sur le plan précédent si $\nu$ > 1e-3)** : 37/40 aussi, mais **qualitativement pire** que R1. Le repli exécute un plan calculé sur un estimé périmé et réintroduit 2 passages sous la surface (graines 0 et 21). Le bilan apparié avec R1 est de 1 gagné et 1 perdu.
3. **R3 (R2 + 10 itérations aux nœuds 36 et 38)** : résultats **identiques à R2**, tirage par tirage. Les 12 replanifications à $\nu$ > 1e-3 le restent après 10 itérations. **P25 est donc une vraie infaisabilité** du sous-problème linéarisé (poussée max + plancher + boîte), pas une non-convergence de la RTI. C'est le diagnostic le plus utile du cycle.
4. **Non-régression de R1 sur le cas bon** (5 s, paramètres du Théoricien, graines 0–19) : ****20/20 [83,9–100], aucune régression** (0 / 0 apparié contre R_a). Médiane des ergols +0,06 kg (de −0,39 à +3,51 kg) ; erreur de porte max 8,2 m contre 35,6 m**.
5. **Critère du cycle** (≥ 95 % sur 40 tirages appariés) : **non atteint** (92,5 % ; borne de Wilson 80,1 %). Le résidu ne relève plus du freinage mais de la phase verticale (mode (c) du cycle 1). Le prochain remède est une loi verticale qui ne poursuit pas le site à l'horizontale, ou un divert LCvx à la porte.

## (2) Affirmations numérotées

1. [VÉRIFIÉ : `R2/CHK_base.jsonl` contre `cycle1/reviewer/E_orb.jsonl`, graine 0] Le code modifié reproduit exactement la référence quand les remèdes sont désactivés : porte à 63,32 m, ergols 245,845 kg, échec « surface_freinage », dans les deux cas. L'appariement avec E_orb est donc valide.
2. [VÉRIFIÉ : `R2/cmp_R1.txt`] **R1** : 37/40 [80,1–97,4] contre 33/40 [68,0–91,3]. Bilan apparié : +4 / −0, p = 0,125.
   - Ergols : médiane 220,9 kg ; p95 223,4 kg contre 245,4 kg ; max 223,8 kg contre 248,2 kg.
   - Erreur de porte : médiane 17,9 m contre 20,7 m ; max 49,5 m contre 109,0 m. Écart horizontal au contact : médiane 13,1 m, max 45,0 m.
   - Modes d'échec : {v_h : 3} contre {surface : 6, v_h : 1}.
3. [VÉRIFIÉ : `R2/R1.jsonl`, traces des graines 14 et 26] Dans les échecs de R1, la navigation est bonne (6–10 m à la porte). La replanification du nœud 36 reste à $\nu$ = 3,4e-3 et 4,3e-3 ; celle du nœud 38 redescend à ≤ 2e-4. On arrive à la porte à 45–50 m du point visé. La loi verticale (kp = 0,02, kv = 0,3), qui rappelle vers le site, touche alors avec v_h = 1,10 et 1,50 m/s.
4. [VÉRIFIÉ : `R2/cmp_R2.txt`, `R2/cmp_R2_R1.txt`] **R2** : 37/40, +4 / −0 contre E_orb, 1 / 1 contre R1. 12 replis au total.
   - Échecs : graine 0 (surface, −12 m), graine 21 (surface, −26 m), graine 26 (v_h 1,35 m/s).
   - Ergols max 245,7 kg (la queue revient) ; |v_z| max 1,46 m/s.
5. [VÉRIFIÉ : `R2/cmp_R3.txt`, `R2/R3.jsonl`, comptage des itérations par nœud] **R3** : les 11 replanifications du nœud 36 et les 4 du nœud 38 qui ne convergeaient pas passent bien à 10 itérations ($k$ = 10 dans les traces). Les 12 cas à $\nu$ > 1e-3 restent identiques, et les 40 issues sont identiques à R2. **L'infaisabilité est structurelle.**
6. [VÉRIFIÉ : `R2/cmp_NR.txt`] Non-régression : 20/20 contre 20/20 (R_a), 0 discordance. Ergols : médiane 221,2 kg, max 225,5 kg ; différence appariée médiane +0,06 kg [−0,39 ; +3,51]. Erreur de porte : médiane 4,5 m, max 8,2 m (contre 5,0 et 35,6 m). Écart horizontal au contact : médiane 1,8 m, max 4,3 m. |v_z| max 1,01 m/s.
7. [SUPPOSÉ] Choix de réglage de R1 : $w_g$ = 0,1. La pénalité sur l'écart à la porte (1 m ≈ 0,1) est inférieure à celle de la commande virtuelle (1 m de défaut de dynamique ≈ 1), mais supérieure au coût de 1 kg d'ergols (≈ 0,033). **Aucun balayage** de $w_g$, $B_r$, $B_v$.

## (3) Résultats (pertinence Encelade 4/5 : c'est le mode d'échec dominant du candidat 1 avec une navigation à 45 s)

| Configuration | n | Succès | Wilson 95 % | Apparié | Ergols méd. / p95 / max | Passages sous la surface | Replis |
|---|---|---|---|---|---|---|---|
| E_orb (référence dégradée, cycle 1) | 40 | 33 | [68,0 ; 91,3] | — | 221,0 / 245,4 / 248,2 | 6 | — |
| **R1** porte molle (boîte ±30 m, ±0,5 m/s, ℓ1, plancher dur) | 40 | **37** | [80,1 ; 97,4] | +4 / −0, p = 0,125 | 220,9 / 223,4 / 223,8 | **0** | 0 |
| R2 = R1 + repli si $\nu$ > 1e-3 | 40 | 37 | [80,1 ; 97,4] | +4 / −0 (1 / 1 contre R1) | 221,0 / 224,4 / 245,7 | 2 | 12 |
| R3 = R2 + 10 itérations aux nœuds 36 et 38 | 40 | 37 | [80,1 ; 97,4] | identique à R2 | idem R2 | 2 | 12 |
| R_a (cas bon, 5 s, cycle 1) | 20 | 20 | [83,9 ; 100] | — | 221,0 / — / 224,9 | 0 | — |
| **R1 sur le cas bon** (non-régression) | 20 | **20** | [83,9 ; 100] | 0 / 0 contre R_a | 221,2 / 224,6 / 225,5 | 0 | 0 |

Remède retenu : **R1**. Le repli est nuisible et les itérations supplémentaires sont inutiles.

## (4) Ce qui n'a pas marché

- **≥ 95 % non atteint** sur le cas dégradé. Les 3 derniers échecs sont dans la phase verticale : avec une porte à 35–50 m, la loi pilotée arrive avec v_h > 0,5 m/s.
- **Le repli (R2) est contre-productif** : exécuter le plan décalé revient à ignorer la correction de navigation pendant 45–90 s, à 200–650 m d'altitude.
- **10 itérations (R3) ne changent rien** : ce qui manque, c'est l'autorité ou la faisabilité, pas la convergence.
- **Rien n'est balayé** ($w_g$, $B_r$, $B_v$). La boîte de 30 m est arbitraire ; à 50 m, R1 aurait peut-être aussi supprimé la commande virtuelle au nœud 36.
- La « marche sous 5 km » et le biais de carte (autres questions de l'angle du cycle) n'ont pas été testés : pas de temps sur un seul cœur.

## (5) Livrables (`R2/`)

- `mc_ekf.py` : options `soft`, `br`, `bv`, `wg` (R1, implémentées dans la copie locale `mc_term_TR.py`, fonction `sub`), `fb` (R2) et `kmaxl` (R3) ; compteur `n_fallback`.
- `cmp2.py` : comparaison appariée (Wilson, McNemar exact, ergols appariés, modes d'échec).
- Résultats : `R1.jsonl`, `R2.jsonl`, `R3.jsonl`, `NR_R1.jsonl`, `CHK_base.jsonl` ; `cmp_R1.txt`, `cmp_R2.txt`, `cmp_R2_R1.txt`, `cmp_R3.txt`, `cmp_R3_R1.txt`, `cmp_NR.txt`.
- `CMDS.txt`, `run_all.sh`, `run_nr.sh`. **La ligne NR_R3 de `run_all.sh` a été annulée** : c'est R1 qui a été testé en non-régression.

## (6) Avocat du diable

**Le remède est-il de la triche au regard du critère de succès ?** Non, pour trois raisons :
- Le critère de succès porte sur le **contact** (vrai état : |v_z| ≤ 1,5 m/s, v_h ≤ 0,5 m/s, r_h < 100 m, pas de passage sous la surface en continu, ergols ≤ 274 kg). Il est inchangé.
- La porte est une **cible interne du guidage**. La rendre molle ne relâche aucun critère de succès.
- Le plancher de 40 m reste dur, et les ergols ne bougent pas (médiane −0,0 kg appariée).

Il y a cependant deux réserves honnêtes :
- R1 **déplace** le risque vers la phase verticale : écart horizontal au contact jusqu'à 45 m, et c'est là que restent les 3 échecs. Avec un critère de précision plus strict, par exemple r_h < 20 m, R1 perdrait une partie de son gain. Il faut **publier la distribution de r_h**, pas seulement le taux de succès.
- La boîte de 30 m et $w_g$ ont été choisis une seule fois, sans balayage. C'est un réglage, et un relecteur demandera la sensibilité.

**Publiable ?** Comme **sous-section** du candidat 1, oui. Un relecteur MPC y reconnaîtra les remèdes standard (ensemble terminal plus coût terminal, repli sur la solution décalée : buerger2025etube, Th. 1 et Alg. 1, lu en entier par Veille A). Deux résultats ont un intérêt propre :
- dans une descente à horizon décroissant, le repli classique est **nuisible** : il exécute un plan à navigation périmée près du sol ;
- l'infaisabilité du nœud 36 n'est **pas** une non-convergence de la RTI.

En revanche, comme contribution, c'est mince : il n'y a ni preuve de faisabilité récursive, ni ensemble terminal invariant (impossible au sens classique avec un horizon décroissant, P25).

**Ce qui reste artificiel** :
- la loi verticale ad hoc ;
- la cadence de 45 s du cas dégradé : avec de bons capteurs, le problème disparaît presque, comme au cycle 1 ;
- la porte fixe à 50 m ;
- l'absence de bruit d'exécution de poussée sur la vérité.

## (7) Questions pour Aug

1. Quel critère de précision au contact veux-tu défendre : r_h < 100 m comme ici, < 20 m, ou l'exigence ESA de 1 km TBC ? Le jugement sur R1 en dépend.
2. Préfères-tu traiter P25 côté guidage (porte molle + divert LCvx à la porte) ou côté exigence capteur (cadence ≤ 5 s) ? Le cycle 1 montre que la seconde voie suffit.

## (8) Terrain : actus

Sans objet pour ce rôle.

---

## Critique croisée du cycle 2 : rapport du Théoricien (ajoutée à 04:33, heure de Paris)

### (b) Test : R1 + β constant (`bconst=1`, β = 3 %) contre R1, E_orb, graines 0–19, appariés

Commande archivée dans `CMDS.txt`. Fichiers : `R1B.jsonl`, `cmp_R1B_R1.txt`.

| | R1 (β décroissant, 3 % → 0) | R1 + β constant 3 % |
|---|---|---|
| Succès | **19/20 = 95 %** [76,4 ; 99,1] | **13/20 = 65 %** [43,3 ; 81,9] |
| Apparié | — | **0 gagné, 6 perdus, McNemar exact p = 0,031** |
| Replanifications à $\nu$ > 1e-3, nœud 36 / nœud 38 | 4/20 et 0/20 | **14/20 et 6/20** |
| Erreur de porte médiane / max | 14,2 / 45,2 m | 33,7 / 144,7 m |
| Ergols appariés (succès communs) | — | +0,68 kg en médiane |
| Modes d'échec | v_h : 1 | v_h 4, v_z 3, r_h 1, surface 1 |

[VÉRIFIÉ : sorties ci-dessus] **La prédiction du Théoricien est réfutée** : β constant n'enlève pas la commande virtuelle aux nœuds 36 et 38, il la multiplie par 3,5 au nœud 36. L'explication est algébrique (voir (a), T3).

### (a) Jugement des affirmations

| Affirmation | Jugement | Utilité (1–5) | Objection / preuve |
|---|---|---|---|
| **T1** : 100 → 73 → 53 → 40 % pour $h_{\text{TRN}}$ = 5 → 3 → 2 → 1 km, n = 15 | **Plausible** | 4 | Monotone, ordre de grandeur de GLASS, 3 km contre 1 km p = 0,031. Mais n = 15, intervalles de ±20 points, et **pas de case de référence à 5 km avec la même TRN** : il compare à « carte 50 m, critère carte », ce qui n'est pas la même case. « Pas de marche franche » ne se tranche pas à n = 15 : l'écart 5 → 3 km (≈ 27 points) n'a pas de test apparié propre |
| **T1, changement de mode** (vertical à 3 km, surface à 1 km) | Plausible | 4 | Cohérent avec mes modes (a)/(b)/(c) du cycle 1 |
| **T2** : biais de carte transmis en entier, guidage intact | **Plausible, presque tautologique** | 3 | Un biais constant inconnu et non observable (la TRN est la seule mesure horizontale) passe forcément dans l'estimé : c'est un résultat d'observabilité, pas de guidage. Le message utile est la spécification ($\sigma_{\text{carte}} \lesssim$ 30 m pour 100 m vrais) et le choix du repère du critère. Le passage sous la surface à 300 m (conflit biais vertical / altimètre) n'est pas diagnostiqué |
| **T3, algèbre du lemme** | **Vérifiée** | 4 | Avec $h=T/2$ : vitesse $\delta v+(a_1+a_2)h=0$ et position $\delta r+\delta vT+a_1\cdot\tfrac{3h^2}{2}+a_2\cdot\tfrac{h^2}{2}=0$. Cela donne $a_1=-4\delta r/T^2-3\delta v/T$ et $a_2=4\delta r/T^2+\delta v/T$. La borne $\max\lvert a\rvert\le4\lvert\delta r\rvert/T^2+3\lvert\delta v\rvert/T$ par axe, puis $\sqrt3$ pour passer à la norme : correct. Les valeurs numériques sont exactes : 2,52 m au nœud 36 et 0,32 m au nœud 38 avec $\mu=\beta_j\rho$, $\rho\approx0{,}178$ m/s² ; 25 m et 6,2 m pour β = 3 % |
| **« Poussée maximale du nœud 12 à la fin »** | **Vérifié sur mon nominal** (`nominal.pkl` recalculé) | 3 | $\lVert u\rVert/\rho$ ≥ 0,998 dès le nœud 9, = 1,000 des nœuds 11 à 39. Les nœuds 0–2 sont aussi saturés, avec un arc balistique aux nœuds 3–8 : profil bang–off–bang. Vrai « du nœud 11 », à un nœud près |
| **T3 appliqué, « la marge est la réserve $\beta_j$ »** | **Faux** | — | **C'est l'erreur qui fait échouer la prédiction.** Dans le sous-problème de replanification au nœud $j$, la borne de poussée vaut $(1-\beta_j)\rho$ ; le plan de référence (décalé) a été calculé avec $(1-\beta_{j-4})\rho$. La marge utilisable est donc $\mu_j=(\beta_{j-4}-\beta_j)\rho$, pas $\beta_j\rho$. Avec β décroissant linéaire, $\beta_{j-4}-\beta_j=0{,}003$, ce qui coïncide par hasard avec $\beta_{36}$ = 0,003 : ses nombres de 2,5 et 0,3 m sont justes, mais pour une autre raison. **Avec β constant, $\mu_j=0$** : aucun saut n'est absorbable, d'où les 14/20 replanifications à $\nu$ > 1e-3 au nœud 36. La réserve n'aide que si le planificateur a le droit de la **consommer** en fin d'horizon |
| **Remède proposé** (β constant) | **Réfuté par MC** (19 → 13/20, p = 0,031) | — | Le remède correct que suggère le lemme bien posé est l'inverse : **β plus grand en milieu de descente, relâché vers 0 sur les 2 dernières replanifications** (par exemple β = 3 % jusqu'au nœud 32, puis 0). Cela donne $\mu_{36}=0{,}03\rho$, soit environ 25 m garantis. Non testé |
| **T3, « prouvable pour le sous-problème, pas en boucle fermée »** | Plausible | 3 | D'accord. Il faut ajouter que les conditions (ii) trust region et (iii) plancher ne sont pas vérifiées sur nos traces, et que le lemme (paliers constants) ne dit rien de la direction : son « affinement latéral » est [SUPPOSÉ] |
| **Affinement « direction critique = verticale »** | Plausible | 3 | Cohérent avec les échecs « surface » (estimé trop haut ⇒ plongée), mais mes échecs résiduels de R1 sont horizontaux (v_h). Les deux directions comptent, selon le remède |

### Ce que je retiens
- **Le lemme T3 est juste et utile**, à condition de corriger la définition de la marge : c'est l'écart entre la borne du plan de référence et celle du sous-problème. Cela en fait un argument de **conception du profil de réserve β(t)**, ce qui rend P25 démontrable en section. C'est aussi plus propre que ma porte molle, qui reste un réglage.
- **Test prioritaire au cycle suivant** : R1 + « β = 3 % jusqu'au nœud 32, puis 0 » (consommation de la réserve en fin d'horizon), apparié avec R1 sur 40 graines.
- **Ne pas écrire « β constant »** dans DECISION.md ni dans le papier : c'est mesuré comme nuisible.
