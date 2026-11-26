# Recherche quotidienne (branche `claude/recherche-quotidienne`)

Chaque nuit vers 2 h 10 (heure de Paris), une session Claude avance le projet sur **cette branche uniquement**. Elle ne touche jamais `main`, `maree-saturne-modele` ni `claude/ryugu-scvx-port`.

## Ce qu'il faut lire en revenant

| Fichier | Contenu |
|---|---|
| `PROBLEMES.md` | Carte des problèmes ouverts (papiers récents, missions, hardware, forums), classés par pertinence pour Encelade. C'est le livrable principal tant qu'on n'a pas choisi le problème. |
| `ROADMAP.md` | Où on en est, ce qui est publiable ou non, où aller ensuite. Réécrit chaque nuit. |
| `BILAN.md` | Bilan des nuits du 10 au 26 nov. 2026 : résultats recalculés, théorie, ce qui a été faux, solide/fragile, ébauche d'abstract IAC, reproductibilité (26 nov.). |
| `journal/AAAA-MM-JJ.md` | Le compte rendu d'une nuit : question du jour, ce qui a marché ou pas et pourquoi, chiffres, débat entre les 4 agents, verdicts. |
| `scripts/AAAA-MM-JJ/` | Scripts des agents d'une nuit (jouets, mesures), copiés pour reproduire les chiffres du journal ; exploratoires, non testés. |
| `../figures/recherche/` | Figures produites par la nuit (PNG < 500 Ko), chacune générée par un script de `scripts/`. |
| `notes/` | Notes techniques écrites par la nuit (preuves, dérivations), relues par un agent ; ex. `notes/preuve_P18.md`. |
| `QUESTIONS.md` | Questions ouvertes à trancher avec Aug (débat). |
| `LITTERATURE.md` | Papiers lus, résumés, ce qu'on peut en reprendre. |
| `CONSIGNES.md` | **Écrit par Aug** : priorités, idées, ce qu'il faut arrêter. Lu en premier chaque nuit. |
| `PAPIERS_A_TROUVER.md` | Papiers que la nuit n'a pas pu lire (paywall, introuvables). Aug dépose les PDF dans `papiers/` ; ils sont lus en priorité la nuit suivante. Aussi listés en tête du message du matin. |

## Déroulé d'une nuit

1. **Mise à jour** : fusion dans cette branche des branches listées dans `CONSIGNES.md` (lecture seule sur elles ; en cas de conflit, la fusion est annulée et notée dans le journal), installation, tests.
2. **Phase et angle du jour**, d'après le calendrier de `CONSIGNES.md` (exploration, faisabilité, exécution, bilan), `PROBLEMES.md`, `ROADMAP.md` et `QUESTIONS.md`.
Les étapes 2 à 5 forment un **cycle**. La nuit enchaîne les cycles jusqu'à épuisement du quota, ou au plus tard jusqu'à 7 h 30, et pousse chaque cycle dès qu'il est fini. Les cycles suivants approfondissent les meilleurs problèmes, ou l'étape suivante en exécution ; ils n'élargissent pas la recherche. Si le quota coupe la nuit, il n'y a pas de message du matin : tout ce qui a été fait est dans le journal du jour.

3. **Recherche, 1 h 45 maximum par cycle**, 5 agents en parallèle. En exploration :
   - **Veille A** (préprints et méthodes récentes) et **Veille B** (revues, conférences, petits corps et lunes glacées) : 7 papiers à eux deux, lus en entier. Chaque affirmation cite la section, l'équation ou la figure du papier.
   - **Terrain** : les vrais problèmes de GNC (Guidance, Navigation and Control) : besoins exprimés par les agences, retours de missions, hardware embarqué, autonomie, actus, forums (preuve faible, signalée comme telle).
   - **Théoricien** : pourquoi le convexe et le CC (covariance control, chance constraints) sont limités, vérifié sur de petits cas et sur notre code.
   - **Reviewer** : relecteur IAC (International Astronautical Congress) ou JGCD (Journal of Guidance, Control, and Dynamics) : ce problème est-il réel, ouvert, pertinent pour Encelade, publiable ?

   En exécution : **Ingénieur** (implémente), **Expérimentateur** (expériences, Monte Carlo, comparaisons de référence, figures), **Théoricien**, **Reviewer**, **Veille ciblée** (3 papiers sur le problème choisi).
4. **Critique croisée** (45 min maximum) : chaque agent juge les rapports des autres, affirmation par affirmation (vérifié / plausible / faux, utilité 1 à 5, objection principale).
5. **Intégration** : seules les modifications qui survivent à la critique **et** passent les tests sont commitées. Journal, roadmap, questions et biblio mis à jour, puis push sur cette branche.

## Règles d'écriture

