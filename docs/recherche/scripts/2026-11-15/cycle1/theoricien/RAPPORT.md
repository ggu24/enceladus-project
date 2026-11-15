# Rapport du Théoricien, cycle 1 (nuit du 15 nov. 2026, phase FAISABILITÉ)

Dossier : `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle1/theoricien/`. Le repo n'a pas été modifié.

## (1) Résumé en 5 lignes

1. **Q35 est tranché, et ce n'est aucune des deux lectures.** Avec un vrai filtre (covariance RF 13 états à l'allumage, puis Kalman discret altimètre + TRN pendant le freinage), la règle de trust region ($\Delta_0$ = 0,5, $\kappa$ = 1,5) et la porte de 50 m, la part « navigation » du seuil **disparaît** : 100 % de succès dans les 3 cases, avec $n$ = 42, 41 et 40 tirages (Wilson 95 % ≥ 91,2 %), 0 discordance appariée. Il n'y a de marche ni en $h_{\text{TRN}}$ (5 ou 20 km) ni en $\tau$ (0 ou 2 h).
2. Le seuil du 14 venait de deux choses. D'abord la RTI étroite (déjà vu). Ensuite l'erreur *prescrite* à décroissance linéaire, qui garde des centaines de mètres d'erreur jusqu'à 2–3 km d'altitude. Un vrai filtre TRN ramène jusqu'à 1,9 km d'erreur à ~4 m en un intervalle de 45 s, et la règle de trust region absorbe ce saut ($\delta_j$ jusqu'à 4,75).
3. $\tau$ ne joue plus que sur les **ergols** : médiane −0,4 kg à $\tau$ = 2 h contre $\tau$ = 0 (appariés, $n$ = 40), jusqu'à −8 kg pour le pire tirage. Le candidat 2 est donc **séparable**. Il devient une section du n° 1, un « budget de navigation » chiffré en kg, pas en probabilité de succès.
4. Candidat 3 (P18). Le banc 1-D vertical est **dégénéré** : avec $u=\sigma$, les ergols valent $m_0(1-e^{-\alpha(g t_f+|v_0|)})$ quel que soit le profil, donc seule la faisabilité compte. Les bancs du 14 et du début de cette nuit comptaient des nœuds « lâches » qui ne sont que du bruit de dégénérescence.
5. Sur les bancs propres (1-D exact convexe, 2-D avec cône de pointage, $z_{\text{ref}}$ commun) : **pas de contre-exemple propre à $\rho'<0$**. Quand $\rho(z)$ est active (jusqu'à 29 nœuds sur 80), il y a 0 nœud lâche. Plus de $n_x-1$ nœuds lâches n'apparaissent qu'au bord de faisabilité en temps (problème exact infaisable, relaxé faisable) ou sur des solutions mal conditionnées. Ces deux cas existent aussi pour $\rho'=0$ : ils ne viennent pas de $\rho(z)$. [VÉRIFIÉ numériquement sur une grille, pas une preuve]

## (2) Affirmations numérotées

**Candidat 2 (Q35)**

A1. Covariance RF du lander à l'allumage (filtre 13 états de `tau_bias.py` : biais de distance a priori 10 m, bruit de processus $a=10^{-9}$ km/s², coupure RF 1 h avant l'allumage, NRHO L2, $h_p$ = 2 km, $t_{\text{lead}}$ = 960 s). 1σ par axe dans le repère du modèle :
- $\tau$ = 0 : (674 ; 1985 ; 668) m et (0,22 ; 0,73 ; 0,53) m/s ;
- $\tau$ = 2 h : (619 ; 171 ; 86) m et (0,29 ; 0,11 ; 0,056) m/s.

Sans coupure : $\tau$ = 0 donne (366 ; 248 ; 234) m, $\tau$ = 2 h donne (271 ; 53 ; 65) m. [VÉRIFIÉ : `p0_rf.py` exécuté → `P0_tau{0,2}_cut{0,3600}.npy`. Les normes 3-D (2200 m et 648 m) retrouvent la ligne `cut=1.0 a=1e-09 biais=10 m` de `scripts/2026-11-14/cycle2/theoricien/tau_bias_synth.txt` (2200 et 647/648 m).] J'ai retenu la coupure d'1 h parce que c'est le pire cas du 14 (environ 1,27 km par axe en moyenne quadratique, cf. Q35). [SUPPOSÉ : rien ne dit qu'une heure sans lien RF soit réaliste ; c'est un choix pessimiste]

