# Critique croisée, cycle 1 (nuit du 17 nov. 2026) : Reviewer

*Écrit entre 02:57 et 03:01 (heure de Paris). J'ai lu les RAPPORT.md de l'Ingénieur, de l'Expérimentateur, du Théoricien et de la Veille. Relances faites (`nice -n 19`, moins de 10 s chacune) : `theoricien/calc_p25.py` et `theoricien/check_g.py` ; leurs sorties sont dans `reviewer/rerun/`, identiques aux fichiers .txt du Théoricien, à deux avertissements numpy près. J'ai aussi recalculé les sorties partielles du confirmatoire (`experimentateur/FINAL_*.jsonl` à 115–123 tirages) et vérifié les sha256 et les dates de modification des fichiers.*

Verdicts : **V** = vérifié (preuve), **P** = plausible (non contredit, non vérifié), **F** = faux. U = utilité pour le papier, de 1 à 5.

Sigles : MC (Monte Carlo), EKF (Extended Kalman Filter), CP (Clopper-Pearson), L&K (Leung & Kolmanovsky 2023), SOCP (Second-Order Cone Program), ANEES (moyenne du NEES, Normalized Estimation Error Squared). Notations : $m_j(\delta)$ (certificat exact du Théoricien), $g_j$ (sa borne explicite centrée), $\gamma_T$ (constante de Grönwall), $\beta^\star$ (profil de réserve de poussée).

## (a) Théoricien, en priorité

| Affirmation | Verdict | U | Preuve / objection principale |
|---|---|---|---|
| **A3** : Grönwall, $14\gamma_T<1$ seulement au nœud 38 (0,481), 1,426 au nœud 36 | **V** (chiffres), **P** (preuve) | 3 | Relance identique. Contrôle à la main au nœud 38 ($T$ = 90 s) : $\omega_G^2 = 2GM/R^3 + 3n^2 = 9{,}09\cdot10^{-7}$ s⁻², d'où $\chi = 0{,}0074 + 0{,}0095 = 0{,}0169$, $\gamma_T = 0{,}0343$, $14\gamma_T = 0{,}48$. Je n'ai pas relu la preuve (§4.1–4.3 du livrable). **Objection** : une borne inutilisable sur 5 nœuds de replanification sur 6, et 400 fois trop lâche au nœud 38 (exact 0,0022 contre borne 0,926). Dans le papier, au mieux une remarque ; le Théoricien le dit lui-même. |
| **A4** : effet exact de la gravité et de Coriolis ≤ 3,8 % sur les nœuds 28–38 | **V** (chiffres), **P** (représentativité) | 3 | Relance identique. **Objection** : le modèle « exact » est un jouet à coefficients constants. Le code écrit lui-même « ordre de grandeur », avec un terme centrifuge `diag(4n², n², 0)` non justifié et $\vec\omega$ approché. Or les vraies matrices $A_k, B_k$ existent dans le code (`A.zoh_holdT`) : le certificat exact doit être calculé avec elles, pas avec ce modèle. |
| **A5** : $m_j$ exact ≤ $g_j$ (0/300), $m_j/g_j$ = 0,50 en médiane, $m_j$ / statistique du 15 = 0,30 | **V** | 4 | Relance identique. Le rapport 0,500 est **structurel**, pas un hasard : la correction à deux paliers vaut $\max(\lVert 4p-q\rVert,\lVert 3q-4p\rVert)/T^2$ (je l'ai dérivé ; c'est exactement `m_ex`). Quand la tolérance en vitesse le permet ($\lvert dv-2p/T\rvert\le w_v$), le choix $q=2p$ divise le pic par 2, ce que $g_j$ n'exploite pas. Le min et la médiane valent donc 0,500. **Objections** : (i) le test ne porte que sur $T$ = 180 s (nœud 36) et sur des sauts tirés à la main (17 m × {1, 3}, 0,05 m/s × {1, 5}), pas sur les innovations de l'EKF ; (ii) le modèle est un double intégrateur, donc la gravité est ignorée (légitime vu A4, mais à dire). Validation 3-D sur les traces du 16 non faite (le Théoricien le signale). |
| **A6** : $m_j$ convexe, $g_j$ non convexe (4077 violations sur 20 000) | **V** | 4 | Relance identique pour $g_j$. Pour $m_j$ : la fonction est jointement convexe en $(\delta,d,e,t)$ (normes de fonctions affines) sous des contraintes de boîte convexes, et la minimisation partielle préserve la convexité. C'est standard ; le Théoricien n'a pas relu Boyd & Vandenberghe, mais le raisonnement suffit. **Conséquence juste** : Prékopa doit porter sur $m_j$, pas sur $g_j$. |
| **A9** : L&K Th. 15 inapplicable à notre coût (pas de coût d'état, donc $\gamma=0$) | **V** | 5 | Texte du PDF (`theoricien/pdf/lk.txt` l. 2227 et 2346–2390) : l'Hyp. 3 exige $Q\in\mathbb S^n_{++}$ ; le Th. 15 impose $\beta_k\in(0,(N-k)\gamma]$. Notre coût `mc_term_TR.py:81` n'a pas de terme d'état. **C'est le meilleur résultat de la nuit pour l'énoncé de nouveauté** : le mécanisme (marge libérée, Rem. 17) est chez L&K, mais leur théorème ne couvre pas le guidage optimal en ergols à poussée saturée. Il faut le citer comme origine du mécanisme, pas comme antériorité du résultat. |
| **A11** : L&K certifie « ≤ 2,2 % » des sauts par nœud, le lemme v2 98–100 % | **V** (calcul), contestable (lecture) | 2 | Relance identique : $P_{\max}$ vaut 0,020–0,022 pour 2 réglages sur 4, 0,004–0,007 pour un autre et 0,000 pour $\lambda=10^3$. La formule codée est l'étape intermédiaire du Th. 15 (éq. 11, norme $W_k$), légèrement **plus favorable** à L&K que le théorème lui-même (norme euclidienne × $\rho_k$). Le décalage d'indice sur $\bar V$ ($(N-k)\gamma$ au lieu de $(N-k-1)\gamma$) est négligeable (tolérance 0,128 contre 0,130 au nœud 38). **Objection principale** : c'est une comparaison de pommes et d'oranges. L&K certifie l'arrivée dans un ellipsoïde terminal inscrit dans la boîte (donc plus petit qu'elle), avec un coût LQ ajouté par nous et des poids $Q,R,\lambda$ choisis par nous ; le lemme certifie la faisabilité de la replanification suivante dans la boîte. Le « 2,2 % » est une propriété de **nos** réglages, pas de L&K. Le Théoricien conclut lui-même « non comparable » : alors ce chiffre ne doit pas figurer dans le papier comme comparaison, au plus dans une phrase de §7 (« sur un cas jouet LQ, la tolérance de L&K vaut ~0,1 fois la médiane des sauts »). À retirer du résumé. |
| A1 / A2 : H2 violée par le code (référence = `xx.value`, défauts $D_k\neq0$) ; proposition 3 | **V** (code), **P** (preuve) | 4 | `mc_term_TR.py:86-87` renvoie `xx.value`, qui sert de référence au replan suivant (`mc_final.py` l. 186, 194). Je confirme la lecture. Le correctif (re-propager la référence) est simple, mais il change le guidage : MC post-confirmatoire seulement, d'accord. |
| A7 / A8 : Prékopa, indépendance des sauts | **P** | 3 | Hypothèses correctement listées, mais l'indépendance suppose des marges de référence indépendantes des sauts passés, ce que contredit A1/A2 (les défauts dépendent de $\nu_{36}$). Il faut donc utiliser la borne de Boole dans le papier, et non le produit. |

