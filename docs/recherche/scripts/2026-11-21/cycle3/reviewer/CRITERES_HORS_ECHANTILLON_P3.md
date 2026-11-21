# Critères du test hors échantillon sur P3 (Reviewer, 21 nov. 2026, cycle 3, 04:13 Paris)

## Honnêteté sur l'horodatage

- J'écris ce texte **sans avoir lu** `cycle3/experimentateur/RESULTAT_P3.md`, `test_P3.txt` ni `mw_P3.txt`, mais ces fichiers existent déjà depuis 03:51.
- **Le vrai pré-enregistrement n'est donc pas ce texte.** C'est l'hypothèse de `cycle2/experimentateur/DIAG_FILET.md`, hachée à 02:58:59 (sha `29fdf1b7…`), quand P3 tournait en aveugle et que personne n'en avait lu le contenu.
- Le plan `PLAN_TEST_P3.md`, haché à 03:50:15, l'a été **après** la fin de P3 (03:48:02). Il ne compte comme pré-enregistré que s'il ne fait que reprendre les définitions et seuils du 02:58. Tout écart est un degré de liberté du chercheur, et doit être déclaré.

## Hypothèse testée (celle de 02:58, sans réglage nouveau)

- **P-a (signe).** Les filets ont $b_z$ > 0, le biais vrai étant rejoué depuis la graine avec la même méthode, contrôlée sur `e_ign`. Pré-enregistré au cycle 2 : 9/9 filets à $b_z$ > 0, contre 0/47 pour $b_z$ ≤ 0.
- **P-b (médiateur).** Pour les filets, $e_{\hat\delta,16}=\hat\delta_{16}-\delta$ est négatif et sépare les filets des non-filets.
- **P-c (précurseur).** $\nu_{24}$ et $\nu_{28}$ sont supérieurs à 1e-3 chez les filets.

## Ce qui compte comme reproduction sur P3 (14 filets, 230 tirages)

| Prédicteur | Reproduit si | Échoue si |
|---|---|---|
| P-a | Fisher exact unilatéral ($b_z$ > 0 contre ≤ 0) × filet, p < 0,05, **et** au moins 12 filets sur 14 à $b_z$ > 0 | p ≥ 0,05, ou au moins 3 filets à $b_z$ ≤ 0 |
| P-b | AUC de $e_{\hat\delta,16}$ (filet contre non-filet) ≤ 0,20, ou ≥ 0,80 dans le sens prédit (filets plus négatifs), avec Mann-Whitney p < 0,01 | sinon |
| P-c | AUC de $\nu_{28}$ ≥ 0,90 | sinon |

Règles communes :
- **Seuils interdits.** Aucun seuil ajusté sur P3 : pas de « $b_z$ > 50 µg » choisi après lecture, pas de nouveau nœud.
- **Unité.** L'unité est le tirage, pas l'échec. Les 6 échecs sont un sous-ensemble des 14 filets.
- **Rejeu.** Le contrôle de rejeu `check_replay` doit passer sur P3, sinon on ne conclut pas sur P-a.

## Ce qu'on a le droit d'écrire

- **Les trois prédicteurs reproduits, et les vérifications F conformes aux règles de l'amendement exploratoire :** on peut écrire « an association identified post hoc on the L2 block (bias component along thrust → under-estimated δ̂ → infeasible re-plans → safety net) **was reproduced out of sample** on the independent P3 block (230 runs, hypothesis hashed before P3 was read) ».
  - On n'écrit **pas** « confirmed hypothesis » au sens confirmatoire : le test n'était pas un confirmatoire planifié avec puissance et règle d'arrêt, et le plan de test a été haché après la fin de P3.
  - Le mot « cause » n'est permis que si les vérifications appariées F1 et F6 l'établissent selon les règles du 03:18.
- **P-a reproduit seul :** « the sign association with the vertical bias component replicated on P3; the mediator did not ».
- **Rien de reproduit :** l'hypothèse reste post hoc, et on écrit « not replicated ».
- **Dans tous les cas :** le résultat ne change ni H1, ni H1′, ni H2. Il ne va dans l'abstract IAC qu'en une demi-phrase, par exemple « failures were traced to accelerometer-bias leakage into the efficiency estimate (exploratory) ».
