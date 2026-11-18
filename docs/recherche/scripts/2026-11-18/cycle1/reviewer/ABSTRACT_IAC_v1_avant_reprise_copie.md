# Ébauche d'abstract IAC 2027, v1 (Reviewer, nuit du 18 nov. 2026, cycle 1, ~02:40 CET)

*Diff par rapport à la v0 (`ABSTRACT_IAC_v0_copie.md`, même dossier) : (a) cumul L2 290 tirages mentionné comme lecture secondaire, bornes par campagne gardées ; (b) contribution « diagnostic de $\nu$ » remontée en 2e phrase de résultats (recentrage, `MANQUES_PAPIER_v1.md` §2.3) ; (c) phrase conditionnelle sur la loi classique, **à supprimer** si la règle d'arrêt (nuit du 19) n'est pas tenue ; (d) limites : sensibilité annoncée comme résultat à venir. Toujours rien de chiffré sur la loi classique, rien sur la nouveauté de $\beta^\star$. ≈ 330 mots.*

---

**Sequential convex guidance from Saturn–Enceladus libration-point orbits to the South Polar Terrain: a pre-registered Monte Carlo assessment with a navigation filter in the loop**

Landing on the South Polar Terrain of Enceladus from libration-point orbits requires guidance that connects a three-body orbit to a powered descent with little thrust margin. We present a chain of sequential convex problems, simulated in the Saturn–Enceladus circular restricted three-body problem: a deorbit burn targeted at periapsis by homotopy with an explicit convergence check [1]; a braking phase solved by successive convexification in a real-time-iteration scheme, with a scheduled thrust reserve [2]; a soft terminal gate (30 m, 0.5 m/s); and a vertical terminal phase. The vehicle, a 3 t lander with one 500 N engine (thrust-to-weight ratio 1.47 at ignition), is a deliberately low-margin case. A 12-state extended Kalman filter with a map-tie bias, fed by altimetry and terrain-relative fixes, runs inside the loop [3].

Reliability was assessed by Monte Carlo campaigns pre-registered before the first run, with frozen scripts and fresh seeds, from a near-rectilinear halo orbit about L2 and a period-3 halo orbit about L1 [4]. All runs met the primary criterion (soft contact, minimum height above 10 m, within 100 m of the target in the map frame): 230 of 230 per orbit in the main campaign, a one-sided Clopper–Pearson lower bound of 99.0 % at 90 % confidence, and 290 of 290 for L2 over two campaigns [5]. We show that most late activations of the virtual control are an artefact of the ℓ1 penalty competing with the soft gate, not true infeasibilities, and that a convex feasibility test separates the two [8]. Minimum braking height was 20.8 m, maximum propellant 234.8 kg for a 274 kg budget, and the filter stayed consistent [6]. Accuracy with respect to the true site is limited by the map-tie bias, not by guidance [7]. **[CONDITIONNEL]** On the same seeds, navigation and errors, an Apollo-type quadratic guidance law with throttle saturation [11] … Forced activations of the end-of-braking fallback landed 60 of 60 runs [9]. The sensitivity of these figures to filter mistuning, altimeter loss and mass uncertainty, and the limitations of the smooth-sphere truth model, are quantified [10].

---

## Phrases fragiles (seules les lignes changées depuis la v0 ; les autres : voir v0)

| # | Phrase | Statut | Ce qui manque |
|---|---|---|---|
| [5] | « 290 of 290 for L2 over two campaigns » | [VÉRIFIÉ : CONTEXTE.md, journal 17 l. 294] comme décompte ; **le cumul n'était pas pré-enregistré** (journal 17, « Le débat ») | ne pas en tirer de borne dans l'abstract (99,2 % seulement dans le corps, étiqueté secondaire) ; « 230 of 230 per orbit » : graines **identiques** sur les deux orbites (v0 [4]) |
| [8] | Diagnostic ℓ1 / porte molle, remonté | **[À CONSOLIDER]**, inchangé : $c$ = 1,5 ne couvre pas le plan initial ($j$ = 0) ; Prop. 6 à énoncer avec $\Phi$ ; verdict Q56 (pondération et infaisabilités 16–24) attendu ce soir | si Q56 montre que la pondération **crée** des infaisabilités aux nœuds 16–24, la phrase doit dire « in the final configuration (uniform weights) » ; sinon inchangée |
| [6] | « 20.8 m, 234.8 kg » | valeurs de la campagne principale (v0) ; **à revérifier** sur le cumul 290 (le min/max peut changer) | relire les jsonl du cumul avant soumission |
| [11] | loi classique | **[NON PUBLIABLE]** à ce jour : aucun nominal posé | règle d'arrêt (MANQUES v1 §2.3) ; si tenue : « …required X % more propellant (paired 90 % CI) with Y/N successes », sans revendication de fiabilité (≤ 60 paires) ; écrire « Apollo-type », jamais « Apollo P63 » (écarts : `CODE_REVIEW.txt` K3) |
| [10] | « are quantified » | **promesse** : rien n'a tourné | si la sensibilité (n° 3) n'a pas tourné au 25, revenir à « are discussed » (v0) |
| — | « free-final-time » **retiré** de [2] | **la v0 était fausse** : `mc_term_TR.py` l. 3 « t_b = 1800 s fixe », l. 39 `TB = 1800.0` [VÉRIFIÉ : lecture] ; cohérent avec le Théoricien (journal 17 l. 283) | écrire « fixed-duration braking (1800 s) » dans le papier ; cela pèse aussi sur la comparaison classique (PROTOCOLE A12) |

### Ce que l'abstract n'affirme toujours pas
Pas de « first » / « novel » ; pas de comparaison à Konstantinidis 2020 ; pas de temps de calcul ; pas de nouveauté sur $\beta^\star$ ; pas de « necessary » pour $\beta^\star$ (Fisher p = 0,25).
