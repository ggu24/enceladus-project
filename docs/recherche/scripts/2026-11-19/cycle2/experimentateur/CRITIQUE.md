# Critique croisée cycle 2 — Expérimentateur (04:35, aucun nouveau calcul)

## Jugement des résultats

| # | Résultat (agent) | Verdict | Utilité | Objection principale |
|---|---|---|---|---|
| 1 | `dhat=1` à δ = 2 % : 30/30, +4,0 kg [2,4 ; 5,6], 2 filets (Ingénieur, R3) | VÉRIFIÉ (STATS_APRIME, Reviewer K) | 5 | Le h_min minimal de 10,2 m est à 0,2 m du critère. Le remède dépense β : la marge pour les sauts de navigation tombe à $\beta_j-\delta$, nulle après le nœud ~28. |
| 2 | A′ à δ = 2 % : 25/30, 17 filets, +14,7 kg ; δ = 0 : +0,01 kg (Ingénieur) | VÉRIFIÉ | 5 | Le score de 25/30 vient des sauvetages par filet. Le critère de l'angle n'est atteint qu'à la lettre ; il faut écrire « échec du mécanisme ». |
| 3 | Mécanisme : $\hat\delta(4)=0$ ⇒ filet 16/16 (Ingénieur) ; corollaire B (Théoricien) | PLAUSIBLE, fort | 5 | Le découpage est post hoc et les groupes ne sont pas randomisés. Il concorde pourtant avec l'algèbre du corollaire B et avec mon décrochage en ν dès le nœud médian 24 sans remède (affirmation 7 de mon rapport). |
| 4 | R4′ ($\hat\delta_0=\delta$) : 29/30, plongée médiane à 1 197 m (Ingénieur) | VÉRIFIÉ | 3 | C'est un ORACLE : $\hat\delta_0$ est égal à la vraie valeur. Il donne une borne haute et ne constitue pas un remède. Il faut l'étiqueter ainsi partout, y compris dans l'abstract. |
| 5 | Le repli (b) du garde-fou transforme 1021 en crash (Reviewer, rejeu guard=0 réussi) | VÉRIFIÉ (rejeu, n = 1) | 5 | Une seule graine, mais le mécanisme est clair : on exécute un plan décalé périmé sous déficit. |
| 6 | Lemme P25 avec $\hat\delta$, libération effective $\tilde r_j$ (Théoricien) | PLAUSIBLE (preuve écrite, non relue ligne à ligne par moi) | 5 | Hypothèse de premier ordre : ‖u‖ constant par nœud. Elle est fausse sur les nœuds 3–8 (vol libre), là même où se joue la latence de $\hat\delta$. |
| 7 | Prévision (a) du Théoricien : 27 / 4 / 0 sur 30 à 0,5 / 1 / 1,5 %, seuil 50 % ≈ 0,75 % | VÉRIFIÉE en ordre de grandeur (j'obtiens 26 / 9 / 0, ≈ 0,82 %) | 4 | Ce n'est pas un test serré (n = 30), et 1 % est sous-estimé (4 prévus contre 9 observés, dont tous les sauvetages par filet). |
| 8 | Apollo 14 : +0,7 à +0,9 % en régime FTP (pleine poussée) ; −2,5 % en manette, peu fiable (Veille) | VÉRIFIÉ (Tab. 3–4 lus) | 4 | Le SIGNE compte : Apollo 14 a eu un EXCÈS de poussée, ce qui est bénin pour l'autorité. Notre test ne couvre que le déficit. |
| 9 | $\hat\delta$ absorbe une erreur de masse une pour une (Veille, affirmation 15) | SUPPOSÉ, juste au 1er ordre | 4 | Pour le guidage, seul compte le rapport $T/m$ : absorber une erreur de masse dans $\hat\delta$ est donc plutôt souhaitable avec `dhat=1`. Ce n'est un problème que si la masse sert ailleurs (débit, EKF). |
| 10 | Mes ergols appariés à 1 % : +30,8 kg (m = 9), contre +6,6 kg chez le Reviewer (K5) | Les deux sont VRAIS, sur des sous-ensembles différents | 3 | J'apparie les paires avec contact réussi des deux côtés (`stats_vert.contact`). Le Reviewer apparie probablement tous les posés, crashs compris [SUPPOSÉ]. Le papier doit citer la version conditionnée au succès et dire qu'elle est sélectionnée. |
| 11 | Mon plan dit « vers 03:42 » alors qu'il est daté de 03:39:34 (Reviewer) | VRAI, erreur de rédaction | — | Le hachage précède bien le premier tirage (même seconde que son lancement) ; l'ordre n'est pas en cause. |

## Points chauds

**(C1) Quel remède pour le papier.**
- `dhat=1` marche (30/30, +4 kg), mais n'est exact au sens de P25 que tant que $\beta_j\ge\hat\delta$.
- A′ est exact, mais non faisable à durée de vol (TOF) fixe sans remodelage (corollaire B).
- R4′ est un oracle.
- Je recommande **A″ = borne $\min(1-\beta_j,\,1-\hat\delta)T_{\max}$ + commande compensée**. Quand $\beta_j\ge\hat\delta$, la planification est identique à `dhat=1` : on garde donc son 30/30, sans les nœuds plafonnés que montre `test_aprime` (7 sur 8 au nœud 32). Sur la queue du vol, la borne devient honnête.
- Au sens de P25, A″ est démontrable avec une réserve de navigation réduite à $r_j=\max(\beta_j-\hat\delta,0)$. Le certificat couvre alors les sauts de navigation seulement tant qu'ils tiennent dans cette réserve. Le papier doit le dire ainsi : on ne peut pas couvrir à la fois δ = 2 % et les sauts avec β* = 3 % sans payer (proposition C, ≥ +9 kg).
- A″ n'a pas été testé : c'est la priorité n° 1.

**(C2) Repli (b) du garde-fou.** Je recommande de le **conditionner**, pas de le retirer : n'accepter (b) que si le plan décalé, réévalué depuis l'état courant avec la borne courante, donne ν ≲ 1e-6 ; sinon prendre le repli (a). Les refus sont rares (1 sur ~320 sans R4′) et l'écart de relaxation exécuté reste inférieur à 5e-5 partout. Retirer le garde-fou ferait perdre la propriété démontrée sur T_min. Il faut un test avant/après sur 1021 et 1015.

**(C3) Le remède est-il obligatoire ?** OUI.
- Mes données : dès 0,5 %, 10/30 vols passent par le filet, avec 3 crashs. À 1 %, il y a 21 crashs et le filet se déclenche 30 fois sur 30.
- La tolérance réaliste sur la poussée est de 0,5 à 1 % (Veille). Sans remède, la configuration A n'est sûre que pour un déficit nettement inférieur à 0,5 %.
- Nuance pour le papier : Apollo 14 est un excès. Il faut un test δ < 0 (−1 %, −2 %), sans doute bénin, pour écrire une enveloppe signée.
- Formulation proposée : « seuil sans remède entre 0,5 et 1 % (50 % de réussite ≈ 0,8 %), premier filet sous 0,5 % ; remède requis ».

**(C4) Plancher d'altitude aux seuls nœuds (hfloor).**
- C'est un artefact réel : avec des nœuds espacés de 45 s, R4′ descend à 28 m sur 1015 et à −19 m sur 1021 aux nœuds 12–28, contre plus de 1,5 km en référence.
- Le crash de 1021 est surtout dû au repli (b) (le rejeu avec guard=0 réussit à 55 m). La plongée l'a cependant rendu possible.
- Sur un relief réel au pôle Sud, c'est inacceptable. Il faut un plancher inter-nœuds (contrôle sur sous-nœuds ou cône de pente) **avant tout confirmatoire**.
- Le test se fait sur un rejeu de quelques graines, avec h_min mesuré entre les nœuds, et pas seulement au contact.

**(C5) Run du 20.**
1. Ingénieur : A″ + repli (b) conditionné + plancher inter-nœuds ; test avant/après ; contrôle de défaut champ par champ.
2. MC exploratoire apparié sur 1000–1029 :
   - A″ à δ = 0 / 1 / 2 % contre `dhat=1` (R3 déjà fait) ;
   - δ = −1 % ;
   - erreur de masse de 1 % (proposition de la Veille).
3. Expérimentateur : seuil fin sans remède à 0,25 et 0,75 % sur 1030–1059 (apparié à mon S0), si l'on veut le chiffre exact pour le papier. Sinon, A″ au seuil de 1 %.
4. Théoricien : P25 avec A″ ($r_j=\max(\beta_j-\hat\delta,0)$) et coût chiffré de la proposition C.
5. Pas de confirmatoire (graines 1100+) avant que A″ et le plancher soient figés.
6. Il faut une nouvelle plage exploratoire de graines, car 1000–1099 est épuisée : à décider par Aug.
