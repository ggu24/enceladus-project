# Ébauche d'abstract IAC 2027, v0 (Reviewer, cycle 3, nuit du 17 nov. 2026, ~05:05 CET)

*Fondé uniquement sur les résultats vérifiés des cycles 1–2 de la nuit (`docs/recherche/journal/2026-11-17.md`). Rien sur la loi P63 ni sur le correctif (b) du cycle 3 (en cours). Pas de revendication de nouveauté sur $\beta^\star$, pas de comparaison à Konstantinidis 2020, pas de chiffre d'ergols de l'E-guidance. ≈ 305 mots hors titre.*

---

**Sequential convex guidance from Saturn–Enceladus libration-point orbits to the South Polar Terrain, validated by a pre-registered Monte Carlo campaign with a navigation filter in the loop**

Landing on the South Polar Terrain of Enceladus from libration-point orbits requires guidance that connects a three-body orbit to a powered descent with little thrust margin. We present a chain of sequential convex problems, simulated in the Saturn–Enceladus circular restricted three-body problem: a deorbit burn targeted at periapsis by homotopy with an explicit convergence check [1]; a free-final-time braking phase solved by successive convexification in a real-time-iteration scheme, with a scheduled thrust reserve [2]; a soft terminal gate (30 m, 0.5 m/s); and a vertical terminal phase. The vehicle, a 3 t lander with one 500 N engine (thrust-to-weight ratio 1.47 at ignition), is a deliberately low-margin case. A 12-state extended Kalman filter with a map-tie bias, fed by altimetry and terrain-relative fixes, runs inside the loop [3].

Reliability was assessed by a Monte Carlo campaign pre-registered before the first run, with a frozen script and 230 fresh seeds, from a near-rectilinear halo orbit about L2 and a period-3 halo orbit about L1 [4]. All 460 runs met the primary criterion (soft contact, minimum height above 10 m, within 100 m of the target in the map frame): a one-sided Clopper–Pearson lower bound of 99.0 % at 90 % confidence for each orbit [5]. No crash occurred; minimum braking height was 20.8 m, maximum propellant 234.8 kg for a 274 kg budget, and the filter stayed consistent [6]. Accuracy with respect to the true site (93.5–94.4 % within 100 m) is limited by the map-tie bias, not by guidance [7]. Most virtual-control activations late in braking are shown to be an artefact of the ℓ1 penalty competing with the soft gate, which a convex feasibility test separates from true infeasibilities [8]. Forced activations of the end-of-braking fallback landed 60 of 60 runs [9]. Limitations (smooth sphere, filter tuned to the simulated errors, unsourced lander parameters) are discussed [10].

---

## Phrases qui reposent sur un résultat encore [À CONSOLIDER] et ce qui manque pour les rendre sûres

Les numéros renvoient aux crochets du texte. « Sûr » veut dire : défendable face à un relecteur IAC qui lit le papier complet.