A2. Modèle de filtre pendant le freinage (`mc_kf.py`, copie de `cycle4/reviewer/mc_term_TR.py`) :
- **Allumage** : réalisation d'erreur $e_0=\text{chol}(P_0^{RF}(\tau))\,\xi$.
- **Propagation** : double intégrateur par sous-pas de 5 s, plus une accélération blanche non modélisée de densité $q_a$ = 5·10⁻⁷ km/s²/√Hz, soit ~0,5 mm/s² à 1 Hz. [SUPPOSÉ]
- **Altimètre** dès l'allumage : projection sur la verticale du site, $\sigma_{\text{alt}}=\max(1\text{ m};\,0{,}2\%\,h)$. [SUPPOSÉ]
- **TRN** : position sur 3 axes dès que $h<h_{\text{TRN}}$, $\sigma_{\text{TRN}}=\max(5\text{ m};\,0{,}5\%\,h)$, à 0,2 Hz. [SUPPOSÉ]
- **Mise à jour** de la réalisation : $e^+=(I-KH)e+Kv$, avec le gain de Kalman calculé sur la covariance.
- **Phase verticale** : le biais tenu est l'erreur du filtre au dernier nœud, comme le 14.

Tous ces paramètres sont en tête de script (`QA`, `DTK`, `SIG_ALT`, `SIG_TRN`) pour que la Veille B les remplace par des valeurs sourcées. Le reste est inchangé par rapport à `mc_term_TR.py` : scénario B (dispersion 1,5 km / 1,5 m/s par axe), règle de trust region $\Delta_0$ = 0,5 et $\kappa$ = 1,5, porte 50 m / 1 m/s, plancher 40 m, phase verticale, critères Orbilander, 274 kg. [VÉRIFIÉ : lecture du script]