**Synthèse (a)** : le certificat exact $m_j$ (SOCP 6×6, convexe, deux fois moins conservateur que $g_j$) et l'inapplicabilité de L&K à notre coût sont des acquis solides. Grönwall et le « 2,2 % » sont secondaires. Prochaine étape indispensable : $m_j$ calculé avec les vraies $A_k,B_k$ et rejoué sur les traces du 16 (V1t, VB).

## (b) Veille et énoncé de nouveauté

| Affirmation | Verdict | U | Preuve / objection |
|---|---|---|---|
| kim2026iip : croisière balistique remplacée par une contrainte terminale analytique ; erreur 0,0094 m contre 1,129 m | **P** (non relu) | 3 | Antériorité de **structure** de notre désorbitation (Terre, képlérien), pas de fond. Bonne lecture. |
| chen2025dispctl, origer2024ett : statistiques à hypothèse gaussienne, donc argument pour Clopper-Pearson | **P** | 2 | Argument rhétorique utile pour l'IAC (origer2024ett est un papier IAC C1). |
| Aucune chaîne convexe NRHO/halo → sol avec MC trouvée | **P** (recherche incomplète, de l'aveu même de la Veille) | 4 | L'API arXiv a été limitée en débit. « À notre connaissance » obligatoire. |
| **ridderhof2021throttle** : antériorité la plus directe de $\beta^\star$ | **P** [abstract seulement] | 5 | Voir ci-dessous. |

**Menace de Ridderhof & Tsiotras 2021 sur $\beta^\star$ : élevée sur l'idée, moyenne sur le résultat** [SUPPOSÉ : titre et abstract seulement ; papier non lu, ni par la Veille ni par moi].
- Le titre dit exactement « marges de manette dérivées stochastiquement » pour un guidage de descente **en boucle fermée** à ergols minimaux. Si, comme le suggère l'abstract, la marge sous $T_{\max}$ est dimensionnée à partir de la covariance de la commande en boucle fermée (covariance steering : $u=\bar u+K(x-\bar x)$), alors « réserve de poussée dimensionnée par l'incertitude » **n'est plus nouveau**. Notre énoncé « réserve allouée par un programme log-concave sous contrainte de chance » devient une variante.
- Ce qui resterait à nous [SUPPOSÉ, à confirmer en lisant le papier] :
  - (i) une marge **libérée** entre replanifications d'un MPC à horizon décroissant, et non une marge tenue pour une loi de retour linéaire ;
  - (ii) une exigence venant de la **faisabilité de la replanification** ($m_j$), pas de la saturation de la loi $K$ ;
  - (iii) des sauts qui sont des innovations d'un EKF (estimé qui saute), pas un bruit de processus ;
  - (iv) une validation non linéaire en CR3BP avec filtre dans la boucle, quand eux sont (probablement) en gravité uniforme.
- **Action** : lire le papier en entier avant d'écrire une ligne sur $\beta^\star$ (proxy de Toulouse, question de la Veille à Aug). C'est la lecture n° 1 de la prochaine nuit, avant Lu & Callan.

**Konstantinidis 2020, « 94,1 % »** :
- Le chiffre est **V** au sens du registre : `LITTERATURE.md` l. 83 (« 94,1 % de succès sur 1000 MC (§V.D) » ; « guidage non exécuté dans le MC (§V.D) »), et journal du 13, l. 9, lu en entier via WebFetch. Je n'ai pas pu le relire dans le PDF : `curl` vers esa.int renvoie un 403 du proxy [VÉRIFIÉ : tentative à 02:58].
- **Mais ma propre phrase de `MANQUES_PAPIER.md` (« ≥ 99 % contre 94,1 % ») est trompeuse, et je la corrige ici.** Leur MC inclut la **détection et l'évitement des obstacles** dans un canyon de tiger stripe, avec un critère de sol sûr. Le journal du 13 (l. 160) montre que toutes les politiques plafonnent à 92–96 % à pleine densité d'obstacles, comme leurs 94,1 % : leur taux d'échec vient en grande partie du **terrain**. Notre MC n'a ni relief (Encelade est une sphère, `mc_term_TR.py:115`) ni obstacle. Les deux chiffres ne mesurent pas la même chose ; les opposer serait le premier reproche d'un relecteur qui connaît ce papier.

**Énoncé de nouveauté corrigé (proposition)** : « À notre connaissance, première chaîne convexe séquentielle, vérifiable de bout en bout, des orbites à trois corps de Boone et al. jusqu'au repos au pôle Sud d'Encelade, validée par un MC non linéaire pré-enregistré, avec un EKF à biais de carte dans la boucle : fiabilité de guidage et navigation ≥ 99 % à 90 % de confiance (sol lisse, filtre accordé). Mécanisme de faisabilité en fin d'horizon : marge de poussée libérée (L&K 2023, Rem. 17), avec un certificat exact pour le guidage optimal en ergols, que le Th. 15 de L&K ne couvre pas. » Ajouter Ridderhof & Tsiotras 2021 dès qu'il est lu.
- Ce qui **tient** : « première chaîne convexe CR3BP → sol » (à notre connaissance), « EKF dans la boucle », « ≥ 99 % » (si les 230 L2 passent).
- Ce qui **ne tient pas** : la comparaison à 94,1 %, et toute nouveauté de « réserve dimensionnée stochastiquement » avant lecture de Ridderhof.

## (c) Expérimentateur, Ingénieur, et levée de B1/B2

**B1 (code non figé) : levé en pratique, pas formellement.**
- `SHA256_0300.txt` (02:56) concorde avec mon propre `sha256sum` des 6 fichiers [VÉRIFIÉ].
- Les dates de modification sont **toutes antérieures** au lancement de 02:26:14 (`progress.txt`) : mc_final.py 02:18:29, mc_term_TR.py 02:18:02, seq.py et bstar.json 02:17:34, pickles 02:18:45 / 02:19:17 (heure de Paris) [VÉRIFIÉ : `stat`]. Le code qui tourne est donc bien celui-là.
- Limites : le hachage a été fait **après** le 1er tirage, et une date de modification se falsifie. Il faut l'écrire tel quel dans un amendement 4 (« sha256 relevés à 02:56, après lancement ; mtimes antérieurs au lancement »), sans prétendre à un gel préalable.
- Le bstar.json est bien celui du 16 (md5 identique à cycle3 et cycle4, vérifié au 1er rapport).

**B2 (exception = échec non implémenté) : levé à condition d'un contrôle final de contiguïté.**
- 0 « Traceback » dans les deux logs [VÉRIFIÉ]. Graines contiguës sans doublon ni trou : L2 190..304 et P3 190..302 à 02:57 [VÉRIFIÉ : python].
- Attention : `run.sh` tourne par blocs de 10. Une exception tuerait la fin de son bloc et le flux reprendrait au bloc suivant, ce qui laisserait un **trou** dans les graines, pas forcément un échec visible dans `stats.py`.
- Le contrôle final doit donc vérifier **les deux** : 0 Traceback **et** les ids égaux à range(190, 420) pour chaque orbite. Avec ces deux conditions, B2 est levé.

**B3 (reproduction préalable)** : levé par l'Ingénieur. Reproduction à la décimale sur 9 cas, bit à bit en homot=0 [VÉRIFIÉ : `cmp_out.txt`, au 1er rapport]. Reste : les graines critiques 158 et 161 non rejouées (pas bloquant).

**Résultats partiels de l'Expérimentateur** [VÉRIFIÉ : recalcul indépendant à n = 115] :
- critère principal 115/115 sur chaque orbite ; $h_{\min}$ min 23,84 m (L2, graine 279, $\nu_{36}$ = 1,008e-3 juste au-dessus du seuil, $\nu_{38}$ = 1,7e-10) et 29,84 m (P3) ;
- filet jamais déclenché ;
- NEES12 moyen à la porte 11,60 (L2) et 11,91 (P3), dans l'intervalle ANEES à 95 % pour N = 115 (≈ [11,1 ; 12,9]) : filtre cohérent ;
- échecs au site vrai (n = 123/122) : 7 en L2, 8 en P3, tous avec $\lvert b_h\rvert$ ≥ 74 m (L2) et ≥ 57 m (P3), et $r_h$ carte ≤ 50 m. L'affirmation de l'Expérimentateur (« ≥ 57 m ») est donc juste. **4 de ces graines (190, 213, 258, 307) échouent sur les deux orbites** : c'est l'effet des graines communes (même biais de carte), comme annoncé.

**Le point visé de `ebias=1` se confirme sur le confirmatoire** [VÉRIFIÉ] :
- $r_h$ carte max 49,3 m (L2) et 58,1 m (P3), contre 43,7 m au pire le 16 sans `ebias` ;
- corrélation entre $r_h$ carte et $\lvert\hat b_h\rvert$ : 0,46 (L2) et 0,52 (P3) ;
- pire cas P3 (graine 260) : posé à **2,3 m du site vrai et 58 m du site de la carte**. Le véhicule vise bien le repère vrai, pas la carte.
- Pas d'échec au seuil de 100 m, mais la précision « carte » rapportée est dégradée par construction. À dire dans le papier, ou à corriger (option `aimmap`).

**Objections de fond au confirmatoire** :
1. **Le filet fb38=5 n'est jamais déclenché** (0/230 attendu) : le confirmatoire ne teste pas le filet. La « configuration finale » ne peut revendiquer fb38 que sur les 5/5 et 20/20 forcés post hoc du 16. Un test forcé (fbth=−1) sur ≥ 50 graines neuves est nécessaire (U 4, d'accord avec l'Expérimentateur).
2. $h_{\min}$ min descend à 23,8 m contre 30,8 m le 16 (le cas est à $\nu_{36}$ ≈ seuil) : ce n'est pas un échec, mais la queue de $h_{\min}$ est à rapporter avec le q1 %.
3. L'amendement 3 (balayage $q_c$, graines 420–439, exploratoire) est correct : écrit avant tout résultat $q_c$, sur des graines distinctes.

**Ingénieur** :
- **V** sur les nominaux (L2 216,774 kg / 6,584 m/s ; P3 217,292 kg), sur les TargetingError forcés (rc = 3) et sur la reproduction.
- **P** sur le patch `autonomy/targeting.py` + tests (4 passed) : non relu par moi. Objection : un test lent de 57 s en CI ; il faut un marqueur `slow` exclu par défaut, ce qu'il indique avoir fait.
- U 4 : sans lui, pas de confirmatoire valide.

## Corrections à mes propres livrables
- `MANQUES_PAPIER.md` §0 : retirer « nous visons ≥ 99 % démontré » **face à** konstantinidis2020 (94,1 %). Ce n'est pas comparable (obstacles et terrain chez eux, sphère lisse chez nous) ; voir (b).
- `MANQUES_PAPIER.md` : ajouter Ridderhof & Tsiotras 2021 en tête des lectures (menace sur $\beta^\star$), et le point (a) « $m_j$ avec les vraies $A_k,B_k$ » comme moyen le moins coûteux (0,5 nuit) de renforcer la pièce théorique (point 11).
- `PREREG_REVIEW.txt` B1/B2 : levés comme décrit en (c), sous réserve du contrôle final de contiguïté des graines.