- Français, maths en `$…$` et `$$…$$` (Obsidian), jamais `\( \)` ni `\[ \]`.
- Chaque affirmation sourcée : papier (lien), fichier et ligne du repo, ou sortie de script.
- Sigles définis à leur première apparition dans chaque fichier.
- Un symbole = un objet. Les notations de `docs/maree-saturne-modele-dynamique.md` font foi ; tout nouveau symbole est ajouté à la table de notations de `ROADMAP.md`.
- Verdicts : `[PUBLIABLE]` (nouveau et validé), `[À CONSOLIDER]`, `[NON PUBLIABLE]` (déjà connu, non validé ou faux). Ce sont des avis de Claude, à valider par Aug et Tomohiro.

## Téléchargement des PDF (le matin)

La nuit tourne dans le cloud, sans le Mac d'Aug, donc elle ne télécharge rien sur son disque. Elle lit en revanche les PDF ouverts en entier : arXiv, NTRS et HAL sont joignables depuis le 11 nov. 2026. Pour les papiers payants, le navigateur de l'app Claude demande une confirmation (« Enregistrer ») à chaque téléchargement, et personne n'est là pour cliquer la nuit.

À la place, la nuit remplit `A_TELECHARGER.md` : les 7 papiers, avec leur catégorie, le nom de fichier visé et le lien (PDF ouvert, ou lien éditeur via le proxy de la bibliothèque).

Le matin, dans une conversation liée au Mac d'Aug avec le dossier `~/Documents/claude_papers` connecté, Aug écrit « télécharge ». Claude :
1. télécharge directement les PDF ouverts dans le bon sous-dossier, sans clic (domaines autorisés : `arxiv.org`, `export.arxiv.org`, `ntrs.nasa.gov`, `hal.science`) ;
2. lance les PDF payants dans le navigateur intégré ; Aug clique sur « Enregistrer » et choisit `claude_papers` ;
3. range chaque fichier dans son sous-dossier sous son nom `AAAA_Auteur_titre-court.pdf`, puis met à jour `A_TELECHARGER.md` et la colonne « PDF sur le Mac » de `LITTERATURE.md` ;
4. pour les papiers que la nuit n'a lus qu'en abstract, copie aussi le PDF dans `docs/recherche/papiers/<clé>.pdf` sur la branche (le repo est privé), pour que la nuit suivante le lise en entier.

Accès qui marchent (testé le 11 nov. 2026) :
- IEEE Xplore en direct (session ISAE) ;
- AIAA ARC et Springer via `https://login.gorgone.univ-toulouse.fr/login?url=<URL de l'éditeur>`.

ScienceDirect (Elsevier) refuse le navigateur de l'app Claude, même via le proxy. Aug télécharge ces papiers lui-même.

## Papiers à trouver : règle depuis le 18 nov. 2026

`PAPIERS_A_TROUVER.md` ne garde dans « À trouver » que les papiers **indispensables au problème choisi**, au plus 2 nouveaux par nuit, par ordre de priorité. Un papier ouvert mais bloqué par le proxy va dans « En pause : accès ouvert » ; un papier utile seulement plus tard ou lié à un problème écarté va dans « En pause : problèmes écartés ». Aug ne cherche que la première section.

## Sources de veille (actus et vrais besoins)

L'agent Terrain en couvre une partie chaque nuit, en tournant. Ce qui vient des actus et des forums est une preuve faible, à recouper.

| Type | Sources |
|---|---|
| Préprints du jour | arXiv « new » : [math.OC](https://arxiv.org/list/math.OC/new), [eess.SY](https://arxiv.org/list/eess.SY/new), [cs.RO](https://arxiv.org/list/cs.RO/new), [astro-ph.EP](https://arxiv.org/list/astro-ph.EP/new) |
| Ce que les agences veulent | [NASA Civil Space Shortfall Ranking (2024)](https://www.nasa.gov/wp-content/uploads/2024/07/civil-space-shortfall-ranking-july-2024.pdf), sujets GN&C des appels NASA SBIR/STTR, NASA TechPort, ESA OSIP (Open Space Innovation Platform), appels d'offres ESA (EMITS) |
| Actus spatiales | SpaceNews, NASASpaceflight.com, European Spaceflight, Payload, Ars Technica (espace), Aerospace America (AIAA), IEEE Spectrum (aérospatial) |
| Agences et missions | ESA (Space Engineering & Technology), NASA STMD (Space Technology Mission Directorate), JPL News, The Planetary Society |
| Conférences | programmes de l'AAS GN&C Conference (Breckenridge), AIAA SciTech, IAC, conférence GNC de l'ESA |
| Forums | Space Stack Exchange, NASASpaceflight Forum, r/ControlTheory, r/aerospace |

## Papiers inaccessibles

Quand un papier n'est pas lisible en entier, la nuit cherche d'abord une version ouverte (arXiv, HAL, NTRS, page de l'auteur), jamais un site pirate. Si elle échoue, elle l'ajoute à `PAPIERS_A_TROUVER.md` avec la référence exacte, ce qui a bloqué et pourquoi il compte, et le liste en tête du message du matin. Ce qu'elle en tire en attendant est tagué `[SUPPOSÉ : abstract seulement]`.

## Piloter

Écrire dans `CONSIGNES.md` (sur cette branche, depuis GitHub ou en local). La nuit suivante en tient compte en priorité.