A3. Graines communes : même dispersion vraie et même flux de bruit de navigation pour un indice $i$ donné dans toutes les cases (`rng` d'origine pour la dispersion, `rngn = default_rng(7770000+1000·seed+i)` pour la navigation). Le test apparié est un McNemar exact sur les mêmes $i$. [VÉRIFIÉ : code, `stats_kf.py`]

A4. Résultats : voir le tableau en (3). Toutes les cases sont à 100 % et il n'y a aucune discordance appariée. [VÉRIFIÉ : `kf_grid.jsonl`, `stats_kf.txt`]

A5. Mécanisme : avant la TRN, l'erreur atteint jusqu'à 1,93 km à $\tau$ = 0, au-dessus du pire cas du 14. Un intervalle de 45 s de TRN (9 mesures) la ramène à 3–4 m, puis à ≤ 3 m au dernier nœud. Le saut d'estimé correspondant ($\delta_j$ jusqu'à 4,75 en unités $S_x$) est absorbé par la règle de trust region : 0 échec de RTI, $\nu_{\max}$ ≤ 6·10⁻³ sur une replanification intermédiaire, et l'écart à la porte reste ≤ 5,1 m. [VÉRIFIÉ : champs `e_hist`, `innov_max`, `nu_max`, `gate_err_m` de `kf_grid.jsonl`] À comparer avec le modèle du 14 : la décroissance linéaire de $\sigma$ de 300 m (ou 1,27 km) au nœud 0 vers 20 m au nœud 39 laisse encore environ 25 % de l'erreur initiale vers le nœud 30, soit environ 3 km d'altitude (`mc_term_TR.py`, fonction `sig`). C'est cette erreur tardive que la RTI étroite ne rattrapait pas. [VÉRIFIÉ : lecture du code ; l'altitude au nœud 30 se lit dans `e_hist` (≈ 2,6 km au nœud 28)]

A6. Le seul effet de $\tau$ porte sur les ergols. Différence appariée $\tau$ = 2 h − $\tau$ = 0 à $h_{\text{TRN}}$ = 5 km : médiane −0,39 kg, de −8,0 à +0,06 kg ($n$ = 40). Effet de $h_{\text{TRN}}$ (20 − 5 km) : médiane −0,03 kg ($n$ = 41), de −1,8 à +4,3 kg. Les marges restent larges : ergols ≤ 227,3 kg pour une limite de 274 kg, $|v_z|$ ≈ 1,0 m/s, $v_h$ ≤ 0,006 m/s, écart horizontal au contact ≤ 3,3 m, hauteur minimale pendant le freinage ≥ 45 m. [VÉRIFIÉ : `stats_kf.txt`]

A7. Ce que la grille ne teste pas : $h_{\text{TRN}}$ < 5 km (le saut SLIM était fatal à 2,7 km le 14), une TRN dégradée (biais de carte, valeurs aberrantes, $\sigma$ dix fois plus grand), ni L4. La « marche en $h_{\text{TRN}}$ » vue le 14 peut exister **sous** 5 km. [SUPPOSÉ]

**Candidat 3 (P18)**

B1. Le banc 1-D vertical est dégénéré. Avec $u_k=\sigma_k$, $\sum_k u_k\Delta t = g\,t_f + |v_0|$ est imposé par $v_N=0$, et $z_N = z_0-\alpha\sum_k\sigma_k\Delta t$ est donc fixé par $t_f$. Toutes les trajectoires exactes faisables ont les mêmes ergols, et le relaxé ne peut faire mieux que $\sigma=u$. En 1-D, la relaxation est donc sans perte si et seulement si le problème exact est faisable, et le nombre de nœuds lâches d'une solution n'a pas de sens : la solution est non unique. [VÉRIFIÉ : algèbre. Contrôle numérique : $t_f$ = 800 s, $v_0$ = −20 m/s donne $3000(1-e^{-\alpha(0{,}1135\cdot800+20)})$ = 90,22 kg, et le banc donne 90,2245 kg pour $c$ = +1 et $c$ = 0 (`p18_clean.jsonl`) ; `p18_upcheck.txt` : 40/40 nœuds strictement intérieurs, aucune borne active]

B2. Le banc du 14 (`p18_bench.py`) et mes deux premiers bancs ont deux défauts. Le relaxé et l'exact y sont linéarisés en des $z_{\text{ref}}$ différents, d'où des écarts *négatifs*, jusqu'à −0,40 kg (`p18_annulus.jsonl`, $c$ = 2, $N$ = 80, $t_f$ = 400 s). Et le seuil de 10⁻⁴ compte des nœuds dont $\sigma-u\sim10^{-4}$, c'est-à-dire la tolérance du solveur. [VÉRIFIÉ : sorties]

B3. Banc à $z_{\text{ref}}$ commun (`p18_fixed.py`, 1-D, $u\ge0$, exact = SOCP, anneau étroit $T_{\min}$ = 400 N > $mg$) :
- Partout où le problème exact est faisable, l'écart est nul à la tolérance du solveur près (|écart| ≤ 0,01 kg) pour $c\in\{2,1,0,-1\}$, c'est-à-dire $\rho'<0$, $=0$, $>0$. Le nombre de nœuds lâches à 10⁻³ y vaut 0 ou 1, sauf un cas mal conditionné : $c$ = 0, $N$ = 80, $t_f$ = 290 s, 64 nœuds avec un écart de −0,08 kg, donc une solution inexacte.
- Hors de la plage de faisabilité de l'exact, le relaxé reste faisable (au bord du temps minimal, $u\approx0<\sigma$ aux premiers nœuds ; au-delà du temps maximal, aux derniers nœuds), avec un nombre de nœuds lâches qui croît avec $N$ et dépasse $n_x-1=2$ : 4 à 5 nœuds pour $c$ = 1 ou 2 à $N$ = 80, 29 nœuds pour $c$ = 0 à $N$ = 80. Ce phénomène existe pour $\rho'=0$ : il ne vient pas de $\rho(z)$. [VÉRIFIÉ : `p18_fixed.jsonl`]

B4. Banc 2-D (`p18_2d*.py`, état $(x,h,v_x,v_z,z)$, $n_x$ = 5, cône de pointage de 60°, $T_{\min}$ = 150 ou 400 N). Près du temps minimal avec $\rho'<0$ ($c$ = 2, $t_f$ = 250 s), la borne haute $\rho(z)$ est **active sur 25/40 et 29/80 nœuds** et il y a **0 nœud lâche** pour $N$ = 20, 40, 80. Les grands nombres de nœuds lâches (13 à 80) n'apparaissent que sur des solutions dont les ergols dépassent ceux des $N$ voisins, donc des points fixes de SCP non optimaux ou des solutions inexactes. On les voit pour $c$ = 0 ($N$ = 40, $t_f$ = 290, 300, 330 s ; $N$ = 80, $t_f$ = 300, 400 s) comme pour $c$ = 2 ($T_{\min}$ = 400 N, $t_f$ = 600 s). Par exemple, à $c$ = 0 et $t_f$ = 290 s, on a 40 nœuds lâches et 39,26 kg à $N$ = 40, contre 0 nœud et 38,81 kg à $N$ = 80. Au bord du temps minimal pour $c$ = 0 ($t_f$ ≈ 280 s) et $c$ = −1 ($t_f$ ≈ 310 s), la borne haute n'est pas active à la tolérance relative de 10⁻⁴, et il y a 0 ou 1 nœud lâche à $N$ = 80. La configuration « $\rho(z)$ active » n'a donc été testée que pour $\rho'<0$, qui est le cas qui nous intéresse. [VÉRIFIÉ : `p18_2d.jsonl`, `p18_2d_edge.jsonl`, `p18_2d_edge2.jsonl`]

B5. Réponse à (Q-a) et (Q-b) de `DECISION.md` §4 : aucun contre-exemple où la relaxation gagne strictement *à cause* de $\rho'<0$ sur ces grilles. La borne de $n_x-1$ nœuds lâches tient dans tous les cas bien posés (exact faisable, solution bien conditionnée), y compris quand $\rho(z)$ est active. Elle est dépassée hors de la plage de faisabilité en temps, pour toute valeur de $\rho'$. [VÉRIFIÉ numériquement sur ~600 sous-problèmes ; PAS une preuve] Je n'ai pas relu les hypothèses exactes du Th. 20 de Luo et al. : je ne sais pas si « exact infaisable » est exclu par une hypothèse ou couvert par le §6.2 (« davantage de nœuds dans les cas construits », d'après `LITTERATURE.md` l. 27 et le journal du 14, l. 171). [SUPPOSÉ]

