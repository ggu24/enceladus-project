# Ce qui manque au papier IAC 2027 — v1.5 (Reviewer, 22 nov. 2026, cycle 1, 02:29 Paris)

Met à jour `scripts/2026-11-19/cycle1/reviewer/MANQUES_PAPIER_v1_4.md` et la section « Ce qu'il faut pour un papier IAC 2027 » de la ROADMAP. Écrit **avant** le résultat du confirmatoire v3, donc valable pour les deux issues. Sigles : TRN (navigation relative au terrain), IMU (centrale inertielle), MC (Monte Carlo), T/W (rapport poussée/poids).

## Classement

| Rang | Manque | Classe | État au 22, 02:29 | Coût |
|---|---|---|---|---|
| 1 | Résultat du confirmatoire v3 rédigé avec le gabarit, première campagne citée au même niveau | **bloquant** | gabarit haché (`GABARIT_RESULTATS_v3.md`) ; run en cours | ce matin, 0 calcul |
| 2 | Énoncé de nouveauté face à Açıkmeşe et al. 2011 (Q72, **toujours à lire**), Ridderhof & Tsiotras 2021, Carson 2008, Gao et al. 2026, leung2023tdo, quan2025prisoft (antériorité générique de `nurel`) | **bloquant** (la contribution = chaîne + MC pré-enregistré + mécanisme « réserve consommée par un paramètre estimé ») | énoncé v2 [À CONSOLIDER] | 1 cycle Veille |
| 3 | Portée IMU dans l'abstract (plateforme stabilisée ; strapdown non couvert, Q90) | **bloquant** si absente, gratuit sinon | phrase prête (R.7 du gabarit) | 0 |
| 4 | Sous-section P25 réécrite **sous `nurel`** : la règle consomme la réserve que P25 garde pour les sauts de navigation ; la faisabilité de la re-résolution ne tient que sous la condition (C) ; rien n'est certifié avant le nœud 28 | **important** (c'est la sous-section annoncée du problème n° 1) | lemme sous `nurel` en cours (journal du 21, cycle 4) | 1 cycle Théoricien, 0 calcul |
| 5 | `htrn=5` (Q95) : avec la TRN à 30 km, le risque P25 de `nurel` (réserve consommée avant l'arrivée de la TRN) n'est pas testé | **important** | non fait | ≈ 20 min sur 2 cœurs |
| 6 | Temps de calcul embarqué (n° 8) : médiane, p99, max par appel, sur un cœur sans charge, y compris les replanifications refaites après une libération | **important** (« real-time » implicite) | non fait ; seule la médiane `t_replan_med_s` existe dans les jsonl | ≈ 15 min sur 1 cœur + un petit patch d'instrumentation (diff haché) |
| 7 | Lander sourcé ou balayage T/W (n° 4) | important | non fait | ½ nuit |
| 8 | Relief simplifié (n° 7), état d'échelle d'altimètre (Q74) | important pour JGCD, cosmétique pour l'IAC si déclaré | non fait | 1 nuit |
| 9 | Butterfly (n° 10 ; comparaison d'orbites demandée par Aug selon v1.4) | cosmétique pour l'IAC | non fait | ½ nuit |
| 10 | Figures (chaîne, traces de filet, $\hat\delta$ contre δ, $h_{\min}$ apparié), artefacts déclarés (masse connue, phase terminale commandée en vitesse, ergols et $h_{\min}$ relevés au filet) | cosmétique | figures du 21 existent | écriture |

Retirés (inchangé) : 1000 tirages, référence IPOPT. **Mini-pilote P3 de `nurel` : à retirer** — le bloc P3 du confirmatoire v3 (3500–3729, avec `nurel`) en tient lieu ; un mini-pilote P3 après coup serait redondant et ouvrirait la porte au récit a posteriori.

## Proposition pour le cycle 2 de cette nuit (≈ 04:45–07:00)

Dans l'ordre, chaque calcul avec un plan haché avant le premier tirage :
1. **Dès la fin du run** (sans cœur) : `stats_conf3.py`, `chk_conf3.py`, `recalc_v3_rev.py` (avec `hstop=06:35:00` si besoin), puis remplissage du gabarit et du paragraphe 6 v1.9 ; traces des échecs (R.4). ≈ 30 min.
2. **`htrn=5`, exploratoire** (Q95) : 30 graines neuves **3800–3829** (libres : balayage de 467 jsonl à 02:28, aucune graine 3730–4999), L2, A‴ et A″ appariés, même table de loi (nouvelle `SeedSequence`), 60 tirages ≈ 9 min sur 2 cœurs à 16,5 s. Prévision à écrire avant : filets A″ en hausse, A‴ ≥ 29/30. Étiquette : [exploratoire], hors abstract.
3. **Temps de calcul** : 30 tirages A‴ (graines 3900–3929) sur **un seul cœur, l'autre au repos**, avec instrumentation par appel (diff minimal, sans changer le calcul : rejeu d'une graine du confirmatoire identique feuille à feuille avant). Rapporter médiane, p99, max par replanification, et le surcoût des libérations.
4. S'il reste du temps : rien d'autre en calcul ; le Théoricien écrit P25 sous `nurel` (manque 4).

## Runs des 23–25 et bilan du 26

| Run | Si H1 acceptée | Si H1 rejetée (ou futilité) |
|---|---|---|
| 23 | T/W (balayage au nominal + 30 tirages à 1,3) ; relief simplifié si une nuit suffit | analyse post hoc des échecs d'A‴ (étiquetée), **pas de nouveau remède présenté comme résultat** ; T/W |
| 24 | écriture : Results, P25 sous `nurel`, figures | écriture : abstract centré sur H2 du 21, résultat négatif de `nurel` rapporté |
| 25 | écriture, relecture croisée, butterfly si une demi-nuit reste | idem |
| 26 | **bilan** (pas de calcul nouveau) | **bilan** |

Pas de troisième confirmatoire avant l'IAC, quelle que soit l'issue : il faudrait un nouveau mécanisme, un pilote et une fenêtre de 3,5 h, et chaque campagne de plus affaiblit la lecture des précédentes.
