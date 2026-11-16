# Critique croisée du Reviewer, nuit du 16 nov. 2026, cycle 1

Dossier : `R/` = `/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle1/reviewer/`. Commandes ajoutées en fin de `R/CMDS.txt`. Deux MC courts ont été lancés l'un après l'autre, avec `nice` :

- `R/mc_ekf_z.py` : identique à `mc_ekf.py`, avec en plus la trace de l'erreur verticale $e_z$, de $e_{v_z}$ et de $\sigma_z$ ; sortie `R/Z_map.jsonl`, `R/Z_nomap.jsonl` ;
- $\beta^\star$ : copie des scripts du Théoricien, sortie `R/bstar/VB_low.jsonl`.

Sigles : MC (Monte Carlo), EKF (filtre de Kalman étendu), TRN (Terrain-Relative Navigation), LRF (télémètre laser), CC (contrainte de chance), SMPC (MPC stochastique).

## 0. Correction de mon propre rapport (affirmation 8 de `R/RAPPORT.md`)

**Faux : le $h_{\min}$ bas ne vient PAS d'une erreur verticale de navigation.**

- **Erreur verticale à la porte** [VÉRIFIÉ : `R/Z_map.jsonl`, `R/Z_nomap.jsonl`, graines 40, 66, 98, 109 avec biais ; 66 et 98 sans biais].
  - $|e_z|$ ≤ 6,9 m et $|e_{v_z}|$ ≤ 0,15 m/s à la porte. Pour la graine 40, $e_z$ = −3,6 m : l'estimé est *plus bas* que le vrai, donc l'erreur va dans le sens sûr.
  - Le biais vertical de carte (jusqu'à −96 m) est presque entièrement résorbé par l'altimètre avant le nœud 36. Graine 109 : $e_z$ = −75 m à 5,7 km, −46 m à 1,9 km, −3,6 m à 700 m, −0,5 m à 250 m.
- **Cause : P25 lui-même** [VÉRIFIÉ : même sortie, et décompte sur `V1map_L2` et `V1nomap_L2`].
  - 5 des 6 cas à $h_{\min}$ < 10 m ont $\nu$ > 1e-3 aux nœuds 36 et/ou 38 (graine 40 : 4,1e-3 / 4,8e-3).
  - Sans biais, les 45 graines sans $\nu_{36/38}$ > 1e-3 ont $h_{\min}$ ≥ 23,7 m (médiane 47,4 m). Les 14 graines avec $\nu$ élevé ont une médiane de 22,9 m et un minimum de 3,25 m.
  - Le plan final n'est pas dynamiquement réalisable : l'état vrai s'écarte du plan, y compris en vertical, et la porte « 50 m » est franchie quelques mètres au-dessus du sol.
- **Exception, graine 109** : $\nu$ ≈ 1e-10, mais une forte correction verticale tardive (Δ$e_z$ ≈ 42 m entre 1,9 km et 0,7 km). Voir (b).
- **Conséquence** : P25 n'est pas qu'un problème de précision horizontale, c'est un **mode de sûreté** (perte d'altitude jusqu'à moins de 1 m du sol). C'est un meilleur argument pour le papier, et une exigence de plus : le critère de succès doit contenir une marge de $h_{\min}$.

## 1. Théoricien

| Affirmation | Verdict | Preuve | Utilité (1–5) | Objection principale |
|---|---|---|---|---|
| A1 : reproduction de V1 à l'identique | **Vérifié** | V1t a le même $h_{\min}$ min (17,97 m) que le V1 d'hier ; `cmp_V1_VB.txt` | 4 | — |
| A3 : $\delta v_{38}$ endogène (causé par $\nu_{36}$) | **Plausible, renforcé** | Mon constat ci-dessus (un $\nu$ élevé dégrade l'état vrai) va dans le même sens | 5 | Montré sur 8 graines seulement |
| A4–A5 : LP dur infaisable (37 %, $(1-\beta)\rho\approx g_E$) | **Vérifié (calcul)** | $T/W$ = 500 / (3000 · 0,1135) = 1,47 à l'allumage (`ld.m0` = 3000, `T_max` = 500, exécuté) ; ρ = 0,178 correspond à m ≈ 2810 kg | 4 | Le facteur Grönwall reste une majoration grossière (4,7 au nœud 4) |
| A6 : log-concavité de $F_j$ (Prékopa) | **Plausible** | Prékopa non lu ; mais $F_j$ est empirique et en escalier, donc la concavité numérique n'est pas garantie | 3 | Avec $j_{\min}$ = 4, l'optimum redonne V1 : c'est le choix manuel $j_{\min}$ = 28 qui fait $\beta^\star$ |
| A7 : $\nu_{36}$ 8 → 2, p = 0,031, succès inchangé, +0,98 kg | **Vérifié** | `cmp_V1_VB.txt` ; p = 2·0,5⁶ = 0,031 ; `PREDICTION.txt` (01:24 UTC) précède la fin de `VB.jsonl` (01:39) | 4 | Critère secondaire, n = 40, un seul p de 0,031 |
| A9 : 0 « prédit faisable / observé infaisable » sur 800 | **Vérifié (sortie de script)** | `l2_exact_*.txt` | 4 | Couverture de 3 à 13 % : le lemme reste explicatif, pas opérationnel |
| A10 : $e_N^r$ = 0 partout | **Plausible** | La pénalité ℓ1 avec $w_g$ = 0,1 centre la référence | 3 | — |

**(a) $\beta^\star$ est-il publiable, et le $h_{\min}$ bas change-t-il de signe ?**

- **Nouveau MC** [VÉRIFIÉ : `R/bstar/VB_low.jsonl`, sans biais, comparé à `R/V1nomap_L2.jsonl`]. $\beta^\star$ remonte $h_{\min}$ sur les 3 graines critiques :

  | Graine | $h_{\min}$ V1 → $\beta^\star$ | Ergols V1 → $\beta^\star$ |
  |---|---|---|
  | 98 | 3,25 → 20,7 m | 215,6 → 217,4 kg |
  | 66 | 4,62 → 43,1 m | 223,0 → 227,3 kg |
  | 40 | 15,1 → 32,5 m | 217,7 → 219,7 kg |

  $\nu_{38}$ tombe à 1e-10 dans les 3 cas, alors que $\nu_{36}$ reste à 4,9e-3 pour la graine 98.
- Sur les graines 0–39 (fichiers du Théoricien), le $h_{\min}$ minimal passe de 17,97 m (V1t) à 23,85 m (VB). Le signe ne change pas : il est le même partout. **$\beta^\star$ améliore la sûreté verticale.**
- **Publiable ?** Oui, si l'on change de critère : $\beta^\star$ ne gagne rien en succès « $h_{\min}$ > 0 », mais il gagnerait avec un critère « $h_{\min}$ > 10 m ».
  - Avec ce critère, V1 sans biais perd 2 cas sur 59 (66 et 98), et $\beta^\star$ récupère les 2. V1 avec biais perd 4 cas sur 80.
  - [SUPPOSÉ] Il faut un MC apparié $\beta^\star$ contre V1 sur les graines 40–119 avec un critère de marge pré-enregistré. Avec 3 cas seulement, c'est une indication, pas un résultat.
  - Le coût en ergols (+1 à +4 kg) est à afficher.

## 2. Veille B

| Affirmation | Verdict | Preuve | Utilité (1–5) | Objection |
|---|---|---|---|---|
| 1–5 : plans de Hanson (k ≤ 1 sur 80 ; Wilson ≥ 88 % ⇒ ≥ 77/80) | **Vérifié (calcul)** | Wilson 77/80 : [0,896 ; …] cohérent avec `stats_map.py` (73/80 → 0,830) | 5 | — |
| 6 : figer le biais de carte par lot | **Plausible, et pertinent** | Mon MC tire le biais par graine ; le succès au site vrai dépend alors de la loi du biais, pas du guidage | 4 | Il faut les deux : par lot (pire cas 3σ) et tiré |
| 10–13 : Mahajan, bang-bang et MC sans bruit après allumage | **Plausible** (non relu) | — | 4 | Antériorité structurelle forte : la saturation est l'optimum, donc P25 est générique |
| 15 : $v_c=\sqrt{2(N_0-1)g\Delta h}$ = 2,06 m/s pour Δh = 40 m | **Plausible en 1-D, non observé** | $|v_z|$ max au contact = 1,31 m/s (graine 40, `R/stats_V1map_L2.txt`), car la porte et la loi verticale en vitesse prennent le relais ; Δh tardif réel ≤ 7 m (traces Z) donne $v_c$ ≈ 0,9 m/s | 3 | Dans V1, l'erreur d'altitude ne se traduit pas en vitesse au contact mais en **perte de $h_{\min}$** pendant le freinage |
| 16 : $\beta(h)=0{,}32\,\Delta h/h$ | **Plausible, ordre de grandeur bon** | Graine 109 : Δh ≈ 42 m corrigés entre 1,9 et 0,7 km, d'où β ≈ 0,32·42/1900 = 0,7 %, alors que V1 libère 0,3 % entre les nœuds 32 et 36 : déficit prédit, $h_{\min}$ observé 5,3 m. Graine 40 : Δh ≈ 3 m à 627 m, d'où β ≈ 0,15 % < 0,3 %, mais $\nu$ élevé quand même | 4 | La formule est 1-D, verticale : elle ignore les sauts **horizontaux** (12–36 m au nœud 36, A2 du Théoricien), qui dominent $\nu_{36}$ |
| 18 : actionneur ISRO ±2,5 % | **Plausible** | — | 3 | Transposition de 800 N à 500 N supposée |

N.B. : avec $N_0$ = 1,47, la valeur vaut 1,47 à l'allumage et environ 1,58 en fin de freinage (masse ≈ 2780 kg). La décélération nette passe donc de 0,053 à 0,066 m/s², soit +25 %.

## 3. Terrain : la nouveauté de P25 est-elle ébranlée ? (c)

| Preuve | Verdict | Effet sur la nouveauté |
|---|---|---|
| ispace M2 Resilience | **Plausible**, seconde main (seradata, AFP) ; ispace ne donne aucun chiffre | **Ne touche pas la nouveauté** ; bonne motivation. Mais le mécanisme est une **panne de capteur** (première altitude tardive), pas un saut d'estimé avec des capteurs nominaux : c'est une analogie, pas une instance de P25 |
| HAKUTO-R M1 | **Vérifié** (communiqué primaire ispace cité) | Renforce l'intérêt (ne pas rejeter la correction). À citer comme le risque symétrique de la porte d'innovation |
| Apollo (Klumpp R-695, Kraft 1970) | **Vérifié** (PDF NTRS / ALSJ lus en partie) | **Ébranle la nouveauté des remèdes** : reprise de manette d'environ 2 min et « atterrir où l'on est » datent de 1969. Ne touche pas le lemme |
| Everett & Iyer 2020 (« lower throttle limit then full throttle ») | **Vérifié** (NTRS, extraits) | **Ébranle la nouveauté de la « réserve libérée »** comme idée. Il reste le dimensionnement de $\beta(t)$ (Δβ entre replanifications), que personne ne fait |
| Tomita et al. 2026 (MERL) | **Vérifié** (TR lu) | Antériorité de forme (faisabilité récursive par ensemble contrôlable, cible rétrécie) ; sans filtre, donc pas P25 |
| IM-1 / IM-2 | **Vérifié** (AAS 26-173, extraits) | Contre la pertinence : en vol, l'échec dominant est « pas de correction » |

**Verdict.** La nouveauté de P25 ne repose plus que sur le **lemme quantitatif** (marge = Δβ entre replanifications, sous un saut d'estimé issu d'un filtre, avec un horizon décroissant), sur l'**allocation $\beta^\star$** et sur le constat ci-dessus que P25 coûte de l'**altitude**. La porte molle, la réserve libérée et l'atterrissage sur place sont de l'art antérieur (Apollo, MSFC, Mahajan, Chandrayaan-3). Veille A ajoute que le resserrement par la covariance d'un KF est classique en SMPC (sa 20e affirmation, [SUPPOSÉ]). Le risque le plus sérieux non lu reste Lu & Davami 2024 (JGCD 47(10)) et lishkova2024 (MERL).

## 4. Veille A (lue en partie, 40 premières lignes)

- Le constat « pas de menace directe, 5 préprints » est **plausible**.
- Doodeman a une faisabilité récursive valable seulement quand $w\in\mathcal W$, et Shimane suppose « $u_{\max}$ assez grand » : ce sont de bons appuis pour dire que P25 remplace une hypothèse qualitative par un lemme. Utilité 4.
- Objection : affirmation 21. Le « repli » de Dey et al. est sur des **estimés** précédents, pas sur le plan précédent : la comparaison avec mon repli nuisible du 15 est approximative.
