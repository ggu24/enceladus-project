# Ce qui manque au papier d'application n° 1 — v1.5 (Reviewer, nuit du 19 nov. 2026, cycle 3, 04:50–05:30 CET)

*Ce fichier met à jour `scripts/2026-11-19/cycle1/reviewer/MANQUES_PAPIER_v1_4.md` (v1.4, 03:00).*
- *La numérotation des manques reste celle de v1.1 (ROADMAP.md, n° 1–12 ; n° 13–16 ajoutés en v1.4 ; n° 17–18 nouveaux ici).*
- *Les chiffres du cycle 3 sont **exploratoires** et ont été recalculés par moi à partir des .jsonl, avec `reviewer/chk2.py` (définitions de `chk_stats.py`, indépendantes des scripts des agents). Ils sont arrêtés à l'heure indiquée dans `CHECKS_C3.txt`.*

**Sigles.**
- IAC : International Astronautical Congress.
- JGCD : *Journal of Guidance, Control, and Dynamics*.
- MC : Monte Carlo.
- EKF : filtre de Kalman étendu.
- CP : Clopper-Pearson, unilatéral à 90 %.
- RLS : moindres carrés récursifs.
- SCvx : convexification successive.
- IMU : centrale inertielle.

**Notations.**
- $\delta_T$ : déficit relatif de poussée non modélisé ($\delta_T<0$ pour une sur-poussée) ; $\hat\delta_T$ : son estimée.
- $\beta_j$ : réserve au nœud $j$.
- A″ (option `dhat=3`) : borne $\min(1-\beta_j,\,1-\hat\delta_T)\,T_{\max}$ et commande compensée $u/(1-\hat\delta_T)$.
- $\varsigma$ : écart de relaxation.
- $e_u$ : biais d'accéléromètre le long de la poussée.

## 0. Ce qui a bougé depuis v1.4

| # | Manque | v1.4 (03:00) | v1.5 (05:30) | Preuve |
|---|---|---|---|---|
| 3e | Déficit de poussée | 0/30 à 2 %, sans remède | Seuil sans remède mesuré : ≈ 0,6 % sans filet, ≈ 0,8 % avec (cycle 2). Remède A″ implémenté et en cours de MC exploratoire (2000–2029) ; voir §1 | CHECKS_C2 K5–K6 ; CHECKS_C3 |
| 13 | Garde-fou | implémenté ; replis a/b/c | Le repli (b) **non conditionné a causé un crash** (1021, cycle 2). **Il est maintenant conditionné** ($\nu\approx0$ et $\lvert\Delta\hat\delta_T\rvert<10^{-3}$, sinon (a) prolongé puis (c)) et **testé** : 1021 passe d'un crash (h_min −53,6 m) à un succès (55,4 m). | CHECKS_C3 K3 [VÉRIFIÉ : jsonl] |
| 17 (nouveau) | Plancher d'altitude entre les nœuds | — | Contrainte aux sous-nœuds (Hermite) ajoutée sous 1,5 km. **Mais la plongée de 1021 venait du repli (b), pas de l'absence de plancher entre les nœuds** : avec (b) corrigé, hsub ne change rien sur 1021 (h_min 55,37 contre 55,43 m). La contrainte est sautée quand la référence est sous la surface (défaut hérité). | CHECKS_C3 K3, REVIEW_PLANS_C3 I4 |
| 18 (nouveau) | Enveloppe bilatérale (sur-poussée) | non testée | MC exploratoire $\delta_T=-1\,\%$ en cours (2060–2089). Le modèle donne un Isp gratuit de +1 % (débit = commande) : **l'écart d'ergols à $\delta_T<0$ n'est pas interprétable**. L'estimateur du cycle 2 était borné à $[0\ ;0{,}2]$ (aveugle à la sur-poussée) ; le RLS l'est à $[-0{,}05\ ;0{,}10]$. | REVIEW_PLANS_C3 E1, I5 |
| 14 | Exactitude sur les 350 confirmatoires | non mesurée | Rejeu $\varsigma$ des graines 730–789 sans garde-fou **en cours**, partiel à 05:28 (voir CHECKS_C3 K6) | — |

## 1. Où en est le remède (05:19, `CHECKS_C3.txt` K4–K6)

