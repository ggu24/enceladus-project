# Recherche quotidienne (branche `claude/recherche-quotidienne`)

Chaque nuit vers 2 h 10 (heure de Paris), une session Claude avance le projet sur **cette branche uniquement**. Elle ne touche jamais `main`, `maree-saturne-modele` ni `claude/ryugu-scvx-port`.

## Ce qu'il faut lire en revenant

| Fichier | Contenu |
|---|---|
| `PROBLEMES.md` | Carte des problèmes ouverts (papiers récents, missions, hardware, forums), classés par pertinence pour Encelade. C'est le livrable principal tant qu'on n'a pas choisi le problème. |
| `ROADMAP.md` | Où on en est, ce qui est publiable ou non, où aller ensuite. Réécrit chaque nuit. |
| `journal/AAAA-MM-JJ.md` | Le compte rendu d'une nuit : question du jour, ce qui a marché ou pas et pourquoi, chiffres, débat entre les 4 agents, verdicts. |
| `QUESTIONS.md` | Questions ouvertes à trancher avec Aug (débat). |
| `LITTERATURE.md` | Papiers lus, résumés, ce qu'on peut en reprendre. |
| `CONSIGNES.md` | **Écrit par Aug** : priorités, idées, ce qu'il faut arrêter. Lu en premier chaque nuit. |
| `PAPIERS_A_TROUVER.md` | Papiers que la nuit n'a pas pu lire (paywall, introuvables). Aug dépose les PDF dans `papiers/` ; ils sont lus en priorité la nuit suivante. Aussi listés en tête du message du matin. |

## Déroulé d'une nuit

1. **Mise à jour** : fusion dans cette branche des branches listées dans `CONSIGNES.md` (lecture seule sur elles ; en cas de conflit, la fusion est annulée et notée dans le journal), installation, tests.
2. **Choix de l'angle du jour**, d'après `CONSIGNES.md`, `PROBLEMES.md`, `ROADMAP.md` et `QUESTIONS.md`. Priorité actuelle : trouver les problèmes avant les solutions.
3. **Recherche, 1 h maximum**, 4 agents en parallèle :
   - **Veille** : 7 papiers par nuit, les plus récents d'abord ; pour chacun, le problème attaqué, pourquoi, et ce qui bloque encore.
   - **Terrain** : les vrais problèmes de GNC (Guidance, Navigation and Control) : retours de missions, hardware embarqué, besoin d'autonomie, feuilles de route NASA et ESA, actus, forums (preuve faible, signalée comme telle).
   - **Théoricien** : pourquoi le convexe et le covariance control sont limités (hypothèses qui cassent, conservatisme, coût de calcul), vérifié sur de petits cas et sur notre code.
   - **Reviewer** : relecteur IAC (International Astronautical Congress) ou JGCD (Journal of Guidance, Control, and Dynamics) ; ce problème est-il réel, ouvert, pertinent pour Encelade, publiable ?
4. **Critique croisée** (dans l'heure) : chaque agent juge les trois autres, affirmation par affirmation (vérifié / plausible / faux, utilité 1 à 5, objection principale).
5. **Intégration** : seules les modifications qui survivent à la critique **et** passent les tests sont commitées. Journal, roadmap, questions et biblio mis à jour, puis push sur cette branche.

## Règles d'écriture

- Français, maths en `$…$` et `$$…$$` (Obsidian), jamais `\( \)` ni `\[ \]`.
- Chaque affirmation sourcée : papier (lien), fichier et ligne du repo, ou sortie de script.
- Sigles définis à leur première apparition dans chaque fichier.
- Un symbole = un objet. Les notations de `docs/maree-saturne-modele-dynamique.md` font foi ; tout nouveau symbole est ajouté à la table de notations de `ROADMAP.md`.
- Verdicts : `[PUBLIABLE]` (nouveau et validé), `[À CONSOLIDER]`, `[NON PUBLIABLE]` (déjà connu, non validé ou faux). Ce sont des avis de Claude, à valider par Aug et Tomohiro.

## Papiers inaccessibles

Quand un papier n'est pas lisible en entier, la nuit cherche d'abord une version ouverte (arXiv, HAL, NTRS, page de l'auteur), jamais un site pirate. Si elle échoue, elle l'ajoute à `PAPIERS_A_TROUVER.md` avec la référence exacte, ce qui a bloqué et pourquoi il compte, et le liste en tête du message du matin. Ce qu'elle en tire en attendant est tagué `[SUPPOSÉ : abstract seulement]`.

## Piloter

Écrire dans `CONSIGNES.md` (sur cette branche, depuis GitHub ou en local). La nuit suivante en tient compte en priorité.
