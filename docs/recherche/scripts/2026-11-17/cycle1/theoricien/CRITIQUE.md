# Critique croisée du cycle 1 (Théoricien), 17 nov. 2026

Rapports lus :
- `ingenieur/RAPPORT.md` (lu en entier, jusqu'à l'affirmation 9) ;
- `experimentateur/RAPPORT.md` (lu en entier) ;
- `reviewer/RAPPORT.md` et `reviewer/reviewer_mc_final.patch` (lus en entier) ;
- `veille/RAPPORT.md` : seulement les passages sur Ridderhof et Tsiotras, faute de temps ;
- `MANQUES_PAPIER.md` : non lu, faute de temps.

J'ai aussi analysé les fichiers `FINAL_L2.jsonl` (136 lignes) et `FINAL_P3.jsonl` (135 lignes) à 03:05, en `nice -n 19`, en moins de 5 s.

## (a) Point visé avec `ebias=1` : la trouvaille du Reviewer est juste

**Jugement : VÉRIFIÉ en théorie, cohérent avec ses chiffres. Utilité 5/5.**

Modèle du code. La carte voit une position $y = r + b_c$ (`mc_final.py:36,89`), et le site de la carte est l'origine de la carte, donc en $r = -b_c$ dans le repère éphémérides. Le critère principal est $r_{h,\text{carte}} = \lVert P_h(r_N + b_c)\rVert$ (l. 258).

**Sans `ebias`.** Le filtre absorbe le biais horizontal dans l'estimé : $\hat r_h \approx r_h + b_{c,h}$. Le guidage pousse $\hat r_h$ vers 0, donc il vise de fait le site de la carte.

**Avec `ebias=1`.** La TRN ne contraint que la somme : $\hat r_h + \hat b_{c,h} \approx r_h + b_{c,h}$. Le guidage pousse $\hat r_h$ vers 0, ce qui donne :
- $r_{h,\text{carte}} \approx \lVert\hat b_{c,h}\rVert$ ;
- $r_{h,\text{vrai}} \approx \lVert b_{c,h}-\hat b_{c,h}\rVert$.

C'est exactement ce que le Reviewer mesure : corrélation de 0,90 entre $\Delta r_{h,\text{carte}}$ et $\lvert\hat b_h\rvert$ ; $r_{h,\text{vrai}}$ en baisse de 8,4 m ; $r_{h,\text{carte}}$ en hausse de 8 m. Le mécanisme n'est plus [SUPPOSÉ] : c'est l'algèbre de la contrainte d'observation.

**Le bon point visé, si le critère principal est dans le repère de la carte (Q44).**
- **Horizontal : le site de la carte.** En éphémérides, sa meilleure estimée est $-\hat b_{c,h}$ ; on vise donc $\hat r_h + \hat b_{c,h} = 0$. C'est le seul choix cohérent si les dangers sont repérés sur la carte : un site sûr est un point de l'image, pas une coordonnée d'éphémérides.
- **Vertical : ne pas corriger.** Le sol physique est là où il est. Le plancher, la porte à 30 m et le contact doivent utiliser la meilleure estimée de la hauteur vraie, $\hat r_z$, que fixe l'altimètre non biaisé. Corriger aussi le vertical par $\hat b_{c,z}$ réintroduirait le mécanisme de la graine 109.

Le choix du Reviewer, une correction horizontale seule par `PHs`, est donc le bon.

**Le patch `aimmap=1` est correct, avec 3 réserves.** Ce qui est juste :
- le signe : on décale l'estimé passé au planificateur de $+\hat b_{c,h}$, et le planificateur ramène $\hat r + \hat b_{c,h}$ à 0 ;
- les unités : `Ci @ (...) / L`, comme à la l. 213 ;
- la portée : le décalage est appliqué à chaque replanification et à `eb` pour la phase terminale ;
- l'altitude : l'effet du décalage horizontal sur `hgt` est négligeable ($\Delta h \approx d^2/2R$, soit 0,01 m pour 70 m).

Les réserves :
1. **Effet sur la référence.** Chaque mise à jour de $\hat b_{c,h}$ devient un saut horizontal de la référence ; au sens du lemme, cela s'ajoute à $\delta$. Comme $\sigma_{b_h}$ ne passe que de 40 à 37,7 m, ces sauts sont petits, mais ils ne sont pas nuls. Il faut tracer `innov` dans les deux variantes.
2. **Lisibilité des sorties.** `nav_gate.r_m` et `err_r_m` mélangent désormais erreur de navigation et décalage voulu. Il faut écrire ce décalage dans un champ séparé, par exemple `aim_shift_m`.
3. **Porte et filet.** `terminal_pv`, le reciblage de fb38, doit lui aussi viser la carte. Le patch passe par `eb`, donc c'est probablement le cas, mais je ne l'ai pas vérifié ligne à ligne [SUPPOSÉ].

