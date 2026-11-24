# Critique croisée, cycle 1 — Théoricien (24 nov. 2026, 02:40)

Sources lues : `DIGEST_RAPPORTS.md` ; `ingenieur/ANA_Q104_sortie.txt`, `ingenieur/PATCH_wvp_Q104_git.diff` ; `experimentateur/critique/{recompte_q104,recompte_zone_nu,verif_prop1}_sortie.txt` ; `reviewer/PAPIER_S1_S10_v0_4.md`, `reviewer/RELECTURE_IAC_v0_3.md` (objections 5 à 9) ; `veille/c_2608.08921.txt` (l. 325–346, 458–490, 138–147). Calcul : `theoricien/critique_q104_lemme.py` → `critique_q104_lemme_sortie.txt`.

## (a) Q104 : mécanisme I3 contre le lemme du filet (Lemma 2, ex-Lemma 1)

**Cohérent, et vérifié quantitativement.** J'applique la borne d'arrêt du lemme, $w_{\text{td}}^2=w_0^2-2a\,h_0$ (égalité sous saturation), à l'état d'entrée du filet de chaque graine :
- avec $a_{\text{net}}=a_{zc}-\hat\delta(g+a_{zc})$ pour A″ ;
- avec $a=a_{zc}=0{,}040$ m/s² pour A″+`wvp`.

J'utilise $\hat\delta_{\text{final}}$ comme approximation de $\delta$ et $g=0{,}1135$ m/s².

| Graine | Prédit A″ | Observé A″ | Prédit `wvp` | Observé `wvp` | Verdict (seuil 1,5 m/s) |
|---|---|---|---|---|---|
| 5006 | 1,83 | 1,795 | **1,487** | **1,495** | sauvée, à 5 mm/s du seuil |
| 5089 | 2,60 | 2,532 | **2,137** | **2,135** | non sauvée |
| 5072 | 3,78 | 3,755 | 3,682 | 3,677 | non |
| 5110 | 2,26 | 2,222 | 2,062 | 2,043 | non |
| 5053, 5056 | arrêt avant le sol | ≈ 1,0 | arrêt | ≈ 1,0 | OK (descente à $v_G$) |

[VÉRIFIÉ : `critique_q104_lemme_sortie.txt`.] L'écart est au plus 0,02 m/s avec `wvp` et 0,06 m/s sans.

**Oui, je prédis 5006 sauvée et 5089 non.** Ce n'est pas une prévision aveugle : le calcul a été fait après lecture des résultats. Il n'utilise toutefois que l'état d'entrée du filet et la formule du lemme, sans aucun paramètre ajusté. La prévision aveugle et hachée est celle de l'Ingénieur (02:18).

Conséquences :
1. I3 est **vérifié** : `wvp` ramène la décélération nette sous saturation à $a_{zc}$ (0,0400 mesuré), donc il retire exactement le terme $\delta^+(g+a_{zc})$.
2. Le gain de `wvp` est **marginal par construction**. Il ne rend que $\delta(g+a_{zc})\approx0{,}0015$ m/s², soit 4 % de $a_{zc}$, alors que `fbv` relève la borne elle-même. 5006 est sauvée à 1,495 contre un seuil de 1,5 : à publier comme « sauvée de justesse », pas comme une correction.
3. La recommandation de l'Ingénieur, à laquelle j'adhère, est de documenter $a_{\text{net}}$ avec $\delta^+$ au §9 et de garder `wvp` optionnel. Une seule phrase pour le §9 : « With vertical priority under saturation (`wvp`), the realised net deceleration returns to $a_{zc}$ and the stopping bound predicts the touchdown speed of the four vertical failures within 0.02 m/s; only one, 0.005 m/s below the limit, is recovered (exploratory, seen seeds). »

## (b) §1 et §10 du Reviewer contre ce que le §6 démontre