| # | Phrase | Statut (journal du 17) | Ce qui manque |
|---|---|---|---|
| [1] | ciblage par homotopie, test de convergence | **[VÉRIFIÉ]** : `autonomy/targeting.py`, 4 tests, `TargetingError` sur les deux cas forcés (journal l. 46–49) | rien pour l'abstract |
| [2] | « scheduled thrust reserve » | fait partie de la configuration validée, mais l'argument « $\nu_{36}$ 14 → 2 » est **retiré** (journal l. 172) ; 2 crashs sur 70 sans contre 0 sur 70 avec : Fisher p = 0,25 | ne rien affirmer sur son utilité. Pour dire qu'elle est *nécessaire* : MC apparié V1 seul contre V1 + $\beta^\star$ sur ≥ 230 graines neuves. Pour toute nouveauté : lire Ridderhof & Tsiotras 2021 et la thèse (Q55) |
| [3] | EKF à 12 états, biais de carte, TRN + altimètre | décrit dans le code (`mc_final.py`) ; **[À CONSOLIDER]** : $R$ du filtre calculé avec la hauteur vraie, erreur d'estime gelée en phase terminale (MANQUES n° 12) | corriger ou déclarer ces deux artéfacts ; sinon la phrase « runs inside the loop » est vraie mais trop généreuse |
| [4] | « 230 fresh seeds per orbit » | **[VÉRIFIÉ]** (contiguïté, sha256 en fin de run) ; mais **les mêmes graines pour les deux orbites** (même biais de carte par graine, journal l. 53) | écrire « the same 230 seeds on each orbit » dans le papier ; ne pas présenter les 460 comme indépendants (l'abstract dit « all 460 runs », acceptable car aucun cumul de borne) |
| [5] | 99,0 % à 90 % par orbite | **[À CONSOLIDER]** dans le journal à cause des hypothèses (sol lisse, filtre accordé, ENCORE, filet non déclenché), pas du calcul | le calcul est sûr ; la portée ne l'est pas : sensibilité capteurs/filtre (MANQUES n° 3), relief (n° 7). Le cumul (c) à 290 tirages L2 (cycle 3, en cours) monterait la borne L2 à 99,2 % |
| [6] | « the filter remained consistent » | NEES moyen 12,24 / 12,01 pour 12 à la porte **[VÉRIFIÉ : stats.py]** ; mais moyenne seulement, et filtre accordé sur la vraie loi des erreurs | donner la fraction de tirages dans l'intervalle χ² à 95 % ; balayage « filtre mal accordé » (MANQUES n° 3) |
| [7] | « limited by the map-tie bias, not by guidance » | tous les échecs au site vrai ont $\lvert b_h\rvert \ge 57$ m et $r_h$ carte ≤ 50 m [VÉRIFIÉ, journal l. 72] ; corrélations 0,83/0,85 (cycle 2, l. 190) | sûr comme constat ; dire que `aimmap=1` arbitre entre les deux critères (Q52) et ne pas promettre d'amélioration |
| [8] | artefact de la pénalité ℓ1, test de faisabilité convexe | **[À CONSOLIDER]** : Prop. 6 démontrée (double intégrateur, 1er ordre), certificat $\mathcal E_j$ sur 20 graines / 200 replanifications, correctif testé sur 20 graines déjà vues ; **le poids $c = 1{,}5$ ne couvre pas le plan initial** (j = 0, ratio 1,03 avec vraies matrices, `reviewer/chk/wcheck.py`) | (i) confirmatoire (b) du cycle 3 terminé (230/230, artefacts = 0) ; (ii) classement des 14 cas du 16 par $\mathcal E_{36}$ (cycle 3, d) ; (iii) Prop. 6 énoncée avec la vraie sensibilité $\Phi$ (pas seulement $\tau_k$) |
| [9] | filet 60/60 | **[À CONSOLIDER]** : déclenchement forcé, états de cinématique typique mais pas de cause typique (pas de saut de vitesse verticale) ; crash ≤ 3,8 % à 90 % seulement ; $h_{\min}$ non mesuré pendant le palier | test avec saut vertical injecté (0,5–1 m/s) au nœud 38 ; erreur de navigation non gelée pendant le palier. Sinon écrire « forced activations from typical states » |
| [10] | limites | — | ajouter « no comparison with a classical law yet » tant que la loi P63 loyale n'a pas tourné : c'est la première question d'un relecteur (MANQUES n° 1) |

### Ce que l'abstract n'affirme volontairement pas

- Pas de « first » / « novel » : l'énoncé de nouveauté retenu au cycle 1 (« à notre connaissance, première chaîne convexe orbite CR3BP → sol avec EKF dans la boucle ») reste défendable mais repose sur une recherche bibliographique d'une nuit ; à réintroduire après la veille complète (woffinden2022, Orbilander, Miceli GLEX 2020 abstract seulement).
- Pas de comparaison de fiabilité à la littérature (Konstantinidis 2020 : MC avec HDA et terrain, non comparable).
- Pas de chiffre d'ergols contre une loi classique (l'E-guidance du cycle 2 n'est pas une référence loyale).
- Pas de temps de calcul : « 0,7 s par replanification » et « 0,30–0,33 s médian » coexistent dans les notes (journal l. 107 contre MANQUES n° 8) ; à unifier avant d'en écrire un.
- « Free-final-time » : vrai pour le freinage SCvx/RTI (COMMUN.md) ; je ne l'ai pas revérifié dans le code cette nuit [SUPPOSÉ].
