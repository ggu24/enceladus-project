# Critique croisée — Expérimentateur, 24 nov. 2026, cycle 1 (02:35, heure de Paris)

Scripts et sorties : `experimentateur/critique/` (chemin complet : /tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/experimentateur/critique/).
- `recompte_q104.py` → `recompte_q104_sortie.txt`
- `recompte_zone_nu.py` → `recompte_zone_nu_sortie.txt`
- `verif_prop1.py` → `verif_prop1_sortie.txt`

Les définitions des critères sont celles de `stats_conf3.py` l. 27–33.

## Priorités (a)–(d)

**(a) Q104 (I3) : VÉRIFIÉ.** Le recompte indépendant utilise le bras A″ du dépôt (`2026-11-23/cycle2/ingenieur/code/FBV_A2_p*.jsonl`), le bras fbv du dépôt, et `Q104_W.jsonl` / `Q104_FW.jsonl` de l'Ingénieur.
- **Sélection des graines.** Les 12 graines sont exactement les graines à filet d'A″ avec `dh_final` > 0 : 5006, 5053, 5056, 5072, 5089, 5110, 5204, 5229, 5347, 5352, 5387, 5394.
- **Bilan, critère principal :**
  - A″ : 8/12 → A″+wvp : 9/12 ;
  - fbv : 12/12 → fbv+wvp : 12/12.
- **Bilan, site vrai :**
  - A″ : 7/12 → A″+wvp : 8/12 ;
  - fbv : 10/12 → fbv+wvp : 10/12.
- **Seul changement : 5006.** Sous wvp, $|v_z|$ = 1,495 m/s, sous la limite de 1,5 m/s. C'est un sauvetage à 5 mm/s du seuil : il ne faut pas le présenter comme un gain robuste.
- **Échecs restants sous A″+wvp :** 5072, 5089, 5110.
- **Coût en ergols (médiane) :** +0,50 kg pour A″+wvp contre A″, +0,76 kg pour fbv+wvp contre fbv. Le « +0,5 kg » du digest ne vaut que pour A″.
- **WN (5078, 5159, δ̂ < 0) :** $v_z$ et ergols identiques à A″, donc wvp est bien inerte.

Objection principale : la sélection « δ̂_final > 0 » utilise une grandeur de fin de vol, pas celle au déclenchement du filet. À écrire ainsi dans le papier, avec « graines vues, 12 tirages, exploratoire ».

**(b) Zone muette (T5) : VÉRIFIÉ, avec deux précisions.** Sur CONF3_L2 : 102 entrées sur 3 900, soit 2,62 %, réparties sur 89 graines (P3 : 69 sur 2 300, soit 3,00 %, 55 graines).
- **Échantillonnage du champ `trace`.** Il couvre bien toutes les replanifications : le code en fait 10 (nœuds 4, 8, …, 36 et 38 ; `mc_final_vert2.py` l. 329) et `trace` en a 10 par tirage. Le champ `n_rti` (médiane 20) compte les itérations RTI, pas les replanifications : il ne faut pas les confondre.
- **Libérations.** 2 des 102 entrées tombent à un nœud où `nurel` a libéré la réserve (le ν rapporté est après libération). « Sans libération » vaut donc strictement 100/3900.
- **Statut.** C'est une mesure post hoc, sur graines vues.

**(c) Graines 440–499 de C0 (R3) : VÉRIFIÉ.**
- `2026-11-17/cycle2/experimentateur/FB5F_L2.jsonl` contient 60 lignes, graines 440–499, en filet forcé (`run2.sh` l. 18 : fbth=−1 ; `PREREG2.txt` l. 16).
- Ces graines ont été tirées au cycle 2, avant `C_L2.jsonl` (cycle 3, `PREREG3.txt` l. 18 : « APPARIEES a … FB5F_L2.jsonl »).
- Le segment 190–419 a son plan écrit à 02:17:26, avec un 1er tirage à 02:26:14 (`progress.txt` l. 1). `SHA256_0300.txt` ne contient pas de hachage du PREREG.
- Précision à ajouter : le segment 440–499 a été conçu comme une mesure appariée du **coût du filet** (PREREG3 l. 20), pas comme un segment de fiabilité ; il n'a été agrégé à C0 qu'ensuite. Cela renforce la correction du §7.1 proposée par le Reviewer.
- Mon tableau Q103 reste juste en chiffres, mais sa ligne C0 doit porter la note du Reviewer.

**(d) Prop. 1 (T4) contre bstar.json : VÉRIFIÉ.**
- **Copie de bstar.json.** Celle de l'Ingénieur a le même SHA que celle du code figé (2aaabc61…).
- **Écart formule fermée / définition** sur δ̂ ∈ [−5 ; 10] % (1 501 points) :
  - réserve restante : 1,5e-16 ;
  - marge libérée : 9,0e-17.