| Énoncé du Reviewer | Statut au §6 | Verdict |
|---|---|---|
| §1 : « an unmodelled thrust deficit of well under one percent is enough to consume the withheld reserve and to make the late subproblems infeasible (Section 5) » | « Late subproblems infeasible » est **mesuré** (ν > 10⁻³, filets). « Consume the reserve » n'est **démontré** (Prop. 1) que pour le déficit **estimé** sous A″. Pour la chaîne A non compensée, c'est une interprétation : le seuil mesuré de 0,55–0,7 % est du même ordre que les marges libérées 0,685–0,81 %, mais le lien n'est pas démontré. | **Plausible, à reformuler.** Proposition : « …is enough to make the late subproblems infeasible (measured, Section 5); under compensation, the estimated deficit takes the place of the reserve (Proposition 1, Section 6) ». Renvoyer à §5–6, pas à §5 seul. |
| Contribution 2 : « silently consumes the thrust reserve » | idem | « identification and measurement » : ça passe, car le mot *measurement* y est. Ajouter « and, under compensation, its closed form (Section 6) » donnerait au §6 sa contribution propre. |
| Contribution 3 : « releases only pre-allocated thrust authority » | Exact (MF.py l. 410). La Prop. 1 implique pourtant un cas dégénéré : si $\hat\delta_j\ge\beta_j$, on a déjà $f_j=1-\hat\delta_j$ et la libération ne change pas la borne ; elle n'ajoute que des itérations (≥ 3). | **Compatible.** L'abstract le dit déjà (« with additional solver iterations ») ; le §1 devrait le dire aussi. |
| Contribution 3 : « carries no guarantee: recursive feasibility … not established » | Corollary 1 : marge nominale si (C) tient, aucune garantie sinon ; (C) a tenu dans 78 % et 75 % des graines déclenchées (mesuré). | **Compatible.** Suggestion : « …not established; a window-limited variant would preserve the margin by construction (Proposition 2) and was not tested ». |
| §10 « Re-solvability… not established; the effect… measured, on seeds not used to design it » | Conforme au tableau 6b. | **Vérifié.** |
| §1 : leung2023tdo « with a guarantee of reaching the terminal set » | Hors §6. | Plausible (lu en entier selon le registre). |

Aucun énoncé du §1 ou du §10 ne revendique une démonstration absente du §6. Le seul défaut est le verbe « consume » attribué au déficit non modélisé.

## (c) Iskender 2026 (arXiv:2608.08921) contre la Prop. 1

**Ne touche pas la Prop. 1.** Ce que contient le papier [VÉRIFIÉ : lecture de `c_2608.08921.txt`] :
- éq. 12 (l. 341) : une incertitude multiplicative de poussée/masse bornée **au pire cas** $\delta_{m,\max}$ est convertie en perturbation additive $\bar w_j=\bar w+\delta_{m,\max}\lvert B\rvert u_{\max}$ ;
- éq. 17e (l. 476–479) : resserrement de la borne de commande, $u_{\min}+\lvert K\rvert\bar e_j\le v_j\le u_{\max}-\lvert K\rvert\bar e_j$, croissant avec l'horizon ;
- aucune estimation en ligne de l'incertitude (identification = travail futur §7, selon V1).

La Prop. 1 porte sur autre chose : l'interaction entre une réserve allouée **décroissante** et un déficit **estimé en ligne** dans la borne $\min(1-\beta_j,1-\hat\delta_j)$, et sa forme fermée $(\beta_j-\hat\delta)^+$. Le resserrement d'Iskender est une marge **de rétroaction** au pire cas, sans estimé : il n'y a pas d'objet analogue au « max ».

Iskender est en revanche une antériorité partielle de l'idée « réserve dimensionnée par l'incertitude de poussée ». Elle va au §6.6, à côté de Ridderhof et Leung : « Worst-case thrust uncertainty has been folded into a tube-MPC input tightening [iskender2026], without online estimation. » V1 est donc **vérifié**, utilité 4.

