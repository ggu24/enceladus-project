# Critique croisée — Veille ciblée, cycle 1 (19 nov., 03:3x)

## (P1) Déficit de poussée δ = 2 % ⇒ 0/30

**Le résultat est vérifié, et je le juge plausible comme vraie faiblesse de conception, pas comme artefact. Utilité : 5/5.**
- Chiffres : STATS_VERT.txt relu. Le filet se déclenche 30/30 fois au nœud 38. On a $\nu_{\max}$ médian 0,40, avec un premier $\nu>10^{-4}$ dès les nœuds 12–16, bien en amont du filet.
- L'échec naît donc **avant** le plafond `azc` = 0,04 m/s². Ce plafond n'explique que la dureté du contact sous filet.
- Le débit qui suit la commande (Isp effectif −2 %) coûte quelques kg. Il ne crée pas d'infaisabilité au nœud 12.
- La cause est le triplet suivant, et le Théoricien en a fait la prévision écrite (aff. 9 : β* ne libère que ≈ 0,006 sur l'arc saturé, contre 0,02 à couvrir) :
  - un nominal saturé sur 30 nœuds sur 40 ;
  - un $t_b$ fixe ;
  - une réserve **planifiée**, jamais dépensée pour δ.
- **Objection principale : un seul niveau, pessimiste.** La littérature lue situe l'erreur établie des moteurs pilotables bien sous 2 %. kumar2025thrdyn donne ±2 N établi et ±20 N en transitoire sur 800 N, soit 0,25 % et 2,5 % (LITTERATURE.md l. 35, entrée lue le 16). Il faut le seuil : δ = 0,5 et 1 % (le Reviewer prévoit un seuil critique entre 0,5 et 1 %).

**Que dit la littérature sur un déficit de poussée non modélisé ?** (sources lues seulement)
- **Ridderhof, thèse ch. 2 et ch. 6, SciTech 2019.** Rien.
  - Le bruit est brownien, centré, d'intensité constante. C'est une limite déclarée en [T §2.5].
  - [S §V.A] cite au passage des variations de performance du système, sans les modéliser.
  - Le ch. 6 ne traite pas de l'actionneur. [VÉRIFIÉ : lecture + grep « thrust » et « engine » dans les deux textes]
  - **Sa rétroaction affine corrigerait en partie un biais**, puisque la force est additive. Mais ses marges sont dimensionnées pour un bruit centré : un biais persistant y consommerait la marge en permanence. La question est donc ouverte chez lui aussi.
- **Registre.**
  - everett2020throttle : réserve d'environ 20 % fixée à l'œil, puis libérée. C'est une antériorité pratique, sans dimensionnement (LITTERATURE.md l. 27, ligne de la nuit du 16, non relue).
  - Lee 2023 (lu ce soir) : le biais d'accéléromètre X est le paramètre dominant. L'accéléromètre voit la poussée réelle, donc l'estimation de poussée est possible si l'IMU est bonne.
  - Aucun papier lu ne traite d'un guidage convexe avec poussée estimée.
- **Apollo.** D'après la ligne klumpp1971 du registre (lu partiellement le 17), P63 ne tient la robustesse que par des **marges de temps** : poussée maximale, puis manette quand la commande passe sous 57 %, avec un $t_{go}$ recalculé.
  - Je n'ai pas pu vérifier si le Throttle Routine utilise la poussée mesurée : le PDF NASA a renvoyé un 403 ce soir. [SUPPOSÉ]
  - Point défendable : la loi classique absorbe un déficit par $t_{go}$ libre. Notre chaîne, avec $t_b$ fixe, ne le peut pas.

**Phrase défendable pour le papier :**
> « La réserve β* couvre les sauts de navigation, pas un biais d'actionneur : à durée de freinage fixe et sans estimation de poussée, un déficit persistant non modélisé de 2 % (inférieur à la réserve de 3 %) fait échouer 30/30 tirages exploratoires. »

Dans le papier, il faut y ajouter **le seuil mesuré** et **un remède testé**, l'un ou l'autre :
- $\hat\delta$ mesuré par l'IMU, avec une borne $(1-\beta_j)(1-\hat\delta)T_{\max}$ ;
- ou $t_b$ libre.

## (P2) Garde-fou, ς = 0,27 à $T_{\min}=0$

**Vérifié. Utilité : 4/5.**
- Ridderhof suppose $\rho_2>\rho_1>0$ (éq. 2.7). Son Th. 2.3.7 (pas d'arc singulier) repose sur la LCvx avec $\rho_1>0$.
- À $T_{\min}=0$, l'hypothèse de la relaxation sans perte ne tient pas. Une face optimale non unique n'a donc rien de surprenant. [VÉRIFIÉ pour l'éq. 2.7 ; SUPPOSÉ pour le lien au cas 1072]
- **Il faut retirer « relaxation exacte sur les commandes exécutées » comme énoncé général.**
- Réinstrumenter tout le cumul : non, la sûreté n'est pas en jeu (2/660, ≤ 3,9 kg, ν ≈ 0). Il suffit de rejouer à l'identique ~60 graines du confirmatoire en journalisant ς pour borner le taux.

## (P3) Q65 à la porte

**Plausible. Utilité : 4/5.** Je n'ai pas de source contradictoire. Je retiens « ≥ 54 s » et « forme de loi non mesurable (|·| ≲ 2 kg) ».

**Objection** : le cône n'a pas convergé à $t_f$ libre. Il faut le marquer [À CONSOLIDER] et ne pas écrire 54 s comme un minimum démontré.

## (P4) Phrase de nouveauté : la Veille ou NOUVEAUTE_v2 ?

**Garder NOUVEAUTE_v2 §5 du Reviewer comme phrase d'introduction.** Elle cite aussi Leung & Kolmanovsky, présente P25 comme une adaptation et chiffre la couverture.

**Garder ma phrase en « travaux liés »**, qui oppose rétroaction affine (marge croissante) et replanification (réserve décroissante libérée).

Corrections factuelles à NOUVEAUTE_v2, d'après ma lecture complète :
1. Le SciTech 2019 est lu en entier par la Veille. Rien dans les §III–VII ne change le verdict. Ajouter à charge [S §VI] : une petite marge réglée à la main fait mieux (368,0 kg) que la méthode (379,2 kg).
2. Le renvoi à Açıkmeşe, Carson & Bayard 2011 [34] est en fin de §1.1.1, **p. 6** (pas p. 5).
3. Depuis ce soir, il faut ajouter : « sized from the filter's update statistics; it does not protect against actuator bias ».

## (P5) Biais d'altimètre : NEES 53 et +20 m horizontal

**Mesures vérifiées ; le mécanisme proposé est plausible, non vérifié. Utilité : 3/5.**
- Le Théoricien montre l'inobservabilité exacte $(z,b_{c,z},b_a)$ : $\hat b_{c,z}$ est décalé de $-b_a$.
- Le NEES12 de 53 vient probablement de l'état $b_{c,z}$, de faible σ et décalé d'environ 5 m, plutôt que de $z$. Seul, $(4{,}3/2{,}75)^2\approx2{,}4$ ne fait pas 41 de plus. **Test à faire : décomposer le NEES par état** (une ligne sur VERT_v.jsonl, si P et les états y sont).
- Le +20 m horizontal : un couplage par les corrélations de $P$ entre $b_{c,z}$ et $b_{c,h}$ (géométrie TRN) est plausible. [SUPPOSÉ]
- **Lien avec la littérature lue.** C'est le mécanisme d'Adams et al. 2025 (§V, Fig. 11–16) : un état de biais absorbe une erreur de modèle. Leur remède est un $\chi^2_1$ à 99 % (6,635) avec gonflement de la variance plutôt que rejet (§IV), et des biais par faisceau avec 4 faisceaux redondants. Un altimètre à faisceau unique n'a pas cette redondance.

## Autres jugements

| affirmation | verdict | utilité | objection principale |
|---|---|---|---|
| Expérimentateur (vi) : perte de l'altimètre < 2 km, 30/30, NEES 12,1 | vérifié (STATS) | 4 | $h_{\min}$ minimal 15,7 m sur n = 30 : la queue est à surveiller ; Lee 2023 montre qu'une acquisition plus précoce pèse (+5 % pour 5 km contre 3 km) |
| Ingénieur : coût +4,0 kg à χ = 0,6 | vérifié (STATS_TMIN06) | 3 | nominal non représentatif (arcs à ≈ 0 dans le bras T00) ; dire « contre une loi qui coupe le moteur » |
| Théoricien : facteur d'échelle → contact plus doux de 0,054 m/s | vérifié par l'Expérimentateur (+0,043 m/s) | 3 | — |