- **A″ à 2 %** (2000–2029) : **30/30**, 0 crash, 1 filet ; h_min min **24,4 m** ; +3,78 kg [+2,88 ; +4,68] contre A à δ = 0. **À δ = 0** : −0,015 kg [−0,10 ; +0,07] contre A. **Le critère de l'ANGLE est atteint** (exploratoire).
- **`dhat=1` sur les mêmes graines** : 28/30, avec deux échecs h_min de 7,9 et 8,85 m. Le « 30/30 » du cycle 2 ne se reproduit pas. A″ gagne +10,4 m de h_min [+8,1 ; +12,8] pour +0,46 kg. Mais cette comparaison confond la borne avec le filtre RLS et hsub (I1). Le garde-fou ne s'est déclenché dans aucun des 120 tirages, donc gb n'y joue pas.
- **Sans remède, sur des graines neuves (2060–2089)** :
  - 0 % : 30/30 ;
  - −1 % (sur-poussée) : 30/30, 0 filet ;
  - +0,8 % : **9/30, filet 30/30, 19 crashs**. Le seuil à 50 % est ≈ 0,7 %, plus bas qu'au cycle 2.
- **Rejeu $arsigma$ des graines 730–757** (configuration A, sans garde-fou) : 1 commande exécutée à $arsigma$ = 0,313 (graine 752, ≈ 1,9 kg brûlés sans poussée). Le critère est inchangé sur 28/28.
- **Réserves** :
  - n = 30, exploratoire ;
  - un seul biais d'accéléromètre testé ;
  - le repli (b) conditionné n'est validé que sur les graines de test (1021, 1015) ;
  - hsub n'a pas d'effet mesurable sur 1021, et son effet n'est pas isolé.

## 2. Manques classés par risque de rejet (révisé)

« Nuits » : 20, 21, 22 et 23 pour le calcul ; 24–25 pour l'écriture ; bilan le 26.