## (d) Objection R4 n° 6 : rétrograder le lemme du filet en annexe

**D'accord en partie.**
- Pour : la Prop. 3 et les deux preuves sont classiques (li2026samds) et concernent une loi de repli ajustée à la main, analysée en 1-D avec un état parfait. En annexe, cela libère de la place pour §4–§6, qui portent la contribution.
- Contre la version forte : la **borne d'arrêt elle-même** doit rester au §9, sous forme d'une inéquation numérotée (pas d'un « Lemma »). C'est elle qui explique les 15 échecs verticaux, classe 42/43 et 25/25 en vertical, et prédit Q104 à 0,02 m/s (point (a)). Le §9 perdrait son seul outil quantitatif.

Proposition :
- au §9, une équation, $w_0^2\le v_{\text{td}}^2+2\,a_{\text{net}}h_0$, plus les chiffres de classement, plus la condition (S) ;
- en annexe A, Lemma A.1 (avec preuve) et Prop. A.2 (ex-Prop. 3) ;
- conséquence sur ma table : le « Lemma 2 » disparaît, le §6 garde Lemma 1, Prop. 1–2 et Cor. 1.

## Jugement des autres affirmations (vérifié / plausible / faux ; utilité 1–5 ; objection)

| # | Verdict | Utilité | Objection principale |
|---|---|---|---|
| I1 | plausible (non rejoué) | 4 | — |
| I2 | plausible ; patch lu : `wvp` n'agit que si `nn > umax and vp`, donc rien hors saturation ni hors filet [VÉRIFIÉ : diff l. `wcmd`] | 4 | le débit est mis à l'échelle de la norme : cohérent avec dmf=1 |
| I3 | **vérifié** (point a) | 4 | « 8→9 » repose sur une graine à 5 mm/s du seuil : un résultat de bord, pas un effet |
| I4 | vérifié arithmétiquement (211,3 + 5,44 = 216,7 ≈ 216,8) ; cause de l'écart (code du 11, 70 itérations) plausible | 4 | — |
| I5 | **vérifié**, trouvé indépendamment (mon S4, note 2) ; E1 le confirme sur 2682 tirages | 5 | — |
| E1 | plausible (non recalculé) ; cohérent avec v0.3 (370/390 = 94,9 %, CP90 93,1 %) | 5 | — |
| E2 | plausible | 3 | « 32/370 succès avec bh_err ≥ 77 m » : sous quel seuil de site vrai ? À préciser |
| E3 | plausible | 3 | — |
| E4 | non vu (figures) | 4 | — |
| E (critique de mon T5) | **faux sur un point** | — | Dans `recompte_zone_nu`, « ≥ 1,23 % des replanifications réelles (Σ n_rti = 8277) » confond itérations et replanifications. Il y a exactement 10 replanifications par tirage, nœuds 4, …, 36, 38 (MF.py l. 329), et `trace` en contient 10 sur 10. Le bon dénominateur est 3900, donc 2,62 %. 8277 compte des itérations convexes. |
| E (vérif. de ma Prop. 1) | **vérifié** : même table, écart 9·10⁻¹⁷ | — | — |
| R1 | voir (b) | 4 | « consume » pour le déficit non modélisé |
| R2 | plausible | 3 | — |
| R3 | plausible, non vérifié (horodatages) ; **important** : si exact, la phrase du §7.1 est fausse pour C0 | 5 | — |
| R4 | n° 5 et 7 : d'accord ; n° 7 (ablation « réserve constante plus grande ») : la Prop. 1 dit qu'avec A″ une réserve plus grande ne sert que si $\beta_j>\hat\delta$ aux nœuds tardifs, donc l'ablation doit porter sur $\beta_{36},\beta_{38}$ | 4 | — |
| V1 | **vérifié** (éq. 12, 17e lues) | 4 | à citer au §6.6, pas au §1 |
| V2, V3 | plausibles | 3 | — |
