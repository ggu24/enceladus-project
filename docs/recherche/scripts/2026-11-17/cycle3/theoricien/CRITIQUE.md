# Critique croisée — Théoricien, cycle 3 (17 nov. 2026, vers 05:50, heure de Paris)

Sources lues :
- `cycle3/{ingenieur,experimentateur,reviewer,veille}/RAPPORT.md` ;
- `veille/NOTES_P63.md` ;
- ma borne `theoricien/P63_THEORIE.md` et `P63_BOUND.jsonl`.

Aucun calcul nouveau n'a été lancé pour cette critique. Les chiffres sont repris des fichiers cités.

Sigles : MC (Monte-Carlo), SCvx (programmation convexe séquentielle), T/W (rapport poussée/poids), GTC (guidance thrust command, module de poussée demandé).

## (1) P63 de l'Ingénieur : physique ou défaut de la loi ?

Verdict : la **falaise côté allumage tardif est physique**. **L'échec côté allumage précoce et la sensibilité de 3 s viennent de la loi.**

**Côté physique** [VÉRIFIÉ : `P63_BOUND.jsonl`]. À poussée fixe 0,97 ā, la fenêtre d'allumage est bornée de deux côtés très différents :

| Allumage | Durée de combustion | Ergols | Faisabilité |
|---|---|---|---|
| $s=0$ | — | 232–236 kg | faisable |
| $s=200$ s | quasi temps-minimal, 1581–1600 s | 211–214 kg | faisable |
| $s=300$ et $400$ s | — | — | infaisable même avec 1800 s |

- Le minimum d'ergols est donc **au bord** de la falaise. Une trajectoire temps-minimal n'a, par définition, aucune marge.
- Les chiffres de l'Ingénieur sont cohérents en ordre de grandeur : 211,6 kg à 238 s (arrivée à 7 m/s), et des crashs au-delà. Le décalage entre 200 s et 238 s vient plausiblement des cibles différentes : $x_N=0$ pour ma borne, high gate puis porte pour lui [SUPPOSÉ].
- Le T/W de 1,47 aggrave la situation. Avec $n/(n-1)\approx3$, toute vitesse verticale résiduelle coûte trois fois son module.

**Côté loi** [VÉRIFIÉ par la borne, mécanisme SUPPOSÉ]. Ma borne montre qu'un allumage **plus tôt**, jusqu'à $s=0$, reste faisable à poussée fixe, au prix de 236 kg. Il faut pour cela *gaspiller* l'excès de $\Delta v$ par l'orientation, avec une poussée non alignée.

La loi de l'Ingénieur n'a aucun mécanisme de ce type. Entre 150 et 235 s, elle « freine trop, reste haute et épuise ses ergols ». Le cas à 235 s le montre : la loi stationne à 428 m alors que T/W > 1, et le module demandé n'est pas tenu.

C'est un défaut de loi, pas de physique. La loi quadratique de Klumpp suppose que le module demandé **descend sous la saturation** en fin de phase, et c'est la manette qui absorbe l'excès. Sans manette, il faut une règle explicite d'absorption.

La tentative $\kappa<1$ (excès en travers, à signe alterné) a échoué (`P63h`). C'est un défaut de mise en œuvre, pas une impossibilité : la borne prouve l'existence de trajectoires faisables [VÉRIFIÉ : $s=0$ et $s=100$ faisables].

**46° d'arc et repère plan** [PLAUSIBLE]. Apollo P63 parcourt environ 492 km sur un rayon de 1737 km, soit environ 16° d'arc (NOTES_P63 §Fig. 2). Ici, le freinage couvre environ 46° sur un rayon de 252 km, soit trois fois plus.

Une loi quadratique dans un repère cible plan, avec une gravité gelée à l'état estimé, mal-prédit la rotation de $\vec g$ et le terme centrifuge ($v_h\approx v_c$ au début). Cette erreur se rattrape en recalculant à chaque cycle, mais elle déplace la fenêtre d'allumage. Elle contribue probablement aux 25 à 55 m/s d'arrivée de la règle `mod`, en plus de l'absence de marge de module.