| Rang | # | Manque | Risque IAC | Risque JGCD | Statut au 19, 05:30 | Tient avant le 25 ? | Coût |
|---|---|---|---|---|---|---|---|
| **0** | **3e** | **Déficit de poussée** : remède certifiable et confirmatoire | **élevé** | **élevé** | A″ exploratoire 30/30 à 2 %, h_min ≥ 24 m, 0 kg à δ = 0 ; (b) corrigé ; hsub ajouté | **oui** : clôture exploratoire le 20, confirmatoire le 21 | 2 nuits |
| **1** | **19 (nouveau)** | **Réalisme de $\hat\delta_T$** : biais d'accéléromètre $e_u$ (seul 3e-4 m/s² est testé), masse connue, désalignement | moyen | **élevé** | non testé. Erreur ≈ $e_u/\bar a$ : 0,6 % à 100 µg, ≈ 6 % à 1 mg (AVOCAT_DIABLE (a)) | **oui** : balayage $e_u$ ∈ {30, 100, 300} µg × 20 graines à $\delta_T=2\,\%$, le 20 | ½ nuit |
| 2 | 2 | Nouveauté de $\beta^\star$ / P25 face à Ridderhof et Açıkmeşe 2011 | moyen | élevé | énoncé v2 fait ; Açıkmeşe 2011 introuvable en accès ouvert | **oui** pour l'énoncé ; la comparaison chiffrée avec la marge de Ridderhof est **sacrifiée** (texte seulement) | 0 |
| 3 | 11 | P25 dans le code, et maintenant **avec $\hat\delta_T$** : certificat couvert 39 % → ≈ 24 % à 2 % (prévision du Théoricien), H2 fausse | faible | élevé | lemme avec $\beta_{\text{eff}}$ (cycle 2), évaluation numérique ce cycle | **oui** en sous-section « certificat conservateur, jamais faux » | 0 |
| 4 | 7 | Relief | moyen | élevé | OUVERT | **non** en boucle fermée → **sacrifié** (limite déclarée + discussion) | — |
| 5 | 4 | T/W sourcé | moyen | moyen | OUVERT | **oui** au nominal (balayage 1,3 / 1,47 / 1,8) + 30 tirages à 1,3 (le 22) | ½ nuit |
| 6 | 8 | Temps de calcul | moyen | moyen | OUVERT | **oui** (30 tirages sur un cœur, le 22) | ¼ nuit |
| 7 | 14 | $\varsigma$ exécuté sur les 350 confirmatoires | faible | moyen | rejeu en cours (partiel) | **oui** : finir 730–789 le 20 (≈ 25 min) ; les 350 en entier = ~2,5 h-cœur : **non** | ¼ nuit |
| 8 | 10 | Butterfly | faible | faible | OUVERT | **oui** ½ nuit le 22 ; à ne pas sacrifier sans Aug [mémoire, nov. 2026] | ½ nuit |
| 9 | 15 | Cône d'approche | faible | moyen | référence (cycle 1, non convergée à $t_f$ libre) | dans la boucle : **sacrifié** sauf si le 23 est libre | — |
| 10 | 16 | Contact / renversement (3-DoF) | faible | moyen | limite | **oui** en limite + distributions de $v_h$ (déjà dans les jsonl) | 0 |
| 11 | 12 | Artéfacts : masse connue, phase terminale commandée en vitesse, Isp gratuit à $\delta_T<0$ | faible | moyen | à déclarer | **oui** (texte) | 0 |
| 12 | 5 | Référence IPOPT | faible | moyen | OUVERT | **sacrifié** (Klumpp + référence convexe $t_f$ libre suffisent à l'IAC) | — |
| 13 | 3d | Voie verticale, confirmatoire | moyen | élevé | exploratoire (cycle 1) | **inclus dans le confirmatoire du 21** (biais d'altimètre tiré) ou **sacrifié** | 0 |
| 14 | 9 | 1000 tirages | faible | faible | abandonné | — | — |

## 3. Plan révisé des nuits 20–25 (bilan le 26)

### Nuit du 20 : clore le remède, en exploratoire, sur les graines 2100–2299

**Processus 1 (Ingénieur), dans cet ordre :**
1. Finir A″ contre A sur 2000–2029 si c'est incomplet (même plan, déclaré « suite »).
2. A″ à $\delta_T\in\{-1\ ;+0{,}8\ ;+2\}\,\%$ avec $e_u$ réaliste tiré (la classe d'IMU d'ENCORE est à demander à Tomohiro/TUM, Q76), sur 30 graines.
3. **P2′** = `dhat=1` + RLS + gb + hsub sur 10 graines, pour isoler l'effet de la borne (I1).
4. **β* redimensionné** (proposition C, $\beta_0+\delta_{\text{prior}}$ avec $\delta_{\text{prior}}$ = 0,8 % ou 2 %) contre A″, à $\delta_T$ = 2 %, sur 30 graines. Co-critère : h_min ≥ 20 m.

**Processus 2 (Expérimentateur) :**
1. Finir le rejeu $\varsigma$ des graines 730–789 (≈ 40 graines restantes, ≈ 20 min).
2. Balayage de $e_u$ ∈ {30, 100, 300} µg avec A″ à $\delta_T=2\,\%$, sur 3 × 20 graines.
3. Correction de hsub (contrainte non sautée sous la surface), avec un test.

**Fin de nuit :** écrire et hacher le **plan du confirmatoire du 21** (§4), avec la règle de go/no-go suivante :
- **go** si A″ (ou A″ + β* redimensionné) fait ≥ 29/30 à 2 %, 0 crash, h_min ≥ 10 m partout, et ≤ +1 kg à $\delta_T=0$ ;
- **sinon**, le papier présente le déficit comme une **limite**, avec le seuil mesuré et le remède en exploratoire. Pas de confirmatoire du remède dans ce cas.

### Nuit du 21 : confirmatoire pré-enregistré (§4), sur les deux processus
C'est **la** campagne du papier. Rien d'autre ne tourne cette nuit-là.

### Nuit du 22 : compléments

| Processus | Travail |
|---|---|
| 1 | T/W au nominal (1,3 / 1,47 / 1,8), puis 30 tirages à T/W 1,3 avec la configuration finale |
| 1 | Temps de calcul : 30 tirages sur un cœur seul ; médiane, p99 et max par appel ; replis du garde-fou comptés |
| 2 | Butterfly : nominal, puis 30 tirages de la configuration finale |
| 2 | Site vrai co-principal recalculé sur les 350 de A (aucun tirage) |

### Nuit du 23 : réserve
- **Si le confirmatoire du 21 a échoué** ou est incomplet : le refaire sur une plage neuve (1400+), avec un plan amendé, **une seule fois**.
- **Sinon** : relief simplifié (champ gaussien sur l'altimètre et h_min), en exploratoire. Si possible, le cône à $t_f$ libre.

### 24–25 : écriture et figures. Bilan le 26.

**À sacrifier, dans l'ordre :**
1. relief en boucle fermée ;
2. IPOPT ;
3. cône dans la boucle ;
4. confirmatoire de la voie verticale séparé (absorbé par le 21) ;
5. comparaison chiffrée avec Ridderhof (texte seulement).

**À ne jamais sacrifier :**
- le confirmatoire du 21 ;
- le balayage de $e_u$ ;
- butterfly (sans l'accord d'Aug).

## 4. Le confirmatoire final (nuit du 21) : ce qu'il doit contenir

1. **Configuration figée et hachée** :
   - le script, son sha et son contrôle de défaut ;
   - A″ + RLS + garde-fou avec (b) conditionné + hsub corrigé + β* (redimensionné ou non selon le 20) + filet fb38 = 5 + EKF à biais de carte.
2. **Graines** : 1100–1449.
   - NRHO L2 : 350 tirages, pour une borne CP à 90 % ≥ 99,34 % avec 0 échec, comparable au 350/350 de A.
   - Si le temps manque : au minimum 230 tirages (borne 99,0 %), à **déclarer avant** le premier tirage. Débit : 2 cœurs × ≈ 3,5 h ≈ 1000 tirages, donc 350 tient.
   - Halo L1 : 100 tirages sur 1450–1549 avec le second processus, si le temps reste.
3. **Dispersion de $\delta_T$ bilatérale, tirée dans chaque tirage** :
   - $\delta_T\sim\mathcal U[-2\ ;+2]\,\%$ (±3σ de la dispersion d'Isp d'Avvenire & Wood, §6, d'après la Veille) ;
   - $e_u$ tiré selon la classe d'IMU retenue ;
   - flux aléatoire séparé, pour que l'appariement soit exact avec A sur les mêmes graines.
   - Je ne recommande pas $\mathcal U[-1\ ;+2]$ : l'asymétrie serait à justifier devant le relecteur.
4. **Bras apparié** : A sans remède sur les mêmes graines et les mêmes $\delta_T$, sur les 100 premières graines seulement (coût ≈ 40 min-cœur). On obtient ainsi la **réduction d'échecs** (McNemar) et le coût du remède dans les conditions du papier.
5. **Critère principal** : inchangé (contact ET h_min > 10 m ET < 100 m du site, en repère carte), CP à 90 %.
6. **Co-critères**, déclarés avant le premier tirage et rapportés quelle que soit l'issue :
   - (a) site vrai < 100 m ;
   - (b) taux de filet ≤ 2 % ;
   - (c) h_min ≥ 20 m sur ≥ 99 % des tirages, et h_min min rapporté ;
   - (d) 0 commande exécutée à $\varsigma>10^{-4}$ ;
   - (e) ergols ≤ 274 kg ;
   - (f) $\lvert\hat\delta_T-\delta_T\rvert$ en fin de freinage ;
   - (g) ergols en fonction de $\delta_T$ (pente) ;
   - (h) nombre de replis a/b/c.
7. **Points de stress**, hors confirmatoire (ils ne comptent pas dans la borne) : $\delta_T$ = +2 % fixe sur 60 graines, et $\delta_T$ = +3 % sur 30 (le point de rupture attendu).
8. **Règle d'arrêt** :
   - arrêt dur à l'heure fixée ;
   - n = graines contiguës terminées ;
   - aucun tirage refait ;
   - tout échec rapporté avec sa trace, sans exclusion a posteriori.

## 5. Abstract v1.5

Voir `ABSTRACT_IAC_v1_5.md`.

Phrases interdites :
- « robust to thrust uncertainty » sans le domaine ;
- « certified » sans « conservative » ;
- « guarantees » ;
- « novel reserve ».
