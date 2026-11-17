# Critique croisée, cycle 3 (Reviewer, écrite à partir de 05:42, heure de Paris)

J'ai lu les RAPPORT.md du Théoricien, de l'Ingénieur, de l'Expérimentateur et de la Veille. J'ai refait les tests statistiques avec scipy (commande en ligne, sorties recopiées ici). Je n'ai relancé aucun tirage.

## (1) Théoricien

### (d) : 12 artefacts et 2 vraies infaisabilités en V1, 2 artefacts en V1+β*

**Verdict : VÉRIFIÉ pour les tests, utile.**
- Les deux tests McNemar sont justes :
  - vraies infaisabilités : 2 paires discordantes contre 0, p = 0,50 ;
  - artefacts : 11 contre 1, p = 0,0063.
  - [VÉRIFIÉ : `binomtest`]
- Le rejeu reproduit le 16 nov. à 0,01 près sur 15 cas sur 16. Les 5 prédictions avaient été écrites avant le run.

**La phrase « β* supprime les artefacts de l'indicateur ; son effet sur la vraie faisabilité n'est pas démontré » est la bonne formulation pour le papier.** Elle remplace définitivement l'argument « ν36 14 → 2 ».

**Objection 1.** « β* réduit les artefacts » n'est pas un bénéfice de β* en tant que tel. Les artefacts n'existent que parce que la pénalité ℓ1 est mal pondérée, et le correctif `nuwk` les supprime déjà : 0/150 en (b), contre 10/230 au cycle 1 (Fisher unilatéral p = 0,006, [VÉRIFIÉ : scipy]). Une fois `nuwk` en place, l'effet démontré de β* sur cet indicateur devient sans objet. **Il ne reste à β* aucun effet démontré.**
- C'est à écrire tel quel.
- Pour le démontrer, il faudrait environ 300 paires V1 contre V1+β* (ordre de grandeur donné par le Théoricien, que je n'ai pas recalculé), en configuration `nuwk`.

**Objection 2.** Le mécanisme proposé en A5 (la marge libérée ρ36 rend la porte atteignable sans ν) reste [SUPPOSÉ]. Il est cohérent, mais rien ne le teste.

### Sensibilités vraies (A6, A7)

**Verdict : VÉRIFIÉ, en accord avec mon calcul indépendant.**
- Mon calcul (`reviewer/chk/wcheck.py`) donne les mêmes chiffres : poids requis 27,24 à k = 0, 1,46 au nœud 36, 0,55 au nœud 38 ; rapport de 1,54 à la forme double intégrateur.
- Le Théoricien ajoute le canal « borne de poussée » (jusqu'à 1,04 × le poids donné, à k = 0–3), que je n'avais pas vu. Avec ce canal, il faut c ≥ 1,1 × F_g.
- La formule F_g en sinh/cosh est la forme à mettre dans le papier.

**Objection : A8 est mal tagué.** « ρ_k est une borne inférieure du multiplicateur, donc une condition nécessaire » est juste, mais il ne faut jamais l'appeler « suffisant ». La condition exacte, ‖y_k‖∞ < λ_k, est mesurable : Clarabel renvoie les variables duales des contraintes de dynamique. **Recommandation** : enregistrer ‖y_k‖∞ dans la trace (`trace=2`). C'est le seul vrai certificat d'exactitude de la pénalité.

### Borne P63 (A12 : poussée fixe, +0 à +1,2 % si l'allumage est bien choisi, falaise de faisabilité)

**Verdict : PLAUSIBLE, utile, mais la référence de comparaison doit changer.**

**(i) La borne repose sur un argument non démontré.** A12 dit : « la commande temps-minimal est à pleine poussée, donc réalisable à poussée fixe ». C'est un argument de principe du maximum, [SUPPOSÉ] pour ce modèle. Ce qui est vérifié, c'est le SCvx temps-minimal sur le nominal sans bruit. C'est la borne d'une commande en boucle ouverte optimale, **pas une borne atteignable par une loi explicite en boucle fermée**. Il faut l'appeler « borne inférieure à poussée fixe », pas « P63 atteignable ».

**(ii) Le point le plus important de la nuit est A13.**
- L'optimum convexe à 211,3 kg (plan de freinage) contient un arc balistique **parce que l'heure d'arrivée est imposée** (TB = 1800 s).
- À temps libre, l'optimum en ergols est quasi temps-minimal.
- La comparaison « P63 contre convexe » n'est donc loyale que si le convexe a lui aussi le droit de choisir son allumage et son horizon, ou si P63 arrive à la même heure.
- C'est la question 2 de l'Ingénieur, et je la soutiens : **il faut un convexe à t_f libre (ou balayé) avant de chiffrer l'écart P63.** Sinon, P63 avec allumage libre pourrait « battre » le convexe pour une raison de formulation, pas de méthode.

**(iii) La falaise est un vrai résultat, et elle est loyale.**
- Allumage +200 s faisable, +300 s infaisable. La marge d'allumage coûte environ 0,11 kg/s.
- Réserve : « infaisable » à +300 s peut venir d'un SCvx non convergé. Le crash de l'Ingénieur corrobore la falaise, sans la démontrer.

**(iv) Incohérence des références d'optimum.**
- Le Théoricien prend 211,3 kg (plan de freinage nominal), l'Ingénieur 216,8 kg (nominal L2, qui inclut probablement la désorbitation, environ 5 kg) [SUPPOSÉ].
- Fixer une seule référence avant tout pourcentage. Le critère « +5 à +25 % » de l'ANGLE change de sens selon le choix.

## (2) Ingénieur : P63 à poussée fixe ne pose pas le nominal

**Ce qu'on peut dire honnêtement : c'est un réglage inachevé d'une loi contrainte par nous, pas un résultat sur les lois classiques.** Voici pourquoi.

**1. « Module strictement fixe » n'est pas Apollo P63.**
- Klumpp tient la poussée à la butée seulement tant que la commande dépasse 57 %, puis il module la manette (Veille, affirmations 5–6 ; Throttle Routine).
- Son t_go vient de la cubique en jerk (Eq. 12), pas de « module demandé = disponible ». Cette règle venait de ma revue du cycle 2 : elle est fausse vis-à-vis de Klumpp, j'en prends la responsabilité.
- La loi testée cette nuit est donc « Klumpp privé de sa manette ». Son échec (trop vite à la porte, faute de marge d'autorité, affirmations 7–8) mesure la contrainte qu'on a ajoutée, pas la famille de lois.

**2. La géométrie n'est pas celle d'Apollo, et l'implémentation y est pour quelque chose.**
- L'allumage a lieu environ 46° d'arc en amont, contre environ 16° pour Apollo. La loi quadratique est écrite dans le repère plan du site, avec une gravité gelée au point estimé.
- Apollo replace la cible et le repère à chaque phase (P63 → P64) ; le ciblage hors ligne itère 3 conditions sur 10 (Veille, affirmation 7).
- On n'a fait ni l'un ni l'autre. Une partie de l'échec vient de l'implémentation.

**3. Ce qui est VÉRIFIÉ et peut être dit, en une phrase de « leçon », sans chiffre d'ergols :**
- avec la règle « module demandé = disponible », aucune des configurations testées (environ 6 tours) ne pose ;
- avec la cubique en jerk, la fenêtre d'allumage qui mène près de la porte fait environ 3 s (entre 235 et 238 s).

**4. Fragilité d'une loi classique à T/W 1,47 : PLAUSIBLE, non démontrée.**
- Une fenêtre d'allumage de 3 s face à une dispersion de 1,5 km et 1,5 m/s à l'allumage (scénario B) laisse prévoir un taux d'échec élevé. Ce n'est pas mesuré : aucune graine n'a tourné.
- Pour en faire un résultat, il faudrait une loi qui pose le nominal (Klumpp complet : jerk, manette sous (1−β)T_max, ciblage hors ligne), puis ≥ 30 paires.
- Si cette loi-là échoue souvent, la phrase « une loi explicite classique, même réglée, est fragile à T/W 1,47 alors que le convexe tient 290/290 » devient défendable. **C'est l'argument le plus fort possible pour le papier**, plus fort qu'un écart d'ergols.

**5. Recommandation pour la nuit du 18.**
- Loi de référence = Klumpp fidèle : cubique en jerk, manette vers le bas seulement (≤ (1−β*(t)) T_max, même réserve que le convexe), ciblage hors ligne réglé sur le nominal et les graines d'exploration 900–909, figé dans `P63_CONFIG.txt`.
- Convexe à t_f libre en parallèle (point 1-ii).
- **Ne pas écrire « la loi classique échoue ».**
- Les choix non sourcés listés par l'Ingénieur (affirmation 12) vont dans la configuration pré-déclarée.

**Les +185 kg (affirmation 11) : ne jamais les citer.** Le véhicule ne freine pas jusqu'au bout (contact à 19 m/s).

## (3) Expérimentateur

### Les chiffres

**Verdict : VÉRIFIÉ.**
- Les bornes sont justes [VÉRIFIÉ : 1 − 0,1^(1/n)] :
  - cumul L2 : 290/290 ⇒ ≥ 99,21 % à 90 % ;
  - (c) seul : 60/60 ⇒ ≥ 96,24 %.
- Le cumul est légitime : même sha256 que les cycles 1–2, et la règle de cumul a été pré-déclarée avant tout tirage de (c).
- Réserve d'une ligne : les graines 440–499 avaient déjà été vues en mode forcé.
- Coût apparié du filet forcé : +3,27 kg, IC 90 % [2,81 ; 3,73]. C'est propre, et c'est mieux que les +2,8 kg non appariés du cycle 2.
- **Le filet ne s'est jamais déclenché sur 290 tirages naturels.** Le papier doit le dire ainsi : il est inactif et sans coût sur 290 tirages ; quand on le force, il coûte 3,3 kg et pose 60/60.

### (b) partiel 150/150, ν36 0/150, E36 faisable partout

**Verdict : VÉRIFIÉ, mais deux objections.**

**Objection 1 : ν36 = 0 n'est pas entièrement un résultat.**
- Le correctif pondère ν36 plus fort : une partie de « ν36 → 0 » est mécanique.
- Le Théoricien (A10) et l'Ingénieur montrent que ν se déplace vers les nœuds 16–24 quand le sous-problème linéarisé est vraiment infaisable. En (b), 5 tirages ont un ν > 1e-3 à un autre nœud.
- Le bon énoncé : « artefacts (ν36 > 1e-3 avec E36 faisable) : 10/230 → 0/150 ; vraies infaisabilités au nœud 36 : 0 dans les deux ».

**Objection 2 : « E36 faisable partout » ne distingue pas les configurations.**
- E36 se résout avec ν = 0, donc il ne dépend presque pas du poids de ν (seulement via la trajectoire).
- Au cycle 1 aussi, les 10 cas à ν36 élevé étaient faisables (cycle 2 : 10 sur 10).
- Ne pas présenter « E36 faisable 150/150 » comme un effet du correctif.

**Statistiques encore partielles.**
- h_min : +9,7 m sur le minimum, mais Mann-Whitney p = 0,077, non apparié : ne rien affirmer.
- n = 150 ⇒ ≥ 98,48 % seulement. Le 99 % n'existe qu'à 230/230 (fin prévue vers 05:55).

### Comment présenter le fait que la règle « le cycle 1 reste principal » n'a pas été inscrite avant les résultats partiels de (b)

Proposition de texte pour le journal (à écrire tel quel) :

> « Le Reviewer a proposé, dans `PREREG3_REVIEW.txt` (écrit vers 04:58–05:00) et dans un message au coordinateur avant 05:01, que le confirmatoire du cycle 1 reste le résultat principal quelle que soit l'issue de (b). Cette règle n'a pas été inscrite en amendement de PREREG3 avant que les premiers résultats de (b) soient lus. Elle n'est donc pas pré-enregistrée au sens strict. »

Pourquoi ce n'est pas du p-hacking, et comment le montrer :

1. **La règle va contre le sens des résultats.** (b) passe (150/150, 0 artefact). Un choix guidé par les résultats aurait été de basculer vers la configuration corrigée. Garder le cycle 1 est le choix défavorable aux résultats vus : il ne peut pas les embellir.
2. **La raison de fond ne dépend pas de (b).** (b) ne couvre que L2 ; le cycle 1 couvre L2 et P3. Ce fait était connu avant tout tirage (PREREG3 ne prévoit (b) que sur L2).
3. **Les deux configurations sont rapportées, chacune avec son propre confirmatoire et sa borne.** On ne cumule pas et on ne choisit pas la meilleure des deux.
   - Résultat principal (pré-enregistré, figé avant la Prop. 6) : cycle 1 + (c), soit L2 290/290 et P3 230/230.
   - Secondaire (pré-enregistré, PREREG3 (b)) : configuration corrigée L2, k/230, artefacts 10/230 → 0/k.
4. **Pour la suite.** Si Aug veut que la configuration corrigée devienne la configuration du papier, il faut un confirmatoire P3 neuf, graines 420–649, avec une règle de présentation écrite dans le PREREG avant le 1er tirage. À ce moment-là, la bascule sera propre.

## Synthèse pour le journal

| Agent | Affirmation | Verdict | Retenu |
|---|---|---|---|
| Théoricien | 12 + 2 en V1, 2 en V1+β* ; β* sans effet démontré sur la faisabilité | VÉRIFIÉ | oui. Ajouter : avec `nuwk`, il ne reste à β* aucun effet démontré |
| Théoricien | F_g (sinh/cosh), canal « borne », c ≥ 1,1 F_g | VÉRIFIÉ (recoupé avec `wcheck.py`) | oui ; enregistrer les duales ‖y_k‖∞ |
| Théoricien | borne poussée fixe +0 à +1,2 %, falaise | PLAUSIBLE (boucle ouverte, PMP supposé) | oui comme borne inférieure ; d'abord un convexe à t_f libre |
| Ingénieur | P63 ne pose pas | VÉRIFIÉ ; c'est un réglage inachevé d'une loi privée de manette, pas un résultat | une phrase de leçon au plus ; Klumpp fidèle la nuit du 18 |
| Expérimentateur | 290/290, +3,27 kg, (b) 150/150 | VÉRIFIÉ | oui ; énoncé « artefacts 10/230 → 0/150 » (Fisher p = 0,006), pas « E36 faisable » |
| Règle « cycle 1 principal » | non inscrite avant les résultats partiels | — | le dire tel quel. Elle va contre les résultats et repose sur la couverture P3 |
| Veille | registre klumpp1971 faux ; Klumpp module la manette | VÉRIFIÉ selon son rapport (WebFetch, OCR) | oui ; cela invalide la règle de t_go que j'avais demandée au cycle 2 |
