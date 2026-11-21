# Lemme 0″ : ce qu'un filtre à 6 états de biais peut et ne peut pas estimer (Théoricien, 21 nov., cycle 1)

Sigles : EKF (filtre de Kalman étendu), IMU (centrale inertielle), TRN (Terrain-Relative Navigation), RLS (moindres carrés récursifs), MC (Monte Carlo), NEES (test de cohérence d'un filtre).

## Nouveaux symboles (à ajouter au tableau de `ROADMAP.md`)

| Symbole | Sens | Collision évitée |
|---|---|---|
| $b_s$ | biais d'accéléromètre fixe dans le repère du site (3) | — (le $b$ de l'EKF actuel, états 6–8) |
| $b_v$ | biais fixe dans le repère de poussée $R_B$ (3) ; composantes $(b_{v,1}, b_{v,2}, b_{v,\parallel})$ | — |
| $b_{v,\parallel} = e_3^\top b_v$ | composante axiale (le long de la poussée) ; c'est le $e_u$ du code (`eu_vec`) | — |
| $b_v^{\mathrm{IMU}}$, $b_v^{\mathrm{th}}$ | partie de $b_v$ présente moteur éteint (biais de l'IMU liée au corps) / induite par la poussée (présente seulement moteur allumé, ex. redressement de vibrations [SUPPOSÉ]) | — |
| $R_B(t)$ | repère de poussée exprimé dans le site (convention de `rb_update`, patch `bframe`) | $R$ = rayon d'Encelade, $R_y$ |
| $\Delta\theta_t(t)$ | rotation de la poussée depuis le nœud 4 | $\theta$ (note), $\theta_t$ (inclinaison) |
| $\hat n_p$ | normale au plan du freinage | $n$ (moyen mouvement) |
| $\varepsilon_a(t) = b_s + R_B(t)\,b_v$ | erreur d'accélération totale due au biais, repère du site | — |
| $y_{T,k}$ | canal « poussée » : $\lVert u_k\rVert\,(1-\text{obs. de }\hat\delta)$, cf. `dh_update` | $z$ (log de la masse) |

## Modèle

Erreur de navigation (repère du site, linéarisée comme `Phi_Q`) : $\dot{\delta r} = \delta v$, $\dot{\delta v} = G\,\delta r - \varepsilon_a(t) + w$, avec $b_s$, $b_v$, $\delta$ constants. Mesures : altimètre radial ($h < 20$ km), TRN 3D ($h < 5$ km), et le canal poussée de `dh_update` (`mc_final_vert2.py` l. 103–114) :
$$y_{T,k} = \delta\,\lVert u_k\rVert - \hat u_k^\top \varepsilon_a(t_k) + \nu_k .$$
Avec `dimu=1` (défaut, l. 38), l'accéléromètre mesure la poussée réelle : **$\delta$ n'entre pas dans la dynamique de l'erreur de navigation** [VÉRIFIÉ : l. 426–429, `wm` = poussée vraie + $(b-\hat b)$, sans $\delta$]. Dans le code, le biais « lié au véhicule » est **purement axial et n'existe que moteur allumé** [VÉRIFIÉ : `eu_vec` l. 49–51, nul si $w = 0$] : c'est $b_{v,\parallel}^{\mathrm{th}}$.

## Énoncé (lemme 0″)

Sous ces hypothèses, sur une fenêtre $[t_0, t_1]$ :

1. **Navigation seule.** Les mesures de position observent exactement la fonction $t \mapsto \varepsilon_a(t)$ sur la fenêtre (position mesurée, $G$ connu). Le sous-espace inobservable de $(b_s, b_v)$ est
$$\mathcal N = \{(-R_B(t_0)\,w,\ w) : w \in \textstyle\bigcap_t \ker(R_B(t) - R_B(t_0))\}.$$
   - (a) Poussée fixe ($\Delta\theta_t \equiv 0$) : $\dim\mathcal N = 3$, seule la somme $b_s + R_B b_v$ est estimable ; $b_s$ et $b_v$ sont indiscernables.
   - (b) Rotation autour d'un axe fixe $\hat n_p$ (freinage plan) : $R_B(t) - R_B(t_0) = (\mathrm{Rot}(\hat n_p, \Delta\theta_t) - I)R_B(t_0)$, de noyau $\mathrm{span}(\hat n_p)$ dès que $\Delta\theta_t \ne 0$ : $\dim\mathcal N = 1$, direction $b_{s,\hat n_p} = -b_{v,2}$ (composante hors plan).
   - (c) Rotation autour de deux axes non parallèles : $\mathcal N = \{0\}$, les 6 états sont observables.
2. **La partie inobservable est sans effet.** Pour tout $(b_s, b_v) \in \mathcal N$, $\varepsilon_a(t) = 0$ sur la fenêtre : ni la navigation ni le canal poussée ne la voient. En (b), elle reste sans effet tant que la poussée reste dans le plan ; elle compte seulement pour un divert hors plan.
3. **Séparation de $\delta$.** $\delta$ n'apparaît que dans $y_{T,k}$, avec le terme $\hat u_k^\top\varepsilon_a = \hat u_k^\top b_s + b_{v,\parallel}$. Il est discernable de $b_{v,\parallel}$ par deux voies seulement :
   - (i) la navigation, qui voit $b_{v,\parallel}$ et jamais $\delta$ ; elle n'agit qu'en présence de mesures (rien au-dessus de 20 km, l'altimètre seul de 20 à 5 km, la TRN sous 5 km) ;
   - (ii) la modulation de $\lVert u\rVert$ : les régresseurs $\lVert u_k\rVert$ (pour $\delta$) et $1$ (pour $b_{v,\parallel}$) sont presque colinéaires quand la poussée est quasi constante. En freinage « bang », $\lVert u\rVert$ ne varie que par la perte de masse (0,160 → 0,1755 m/s², +10 %).
   Avant la TRN, l'erreur sur $\delta$ est donc limitée par le prior : $\sigma_\delta \approx \sigma(b_{v,\parallel})/\lVert u\rVert$.
4. **Calibration balistique.** Si le biais existe moteur éteint ($b_v^{\mathrm{IMU}}$), l'IMU en vol balistique, attitude d'allumage tenue, mesure directement $b_s + R_B(t_0)b_v$. Elle fixe $\hat u^\top\varepsilon_a$, qui est la seule grandeur dont $\hat\delta$ a besoin, mais ne sépare pas $b_s$ de $b_v$ (il faut la rotation). Elle est inutile contre $b_v^{\mathrm{th}}$, qui est le modèle du code.

*Preuve* : (1) par construction ($\varepsilon_a$ est observée et $\mathcal N = \{\varepsilon_a \equiv 0\}$) ; (1b) noyau d'une rotation d'angle non nul ; (2) par définition ; (3) $\delta$ n'entre ni dans $F$ ni dans $H$ de la navigation ; (4) mesure directe. Le rang et les écarts-types ci-dessous vérifient le lemme sur le jouet.

## Vérification sur le jouet linéaire (`obs6.py`, `obs4.py`, < 1 s CPU)

Profils tirés des données du 20 : $\Delta\theta_t(j)$ et $\lVert u_j\rVert$ de la graine 2017 (`scripts/2026-11-20/cycle2/experimentateur/DIAG_S4.txt`), $h(j)$ de la graine 2010 (`cycle3/ingenieur/work/B1.jsonl`, champ `trace`). Nœuds de 45 s, bruits `SIGA`, `QA`, `QB` du code, gradient de gravité d'Encelade. **Hypothèses [SUPPOSÉ]** : poussée dans un plan, à 25° au-dessus de l'horizontale au nœud 4 ; roulis nul autour de la poussée ; bruit du canal poussée non corrélé à la VRW (marche aléatoire en vitesse) ; pas de biais de carte TRN ; filtre conjoint optimal à 13 états (borne de ce que peut faire un EKF, pas le RLS séparé du code).

**Rang du Gramien** (sans prior, $Q = 0$, 13 états $\delta r, \delta v, b_s, b_v, \delta$) [VÉRIFIÉ : `obs6_sortie.txt`] :

| Cas | Rang | Direction inobservable |
|---|---|---|
| plan, 65° de rotation, tous canaux | 12/13 | $b_{s,y} - b_{v,2}$ (hors plan) = lemme 1b |
| sans rotation | 10/13 | 3 dimensions = lemme 1a |
| rotation + excursion hors plan de 10° | 13/13 | aucune = lemme 1c |
| navigation seule (pas de canal poussée) | 11/13 | + $\delta$ = lemme 3 |
| modèle du code : $b_s$ + $b_{v,\parallel}$ seul (11 états), plan | **11/11** | aucune (`obs4_sortie.txt`) |
| idem, sans rotation | 10/11 | $\hat u_0^\top b_s$ contre $b_{v,\parallel}$ |

**Écarts-types a posteriori**, profil bang (cas [G] et [J] de `obs6_sortie.txt`) ; priors : $b_s$ à 100 µg, $b_v$ à 100 ou 300 µg, $\delta$ à 1 % :

| Nœud ($h$) | $\sigma(b_{v,\parallel})$, prior 100 | $\sigma_\delta$, prior 100 | corr($b_{v,\parallel}$, $\delta$) | $\sigma(b_{v,\parallel})$, prior 300 | $\sigma_\delta$, prior 300 |
|---|---|---|---|---|---|
| 12 (11,6 km) | 87,6 µg | 0,62 % | +0,60 | 158 µg | 0,85 % |
| 24 (5,1 km) | 80,8 µg | 0,46 % | +0,59 | 147 µg | 0,75 % |
| 28 (3,7 km, TRN) | 63,0 µg | 0,14 % | +0,27 | 78 µg | 0,14 % |
| 38 (0,26 km) | 27,0 µg | 0,06 % | +0,29 | 28 µg | 0,06 % |

- **Calibration balistique** (4 nœuds, biais présent moteur éteint, prior 300 µg, cas [K]) : $\sigma_\delta$ = 0,04 % dès le nœud 8, alors que $\sigma(b_{v,\parallel})$ reste à 94 µg. C'est le point 4 : seule la projection axiale de $\varepsilon_a$ compte.
- **Rampe de poussée** aux nœuds 4–8 (cas [A]) : $\sigma_\delta$ = 0,15 % au nœud 8, contre 0,65 % en bang. La modulation de $\lVert u\rVert$ sert de manœuvre de calibration (point 3-ii). Son coût en ergols n'est pas chiffré.
- **Hors plan** (`obs6_comb_sortie.txt`) : au nœud 38, la somme $b_{s,y} + b_{v,2}$ est connue à 11,8 µg et la différence reste au prior (100 µg) ; avec 10° / 20° d'excursion, $\sigma(b_{v,2})$ = 47 / 30 µg.
- **Cohérence avec le 20** [VÉRIFIÉ : `DIAG_S4.txt`] :
  - le filtre à 9 états annonçait $\sigma_\parallel$ = 6–8 µg aux nœuds 36–38, alors que le jouet donne 27–32 µg honnêtes. L'erreur de 46–68 µg vaut 6–10σ « annoncés » mais seulement ≈ 1,5–2,5σ honnêtes : le défaut du 20 est un **excès de confiance** du modèle fixe dans le site ;
  - aux nœuds 12–20, le $\hat\delta$ du 20 valait 1,70–2,55 % pour un $\delta$ vrai de 2 % [VÉRIFIÉ : S4 = `d=0.02 eu_ug=300 sbf_ug=300`, `cycle2/experimentateur/PLAN.txt` l. 10], soit un écart de −0,3 à +0,55 %. C'est de l'ordre du $\sigma_\delta$ du jouet avant la TRN (0,5–0,85 %).

## Ce que ça impose

1. **Filtre : 4 états de biais suffisent pour la vérité simulée.** $b_s$ (3) + $b_{v,\parallel}$ (1) sont observables dès que la poussée tourne (rang 11/11), et la direction hors plan inobservable n'existe pas dans ce modèle. Le prototype `bframe=1` mettait les 3 composantes dans $R_B$ et perdait $b_s$, d'où sa dégradation sur le cas facile (9/10 contre 10/10). Les 6 états ne sont utiles que si l'on simule un biais transverse lié au corps (option à créer). Il faut alors garder un prior fini sur $b_{v,2}$ (direction 1b).
2. **$\hat\delta$ avant la TRN est limité par le prior** : $\sigma_\delta \approx \sigma(b_{v,\parallel})/\lVert u\rVert$. Trois remèdes, au choix :
   - (a) exigence d'IMU : $\sigma(b_{v,\parallel}^{\mathrm{th}}) \lesssim$ 60 µg pour $\sigma_\delta \le$ 0,35 % (moitié des 0,7 % que A tolère [SUPPOSÉ : seuil choisi par moi]) ;
   - (b) une rampe ou un palier de poussée tôt dans le freinage (manœuvre de calibration, coût à chiffrer) ;
   - (c) calibration balistique, seulement contre $b_v^{\mathrm{IMU}}$ : c'est la pratique d'Apollo selon le journal du 20, cycle 2.
3. **$\delta$ comme 14e état de l'EKF** plutôt qu'un RLS séparé. La corrélation $b_{v,\parallel}$–$\delta$ vaut +0,6 à +0,8 avant la TRN, et le RLS l'ignore : il sur-apprend (signature du 20, nœuds 12–20). C'est à faire après la v4 ci-dessous, pas avant.

## Plan de test MC pour le cycle 2 (à lancer APRÈS la fin du confirmatoire)

À hacher avant le 1er tirage. Configuration A″ du confirmatoire, $\delta$ = 2 %, `dmf=1`.

- **Code** : option `bframe=2`, qui ajoute 1 état $b_{v,\parallel}$ (NX 12 → 13, ou 15 avec `ebias`). $F_{v,b_\parallel} = -R_B e_3$ ; `dh_update` et la mécanisation utilisent $\hat b_s + R_B e_3 \hat b_{v,\parallel}$ ; NEES sur $\varepsilon_a$. Le défaut doit rester identique (sha et feuilles comme au 20).
- **Test unitaire préalable** (sur le modèle de `cycle3/ingenieur/tests/test_bframe.py`) : poussée qui tourne de 60°. Erreur relative de biais < 0,1 **à la fois** pour 300 µg axial et pour 300 µg fixe dans le site. `bframe=1` échoue au second, c'est ce que le test doit attraper.
- **Bras** (25 graines appariées, 2300–2324 [SUPPOSÉ libres : à vérifier contre les plages déjà utilisées]), 2 filtres (`bframe=0`, `bframe=2`) × 3 vérités :
  - T1 : biais fixe dans le site, 100 µg (cas facile) ;
  - T2 : biais axial lié à la poussée, 300 µg, prior 300 ;
  - T3 : biais axial 100 µg, prior 100.

  Total 150 tirages à 11–24 s, soit ≈ 25–30 min sur 2 cœurs.
- **Critères pré-enregistrés** :
  - H1 (T2) : `bframe=2` ≥ 22/25 et McNemar unilatéral p < 0,05 contre `bframe=0`.
  - H2 (T1, non-infériorité) : au plus 1 discordance défavorable.
  - Secondaires : $\lvert e_\parallel\rvert/\sigma_\parallel \le 3$ aux nœuds 36–38 dans ≥ 90 % des tirages ; NEES6 médian ≤ 2× sa valeur sous T1 ; erreur de $\hat\delta$ aux nœuds 12–24 comparée à la prédiction du jouet (0,46–0,62 % / 0,75–0,85 % à 1σ) ; $h_{\min}$ apparié.
  - Futilité : T2 ≤ 15/25, alors on passe à $\delta$ en état de l'EKF.
- **Hors plan de ce test** (à décider par Aug) : un bras « rampe de poussée » (point 2b) et une vérité $b_v^{\mathrm{IMU}}$ présente en balistique (point 2c) demandent tous deux du code nouveau.