B6. Mécanisme propre à une borne dépendant de l'état, identifié mais **non observé** comme gagnant. Dans le relaxé, $\sigma>\lVert u\rVert$ revient à « brûler sans pousser », c'est-à-dire larguer de la masse. Cela baisse $z$ et relève la borne d'accélération $\rho(z)$ (convexe décroissante en $z$ dès que $T_0+c\,m_0>0$, donc aussi pour $c$ = 0). Un contre-exemple propre devrait donc venir d'un problème limité en *autorité*, où larguer de la masse tôt donne plus d'accélération tard. Au bord du temps minimal en 2-D, ce n'est pas arrivé : 0 nœud lâche avec $\rho$ active. [SUPPOSÉ : piste ; la quantité à étudier est $\partial\rho/\partial z$ contre le multiplicateur de la borne haute]

## (3) Résultats chiffrés

### Candidat 2 : grille $\tau\times h_{\text{TRN}}$ (filtre RF + KF TRN, règle de trust region, porte de 50 m)

| $\tau$ | $h_{\text{TRN}}$ | succès | Wilson 95 % | erreur à l'allumage (méd. / max) | erreur max avant TRN | erreur au dernier nœud (max) | écart à la porte (max) | ergols (méd. / max) |
|---|---|---|---|---|---|---|---|---|
| 0 | 5 km | **42/42** | [91,6 ; 100] | 1557 / 4487 m | 1932 m | 3,1 m | 4,9 m | 221,4 / 227,3 kg |
| 0 | 20 km | **41/41** | [91,4 ; 100] | 1540 / 4487 m | 1932 m (avant 20 km) | 3,1 m | 5,1 m | 221,5 / 227,3 kg |
| +2 h | 5 km | **40/40** | [91,2 ; 100] | 366 / 1464 m | 784 m | 3,1 m | 5,1 m | 220,9 / 223,9 kg |
| +2 h | 20 km | 4/4 (abandonnée) | [51,0 ; 100] | 378 / 1130 m | 315 m | 2,8 m | 5,1 m | 221,9 / 223,3 kg |

Tests appariés (McNemar exact, mêmes graines) : (0 ; 5) contre (0 ; 20), $n$ = 41, 0/0 discordants, $p$ = 1 ; (0 ; 5) contre (2 h ; 5), $n$ = 40, 0/0, $p$ = 1. Ergols appariés : $\tau$ = 2 h − 0 : médiane −0,39 kg [−8,0 ; +0,06] ; $h_{\text{TRN}}$ 20 − 5 km : médiane −0,03 kg [−1,8 ; +4,3]. Aucun échec de RTI ; $\delta_j$ max = 4,75 ($\tau$ = 0), 1,17 ($\tau$ = 2 h). CPU : 13–22 s par tirage. Sortie complète : `stats_kf.txt`.