Conséquence attendue : $r_{h,\text{carte}}$ revient au niveau `ebias=0` (≈ 20 m de médiane) et $r_{h,\text{vrai}}$ remonte d'autant, puisque le biais horizontal reste inobservable. Le gain réel de `ebias=1` reste vertical ($h_{\min}$, NEES) : c'est ce qu'il faut garder.

**Objection pour cette nuit.** Le confirmatoire tourne sans `aimmap`. Son critère principal ($r_{h,\text{carte}} < 100$ m) passe : 48–58 m au maximum. Le patch relève donc de l'exploratoire, à pré-enregistrer pour la nuit suivante, et ne doit pas être mélangé au confirmatoire.

## (b) Ridderhof et Tsiotras 2021 (JGCD 44(3)) : ce qu'on peut dire à partir de l'abstract

**Jugement : PLAUSIBLE comme antériorité partielle de β\* ; aucune conclusion possible sur le lemme. Utilité 4/5.**

Ma tentative de lecture a échoué : le PDF de la page du labo (dcsl.gatech.edu) est refusé par le proxy (403, `connect_rejected`). Je n'ai donc que ce que rapporte la Veille, à partir de l'abstract obtenu par WebSearch.

Ce qu'on en tire :
- **La grandeur est la même.** C'est une réserve de manette gardée sur la poussée du plan nominal, pour que la rétroaction respecte les bornes de poussée. Il est donc **faux** de présenter « une réserve de poussée tirée de l'incertitude » comme nouvelle.
- **Le mécanisme est probablement différent** [SUPPOSÉ : abstract seulement]. Chez eux : covariance steering, avec une loi affine en rétroaction calculée hors ligne, et une marge dimensionnée pour que $\lVert u_{\text{nominal}} + K\,\delta x\rVert \le T_{\max}$ en probabilité, via la covariance propagée de la commande.
- **Chez nous** : replanification RTI à budget fixe. La marge n'est pas dépensée par une rétroaction continue ; elle est *libérée* entre deux replanifications. Les sauts sont des innovations de l'EKF (il y a donc un filtre). Le certificat porte sur la faisabilité du sous-problème, avec ses contraintes d'état et sa boîte.

Ce qu'on ne peut pas dire sans le texte :
- si leur marge varie dans le temps, et si elle est allouée sur un budget ;
- s'ils ont un équivalent du lemme 1 ou de la proposition 3 ;
- s'ils incluent un filtre.

**Il faut le texte avant de rédiger l'énoncé de nouveauté.** La formulation sûre pour l'instant : « marges de poussée dérivées de la covariance pour une loi en boucle fermée : Ridderhof & Tsiotras 2021 ; ici, faisabilité de replanifications successives sous sauts d'estimé, et allocation d'un budget fixe ». C'est le papier le plus important à obtenir, par l'accès ISAE.

## (c) Les résultats partiels de l'Expérimentateur au regard du lemme v2 et de la Prop. 3

**Jugement : COHÉRENTS, avec un point que l'Expérimentateur ne rapporte pas.** [VÉRIFIÉ : script sur les deux jsonl]

1. **$\nu_{36}>10^{-3}$ sur 6/136 tirages (L2) et 7/135 (P3), soit environ 5 %.** C'est le taux de β\* au 16 : 2/40 sur les graines 0–39 et 2/40 sur P3.
   - Le lemme ne prédit pas zéro. Avec 0,81 % libérés au nœud 36, $F_{36}$ reste bien en dessous de 1 en 3-D.
   - L'innovation médiane au nœud 36 vaut 0,027–0,030 sur les cas $\nu>10^{-3}$, contre 0,019–0,020 sur les autres. Le sens est bien celui du lemme : un saut plus grand rend l'infaisabilité plus probable.
   - Utilité 4/5.
2. **$\nu_{38}\approx0$ après chaque $\nu_{36}>10^{-3}$ : la Prop. 3 l'explique quantitativement** [SUPPOSÉ : je ne connais pas la composante de $\nu$ qui porte le défaut].
   - Ici $\nu_{36}$ vaut 1,0 à 2,6·10⁻³ en unités `Sx`. Si le défaut porte sur la vitesse, cela fait au plus 0,10 à 0,26 m/s. C'est **sous $w_v$ = 0,5 m/s**, et la dérive correspondante sur $T$ = 90 s reste ≤ 23 m, **sous $w_r$ = 30 m**. La boîte absorbe donc $\delta^{\text{eff}}_{38}$ et $m_{38}\approx0$.
   - Les deux crashs de V1 au 16 avaient $\nu_{36}$ = 5,5–5,8·10⁻³, soit au plus 0,55–0,58 m/s, **au-dessus de $w_v$**. Le nœud 38 y était infaisable ($\nu_{38}$ ≈ 1,1·10⁻²).
   - Le seuil de défaut que prédit le lemme est donc $\nu_{36}\cdot S_{x,v}\approx w_v$. C'est une prédiction testable : tracer la composante de $\nu_{36}$.
