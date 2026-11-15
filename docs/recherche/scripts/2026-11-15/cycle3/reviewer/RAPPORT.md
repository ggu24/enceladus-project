# Rapport Reviewer / expérimentateur — nuit du 15 nov. 2026, cycle 3 (P25 : guidage corrigé, lemme corrigé)

Dossier : `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle3/reviewer/` (noté `R3/` ci-dessous). Repo non modifié. Lignes de commande exactes : `R3/CMDS.txt` (et `run_all.sh`).

**Sigles et notations.**
- RTI (Real-Time Iteration), EKF (filtre de Kalman étendu), TRN (Terrain-Relative Navigation), MC (Monte Carlo).
- $\nu$ : commande virtuelle ; $r_h$ : écart horizontal au contact ; $k_p$ : gain de rappel horizontal de la loi verticale.
- $\beta_j$ : réserve de poussée du planificateur ; $\mu_j=(\beta_{j-4}-\beta_j)\rho$ : marge du lemme corrigé.
- R1 : porte molle du cycle 2 (boîte ±30 m / ±0,5 m/s, ℓ1, $w_g$ = 0,1, plancher dur).

## (1) Résumé en 5 lignes

1. **Critère atteint par V1** (R1 + « atterrir où l'on est » : $k_p$ = 0, amortissement de $v_h$ seul) sur le cas dégradé E_orb, graines 0–39 : **40/40 = 100 % [Wilson 91,2–100]**. Apparié : contre E_orb, 7 gagnés et 0 perdu (McNemar exact p = 0,016) ; contre R1, 3 gagnés et 0 perdu. Ergols inchangés (médiane −0,03 kg) ; $v_h$ max 0,14 m/s.
2. **V2** (V1 + réserve libérée : β = 3 % jusqu'au nœud 32, puis 0) donne aussi 40/40. Il coûte **+0,78 kg** (médiane appariée) et n'apporte aucun gain de succès sur V1.
3. **Le lemme corrigé prédit la bonne répartition des replanifications à $\nu$ > 1e-3.**
   - V1 (β décroissant, Δβ = 0,003 à chaque replanification) : 8/40 au nœud 36, 0 ailleurs.
   - V2 (Δβ = 0 aux nœuds 4–32, Δβ = 0,03 au nœud 36) : l'infaisabilité **migre** vers les nœuds 28 (3/40) et 32 (10/40), et tombe à 1/40 au nœud 36.
   - Ce test pré-enregistré confirme que la marge utile est l'**écart de réserve entre deux replanifications**, et non la réserve elle-même.
4. **Non-régression sur le cas bon** (5 s, paramètres du Théoricien, 20 graines).
   - V2 (V3) donne 20/20, sans perte, mais **dégrade la précision** : $r_h$ p95 29,3 m contre 3,3 m, max 30,9 m contre 4,3 m. L'infaisabilité des nœuds 24–32 est absorbée par la boîte de 30 m.
   - V1 sur le cas bon : **20/20, aucune régression** (0/0 apparié). Ergols +0,03 kg ; $r_h$ max 7,4 m contre 4,3 m ; aucune replanification à $
u$ > 1e-3.
5. **Avocat du diable** : présentable à l'IAC comme sous-section « faisabilité en fin d'horizon » du candidat 1, avec V1 comme recommandation et le lemme corrigé comme règle de dimensionnement de β(t). Il manque :
   - n ≥ 300 ;
   - un critère de précision assumé (V1 pose jusqu'à 46 m du site) ;
   - la sensibilité à la boîte et à $w_g$ ;
   - L4, IPOPT et le bruit d'exécution.

## (2) Affirmations numérotées

1. [VÉRIFIÉ : `R3/cmp_V1.txt`] Comparaison V1 / R1 / E_orb sur les graines 0–39.

   | | V1 | R1 | E_orb |
   |---|---|---|---|
   | Succès | 40/40 | 37/40 | 33/40 |
   | $r_h$ (médiane / p95 / max) | 13,8 / 37,8 / 46,2 m | 13,1 / 24,4 / 45,0 m | 12,8 / 26,4 / 41,1 m |
   | $v_h$ max | 0,14 m/s | 1,50 m/s | 0,69 m/s |
   | Ergols (médiane / p95 / max) | 220,8 / 223,3 / 223,5 kg | — | 221,0 / 245,4 / 248,2 kg |
   | Replanifications à $\nu$ > 1e-3 par nœud | {36 : 8} | {36 : 8} | {36 : 13, 38 : 22} |

2. [VÉRIFIÉ : `R3/cmp_V2.txt`, `R3/cmp_V2_Eorb.txt`] V2 : 40/40 [91,2–100].
   - Contre V1 : 0 gagné, 0 perdu ; ergols +0,78 kg en médiane (max 227,5 kg). Contre E_orb : 7 gagnés, 0 perdu, p = 0,016.
   - $r_h$ : 13,6 / 32,7 / 54,8 m.
   - Replanifications à $\nu$ > 1e-3 : {28 : 3, 32 : 10, 36 : 1}.
3. [VÉRIFIÉ : comptages ci-dessus, et algèbre du cycle 2 (critique croisée)] **Prédiction du lemme corrigé.** La marge garantie au nœud $j$ est $\mu_j=(\beta_{j-4}-\beta_j)\rho$, avec un saut absorbable garanti $\delta r^*=\mu_jT_j^2/(4\sqrt3)$.
   - V1 : $\mu_{36}$ = 0,003ρ, d'où $\delta r^*$ ≈ 2,5 m. Les sauts réels de 10–20 m donnent bien $\nu$ > 1e-3 dans 8/40 cas.
   - V2 : $\mu_{36}$ = 0,03ρ, d'où ≈ 25 m, et 1/40 cas. Mais $\mu$ = 0 aux nœuds 28 et 32, d'où 3/40 et 10/40.
   - Le nœud 38 reste à 0 : la boîte de R1 absorbe le résidu, qu'aucun Δβ ne couvre.
   - Le lemme ne donne qu'une condition suffisante. Il ne prédit pas l'absence de problème aux nœuds 4–24, où l'arc balistique des nœuds 3–8 et le grand $T$ laissent d'autres degrés de liberté.
4. [VÉRIFIÉ : `R3/cmp_V3.txt`] V3 (V2 sur le cas bon) : 20/20, 0/0 apparié contre R_a ; ergols +0,73 kg ; $r_h$ 3,7 / 29,3 / 30,9 m contre 2,0 / 3,3 / 4,3 m ; $|v_z|$ max 1,30 m/s. Replanifications à $\nu$ > 1e-3 : {24 : 3, 28 : 4, 32 : 5, 36 : 3, 38 : 1}, contre {36 : 2, 38 : 5} pour R_a. **Le palier de β constant jusqu'au nœud 32 crée des infaisabilités, même avec une bonne navigation.**
5. [VÉRIFIÉ : `R3/cmp_V1good.txt`] V1 sur le cas bon : 20/20 [83,9–100], 0/0 apparié contre R_a ; ergols +0,03 kg ; $r_h$ 3,8 / 7,4 / 7,4 m (contre 2,0 / 3,3 / 4,3 pour R_a et 1,8 / 2,8 / 4,3 pour R1 sur le cas bon) ; $v_h$ max 0,03 m/s ; $|v_z|$ max 1,01 m/s ; aucune replanification à $
u$ > 1e-3 (R_a : {36 : 2, 38 : 5}). Seul coût : quelques mètres de précision ($k_p$ = 0 ne recentre plus sous la porte).
6. [VÉRIFIÉ : lemme, calcul] **Règle de dimensionnement déduite (non testée).** Pour garantir un saut $\delta^*$ à chaque replanification tardive, il faut $\beta_{j-4}-\beta_j\ge4\sqrt3\,\delta^*/(\rho T_j^2)$. Avec $\delta^*$ = 20 m et ρ ≈ 0,178 m/s², les Δβ requis sont :

   | Nœud | $T_j$ | Δβ requis |
   |---|---|---|
   | 24 | 720 s | 0,0015 |
   | 28 | 540 s | 0,0027 |
   | 32 | 360 s | 0,006 |
   | 36 | 180 s | 0,024 |
   | 38 | 90 s | 0,096 |

   Total ≈ 3,5 % sans le nœud 38, et ≈ 13 % avec. Le nœud 38 ne peut être couvert que par la porte molle, ou il faut le supprimer. Ce profil, croissant vers la fin, est l'opposé du β linéaire actuel. [SUPPOSÉ : condition suffisante, non testée en MC]
7. [SUPPOSÉ] Avec $k_p$ = 0, le lander ne vise plus le site sous la porte : $r_h$ est fixé par l'écart à la porte (jusqu'à ~46 m). Le critère $r_h$ < 100 m le permet ; un critère plus serré, non.

## (3) Résultats (pertinence Encelade 5/5 : c'est le cas principal du candidat 1 avec un filtre réaliste à 45 s)

| Variante | Cas | n | Succès | Wilson 95 % | Apparié | $r_h$ méd. / p95 / max (m) | $\nu$ > 1e-3 par nœud | Ergols méd. / max (kg) |
|---|---|---|---|---|---|---|---|---|
| E_orb | dégradé | 40 | 33 | [68,0 ; 91,3] | — | 12,8 / 26,4 / 41,1 | {36 : 13, 38 : 22} | 221,0 / 248,2 |
| R1 (cycle 2) | dégradé | 40 | 37 | [80,1 ; 97,4] | +4 / −0 contre E_orb | 13,1 / 24,4 / 45,0 | {36 : 8} | 220,9 / 223,8 |
| **V1** = R1 + $k_p$ = 0 | dégradé | 40 | **40** | **[91,2 ; 100]** | +7 / −0 contre E_orb (p = 0,016) ; +3 / −0 contre R1 | 13,8 / 37,8 / 46,2 | {36 : 8} | 220,8 / 223,5 |
| V2 = V1 + β libéré après 32 | dégradé | 40 | 40 | [91,2 ; 100] | 0 / 0 contre V1 | 13,6 / 32,7 / 54,8 | {28 : 3, 32 : 10, 36 : 1} | 221,5 / 227,5 |
| R_a (référence) | bon | 20 | 20 | [83,9 ; 100] | — | 2,0 / 3,3 / 4,3 | {36 : 2, 38 : 5} | 221,0 / 224,9 |
| V3 = V2 | bon | 20 | 20 | [83,9 ; 100] | 0 / 0 | 3,7 / 29,3 / 30,9 | {24 : 3, 28 : 4, 32 : 5, 36 : 3, 38 : 1} | 221,7 / 226,1 |
| V1 | bon | 20 | **20** | [83,9 ; 100] | 0 / 0 contre R_a | 3,8 / 7,4 / 7,4 | {} (aucune) | 221,2 / 225,5 |

**Recommandation : V1.** Il atteint le critère du cycle (≥ 95 %, borne de Wilson ≥ 87 %) sur le cas dégradé, sans coût en ergols. V2 n'apporte rien et dégrade la précision sur le cas bon : il ne faut pas l'adopter sous cette forme. Il faut tester le profil de la règle 6.

## (4) Ce qui n'a pas marché

- Le profil « β = 3 % jusqu'au nœud 32, puis 0 » est mal choisi : il annule la marge aux nœuds 4–32. Le lemme corrigé l'avait prévu, et je n'aurais pas dû le lancer tel quel. Il a cependant servi de test du lemme.
- Le lanceur automatique de V1 sur le cas bon a planté ; je l'ai relancé à la main à 05:03.
- Toujours aucun balayage de la boîte, de $w_g$ ni de $k_p$. n = 40 seulement (borne de Wilson 91,2 %).

## (5) Livrables (`R3/`)

- `mc_ekf.py` : options `kp` (gain de rappel de la loi verticale) et `brel` (libération de β après le nœud `brel`), en plus de celles du cycle 2. `mc_term_TR.py` est la copie locale avec la porte molle.
- `cmp3.py` : succès, Wilson, $r_h$ (médiane / p95 / max), $\nu$ > 1e-3 par nœud, appariement, échecs.
- Résultats : `V1.jsonl`, `V2.jsonl`, `V3.jsonl`, `V1good.jsonl` ; `cmp_V1.txt`, `cmp_V2.txt`, `cmp_V2_Eorb.txt`, `cmp_V3.txt`, `cmp_V1good.txt`.
- `CMDS.txt`, `run_all.sh`.

## (6) Avocat du diable

**Présentable à l'IAC ?** Oui, comme sous-section du candidat 1, avec un récit propre :
1. le filtre réaliste (cycle 1) fait apparaître P25 ;
2. le diagnostic : infaisabilité structurelle, pas une non-convergence (cycle 2, R3) ;
3. le lemme corrigé explique où et pourquoi (cycle 3, migration de $\nu$ avec Δβ) ;
4. le remède simple (porte molle + loi verticale sans rappel horizontal) donne 40/40.

**Est-ce de la triche ?**
- Le critère de succès est inchangé. $k_p$ = 0 consiste à **accepter de se poser où l'on est**, ce que le critère $r_h$ < 100 m autorise, et ce que font les missions sous la porte de décision (pas de retour au site sans HDA).
- Il faut l'écrire franchement et publier la distribution de $r_h$ : V1 pose jusqu'à 46 m du site sur le cas dégradé.
- Avec un critère de précision de 20 m, V1 perdrait environ 10 % (p95 de 37,8 m).

**Ce qui manque pour un relecteur :**
1. n ≥ 300 sans échec pour une borne de 99 % (orphee2023glass, Veille B) ; ici, la borne de Wilson est 91,2 %.
2. La sensibilité aux réglages : boîte (±30 m), $w_g$, $k_p$, cadence.
3. Le profil de réserve dimensionné par la règle 6, qui reste à tester.
4. Le bruit d'exécution de poussée sur la vérité, l'attitude (3-DoF seulement), et le biais de carte combiné (T2 du Théoricien).
5. L4 (masse et T/W différents), la référence IPOPT, les 4 orbites de Boone (ici, NRHO L2 seule).
6. La loi verticale reste ad hoc ; un divert LCvx à la porte serait plus défendable.

**Ce qui est solide** : l'appariement (mêmes vrais états, même flux de navigation, reproduction vérifiée au cycle 2), le diagnostic de mode, et la prédiction qualitative du lemme corrigé.

## (7) Questions pour Aug

1. Accepter un posé « où l'on est » ($r_h$ jusqu'à ~50 m) dans le papier, ou viser un critère de précision qui impose un divert ?
2. Rédiger le lemme corrigé (marge = Δβ entre replanifications) avec la règle de dimensionnement de β(t) : une page, en sous-section guidage ?

## (8) Terrain : actus

Sans objet pour ce rôle.
