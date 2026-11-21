# Contrôle des verdicts de vérification (Reviewer, cycle 3, 21 nov. 2026, 04:20 Paris)

Les verdicts contrôlés sont ceux de `cycle3/experimentateur/VERDICTS_VERIF.md`. Je les ai recalculés moi-même depuis `cycle2/experimentateur/verif/code/V_*.jsonl`, avec le critère principal et le filet `fb38` non vide. Les comptes sont identiques [VÉRIFIÉ : script en ligne, sortie dans le rapport] :
- F1 : 0/5 filets ;
- F3 : 5/5, plus le témoin 1126 qui devient filet puis échec ;
- F4 : 2/5 ;
- F5 : 5/5 ;
- F6 : 0/4 ;
- T-k : 5/5 ;
- N_H : 2/10 ;
- N_L : 0/6 ;
- R0 : 1173, identique au confirmatoire.

Test hors échantillon sur P3 : j'ai recalculé moi-même $e_{\hat\delta,16}$ < −0,4 % (12/27 contre 2/203, p = 4,1e-11) et $\nu_{24}$ et $\nu_{28}$ > 1e-3 (13/23 contre 1/207, p = 2,7e-14) depuis `CONF_P3.jsonl`. Les valeurs sont identiques à `test_P3.txt` [VÉRIFIÉ]. Le test sur $b_z$ n'est pas recalculé par moi, faute de temps ; je le prends de `test_P3.txt` [PLAUSIBLE : le rejeu est contrôlé, `check_replay_P3.txt` 0,05 m].

## Application de mes règles (`AMENDEMENT_EXPLO_FILETS.md`, 03:18)

- **Règle 4, rejeu** : R0 et D0 sont identiques au confirmatoire. **Valide.**
- **Règle 1, causalité** : F1 supprime 5/5 filets, F6 en supprime 4/4, F3 n'en supprime aucun. Le seuil (≥ 3/4, ≥ 3/4, ≤ 1) est **atteint**. On peut donc écrire « cause dans ces graines », avec deux réserves :
  1. F4 laisse 2/5 filets avec un biais vrai de 31 µg et un prior de 100 µg. La cause est l'**erreur d'estimation du biais** $b-\hat b$ le long de la poussée, qui dépend à la fois du biais vrai et du prior, et non le biais vrai seul.
  2. F6 n'est pas un oracle pur : il change aussi la borne d'allumage et le déclenchement des replanifications (`mc_final_vert2.py` l. 291).
- **Règle 3, voie hors $\hat\delta$** : F6 vaut 0/4, donc H5 n'est pas retenue. Le résultat ne porte que sur 4 graines, toutes à δ > 0. Le filet du bras A à la graine 1148, qui n'a pas de $\hat\delta$, reste inexpliqué.
- **Règle 2, généralisation** : N_H − N_L = 2 (< 3), p = 0,375. **Non reproduite.**

## Écarts par rapport à l'amendement

L'Expérimentateur a ajouté T-k et réduit N_L de 10 à 6 graines. Ces changements ont été rehachés à 03:20:24, avant tout tirage. Ils sont datés : c'est conforme à « nouvel amendement daté », mais ils réduisent la puissance de la règle 2. T-k est un remède, réglé ici sur les graines d'échec. Il ne supprime aucun filet, le risque de sur-ajustement est donc sans objet. **Il n'est pas réutilisable comme preuve d'efficacité, ni d'inefficacité générale** (n = 5).

## Fait nouveau important pour le papier [post hoc]

Avec F5 (δ = 0), les 5 filets restent. **L'estimateur $\hat\delta$ de A″ crée donc lui-même le mode de panne, même sans déficit**, quand l'IMU est de classe 100 µg.
- C'est cohérent avec la strate B du confirmatoire : en L2, A″ a 1 échec et 4 filets là où A a 0 échec et 2 filets ; en P3, A″ a 4 échecs en B, dont 2 dans la strate N.
- Conséquence pour l'abstract : la phrase « without a deficit, it costs under 0.1 kg » (v1.7, §4) ne suffit plus. Le coût d'A″ à δ ≈ 0 n'est pas seulement en ergols, il touche aussi la fiabilité, avec une IMU de 100 µg.
