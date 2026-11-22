# Consignes d'Aug

Ce fichier est lu en premier chaque nuit et passe avant la roadmap. Aug l'édite librement ; Claude ne le modifie pas, sauf pour cocher une consigne traitée en indiquant le journal correspondant.

## Branches à suivre

Fusionnées dans `claude/recherche-quotidienne` au début de chaque nuit (jamais modifiées) :

- `main`
- `maree-saturne-modele`
- `claude/ryugu-scvx-port`

## Cadre du projet (repris des réunions, à corriger si besoin)

- Guidage convexe d'atterrissage sur Encelade, pôle Sud ; papier visé : IAC 2027.
- 3-DoF (degrés de liberté) pour l'instant, pas de 6-DoF.
- Guidage écrit dans le repère du site (celui du LCvx classique), conversion depuis les états CR3BP de SEMpy (`simulation/descent.py`).
- Modèle de vérité : CR3BP Saturne–Encelade (réunion du 15 oct. 2026).
- Orbites de départ : les 4 orbites de Boone (NRHO L1, NRHO L2, halo période 3, butterfly), toutes à tester.
- Ne pas recoder le simulateur : rester sur le guidage, la théorie et l'autonomie.

## Retours de Tomohiro (réunion du 9 nov. 2026)

- [x] Poussée entre $0$ et $T_{\max}$ pour l'instant (faire simple). → journal 2026-11-10
- [x] Valeur de la poussée jugée haute : à vérifier (ENCORE : ≈ 500 N pour un lander de ≈ 3 t, T/W 1,5). → journal 2026-11-22
- [x] Démarrer la descente plutôt à l'apoapse de l'orbite. → journal 2026-11-10
- [x] Tester les différentes orbites et configurations. → journal 2026-11-10

## Pistes qui intéressent Aug

- MPC (Model Predictive Control) dont les poids sont réglés automatiquement sur des Monte Carlo avec des algos de RL (Reinforcement Learning) ; trouver un contexte où c'est justifié.
- Nanosats entièrement autonomes, sans repasser par la Terre (direction de fond selon Tomohiro).

## Orientation de la recherche (10 nov. 2026)

**D'abord trouver le problème, la solution viendra après.** Chaque nuit :

- Ce qui s'est fait récemment (les papiers les plus récents d'abord) : pourquoi ils cherchent ça, quel problème ils essaient de résoudre, ce qui bloque encore.
- Pourquoi le CC est limité *(Claude a compris covariance control / covariance steering et chance constraints ; à corriger si c'est autre chose)*.
- Pourquoi le convexe a des limites, et comment vraiment améliorer : pas forcément la précision. Ça peut être le temps de calcul, ou le fait qu'on n'utilise pas assez la technologie actuelle.
- Les problèmes actuels en GNC (Guidance, Navigation and Control) : les limites, le hardware embarqué, est-ce qu'il faut être autonome, et comment.
- Les vrais problèmes appliqués à mon cas : regarder aussi les actus et les forums, pas seulement les papiers.

**Papiers** : 7 par nuit, les plus récents d'abord. Juste les PDF, téléchargés et triés par catégorie dans un dossier sur mon Mac, sans fiches. Prendre le temps de bien les lire, pas en diagonale.

## Calendrier : de bons résultats sous 15 jours (fixé le 11 nov. 2026)

| Runs (date du run, 2 h 12) | Phase | Ce que fait la nuit |
|---|---|---|
| 11, 12, 13 nov. | Exploration | 7 papiers, actus, carte des problèmes |
| 14 nov. | Exploration + dossier | En plus : `DECISION.md`, les 3 meilleurs problèmes comparés côte à côte |
| 15, 16 nov. | Faisabilité | Tant que je n'ai pas choisi : un test rapide sur notre code pour chacun des 3 problèmes du dossier |
| ~16 nov. | **Décision** | J'écris le problème choisi ci-dessous, idéalement après ma réunion avec Tomohiro |
| après la décision → 25 nov. | Exécution | Un résultat concret par nuit sur le problème choisi : chiffre, figure, comparaison, Monte Carlo |
| 26 nov. | Bilan | `BILAN.md` : résultats, figures, chiffres clés, ébauche d'abstract IAC |

Si je n'ai rien choisi au run du 17 nov., la nuit prend le n° 1 du dossier, le dit dans le message du matin, et passe en exécution. Je peux changer d'avis à tout moment ici.

**Problème choisi** : *(à remplir par Aug)*

Budget par nuit (11 nov. 2026) : la nuit ne s'arrête pas après un cycle. Elle enchaîne des cycles complets (5 agents, 1 h 45 de recherche, critique, intégration, push) jusqu'à épuisement du quota, ou au plus tard jusqu'à 7 h 30 pour me laisser du quota pour la journée. Chaque cycle est poussé dès qu'il est fini, pour qu'une coupure par le quota ne fasse rien perdre. Au plus 7 papiers au premier cycle et 5 aux suivants, ciblés sur les meilleurs problèmes.

## Ce que je veux voir chaque matin

- Les questions que Claude s'est posées, pourquoi telle approche ne marche pas et telle autre marche mieux.
- Où en sont les méthodes convexes aujourd'hui.
- Ce qui est publiable ou non, et où aller.
