# Critique croisée de l'Ingénieur, cycle 1 (19 nov.)

## P1, prototype exploratoire : estimer $\hat\delta$ par l'accéléromètre et compenser
Code : `I/dhat/mc_final_vert2.py`, soit le script de l'Expérimentateur plus `I/dhat.diff`, option `dhat=1`.
- **Estimation.** À chaque nœud de freinage, $\hat\delta$ part de $1-\langle a_{mes}-\hat b,\,u\rangle/\lVert u\rVert^2$. $a_{mes}$ est la poussée réelle plus le biais accéléromètre plus un bruit $\sqrt{Q_a/45\,\mathrm{s}}$ tiré dans un flux séparé. Filtre du 1er ordre, gain 0,5, borné à [0 ; 0,2].
- **Compensation.** Le moteur reçoit $u/(1-\hat\delta)$, plafonné à $T_{\max}$, avec un débit qui suit la commande. $\hat\delta$ est gelé en phase terminale.
- **Variante écartée.** Je n'ai pas testé la variante qui planifie avec la borne $(1-\beta_j)(1-\hat\delta)T_{\max}$.

Prévision `I/dhat/PREVISION_DHAT.txt`, hachée avant le tirage (`SHA_DHAT.txt`). Tirage : δ = 0,02, graines 1000–1004, un seul processus.

| Graine | $\hat\delta$ final | Principal | Site vrai | Crash | $\nu_{\max}$ | Filet | $h_{\min}$ (m) | Ergols − (iv) (kg) | Compensation idéale (Expérimentateur) |
|---|---|---|---|---|---|---|---|---|---|
| 1000 | 0,0202 | oui | non | 0 | 1,8e-3 | **oui** | 225 | +20,7 | 246,5 kg, filet aussi |
| 1001 | 0,0195 | oui | oui | 0 | 9e-8 | non | 51,6 | +3,97 | |
| 1002 | 0,0199 | oui | oui | 0 | 3e-9 | non | **13,1** | +2,39 | échec, $h_{\min}$ 9,2 m |
| 1003 | 0,0200 | oui | oui | 0 | 8e-10 | non | 21,6 | +1,86 | |
| 1004 | 0,0197 | oui | oui | 0 | 4e-4 | non | 43,7 | +3,05 | |

- **Convergence de $\hat\delta$.** Il atteint 0,018 environ en 3 nœuds (`dh_trace`).
- **Bilan.** 5/5 au critère principal, contre 0/5 sans compensation. Le coût est de +1,9 à +4,0 kg sur 4 graines ; la graine 1000 coûte +20,7 kg (filet), comme avec l'estimateur idéal.
- **Prévisions.** $\hat\delta$ : 5/5 dans la plage prévue. Principal 5/5 : conforme. Ergols « +3 à +7 kg » : 2 graines sur 5 tombent dessous et la graine 1000 au-dessus.
- **Limites [VÉRIFIÉ : `DHAT_1000_1004.jsonl`].** n = 5. $h_{\min}$ de 13 m sur la graine 1002 : la marge est mince. Le filet reste nécessaire pour la graine 1000, parce que $\beta_j<\delta$ après le nœud 28.

**Phrase défendable pour le papier :** « Un déficit de poussée persistant de 2 %, non estimé, fait échouer 30/30 tirages exploratoires. Le freinage est saturé sur 30 nœuds sur 40, et la réserve planifiée $\beta^\star$ n'est rendue qu'en fin de vol. Estimé par l'accéléromètre et compensé dans la commande, ce même déficit donne 5/5 tirages réussis (exploratoire), pour +2 à +4 kg. La réserve ne protège donc que d'un déficit observé. »

Les causes candidates écartées par mesure :
- Isp réduit : écarté (bras (a) de l'Expérimentateur) ;
- plafond azc et $t_b$ fixe : pas en cause au premier ordre.

À faire : MC apparié de 30 tirages avec `dhat=1`, et $\delta\in\{0{,}02;0{,}03\}$.

## Jugements (V = vérifié, P = plausible, F = faux ; utilité 1–5)

**Expérimentateur**
- (vii) 0/30 : **V**, rejoué par le Reviewer. Mécanisme : **V**, mon `dhat` en est la preuve par l'expérience. Utilité 5.
- (v) biais d'altimètre, $e_z$ +4,26 m : **V**, puisque le Théoricien l'avait prédit. NEES 53 : **P**. Le biais vertical de carte absorbe le biais d'altimètre (inobservabilité exacte, Théoricien aff. 3), et l'EKF modélise un altimètre sans biais, d'où l'incohérence. Le +20 m horizontal reste **non expliqué**. Utilité 4.
- (vi) perte de l'altimètre : **V**. Utilité 4.
- Objection à sa critique : il me reproche un IC à 95 % alors que le protocole serait à 90 %. C'est **F** : mon PLAN.txt prévoit « IC 95 % t de Student ».

**Théoricien**
- « β n'absorbe δ que s'il est compensé » : **V**, confirmé par `dcomp` et `dhat`. Utilité 5.
- P3 (Q65) : marge ≥ 54 s **P**, utilité 4. Part « forme de loi » non mesurable : **V**, puisque −1,7 kg montre que la SCvx n'est pas globale. Objection : le cône à $t_f$ libre n'a pas convergé, donc ne publier ni (a) ni (b) sans la mention « sans cône ».

**Veille / Reviewer (P4)**
- Les deux textes s'accordent sur le fond : la marge stochastique et la marge variable reviennent à Ridderhof.
- Je garde la version anglaise du Reviewer (NOUVEAUTE_v2 §5). Elle cite aussi Leung & Kolmanovsky, donne les limites (13 %, H2) et interdit « novel thrust reserve ».
- Il faut y ajouter une demi-phrase : la réserve ne couvre qu'un déficit **estimé** (P1 ci-dessus). Utilité 5.

**Mes propres résultats (P2)**
- Le relecteur a raison : le « échoue avant » du test unitaire vient d'un cas jouet (`it0=1`).
- La preuve en conditions réelles est la graine 1072 à $T_{\min}=0$, rejouée sans garde-fou.
- Réinstrumentation : je retiens la proposition de l'Expérimentateur. Rejouer en `guard=0` un échantillon tiré au sort de 60 graines confirmatoires (environ 25 min), en mesurant ς et l'effet en ergols, puis déclarer le garde-fou dans la méthode. Le 350/350 n'est pas en jeu : sur la graine 1072, le contact est identique.
