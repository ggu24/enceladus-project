# Ce qui manque pour l'envoi du papier IAC 2027 — v1.6 (Reviewer, 23 nov. 2026, cycle 1)

Remplace `scripts/2026-11-22/cycle1/reviewer/MANQUES_PAPIER_v1_5.md` (chemins relatifs à `docs/recherche/`). Rang 1 (résultat rédigé) : **fait** (`cycle3/reviewer/RESULTATS_v3.md`, abstract v2.0, `AMENDEMENT_v3_CLOTURE.md` de ce cycle).

| Rang | Manque | Classe | État au 23, cycle 1 | Qui / coût |
|---|---|---|---|---|
| 2 | **Énoncé de nouveauté** (Q72) | **bloquant** | voir §1 ci-dessous | Aug (PDF) + Veille ½ cycle |
| 2a | Incohérence abstract / nouveauté : l'abstract v2.0 a retiré « reliability rests on (exact-penalty) » (`cycle3/reviewer/ABSTRACT_IAC_v2_0.md` l. 20), la phrase de nouveauté v4 le garde (`scripts/2026-11-22/cycle2/veille/NOUVEAUTE_v4.md` l. 19) | bloquant (gratuit) | à aligner : retirer « rests on » partout, puisque (C) n'est pas tenue (`journal/2026-11-22.md` l. 249) | Reviewer, 0 calcul |
| 3 | Lander non sourcé : 3 t, 500 N, 370 s, 274 kg n'ont aucune source publique (`cycle1/experimentateur/TW_ENCORE.md` l. 60) | **bloquant** si non déclaré | écrire « representative lander » ; poussée réelle d'ENCORE demandée à Tomohiro (Q96) | Aug |
| 4 | Résultats T/W de ce cycle dans §8.6 / §9, selon `REGLES_T_W.md` (haché) | important | run en cours (Ingénieur) | 0 écriture tant que non fini |
| 5 | §2 (complet), §3, §4, §1, §9, §10 non rédigés ; §7, §8.1–8.6 en v0.1 (`PAPIER_IAC_S7_S8_v0_1.md`) | important | ordre du plan respecté | 24–25 nov. |
| 6 | Statut de pré-enregistrement de C0 (configuration A, 350/350) : le tableau §7.5 le met au même niveau que C1–C2 ; gabarit haché ? graines « réservées » ? | important (un relecteur demandera) | [SUPPOSÉ] non vérifié ; ROADMAP l. 35 ne le dit pas | Reviewer, lecture des journaux du 17–18 |
| 7 | P25 sous `nurel` : aligner `cycle3/theoricien/P25_SECTION_v3.md` sur les phrases ⟨CONF⟩ remplies ; (C) non tenue, résultat empirique | important | texte v3 existe, non relu ce cycle | Théoricien |
| 8 | Figures : F2 (schéma) absente ; F3 titre « nominal thrust » ; F6 à refaire depuis les jsonl ; F7 + panneau A‴ (`PLAN_PAPIER_IAC.md` l. 15–24) | cosmétique / important pour F6 | figures `fig22_*` existent | Expérimentateur |
| 9 | Phrase « CLARABEL sans limite de temps par défaut » [SUPPOSÉ] (`RESULTATS_v3.md` l. 110) | mineur | doc non relue | Ingénieur, 5 min |
| 10 | Longueur de l'abstract (329 mots EN, `ABSTRACT_IAC_v2_0.md` l. 58) vs limite IAC [SUPPOSÉ : inconnue ici] | mineur | règle de coupe prête | Aug |
| 11 | Filets d'A‴ en P3 ($\hat\delta$ surestimé, autre mécanisme) : une phrase descriptive en §8.5, rien de causal | mineur | `journal/2026-11-22.md` l. 244 | Expérimentateur (Q99) |
| 12 | Références : vérifier les clés BibTeX (Wilhite 2008, Orbilander, Green & Lindberg 2018, Gao 2026, Soldati 2025, li2025throttle) | important avant envoi | non fait | Veille |

## 1. Rang 2 : où en est la nouveauté face aux trois antériorités