- **Implémentation.** Le code applique bien $\min(1-\beta_j,1-\hat\delta)$ (`mc_final_vert2.py` l. 91), avec $\hat\delta$ plafonné à 0,2 et non borné en bas.
- **Valeurs du texte, toutes justes :**
  - libération 36→38 : 0,81 % ; 0,31 % ; 0,01 % puis 0 respectivement à δ̂ = 0 ; 0,5 % ; 0,8 % ; 0,81 % ;
  - à δ̂ = 2 % : 32→36 et 36→38 nuls, réserve après le nœud 24 de 0,995 % contre 2,995 %.
- **Nuance de cohérence interne.** La colonne « reserve after node 24 » de la Table 6 calcule $\beta_{24}-\max(\hat\delta,0)$. L'égalité de la Prop. 1, $1-\hat\delta-f_j=(\beta_j-\hat\delta)^+$, donne $\beta_j-\hat\delta$ > β pour δ̂ < 0. Les deux coïncident pour δ̂ ≥ 0 : préciser la définition dans la légende.

## Tableau affirmation → verdict

| # | Affirmation | Verdict | Utilité (1–5) | Objection principale / preuve |
|---|---|---|---|---|
| I1 | Code v4 reconstitué, rejeu 1129 identique | plausible (non rejoué par moi) | 4 | Le bstar.json copié est identique (sha vérifié) ; le reste non recompté |
| I2 | wvp OFF par défaut identique ; inerte si δ̂ ≤ 0 | **vérifié** pour l'inertie (5078, 5159 : $v_z$ et ergols égaux à A″) ; plausible pour l'identité | 4 | — |
| I3 | Q104 : 8→9 / 7→8, fbv+wvp 12/12, +0,5 kg | **vérifié** (a) | 5 | Sauvetage de 5006 à 1,495 m/s : marginal. Coût fbv+wvp : +0,76 kg, pas +0,5 kg |
| I4 | Nominal 216,8 kg ; 217,3 kg vient de la grille du 11 | plausible | 5 | `fuel_plan0` médian vaut 216,9 kg en C2 et 217,1 kg en C0 (plan à l'allumage par graine, dispersé de 211,8 à 225,9 kg). Le papier doit dire « nominal = 216,8 » et ne pas confondre avec la médiane des plans par graine |
| I5 | `ok` = site vrai | **vérifié** | 4 | 0 désaccord sur 2 682 tirages (mon E1) |
| T1 | §4 rédigé, 7 équations sourcées | plausible (non relu ligne à ligne) | 4 | — |
| T2 | 150 N minimum non actif (T_min = 0) | **vérifié** | 4 | `mc_term_TR.py` l. 75 : `tmin` vaut 0 par défaut et la contrainte de l. 99 est conditionnelle ; aucun champ `tmin` dans CONF3_L2 ; `thr_exe_min` = 3,9e-7 pour la graine 3100 |
| T3 | β* = 2,995 % jusqu'au nœud 24, puis 2,31 / 1,60 / 0,81 / 0 % | **vérifié** | 4 | bstar.json |
| T4 | Prop. 1 et Table 6 | **vérifié** (d) | 4 | Nuance sur la définition de la réserve pour δ̂ < 0. Prop. 2 non testée, comme T4 le dit |
| T5 | Zone muette : 2,6 % des replanifications | **vérifié** (b) | 3 | 100/3900 strictement sans libération ; post hoc |
| T6 | Citer 24/25 avec $a_{\text{net}}$ | plausible | 3 | Pas recompté (il faudrait `fbtrace`) |
| T7 | 15 collisions de notation ; $g_E$ faux | plausible | 3 | Non vérifié |
| R1 | §1 et §10 rédigés sans « first » | plausible | 4 | — |
| R2 | 34 références, 15 [À VÉRIFIER] | plausible | 3 | Hors de ma compétence |
| R3 | C0 n'est pas au même standard ; §7.1 faux | **vérifié** (c) | 5 | Ajouter que 440–499 était un bras de coût du filet, agrégé ensuite |
| R4 | 10 objections | plausible | 4 | Objection « critère carte 100 m » : mon E1 montre qu'au site vrai aucune borne ne dépasse 93,1 %, donc l'objection porte. À traiter par le tableau Q103 et non par un changement de critère |
| R5 | MANQUES v1.8, PLAN_BILAN26 | non évalué | 3 | — |
| V1 | Iskender 2026 : antériorité partielle | plausible | 4 | Non relu ; vérifier que l'éq. 12 est bien une marge fixe et non adaptative |
| V2 | Açıkmeşe 2011 et Carson inaccessibles | plausible | 4 | Toujours bloquant pour la nouveauté |
| V3 | Aucun MC publié sous dispersion de poussée | plausible, mais c'est une absence de preuve | 3 | Formuler « nous n'avons pas trouvé » |

## Bilan pour le papier
- (a) I3 peut entrer au §9 comme exploratoire. Phrase proposée : « 1 of 4 vertical failures recovered, at the velocity limit ».
- (b) T5 et (d) T4 tiennent numériquement.
- (c) R3 impose de réécrire le §7.1 et d'annoter C0 dans le tableau Q103.
