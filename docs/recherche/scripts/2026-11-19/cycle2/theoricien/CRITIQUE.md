# Critique croisée du Théoricien, cycle 2 (19 nov. 2026, 04:40)

## (C1) Quel remède est démontrable au sens de P25, et lequel marche

- **`dhat=1` : quelle version de P25 s'applique.**
  - Le plan $j$ planifie avec la borne $(1-\beta_j)\bar a$ ; la commande moteur $u/(1-\hat\delta)$ est plafonnée à $\bar a$.
  - L'accélération exécutée vaut $\frac{1-\delta}{1-\hat\delta}\min\big(\lVert u\rVert,(1-\hat\delta)\bar a\big)\approx\min\big(\lVert u\rVert,(1-\delta)\bar a\big)$.
  - La relation exécuté = plan tient tant que $\beta_j\ge\hat\delta$. Le lemme 1 de v2 s'applique alors **mot pour mot**, avec la même libération $r_j=\beta_{j'}-\beta_j$, car seule la différence de bornes entre deux plans compte.
  - La marge physique réellement disponible est la **réserve réduite $\max(\beta_j-\hat\delta,0)$**, en fraction de $T_{\max}$.
  - Quand $\beta_j<\hat\delta$ (nœuds 32–39 à δ = 2 %), le plan promet plus que la capacité. La commande sature et laisse un déficit de $(\hat\delta-\beta_j)\bar a$, au plus 0,4 % à 2 %. Par la proposition 3 de v2, c'est un **saut endogène caché**, ν = 0 affiché alors que le plan est inexécutable. P25 n'est plus démontré sur ces nœuds.
  - [VÉRIFIÉ : algèbre ; cohérent avec `test_aprime.py` de l'Ingénieur : nœud 32, 7 nœuds plafonnés sur 8, −0,40 % de $T_{\max}$]
- **A″ (borne $\min(1-\beta_j,\,1-\hat\delta)\,T_{\max}$ + commande compensée) est la version certifiée de `dhat=1`.**
  - Sur les nœuds où $\beta_j\ge\hat\delta$, la borne est identique, donc le comportement est **le même**.
  - Là où $\beta_j<\hat\delta$, A″ planifie honnêtement à la capacité $(1-\hat\delta)$. L'exécuté égale toujours le plan, puisque le moteur ne sature jamais.
  - La réserve effective vaut $\beta^{\text{eff}}_j=\max(\beta_j,\hat\delta)$, et la libération $\tilde r_j=\max(\beta_{j'},\hat\delta_{j'})-\max(\beta_j,\hat\delta_j)$. Le lemme 1-δ̂ s'applique avec ce $\tilde r_j$ (preuve identique : seule la différence de bornes intervient).
  - Il n'y a **pas de marche de transition** (corollaire B) tant que $\hat\delta\le\beta_j$. Le saut de $\hat\delta$ de 0 à 2 % au début du freinage ne change pas la borne, puisque $\beta$ = 3 % jusqu'au nœud 24. C'est exactement ce qui tue A′ et épargne `dhat=1`.
  - Condition de validité : $\delta<\beta_0$. **Prix honnête** : à δ = 2 %, les libérations certifiées deviennent 0,69 % (nœud 28), 0,31 % (nœud 32), puis 0 aux nœuds 36 et 38. Les sauts de navigation tardifs ne sont plus certifiés, parce que la marge physique totale n'est plus que $\beta_0-\delta$ = 1 %.
  - **Prévision** (non hachée, critique) : A″ ≈ R3, soit 30/30, ≈ +4 kg, avec de rares filets. La différence avec R3 se limite aux nœuds 32–39.
- **A′ : la borne $(1-\beta_j)(1-\hat\delta)$ est exacte, mais il ne faut pas la retenir.** Elle exige une réserve β *en plus* de δ, ce que β* (dimensionné sans δ) ne permet pas à durée de vol fixe.
  - [VÉRIFIÉ : R1 25/30, 17 filets, +14,7 kg ; post hoc : $\hat\delta(4)=0$ → 16/16 filets, contre 1/14 sinon (`STATS_APRIME.txt`, mon `split_r1.out`)]
  - Utilité 5 comme résultat négatif.
- **R4′ (δ̂ calibré à la désorbitation)** : PLAUSIBLE, utilité 3. Il est certifié par la proposition C, mais il garde la double réserve, d'où une trajectoire qui plonge et +12,5 kg. A″ le domine sur le papier.
- **Pour le papier** : retenir **A″**. Le démontrable est le lemme 1-δ̂ avec $\beta^{\text{eff}}=\max(\beta^\star,\hat\delta)$ ; il couvre la plage $\delta<\beta_0$. À tester au run du 20 : je n'ai pas de MC.

## (C2) Repli (b) du garde-fou

- Le constat du Reviewer est VÉRIFIÉ : rejouée sans garde-fou, la graine 1021 réussit (`G0_1021.jsonl`). Utilité 5.
- **Raison théorique.** Réutiliser le plan $j'$ décalé n'est sûr que si ce plan était exécutable : $\nu_{j'}\approx0$ et une borne de poussée inchangée depuis. Sinon, son résidu devient un saut endogène (proposition 3 de v2).
- **Recommandation** : conditionner (b) à $\nu_{j'}<10^{-4}$ ET à $\lvert\Delta\hat\delta\rvert<10^{-3}$ ; sinon passer à (a) prolongé, puis à (c).

## (C3) Seuil sans remède et remède obligatoire

- **Mes prévisions (a)** :

| δ | ν_max médian prévu / observé | réussite prévue / observée | filets prévus / observés | crashs prévus / observés |
|---|---|---|---|---|
| 0,5 % | 3e-3 / 2,9e-3 | 27 / 26 | 1 / **10** | — |
| 1 % | 0,08 / 0,095 | 4 / 9 | 15 / **30** | 5 / **21** |
| 1,5 % | 0,24 / 0,23 | 0 / 0 | — | — |

  - Seuil de 50 % prévu à ≈ 0,75 % : bon.
  - Les ν_max sont bien prévus ; les filets et les crashs sont **sous-estimés**.
- **Apollo 14** : le +0,8 % est un **excès** de poussée (δ < 0), sans danger pour la capacité. Les −0,8 % à −2,5 % en manette dépassent $\delta_{\max}\approx0{,}6$ %, et à 0,5 % on observe déjà 3 crashs sur 30.
- **Le remède est donc obligatoire** dans la configuration du papier. Ce n'est pas coûteux : A′ à δ = 0 coûte +0,01 kg, et A″ y est identique, car $\hat\delta\approx0<\beta$.

## (C4) Plancher aux nœuds

- Pour 1021, le plancher entre les nœuds n'est pas la cause démontrée : c'est le repli (b) qui l'est.
- Mais la plongée sous réduction d'autorité est réelle : altitude minimale médiane aux nœuds 12–28 de 1 197 m contre 2 620 m (`HMID.txt`). À 45 s de pas, l'écart entre deux nœuds peut atteindre plusieurs centaines de mètres.
- **À corriger avant tout confirmatoire** : vérification de h sous-échantillonnée (contrainte ou rejet) entre les nœuds. Le coût est faible.

## Autres points

- **Ingénieur**
  - R2 (+0,01 kg) : VÉRIFIÉ, et conforme à ma prévision (+0,1 [−0,4 ; +0,8]).
  - R1 : ma prévision (29/30, +3,5 kg) est **fausse** (25/30, +14,7 kg). La cause est le corollaire B, trouvé après le hachage.
  - Son « RLS pondéré par $\lVert u\rVert^2$ » est juste : il évite l'amplification en $1/\lVert u\rVert$ vue à $\hat\delta(4)$ = 0,0099 en R2.
- **Veille** (Green & Lindberg ; masse supposée connue) : PLAUSIBLE, utilité 4.
  - Une erreur de masse $\epsilon_m$ entre dans $\hat\delta$ comme $-\epsilon_m/m$, et cette partie **ne** s'annule **pas** comme le biais : la poussée vraie diffère de la poussée estimée.
  - À tester avec une erreur de masse de 1 %.

## (C5) Run du 20

1. Implémenter A″ : borne min, RLS pondéré, gel au nœud 38, repli (b) conditionné, plancher entre nœuds.
2. Contrôle de défaut, puis MC exploratoire δ ∈ {0 ; 2 %} et masse ±1 % (graines 1090–1099, plus un bloc à attribuer par le coordinateur hors de la plage confirmatoire).
3. Si A″ ≥ 29/30 : MC confirmatoire pré-enregistré, avec δ tiré uniformément dans [−1 ; 2,5 %], sur un bloc de graines ≥ 1100 désigné par le coordinateur.
4. Écrire la sous-section P25 avec $\beta^{\text{eff}}=\max(\beta^\star,\hat\delta)$.
