# Verdicts de la vérification des filets (règles de `cycle2/reviewer/AMENDEMENT_EXPLO_FILETS.md`, fixées à 03:18 avant tirage)

Source : `cycle2/experimentateur/verif/ANA_VERIF.txt` (sortie de `ana_verif.py`, analyse écrite avant tirage). 55 tirages, 0 erreur, fin à 04:05:41. Statut : post hoc, exploratoire.

## Rejeu (règle 4)

R0 (1173) est identique au confirmatoire. D0 (Ingénieur, 6 graines) donne « différents : [] » sur 70 champs (`CHK_DIAG.txt`). **Le rejeu est valide.**

## Résultats par bloc

| Bloc | Graines-filets encore en filet | Ma prévision (`PREVISIONS_VERIF.md`) | Témoins (1126, 1153, 1132) |
|---|---|---|---|
| F1 : `sb=3e-4` (biais vrai et prior à 31 µg) | **0/5** | 0–1 ✔ | 0/3 |
| F3 : prior 31 µg, biais vrai 100 µg | **5/5** | ≥ 4/5 ✔, plus 1 témoin à fort $b_z$ qui bascule | **1126 devient filet (et échec)** ✔ |
| F4 : biais vrai 31 µg, prior 100 µg | **2/5** (1115, 1148) | 0–1 ✘ | — |
| F5 : δ = 0 | **5/5** | ≥ 3/5 ✔ | 0/3 |
| F6 : $\hat\delta$ oracle (δ > 0) | **0/4** | 0–1 ✔ | — |
| T-k (`ksig=2`, hors liste de l'amendement, ajouté par mon addendum de 03:20) | **5/5** | 0–2 supprimés ✔ (Théoricien : ≥ 6/9 supprimés ✘) | — |
| N_H (10 graines neuves, $b_z$ > 100 et $b_h$ > 150 µg) | 2/10 (2444, 2550) | 3–7 ✘ | — |
| N_L (6 graines neuves, $b_z$ < −50 µg) | 0/6 | 0–1 ✔ | — |

## Verdicts

- **Règle 1, causalité** : F1 supprime 5/5 filets et F6 4/4, tous dans le sens prédit ; F3 n'en supprime aucun (≤ 1). La condition est remplie. On peut écrire : **« dans ces graines, le biais d'accéléromètre de 100 µg est la cause du filet, par la sous-estimation de $\hat\delta$ »**.
  - Nuance donnée par F4 : à biais vrai de 31 µg, un prior de 100 µg laisse encore 2 filets sur 5. Les erreurs de $\hat\delta$ au nœud 16 y valent −0,56 % et −0,66 %.
  - Le prior large contribue donc lui aussi : il amplifie le transitoire d'apprentissage. La cause est l'erreur $b-\hat b$ le long de la poussée, qui dépend du biais vrai et du prior.
- **Règle 3, voie hors $\hat\delta$** : F6 ne laisse aucun filet sur 4. **H5 n'est pas retenue.** Fixer $\hat\delta$ suffit pour ces 4 graines.
- **Règle 2, généralisation** : N_H − N_L = 2 (< 3), Fisher unilatéral p = 0,375. **La généralisation n'est pas reproduite** pour une sélection fondée sur $b_z$ et $b_h$.
  - C'est cohérent avec le test P3 hors échantillon (`RESULTAT_P3.md`) : le signe de $b_z$ ne prédit pas le filet (8/14, p = 0,37), alors que $e_{\hat\delta,16}$ et ν persistant le prédisent (p = 4e-11 et 3e-14).
  - La bonne variable amont est le biais **le long de la poussée**, que l'on ne peut pas calculer avec les champs disponibles.
- **δ** : δ = 0 ne change rien (F5 5/5). La loi de δ n'est pas en cause.
- **T-k** ($\min(1-\beta_j,\,1-\hat\delta-2\sigma_{\hat\delta})$) : il ne supprime **aucun** filet sur 5. La marge est inactive avant la TRN, comme prévu. Le remède doit agir sur $\hat\delta$ lui-même (estimation conjointe δ/biais, gel, ou exigence d'IMU), pas sur la borne.
- **Écarts au texte de l'amendement** : le script exécuté est la version du coordinateur (F2 retiré, T-k conservé, N_L réduit à 6 graines au lieu de 10). Total : 55 tirages au lieu de 60.
- **Remarque** : le témoin 1153 reste `ok` = False sans filet, sur F1 et F5 comme dans le confirmatoire. Le motif est `rh` par rapport au site vrai, à cause du biais de carte (`rh_map` = 15–20 m). C'est un succès au critère principal, sans rapport avec le filet.
