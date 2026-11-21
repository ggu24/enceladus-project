# Règles pour la suite et prévisions mises à jour (Reviewer, 21 nov. 2026, cycle 2, 03:20 Paris)

Ce document est écrit **avant** le résultat du bloc P3, qui tourne encore en aveugle et que je n'ai pas lu.

## 1. Diagnostic post hoc sur les graines d'échec : permis, à quatre conditions

1. **Liste déclarée d'avance.** Avant de lancer quoi que ce soit, on écrit la liste des diagnostics, avec leur heure et leur sha.
   - Quelles graines : les 9 filets d'A″ (1115, 1123, 1129, 1131, 1135, 1148, 1169, 1173, 1195), plus des témoins sans filet, appariés sur δ.
   - Quelles variantes : par exemple `sb` 31 µg contre 100 µg, `dmf=0` contre `dmf=1`, `dtab` contre `dthr`, la trace de `gate_err` nœud par nœud.
   - Quelles grandeurs on regarde.
   - **Chaque variante essayée est rapportée**, y compris celles qui n'expliquent rien. C'est le garde-fou contre le « jardin des sentiers qui bifurquent ».
2. **Étiquette.** Dans le journal, on écrit *[post hoc, exploratoire]* ; dans le papier, *post hoc*. Le résultat confirmatoire ne bouge pas : H1 rejetée à 99/102 et 93,6 %. Aucun tirage n'est recompté, aucun n'est exclu.
3. **Causalité.** Une cause ne s'écrit que si un test causal apparié la soutient : on change une seule option, sur les mêmes graines, et l'issue s'inverse dans le sens prédit. Sinon, on écrit « associé à ».
4. **Graines brûlées.** Les graines 1100–1201 et 1500–1729 servent au diagnostic, mais ne peuvent plus servir à confirmer.

Pistes déjà visibles sur les données publiées. Elles sont *[post hoc]*, à tester et non à écrire :
- 6 des 9 graines où le filet se déclenche avec A″ le déclenchent aussi avec A, ce qui suggère une dispersion propre à la graine [VÉRIFIÉ : comptage sur `res_L2A`] ;
- ~~erreur de vitesse vraie à la porte 8,1–9,4 m/s~~ : ARTEFACT, `gate_err_*` est mesuré au nœud 38 quand le filet se déclenche (correction de 03:19, `AMENDEMENT_EXPLO_FILETS.md` §4) ;
- 4 des 9 filets ont lieu à δ < 0,5 %.
- La comparaison « 30/30 le 20 » avec les mêmes options sans `dtab` ni `sb` mélange plusieurs facteurs. Elle ne prouve rien sans test apparié.

## 2. Conditions d'un nouveau confirmatoire (A‴), les 22–23 nov.

1. **Graines neuves**, jamais utilisées dans aucun jsonl, à vérifier par balayage :
   - proposition : L2 3100–3489, bras de comparaison 3100–3199, P3 3500–3729 ;
   - **une table de δ neuve**, avec un `SeedSequence` différent de 20261121, produite par le même `gen_table` (même loi, même plage).
2. **Ce qu'on a le droit de changer** après avoir vu les échecs : le **mécanisme**, c'est-à-dire le guidage, le déclenchement et la loi du filet, et la porte. On peut aussi ajouter des états au filtre, avec une justification écrite qui renvoie au diagnostic du §1. Toute modification de code est figée par son sha avant le pilote.
3. **Ce qu'on n'a pas le droit de changer** (sinon, on fait un autre papier, et on le déclare comme une réduction de portée) :
   - le critère principal et ses seuils (1,5 m/s ; 0,5 m/s ; 274 kg ; 10 m ; 100 m) ;
   - l'objectif ≥ 99 % avec la règle de Clopper–Pearson v2c ;
   - la loi de δ sur [−2 ; +2] % ;
   - la classe d'IMU de 100 µg, et `dmf=1`. Revenir à 31 µg pour « retrouver » 30/30 reviendrait à déplacer la cible.
   - Le filet compte toujours comme succès ; son seuil de 2 % reste un co-critère.
4. **Pilote obligatoire, exploratoire**, sur des graines neuves distinctes (par exemple 2600–2659) :
   - A‴ doit faire au moins 59/60, avec au plus 1 filet en strate D, sinon pas de confirmatoire ;
   - le pilote **n'entre pas** dans le n confirmatoire.
5. **Comparaison appariée A‴ contre A″** sur les 100 premières graines (McNemar exact unilatéral), à la place du bras A, puisque H2 contre A est déjà acquise. Futilité inchangée : au moins 3 échecs sur 100. $H_{\text{stop}}$ déclaré à l'avance.
6. **Plan, script et `stats` hachés avant le 1er tirage**, avec un rejeu du défaut fait par un autre agent que l'auteur du code, et des prévisions écrites. Le présent confirmatoire, rejeté, est **rapporté dans le papier** au même niveau que le suivant (pas de tiroir).

## 3. Bilan de mes prévisions

| Prévision (source) | Valeur prévue | Observé | Verdict |
|---|---|---|---|
| P(≤ 1 échec en L2) (addendum) | 0,6 [0,4 ; 0,8] | 3 échecs sur 102 | **fausse** (score de Brier 0,36) |
| Mécanisme : échecs en haut de la strate D, avec $h_{\min}$ < 10 m (v2 §6) | — | 2 échecs en D à ≈ 1,4 %, 1 en B ; tous par le filet et la vitesse de contact, $h_{\min}$ > 370 m | **fausse** |
| Co-critère (b) en échec, 95–97 % (addendum) | échec | 102/102 | **fausse** |
| Bras A ≈ 35 échecs (v2 §6) | 35 | 32 | juste |
| H2 p < 1e-8 (v2 §6) | < 1e-8 | 1,5e-8 | juste à un facteur 1,5 près ; fausse à la lettre |

Leçon : j'ai extrapolé le mode de panne de S1 (marge en $h_{\min}$), alors que la panne est venue du filet. Je n'avais **pas de prévision sur le taux de filet**, alors que la v0 attendait ≤ 2 % : c'était la lacune.

## 4. Nouvelles prévisions, écrites avant le résultat P3

- **P3 (A″, 230 tirages) : P(0 échec) ≈ 0,05 [0,01 ; 0,2].**
  - Calcul : avec 3/102 ≈ 3 % en L2, on attend 0 échec sur 230 avec une probabilité d'environ $e^{-6{,}8}$ ≈ 0,001. Je relève à 0,05 parce que P3 a fait 230/230 le 17 (configuration différente) et que l'orbite change la géométrie de la porte [SUPPOSÉ].
  - Nombre d'échecs attendu : 3–8. Taux de filet attendu : 5–12 %.
- **H1′ rejetée : probabilité ≈ 0,95.**
- **A‴ au confirmatoire du 22–23, s'il est lancé** : P(≤ 1 échec sur 390) ≈ 0,3. Cela suppose que le diagnostic trouve un mécanisme unique et le corrige ; sinon, ≈ 0,1.