**Recommandation pour le run du 18 :**
1. **Ne pas exiger une poussée strictement fixe.** Apollo ne l'est pas : la poussée reste maximale tant que GTC > seuil, puis la manette prend le relais (NOTES_P63 l. 53–56). La référence loyale est « saturation à $(1-\beta)\bar F$, puis manette », avec la même réserve que le convexe : c'est la recette de NOTES_P63 §79.
2. Le seuil de 57 % d'Apollo est **inapplicable ici** : à 57 %, T/W ≈ 0,84–0,90 < 1, et le véhicule ne peut plus freiner sa descente. Il faut pré-déclarer un seuil donnant T/W ≥ 1,15, soit environ 75–80 % [VÉRIFIÉ : $n$ = 1,47–1,58 dans `P63_THEORIE.md` §1 ; seuil SUPPOSÉ].
3. Faire le ciblage à la Klumpp (Fig. 22) sur **deux paramètres**, allumage et portée initiale (ou $J_{TGZ}$), pour que la reprise de manette tombe environ 60–120 s avant la porte. C'est cette marge de temps qui donne la robustesse aux dispersions, au lieu d'un tir 1-D au bord de la falaise.
4. Si l'on garde une variante à poussée fixe pure (pour le papier, c'est la variante « sans manette »), il faut une loi d'absorption du $\Delta v$ en excès. Le critère de loyauté est alors ma borne : ergols ≥ 211–214 kg au mieux, et environ +0,11 kg par seconde de marge d'allumage.
5. Cibles et gravité dans un repère qui tourne avec le site, avec une gravité réévaluée sur l'arc prédit, ou au moins une high gate plus proche (moins de 20° d'arc restant).

## (2) (b) partiel : ν36 = 0/156, E36 faisable partout, mais ν aux nœuds 16–24

**Cohérent avec la Prop. 6** [VÉRIFIÉ].
- La Prop. 6 ne traite que le cas « $E_j$ faisable mais $\nu>0$ ». L'artefact du nœud 36 disparaît comme prévu : 0/156 contre 10/230 à la référence.
- Cela concorde avec mon rejeu hors boucle (`ana_num.txt`, graine 145 : $\nu_{36}$ passe de 2,2e-3 à 2,8e-10).
- Cela concorde aussi avec (d) : 12 artefacts sur 14 sans pondération.

**Les ν des nœuds 16–24 sont d'une autre nature.**
- À la graine 190, $E_{16}$, $E_{20}$ et $E_{24}$ sont infaisables : ce sont de vraies infaisabilités du sous-problème linéarisé (trust region et linéarisation), donc hors du champ de la Prop. 6.
- Mécanisme [SUPPOSÉ, compatible avec mes A9 et A10]. À poids uniforme, l'optimiseur loge la correction dans un ν **précoce** à fort levier, avec un $\lvert\nu\rvert$ petit. Avec $\lambda_k\propto$ sensibilité, ce levier ne rapporte plus rien. Le ν se déplace et grossit en module, à coût pondéré à peu près égal.
- Donc « $\max\lvert\nu\rvert$ plus grand » ne signifie pas « plus infaisable ». Seul $E_j$ fait foi.

**Objection** : ce n'est pas encore démontré. Il manque `einfo=2` sur la graine 190 **sans** pondération. Si $E_{16}$–$E_{24}$ y sont faisables, alors la pondération (via le mérite Jnl et la trust region) a *créé* ces infaisabilités. Ce serait un effet secondaire à déclarer.

C'est le test à faire en premier le 18 : un seul tirage, en `nice 19`.