| Réf. | Lu ? | Ce qu'elle fait déjà | Ce qui peut rester à nous |
|---|---|---|---|
| **leung2023tdo** (IFAC 2023) | **oui**, en entier le 16 nov. (`PAPIERS_A_TROUVER.md` l. 114) | marge **libérée** d'une suite décroissante $\beta_k\to0$, garantie d'arrivée dans l'ensemble terminal si la perturbation par pas reste sous un plafond lié à $\beta_k-\beta_{k+1}$ (Th. 15) ; arbitrage du budget dans le temps (Rem. 17) | transposition « réserve de poussée » avec contraintes dures (boîte, plancher), saut d'innovation d'EKF, allocation de $\beta^\star$ validée par MC (même ligne). Différence de `nurel` : la libération est **déclenchée par un événement** ($\nu>10^{-3}$), pas planifiée. |
| **quan2025prisoft** | **oui**, en entier le 21 nov. (`journal/2026-11-21.md` l. 285–288) | relâchement en ligne par priorité de contraintes ajustables quand une contrainte dure devient infaisable, relaxation bornée et décroissante, faisabilité récursive si le saut est borné (Algo. 1, Th. 2) : **forme générique de `nurel`** | application en descente propulsée sous déficit de poussée estimé, avec $\nu$ du SCvx comme détecteur ; **sans** leur garantie : pas de borne sur le saut, pas de règle de retour (l. 288), (C) non tenue. On ne peut donc pas revendiquer la règle, seulement son usage et son effet mesuré. |
| **Açıkmeşe, Carson & Bayard 2011** (IJRNC 21(5), doi:10.1002/rnc.1613) | **non** : Wiley payant, aucune version ouverte (`PAPIERS_A_TROUVER.md` l. 27) | [SUPPOSÉ, via résumés NTRS] anticipation nominale en ligne + rétroaction hors ligne sur une borne d'incertitude ; re-résolvabilité (`NOUVEAUTE_v4.md` l. 36) | inconnu : il faut savoir si l'incertitude peut porter sur la commande, type $(1-\delta)u$, et si l'état est mesuré ou estimé |

**Conséquence.** Ce qui reste revendicable sans Açıkmeşe 2011 : (i) la chaîne orbite de libération → sol avec EKF dans la boucle à T/W bas ; (ii) le mécanisme « la réserve est consommée silencieusement par un déficit non modélisé », mesuré (seuil 0,55–0,7 %) ; (iii) deux campagnes MC pré-enregistrées appariées, dont une négative, avec bornes CP. **Le mot « first » reste interdit.** Action : Aug obtient le PDF par l'accès ISAE (Wiley) ; à défaut, la version conférence `carson2008ifac` ou la thèse de Carson 2008 (PDF ouvert, bloqué par le proxy de la nuit, `PAPIERS_A_TROUVER.md` l. 22) suffit pour situer « partition fixe » contre « marge libérée ».

## Ajout après la critique croisée (cycle 1)
| 2b | **menou2022aas** (AAS 22-604) et **menou2022rb** (HAL hal-03934020) : QP avec mode d'urgence, cascade de LP qui négocie des paramètres ($\Delta z_f$, $\Delta\alpha_{\max}$) seulement en cas d'infaisabilité. Antériorité **partielle** de `nurel` (Veille, `cycle1/veille/VEILLE_cycle1.md` l. 5–19) : la poussée n'est pas négociable, il n'y a pas de réserve mise de côté puis libérée, pas de faisabilité récursive, pas d'estimation de déficit | bloquant pour la phrase de nouveauté (gratuit) | AAS lu par WebFetch seulement (curl 403) : à obtenir en PDF | citer avec quan2025prisoft : « online relaxation on infeasibility [Ménou 2022; Quan 2025] » ; thèse Ménou 2023 (tel-04097551) inaccessible |
| 2c | Blackmore, Açıkmeşe & Scharf 2010 (JGCD, minimum-landing-error) : non lu, à citer pour le repli quand l'atterrissage au site est infaisable | important | Veille | — |
| 13 | Le filet publié plafonne la décélération verticale nette à 0,04 m/s² (60 % de l'autorité à 500 N) : à écrire en §3 (description) et en §9 (limite), avec la condition post hoc (42/43) | important | `cycle1/experimentateur/marge_azc_sortie.txt` | Reviewer |