3. **Point non rapporté.** On trouve aussi $\nu>10^{-3}$ aux **nœuds 20 et 24** : L2 1 et 4 cas ; P3 1, 5, et 1 au nœud 28. Au 16, β\* donnait $\max\nu$ = 6·10⁻⁴ sur les nœuds 4–24 (sans `ebias`).
   - Le lemme le permet : β\* tient la réserve **constante** jusqu'au nœud 24, donc $\mu_j=0$ et aucune autorité n'est garantie.
   - La nouveauté vient probablement de `ebias=1` : la mise à jour de $\hat b_{c,z}$ est la plus forte quand l'altimètre prend le dessus [SUPPOSÉ ; à vérifier sur `btrace` aux nœuds 20–24].
   - Il faut l'ajouter au rapport de l'Expérimentateur. C'est aussi un argument pour libérer un peu de marge avant le nœud 28 avec `ebias=1`. Utilité 3/5.
4. **$h_{\min}$ = 23,8 m pour la graine 279** ($b_z$ = −54 m, $\nu_{36}$ = 1,008·10⁻³).
   - Le lemme ne prédit pas $h_{\min}$ : il ne parle que de la faisabilité.
   - Le profil ressemble au mécanisme de la graine 109 du 16 (biais vertical négatif, erreur résiduelle sur $b_z$), atténué par `ebias`.
   - Le fait est cohérent avec ce qu'on sait, mais je ne l'ai pas testé. PLAUSIBLE, utilité 3/5.

Sur les autres affirmations :
- **Ingénieur, repro bit à bit avec `homot=0` (A8)** : jugée VÉRIFIÉE sur la foi de `cmp_out.txt`, que je n'ai pas rouvert. Utilité 5/5.
- **Reviewer, affirmation 7 (fb38 arrête $h_{\min}$ au nœud 38)** : juste et importante si le filet se déclenche ; ici il ne se déclenche jamais. Utilité 3/5.
- **Reviewer, affirmation 8 (fuites vérité → estimé)** : plausibles et sans effet sur le guidage. Seule la masse vraie copiée dans l'estimé touche $\bar a_k$ dans mon lemme (H3), à un ordre négligeable. Utilité 2/5.

## (d) Rejouer le test exact avec $m_j$ : pas faisable sur ces fichiers

**Jugement : NON FAIT, faute de données.**

La trace de `mc_final.py` (l. 201–204) ne contient ni $\delta r$, ni $\delta v$, ni $e_N$. Les champs `dr`, `dv`, `eNr` de la copie du Théoricien du 16 n'ont pas été fusionnés dans `mc_final.py`. Il ne reste que :
- `innov` $=\lVert S_x^{-1}\delta\rVert_\infty$, avec $S_{x,v}$ = 0,1 km/s : une borne de vitesse de 2 à 4 m/s, inutilisable ;
- `err_r_m` et `err_v`, qui sont des erreurs d'estimé et non des sauts.

Un test sur le pire cas de la boîte définie par `innov` donnerait une couverture nulle, sans rien apprendre.

À faire : remettre `dr`, `dv`, `eNr`, et la composante de $\nu$ par état, dans la trace (`trace=2`), puis rejouer `l2_exact` avec $m_j$ sur 20 graines. Il faut 1 cœur pendant environ 5 min ; ce n'est pas pour cette nuit.

## Résumé des jugements

| affirmation | jugement | utilité |
|---|---|---|
| Reviewer : avec `ebias=1`, le guidage vise l'origine de l'estimé | VÉRIFIÉ (algèbre de la contrainte TRN) | 5 |
| Reviewer : patch `aimmap` | correct (signe, unités, horizontal seul) ; 3 réserves | 4 |
| Veille : Ridderhof = antériorité de β\* | PLAUSIBLE (même grandeur, mécanisme probablement différent) ; texte indispensable | 4 |
| Expérimentateur : $\nu_{36}$ ≈ 5 %, $\nu_{38}$ = 0 | cohérent avec le lemme et la Prop. 3 (seuil $\approx w_v$) | 4 |
| Expérimentateur : $\nu>10^{-3}$ aux nœuds 20–28 | non rapporté ; prévu par le lemme ($\mu=0$) | 3 |
| Expérimentateur : graine 279, $h_{\min}$ = 23,8 m | plausible (mécanisme de biais vertical), hors du champ du lemme | 3 |
| (d) test exact avec $m_j$ | impossible : trace sans $\delta$ | — |