**Correction $F_g$ et nuc=2** :
- Le défaut de $c=1{,}5$ ne touche que $k=0$–3 (plan initial, rapport 1,03–1,04). À $k=16$–24, le rapport vaut 0,72 à 0,79, avec une marge d'au moins 1,26 [VÉRIFIÉ : `sens_prop6.txt`, et `chk/wcheck.py` du Reviewer, qui trouve les mêmes valeurs]. Ni $F_g$ ni nuc=2 ne changent donc rien aux ν des nœuds 16–24, qui sont de vraies infaisabilités.
- **nuc=2** couvre la condition nécessaire sur tout l'horizon (rapport max 1,04/1,33 ≈ 0,78). Il est numériquement inoffensif d'après mon rejeu : itérations identiques et temps à ±17 % pour un poids ×27. Il augmentera peut-être encore $\max\lvert\nu\rvert$ là où $E_j$ est infaisable.
- **$F_g$ avec $c'=1{,}2$** est plus économe aux nœuds tardifs, mais demande un symbole et une formule de plus dans le papier.
- J'accepte nuc=2 (formule double intégrateur, plus simple à énoncer), pré-enregistré pour le **prochain** confirmatoire et jamais en cours de run. Dans le papier, la formule s'énonce avec la gravité ($F_g$), et nuc=2 s'en déduit comme majorant.
- Le critère « ν36 ≈ 0 » doit être remplacé par « $E_{36}$ faisable et $\nu_{36}<10^{-6}$ », plus le nombre de $E_j$ infaisables par nœud, rapporté séparément.

## (3) Klumpp (Eq. 7, Eq. 12, 57 %) : ma borne change-t-elle ?

**La borne ne change pas** : elle ne dépend pas de la loi [VÉRIFIÉ : définition].
- Toute loi à poussée fixe $(1-\beta)\bar a$ consomme $\dot m(1-\beta)t_b$ avec $t_b\ge t_{\min}(s)$.
- Les Eq. 7 (forme quadratique de l'accélération) et 12 (choix de $t_{go}$ par le jerk) décrivent comment une loi se place au-dessus de la borne, pas la borne elle-même.

**Son champ change.** La recette « 57 % pendant 2 min » montre qu'Apollo n'est **pas** une loi à poussée fixe. Une loi Klumpp avec manette n'est pas soumise à ma borne.
- Elle peut descendre vers l'optimum convexe à réserve égale, soit environ 211 kg + 1 % (`P63_THEORIE.md` §2-ii).
- En contrepartie, elle paie les pertes par gravité de sa phase à poussée réduite [SUPPOSÉ : non chiffré. À T/W ≈ 1,15, la phase verticale coûte $n/(n-1)\approx7{,}7$ fois la vitesse annulée, contre 3 à pleine poussée. Deux minutes ainsi peuvent coûter plusieurs %].

Le « 16 kg de l'optimum sous la même contrainte de manette » (0,24 %) **n'est pas transposable** au critère « +5 à +25 % » : son référentiel est l'optimum contraint, pas l'optimum libre.

Pour le papier, je propose de rapporter deux écarts :
- loi Klumpp moins optimum convexe libre (attendu de +2 à +8 % [SUPPOSÉ]) ;
- loi à poussée fixe moins ma borne (le coût de la forme de loi seule).

**Objection à la Veille, point mineur** : son affirmation 12 (« critère non sourcé ») est juste. Cependant, l'idée que la marge de la loi « vient surtout des 2 min à 57 % » ne vaut que pour la Lune : sur Encelade, ce seuil n'est pas réalisable (point 1.2).

## Résumé des jugements

| Point | Jugement | Utilité | Objection principale |
|---|---|---|---|
| Échec de P63 aux allumages tardifs | VÉRIFIÉ (physique, falaise) | 5 | — |
| Échec de P63 aux allumages précoces, sensibilité de 3 s | défaut de loi (PLAUSIBLE) | 5 | pas d'absorption de l'excès de Δv ; repère plan sur 46° |
| (b) ν36 0/156 | VÉRIFIÉ, cohérent avec la Prop. 6 | 5 | juger sur E36, pas sur max\|ν\| |
| ν aux nœuds 16–24 | PLAUSIBLE (vraies infaisabilités, ν déplacé) | 4 | manque `einfo=2` à poids uniforme sur la graine 190 |
| nuc=2 (Reviewer) | accepté pour le prochain confirmatoire | 4 | ne résout pas les nœuds 16–24 ; ne pas changer (b) en cours |
| Klumpp et ma borne | borne inchangée ; Apollo hors de son champ (manette) | 4 | 57 % inapplicable sur Encelade (T/W < 1) |