Lecture :
- La part « navigation » du seuil **disparaît** avec un filtre, une RTI réglée et la porte. Il n'y a de marche ni en $\tau$, ni en $h_{\text{TRN}}$ ≥ 5 km.
- Le candidat 2 est **séparable**. L'effet de $\tau$ se paie en ergols (~0,4 kg en médiane, ≤ 8 kg), pas en succès. C'est une section du n° 1 : « budget de navigation : de $\tau$ à la covariance d'allumage (×3,4 en norme) puis à la marge d'ergols ».
- Pertinence Encelade : **3/5** comme section (elle justifie le choix de la phase de l'orbiteur et rend le MC du n° 1 crédible avec un vrai filtre), **1/5** comme problème de recherche.

### Candidat 3 : P18 propre

| banc | ce qu'il teste | résultat |
|---|---|---|
| `p18_clean` (1-D, $u\ge0$) | faisabilité, écart | dégénéré (ergols fixés par $t_f$) ; écart ≈ 0 partout où l'exact est faisable |
| `p18_fixed` (1-D, $z_{\text{ref}}$ commun, $T_{\min}$ 400 N) | écart sans artefact | écart ≤ 0,01 kg (bruit) pour $\rho'<0,=0,>0$ ; > $n_x-1$ nœuds lâches seulement si l'exact est infaisable, aussi pour $\rho'=0$ |
| `p18_2d*` (2-D, cône de 60°) | $\rho(z)$ active ? | active sur ≤ 29/80 nœuds au temps minimal ($\rho'<0$) avec 0 nœud lâche |

Pertinence Encelade : **1/5** (perte possible ≤ $O(t_f/N)$, pas de contre-exemple). Candidat 3 : **pas de contre-exemple**. Je propose de le classer « remarque de section », sauf si Aug veut une preuve de l'extension du Th. 20 à une borne affine en l'état (la piste B6 en serait l'ingrédient).

## (4) Ce qui n'a pas marché, et pourquoi

- **4 cases réduites à 3.** Un cœur partagé, et 13–22 s CPU par tirage au lieu de 10 s (filtre, concurrence avec le Reviewer). J'ai abandonné la case ($\tau$ = 2 h, $h_{\text{TRN}}$ = 20 km) après 4 tirages, pour atteindre ≥ 40 tirages dans les 3 autres. 10 km n'a pas été fait : inutile, puisque 5 et 20 km donnent tous deux 100 %.
- Premier banc P18 lancé avec des cas infaisables ($v_0$ = −50 m/s depuis 10 km à T/W 1,47 : il faut ~23 km pour s'arrêter), puis repris.
- J'ai d'abord lancé un banc P18 en `nice 5`, donc plus prioritaire que le MC. Corrigé en quelques minutes (`renice 19`).
- P18 1-D : la dégénérescence n'a été comprise qu'après deux bancs. Les comptages de nœuds lâches des bancs du 14 et de `p18_clean`/`p18_annulus` ne doivent pas être cités.

## (5) Livrables (`/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle1/theoricien/`)

- `p0_rf.py`, puis `P0_tau0_cut3600.npy`, `P0_tau2_cut3600.npy` (et `_cut0`) : covariances RF 6×6 à l'allumage.
- `mc_kf.py` : MC avec filtre (paramètres de capteurs en tête). Commande : `python -I mc_kf.py scen=B n=60 i0=5 kappa=1.5 Delta=0.5 cases=0:5,0:20,2:5`. Sortie `kf_grid.jsonl`, journaux `kf_grid*.log`, cache `nominal.pkl`.
- `stats_kf.py` → `stats_kf.txt` (Wilson, McNemar exact, ergols appariés).
- P18 : `p18_clean.py/.jsonl` (1-D, dégénéré), `p18_annulus.py/.jsonl` (artefact de $z_{\text{ref}}$), `p18_fixed.py/.jsonl` (1-D propre), `p18_upcheck.py/.txt`, `p18_2d.py/.jsonl`, `p18_2d_edge.py/.jsonl`, `p18_2d_edge2.py/.jsonl` (2-D, cône).
- Copies non modifiées : `mc_term_TR.py`, `tau_bias.py`, `navcov.py`, `seq_tf_libre.py`, `p18_*.py` du 14.

## (6) Papiers inaccessibles

Aucun papier n'a été ouvert ce cycle : tâche de calcul. Le Th. 20 de luo2025dlcvx (arXiv:2410.09748) et arXiv:2501.06931 n'ont pas été relus. B5 porte donc le tag [SUPPOSÉ] sur la portée exacte des hypothèses.

## (7) Questions pour Aug

1. Accepte-t-il que Q35 soit clos ainsi (« avec un filtre, le seuil disparaît pour $h_{\text{TRN}}$ ≥ 5 km ; $\tau$ ne coûte que des kg ») ? Ou veut-il le balayage **sous** 5 km ($h_{\text{TRN}}$ ∈ {1, 2, 3} km) et une TRN dégradée, où le 14 voyait le saut SLIM fatal à 2,7 km ? C'est le prochain MC naturel : 3 cases × 40 tirages, environ 45 min sur un cœur.
2. Les $\sigma$ de TRN et d'altimètre (0,5 % et 0,2 % de $h$) sont [SUPPOSÉ]. Faut-il les prendre chez ALHAT ou chez la Veille B avant d'écrire la section ?
3. P18 : se contente-t-il de « pas de contre-exemple, borne vérifiée numériquement quand $\rho(z)$ est active », ou veut-il tenter la preuve à borne affine en l'état (piste B6 : larguer de la masse pour relever $\rho$) ?

## (8) Terrain : actus

Sans objet pour le Théoricien.

## Critique croisée (ajoutée à 03:22, heure de Paris)

### C0. D'où vient le désaccord avec le Reviewer (100 % chez moi, 50–79 % chez lui) ?

**Test.** J'ai relancé mon `mc_kf.py` avec les capteurs du Reviewer, mêmes graines $i$ = 0–19, $\tau$ = 0, $h_{\text{TRN}}$ = 5 km :
- une mesure toutes les 45 s (`dtk=45`) ;
- TRN avec $\sigma=\max(20\text{ m};\,0{,}5\%\,h)$ ;
- altimètre $\sigma$ = 1 m + 1 % $h$, actif seulement sous 20 km (`alt=rev`).

Sorties : `kf_rev_nobias.jsonl`, `kf_rev_bias.jsonl`, `kf_revall.jsonl`.

| variante | succès | Wilson 95 % | échecs |
|---|---|---|---|
| mes capteurs (5 s, 5 m + 0,5 % $h$, altimètre dès l'allumage), $i$ = 0–19 | 20/20 | [83,9 ; 100] | – |
| **capteurs du Reviewer, sans biais d'accéléromètre** | **15/20** | [53,1 ; 88,8] | 5 × « surface pendant le freinage » ($i$ = 4, 6, 9, 10, 19), $\nu$ = 0,10–0,52 |
| idem + biais de 3·10⁻⁴ m/s² **non estimé** (direction aléatoire) | 3/8 (arrêté à 8) | [13,7 ; 69,4] | 4 surface + 1 $v_h$/$r_h$ ; erreur de navigation de 40–90 m au dernier nœud |
| capteurs du Reviewer, mais altimètre **dès l'allumage**, graines en échec $i$ = 4 et 6 seulement | 1/2 | – | $i$ = 6 réussit ; $i$ = 4 n'écrase plus mais échoue sur $v_z$ |

McNemar apparié, mes capteurs contre ceux du Reviewer (sans biais) : 5 discordants contre 0, $p$ = 0,0625. [VÉRIFIÉ : sorties ci-dessus]

**Lecture.**
1. Le désaccord vient des **paramètres de capteurs**, pas d'une faille de code : mon code reproduit l'ordre de grandeur du Reviewer (75 % contre ses 50–79 %). [VÉRIFIÉ]
2. Dans mon modèle, le facteur dominant semble être **l'instant où l'altimètre devient actif**. Avec l'altimètre dès l'allumage (38,7 km), les deux écrasements testés disparaissent. Sans altimètre au-dessus de 20 km, l'erreur verticale RF (~0,7–2 km) reste entière jusqu'à 20 km. Les corrections tardives qui suivent font voler le véhicule trop bas : au nœud 16, il est à 4,9 km d'altitude contre ~7,7 km au nominal (`e_hist`, $i$ = 4). La RTI, avec la porte en contrainte dure, ne rattrape plus : $\nu$ jusqu'à 0,5. [PLAUSIBLE : seulement 2 graines ; je n'ai pas séparé la cadence de 45 s du plancher de 20 m]
3. Le biais d'accéléromètre **non estimé** est un cas plus dur que celui du Reviewer, dont l'EKF estime le biais. Il montre seulement qu'un filtre qui ignore ce biais rate tout : vitesse fausse de 0,3 m/s, 3/8.

**`mc_ekf.py` a-t-il une faille ?** Je n'en vois pas dans ce que j'ai lu (`MEAS`, l. 55–67 ; boucle principale, l. 95–160) :
- unités cohérentes (m contre km via `L`) ;
- mise à jour de Joseph ;
- résidus non linéaires ;
- `eb = xh - xt` conforme à la convention de `terminal`.

Deux réserves mineures :
- la covariance RF y est diagonale (corrélations perdues) et vient du cas sans coupure : 491 m par axe, contre ~2,2 km en norme 3-D chez moi. Elle est donc *moins* pessimiste que la mienne ;
- l'altimètre (1 m + 1 % $h$, soit 201 m à 20 km) est ~400 fois plus pessimiste que l'altimètre lidar sourcé par la Veille B : $0{,}08+2\cdot10^{-5}R$ m, soit 0,48 m à 20 km. **C'est l'objection principale au « 79 % ».**

[PLAUSIBLE : lecture partielle, 10 min]

**Sensibilité du succès à l'erreur de navigation à la porte.** Dans mes 15 succès avec les capteurs du Reviewer, l'écart à la porte va jusqu'à 23 m et l'erreur de navigation finale jusqu'à 23 m. Les 5 échecs ont 8–16 m d'erreur de navigation finale. **Une erreur de 15–20 m à la porte n'est donc pas fatale en soi.** $\nu$ > 10⁻³ apparaît aussi dans des succès (0,009–0,01) : ce n'est pas un critère d'échec suffisant. La fragilité est bien celle du **guidage** : grosse correction tardive, porte en égalité dure $x_N=x_G$, $\Delta_0$ sur 2 à 4 nœuds, plancher linéarisé, T/W 1,47. [VÉRIFIÉ sur 20 tirages]

**Remèdes, du plus simple au moins simple :**
1. **Porte molle** : remplacer `xx[N,:6] == XG` par une pénalité $\ell_1$ pondérée de $x_N-x_G$, avec une boîte large (par ex. ±30 m, ±0,5 m/s), et garder le plancher. Une ligne dans `sub`. Elle supprime l'infaisabilité structurelle des 2 dernières replanifications.
2. **SCvx convergé aux replanifications des nœuds 36 et 38** : `kmax` = 10 avec la trust region de `scvx`, au lieu d'une RTI à 3 résolutions. Coût : ~1 s.
3. **Altimètre dès l'allumage** (côté capteur). C'est cohérent avec les appels d'offres ESA (20–100 km, Terrain A3), et c'est le levier qui a rattrapé mes écrasements.

Prochain MC conseillé, avec les capteurs du Reviewer : (1), puis (1)+(2), puis (3), sur 40 tirages appariés.

### C1. Jugement des affirmations des autres agents

| agent | affirmation | verdict | utilité | objection principale |
|---|---|---|---|---|
| Reviewer | 10/20 avec la TRN sous 5 km, 72/91 avec la TRN dès 30 km | **plausible** : je retrouve 15/20 avec ses capteurs | 5 | dépend d'un altimètre très pessimiste et tardif (1 m + 1 % $h$, < 20 km) ; à refaire avec l'altimètre lidar sourcé et actif dès l'allumage |
| Reviewer | « le 98/100 du 14 tenait au profil prescrit » | **vérifié** dans l'esprit (même conclusion indépendante chez moi, A5) | 5 | le profil prescrit masquait *aussi* la fragilité de fin d'horizon, pas seulement l'information horizontale |
| Reviewer | les échecs viennent de la fin d'horizon ($\nu$ > 10⁻³ aux nœuds 36/38), avec une navigation à ≈ 15 m | **partiellement faux** comme diagnostic causal : chez moi, $\nu$ ≈ 10⁻² dans des succès, et les échecs ont 8–16 m de navigation | 4 | la cause en amont est une grosse correction tardive (verticale) ; c'est le symptôme qui se lit en fin d'horizon |
| Reviewer | « le cand. 3 n'est pas défendable pour l'IAC 2027 » | **plausible** (mon P18 : pas de contre-exemple) | 4 | d'accord |
| Veille A | Buerger & Cannon 2025 : $\mathcal S$ fixe, recherche linéaire sur l'état initial | **plausible** (non relu) | 3 | leur dichotomie sur $x_0^0$ est une alternative à notre $\kappa$ ; elle traite le symptôme $\nu$, pas la correction tardive |
| Veille A | GAUSCOV (York, Geller & Woffinden 2025) comme outil pour le cand. 2 | **plausible** | 3 | linéaire, sans contrainte d'inégalité ni exemple numérique : elle ne prédit pas nos modes d'échec (écrasement, infaisabilité de la RTI), qui sont non linéaires et de guidage. Utile pour la covariance à la porte, pas pour le succès |
| Veille A | Upadhyay et al. 2026 : pas d'antériorité pour P18, pas d'exactitude après discrétisation | **plausible**, cohérent avec mon banc | 2 | ils n'ont pas de masse ; or la masse est justement ce qui rend $\rho$ dépendant de l'état (B6) |
| Veille B | orphee2023glass = **antériorité du cand. 2** (succès selon l'instant d'accrochage de la TRN, Fig. 20–21) | **plausible et important** | 5 | lecture de figure lissée sur 50 voisins, et les auteurs disent eux-mêmes « à confirmer ». Mais avec mes résultats (le seuil dépend surtout de l'*altimètre* et du guidage ; $\tau$ ne coûte que des kg), la nouveauté du cand. 2 est quasi nulle : **section du n° 1**, en citant GLASS |
| Veille B | 150/150 donne une borne de Wilson à 97,5 % ; la règle des 2000 tirages | **vérifié** ($150/(150+3{,}84)$ = 0,975) | 4 | à 13–22 s par tirage, 2000 tirages font ~10 h sur un cœur : à prévoir pour la version finale seulement |
| Veille B | altimètre lidar $\sigma=0{,}08+2\cdot10^{-5}R$ m de 60 km à 2 m (TSL) | **plausible** (non relu) | 5 | c'est l'argument qui rend le modèle d'altimètre du Reviewer trop pessimiste ; à brancher en priorité |
| Veille B | NDL plafonné à 218 m/s (IM-1) | **plausible** | 3 | il ne servirait qu'en fin de freinage ; pas prioritaire |
| Terrain | appels d'offres ESA pour l'altimètre de L4 : altitude maximale 20–100 km TBC | **plausible** (preuve faible, agrégateurs d'appels d'offres) | 5 | justifie l'altimètre dès l'allumage (38,7 km), le levier dominant de C0 ; à confirmer sur esa-star |
| Terrain | 1-13409 demande des replis en cas d'infaisabilité | **plausible** (preuve faible) | 4 | va dans le sens de la porte molle (remède 1) ; le reciblage FDIR est un « créneau » à dire avec prudence |
| Terrain | la date de 2052 tombe en nuit polaire | **plausible** (dérivé du jouet `saison.txt`, sinusoïdal) | 3 | modèle jouet ; à refaire avec les éphémérides |
| Terrain | actus (Griffin-1 repoussé, Chang'e-7) | non vérifié, preuve faible | 1 | sans effet sur le guidage |

### C2. Conséquences pour mon rapport principal

Le 100 % de la section (3) vaut **pour mes capteurs**, qui sont [SUPPOSÉ] et optimistes : 5 s, TRN 5 m, altimètre dès l'allumage. Avec les capteurs du Reviewer, on tombe à 75 % [53–89]. La conclusion « $\tau$ ne coûte que des kg ; il n'y a pas de marche en $h_{\text{TRN}}$ entre 5 et 20 km » tient pour mes capteurs. La conclusion « la part navigation disparaît » doit être réécrite ainsi : **elle disparaît si l'altitude est mesurée tôt ; sinon, il reste un échec de guidage déclenché par une correction tardive**. La variable système du cand. 2 est donc plutôt **l'altitude d'activation de l'altimètre** que $h_{\text{TRN}}$. [PLAUSIBLE : 2 graines]
