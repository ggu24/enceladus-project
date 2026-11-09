# Recherche quotidienne (branche `claude/recherche-quotidienne`)

Chaque nuit vers 2 h 10 (heure de Paris), une session Claude avance le projet sur **cette branche uniquement**. Elle ne touche jamais `main`, `maree-saturne-modele` ni `claude/ryugu-scvx-port`.

## Ce qu'il faut lire en revenant

| Fichier | Contenu |
|---|---|
| `ROADMAP.md` | Où on en est, ce qui est publiable ou non, où aller ensuite. Réécrit chaque nuit. |
| `journal/AAAA-MM-JJ.md` | Le compte rendu d'une nuit : question du jour, ce qui a marché ou pas et pourquoi, chiffres, débat entre les 4 agents, verdicts. |
| `QUESTIONS.md` | Questions ouvertes à trancher avec Aug (débat). |
| `LITTERATURE.md` | Papiers lus, résumés, ce qu'on peut en reprendre. |
| `CONSIGNES.md` | **Écrit par Aug** : priorités, idées, ce qu'il faut arrêter. Lu en premier chaque nuit. |
| `PAPIERS_A_TROUVER.md` | Papiers que la nuit n'a pas pu lire (paywall, introuvables). Aug dépose les PDF dans `papiers/` ; ils sont lus en priorité la nuit suivante. Aussi listés en tête du message du matin. |

## Déroulé d'une nuit

1. **Mise à jour** : fusion dans cette branche des branches listées dans `CONSIGNES.md` (lecture seule sur elles ; en cas de conflit, la fusion est annulée et notée dans le journal), installation, tests.
2. **Choix de la question du jour** (une principale, au plus une secondaire), d'après `CONSIGNES.md`, `ROADMAP.md` et `QUESTIONS.md`.
3. **Recherche, 1 h maximum**, 4 agents en parallèle :
   - **Veille** : état de l'art du guidage convexe et de l'atterrissage sur petits corps ; papiers réellement ouverts et sourcés.
   - **Ingénieur** : code, bugs, tests, conditionnement numérique, reproductibilité ; tout ce qu'il affirme est exécuté.
   - **Théoricien** : hypothèses mathématiques (convexification sans perte, convergence du SCvx, erreurs de linéarisation), dérivations, notations.
   - **Reviewer** : se place en relecteur IAC ou JGCD ; nouveauté, publiabilité, hypothèses fragiles, réalisme vis-à-vis d'ENCORE.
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
