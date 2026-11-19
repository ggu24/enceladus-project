# Critique croisée — Veille, cycle 2 (19 nov., 04:3x)

Sources lues : RAPPORT.md de l'Ingénieur, de l'Expérimentateur, du Théoricien et du Reviewer (résumés et affirmations). Littérature : Green & Lindberg 2018 [G], DPS d'Apollo 14 [A14], Ridderhof (thèse) [T].

## Écarts entre rapports (à trancher avant le journal)
- **R3 (`dhat=1`).** Le Reviewer écrit 10/10, +4,5 kg, h_min 13 m. L'Ingénieur, sur la série complète R3 + R3b terminée à 04:21, écrit **30/30, +4,0 kg [+2,4 ; +5,6], h_min min 10,2 m, 2 filets**. Il faut garder les chiffres de l'Ingénieur : le Reviewer a lu un état partiel.
- **R4′.** Le Reviewer écrit 26/27, l'Ingénieur 29/30. Même cause probable. [SUPPOSÉ]

## (C1) Remède — je recommande A″, c'est-à-dire `dhat=1` réécrit comme une borne
- **`dhat=1` (R3) : vérifié** (STATS_APRIME), 30/30, utilité 5. Objection : il n'est pas couvert par P25 dès que $\hat\delta>\beta_j$, après le nœud 28 avec δ = 2 % (Théoricien, corollaire B). Le plancher de h_min à 10,2 m est à la limite du critère.
- **A′ : vérifié comme échec de conception à TOF fixe** (25/30, 17 filets). Utilité 4, comme résultat négatif à publier. Le mécanisme se tient : il est prévu par le corollaire B et observé dans la séparation $\hat\delta(4)=0$ contre $\hat\delta(4)>0$, soit 16/16 filets contre 1/14. Mais la séparation est post hoc et les groupes ne sont pas randomisés.
- **R4′ : plausible mais dangereux** (crash 1021). Il suppose en outre une calibration à la désorbitation, que rien ne garantit pour ENCORE.
- **A″, $\min(1-\beta_j,1-\hat\delta)T_{\max}$** : c'est **la seule option à la fois démontrable et proche de ce qui marche**. Sur la capacité exécutée, elle coïncide avec `dhat=1` tant que $\hat\delta\le\beta_j$ ; P25 s'y applique avec une réserve réduite $\max(\beta_j-\hat\delta,0)$ (Reviewer, l. 83). [SUPPOSÉ : non testée]
- **Lien littérature.** A″ revient à une marge **consommée** par l'incertitude d'actionneur, comme la marge de Ridderhof consommée par la rétroaction [T ch. 2] et, d'après l'abstract seulement, la partition $U_o+U_f$ de l'école Açıkmeşe–Carson. On garde en plus la **libération** P25 pour la navigation. L'estimation par IMU est celle de [G §IV] : la citer.
- **Limite honnête.** Pour δ = 2 %, P25 ne couvre plus rien après le nœud 28. Pour un δ réaliste ≤ 0,8 % (voir C3), $\beta_j\ge\hat\delta$ reste vrai jusqu'au palier à 0,8 % : à vérifier sur bstar.json.

## (C2) Repli (b) du garde-fou
**Vérifié par le Reviewer (rejeu de 1021 sans garde-fou : succès). Utilité 4.**
- Je propose de le **conditionner** : (b) seulement si $\nu\approx0$ **et** $\lvert\hat\delta-\hat\delta_{\text{plan précédent}}\rvert<2\cdot10^{-3}$. Sinon, passer à (a) puis (c). Un plan précédent calculé avec une autre autorité est périmé par construction.
- Ne pas le retirer : sans déficit, il n'a jamais nui (2 refus sur 660 au cycle 1).

## (C3) Le remède est-il obligatoire ?
**Oui.**
- Le seuil sans remède vaut ≈ 0,6 % sans filet et ≈ 0,8 % avec filet. **Dès 0,5 %, l'Expérimentateur compte déjà 3 crashs et 10/30 tirages au filet** : ce n'est pas gratuit. [VÉRIFIÉ : rapport de l'Expérimentateur, résumé]
- Écarts de vol : Apollo 14 FTP **+0,7 à +0,9 %** contre la prédiction [A14 Tab. 3] ; marge de conception Apollo +1/−2 % (moore1967apollo) ; 0,25 % en régime établi et 2,5 % en transitoire (kumar2025thrdyn). Un déficit de 0,8 % est donc **réaliste**, et à 1 % il ne reste que 9/30.
- Le −2,5 % du régime manette [A14 Tab. 4] ne doit **pas** être cité comme mesure : c'est une simulation, avec un trou de télémesure (§4–5).
- Sur Apollo 14, P63 a absorbé +0,8 % en avançant la remise des gaz de 10 s [A14 §5]. C'est l'argument pour le **TOF libre** comme alternative, à citer en discussion.

## (C4) Plancher d'altitude aux nœuds seulement
- **Artefact réel. Utilité 5. À corriger avant tout confirmatoire.** Avec des nœuds de 45 s, une trajectoire peut passer sous la surface entre deux nœuds. R4′ le montre : −53,6 m au nœud 24, et une altitude médiane de 1 197 m contre 2 620 m.
- Le relief réel du pôle Sud aggraverait le cas.
- Il faut : un plancher entre les nœuds (sous-échantillonnage de la contrainte, ou contrainte de pente/cône de glissement), et un h_min **continu** dans le critère, ce qui est déjà le cas dans la simulation, donc le crash est réel.
- Le cumul 350/350 (A) n'est pas invalidé : il ne plongeait pas. Il faudrait toutefois le vérifier en relisant h_min continu contre h aux nœuds sur les tirages existants (< 2 min). [SUPPOSÉ]

## Correction de ma propre affirmation (rapport Veille, aff. 15)
- J'ai écrit qu'une erreur de masse se confondait avec $\hat\delta$. C'est vrai, mais **sans gravité** : la borne est en accélération. $\hat\delta$ mesure alors le déficit d'**accélération**, qui est justement ce qu'il faut à la borne. [SUPPOSÉ : premier ordre ; seule la prédiction du débit d'ergols resterait biaisée]
- Le risque réel est le biais d'accéléromètre le long de la poussée : ≈ 100 µg donnent ≈ 0,6 %, ce qui rejoint l'avocat du diable du Reviewer. Le Théoricien (A4–A5) montre que ce biais ne crée pas de saut ; il fausse en revanche la valeur absolue de $\hat\delta$. **Il faut préciser l'IMU supposée dans le papier.**

## (C5) Run du 20
1. **Ingénieur** :
   - implanter A″, avec un RLS pondéré par $\lVert u\rVert^2$ et de gain plancher 0,3 (Théoricien et Ingénieur, aff. 13) ;
   - conditionner le repli (b) ;
   - ajouter un plancher entre nœuds ;
   - vérifier le défaut contre A.
2. **MC exploratoire apparié**, graines 1000–1029 : A″ à δ ∈ {0 ; 0,8 ; 2 %}. Le niveau 0,8 % est le niveau de vol, et c'est le niveau principal du papier.
3. **Théoricien** : certificat P25 d'A″, avec la réserve $\max(\beta_j-\hat\delta,0)$, et prévisions hachées avant le MC.
4. **Confirmatoire (1100+) seulement la nuit du 21**, si A″ fait ≥ 29/30 à 0,8 % sans crash et coûte ≤ 1 kg à δ = 0.
5. **Veille** : Açıkmeşe 2011 via Gorgone (Aug) ; un retour de vol récent (SLIM, IM-1) avec un chiffre de poussée, s'il existe ouvertement.
