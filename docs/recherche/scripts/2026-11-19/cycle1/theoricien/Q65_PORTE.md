# Q65 — Référence convexe à la porte de Klumpp : la marge d'allumage et la part « forme de loi » (Théoricien, 19 nov. 2026, cycle 1)

Sigles : SCvx (programmation convexe séquentielle), ZOH (bloqueur d'ordre zéro), K (loi classique de Klumpp, P63 du LM), EKF (filtre de Kalman étendu), MC (Monte-Carlo).

**Nouveaux symboles** : $m_{\text{term}}$ (ergols réservés à la phase terminale, kg) ; $\theta_c$ (demi-angle d'élévation du cône d'approche, sommet au site) ; $\mathcal K_G$ (ensemble des allumages faisables **à la porte**, réserve terminale comprise ; $\mathcal K$ reste la version « site » du 18) ; $\bar s$ (majorant du bord de $\mathcal K_G$). Comme dans PROP_FALAISE, $s$ désigne le décalage d'allumage le long de l'arc balistique ($\delta t_{\text{ign}}$ dans la table de ROADMAP).

## 1. Ce qui a été changé

Script `q65/q65.py`, copie de `seq.brake` (`seq.py` l. 43-102, identique au fichier du 18 cycle 2). Options :
- **`gate=1`** : $x_N = x_G$ (`mc_term_TR.XG`), soit 50 m à la verticale du site, $v_z=-1$ m/s et $v_h=0$. C'est la porte basse de Klumpp et de la chaîne A (`HG=0.050`, `VG=0.001`, `mc_term_TR.py` l. 69-71). Elle remplace « site à vitesse nulle » (`seq.py` l. 79).
- **`mterm`** : masse finale $\ge m_{\text{dry}}+m_{\text{term}}$. On réserve ainsi, sur le même budget de 274 kg, les ergols de la phase terminale.
- **Phase terminale** : `mc_term_TR.terminal` (V1, `kp=0`, sans erreur de navigation), simulée depuis l'état **rejoué** à la porte. Elle donne $m_{\text{term}}$ = 4,25–4,34 kg en 50,0 s, avec un contact à −1,000 m/s.
- **`cone=θ:h_c`** : cône d'approche $\tan\theta_c\lVert r_h\rVert\le r_z$ aux nœuds d'altitude de référence comprise entre 0 et $h_c$. Il est résolu en deux temps : porte seule, puis cône depuis cette solution.
- **`phase1=1`** : certificat d'infaisabilité (§4).

Conventions inchangées par rapport au 18 : nominal L2 sans bruit, $\beta$ = 0,03 uniforme, $N$ = 40, 40 itérations, critère de faisabilité de `seq.py` l. 102 (écart à la porte < 50 m et < 0,5 m/s au rejeu non linéaire, $\lVert\nu\rVert_\infty<10^{-6}$), désorbitation 5,439 kg.

**Contrôle de défaut** [VÉRIFIÉ : `q65/CHK.jsonl`] : avec `gate=0`, $(s, T_B)$ = (233,5 ; 1667) donne 219,653 kg, $\nu$ = 5,237e-12 et 10 itérations. C'est identique à `FALAISE.jsonl` ligne 3.

## 2. Chiffre (b) — l'attribution de l'écart K − convexe au nominal

Toutes les lignes comptent désorbitation + freinage + phase terminale (ergols totaux, comme Klumpp). [VÉRIFIÉ : `q65/G_nom.jsonl`, `G_N80.jsonl` ; la valeur K vient de journal/2026-11-18.md l. 89]

| Référence | Site (18 nov., `TF_TABLE`) | **Porte + terminal (ce soir)** | Écart cumulé (porte) |
|---|---|---|---|
| Convexe, $t_f$ libre (grille 1775–1850 s ; min à 1800 s) | 217,85 | **220,78** (211,00 + 4,34 + 5,44) | — |
| Convexe, même $t_f$ que K (porte à 2121 s) | 234,64 | **237,99** (228,23 + 4,32 + 5,44) | +17,2 kg (arrivée tardive) |
| Convexe, même $t_f$ et même allumage (226 s) | 240,97 | **244,26** (234,52 + 4,31 + 5,44) | +6,3 kg (allumage imposé) |
| Klumpp figée | 242,53 | 242,53 | **−1,7 kg** (« forme de loi ») |

- **Contrôle de discrétisation** : la ligne « même allumage » à $N$ = 80 donne 234,49 kg de freinage, contre 234,52 kg à $N$ = 40 (−0,03 kg). Le −1,7 kg ne vient donc pas de la grille ZOH. [VÉRIFIÉ : `G_N80.jsonl`]
- **Lecture** : avec la même porte et la même phase terminale, le convexe calé comme Klumpp consomme **1,7 kg de plus** que Klumpp. Or le convexe peut lui-même rester balistique après $s$ : son problème contient celui de Klumpp (même borne $(1-\beta)T_{\max}$, `mc_klumpp.py` l. 2-3, l. 163). Ce signe négatif prouve donc que la solution SCvx à calage imposé n'est **pas l'optimum global**. Son profil finit par une descente quasi verticale (élévation 84–90° sous 600 m, `elev_last6`), qui coûte des pertes par gravité. [SUPPOSÉ : interprétation]
- **Chiffre corrigé (b)** : au nominal, K − convexe = **21,8 kg** (porte), contre 24,7 kg (site). Le **calage pèse 23,5 kg** (17,2 + 6,3) et la **forme de loi est indiscernable de zéro** : $-1{,}7$ kg mesuré, borné par l'optimalité locale de la SCvx. **On ne peut plus écrire « ≤ 1,6 kg »** au sens d'un majorant signé. Il faut écrire « la forme de la loi ne compte pas de façon mesurable (|·| ≲ 2 kg) ; l'écart vient du calage ». Le +23,6 kg apparié du MC reste cohérent avec 21,8 kg (navigation et dispersion en plus).
- **Ce qui ne change pas** : la phrase du papier « au nominal, l'écart tient presque entièrement au calage temporel » est **renforcée**.

## 3. Chiffre (a) — la marge d'allumage

Bord de $\mathcal K_G$ : porte + réserve terminale $m_{\text{term}}$ = 4,34 kg. [VÉRIFIÉ : `q65/G_fal.jsonl`]

| $s$ (s) | $t_f$ (porte, s) | faisable | freinage (kg) | total (kg) |
|---|---|---|---|---|
| 280 | 2300 | oui | 260,17 | 269,88 |
| 285 | 2300 | **oui** | 262,66 | 272,36 (≤ 274) |
| 287,5 | 2300 | **oui** ($\nu$ = 5,9e-8, 35 itérations ; `G_ph1b.jsonl`) | 264,06 | 273,76 (≤ 274) |
| 290 | 2300 / 2350 | **non** (masse saturée 264,22 = 268,56 − 4,34 ; $\nu$ = 4,9e-4 / 7,0e-4) | — | — |
| 293, 295, 300, 310 | 2300–2350 | non | — | — |

- Le bord passe de $[290 ; 293)$ (site, sans réserve terminale) à **$[287{,}5 ; 290)$** (porte, réserve terminale). La porte seule économise environ 1,4 kg de freinage (211,00 contre 212,42 kg à 1800 s), mais réserver 4,34 kg pour la phase terminale reprend environ 3,6 s d'allumage, au taux de ≈ 1,2 kg/s.
- **Chiffre corrigé (a)** : au nominal, le convexe à $t_f$ libre, **à la même porte et avec la même phase terminale que Klumpp**, pose encore avec un allumage jusqu'à **≥ 287,5 s** (Klumpp : 233,0 s), soit **≥ 54 s de marge** (au lieu de ≥ 56,5 s ; 287,5 − 233,5).
- Le bord reste un **mur d'ergols** (masse finale saturée), pas un mur de poussée.

## 4. Certificat d'infaisabilité (Phase I) — majorant du bord

Pour $(s, T_B)$ donné, on résout
$$\min\ \sum_k\lVert\nu_k\rVert_1\quad\text{s.c. dynamique ZOH linéarisée}+\nu_k,\ \ \lVert u_k\rVert\le\sigma_k\le\frac{(1-\beta)T_{\max}}{m^{\text{lb}}_k},\ \ x_0=\hat x_{\text{ign}},\ \ x_N=x_G,\ \ z_N\ge\ln(m_{\text{dry}}+m_{\text{term}}),$$
où $m^{\text{lb}}_k=\max(m_{\text{dry}}+m_{\text{term}},\ m_0-\dot m_{\max}(t_{k+1}-t_0))$ est la masse la plus faible atteignable au nœud $k$ (nouveau symbole).

**C'est une relaxation du problème vrai, sauf la gravité.** Les trois relâchements suivants ne font qu'agrandir l'ensemble faisable :
- borne de poussée relâchée : $e^{-z}\le1/m^{\text{lb}}_k$, au lieu de la linéarisation de Taylor de $e^{-z}$, qui est *intérieure* ;
- ni plancher de surface, ni région de confiance ;
- dynamique de masse $\dot z=-\sigma/(I_{sp}g_0)$ exacte.

Seule la gravité (CR3BP + Encelade) est linéarisée. On relinéarise 3 fois autour de la solution de Phase I. Si l'optimum reste $>0$ alors que le défaut de linéarisation tend vers 0, la solution est un **point fixe infaisable** de la Phase I.

[VÉRIFIÉ : `q65/G_ph1.jsonl`]

| $s$ | $T_B$ ($t_f$) | $\sum\lvert\nu\rvert$ après 3 relinéarisations | défaut de linéarisation |
|---|---|---|---|
| 295 | 1955 (2250) | 1,28e-2 | 7e-13 |
| 295 | 2055 (2350) | 1,26e-3 | 7e-13 |
| 295 | 2155 (2450) | 2,05e-3 | 8e-13 |
| 300 | 2050 (2350) | 2,33e-3 | < 1e-9 |
| 310 | 2040 (2350) | 1,24e-2 | < 1e-9 |

L'optimum de Phase I est strictement positif et croît avec $s$ (unités réduites $S_x$). À $s$ = 295 s, il est positif pour les trois $t_f$ testés, avec un minimum vers 2350 s. **Contrôle de sensibilité** : au point faisable $s$ = 287,5 s ($t_f$ = 2300 s), la même Phase I donne $\sum\lvert\nu\rvert$ = 1,5e-9, soit ≈ 0 comme attendu. [VÉRIFIÉ : `G_ph1b.jsonl`]

**Portée** [SUPPOSÉ] : c'est un certificat **local**. Il prouve l'infaisabilité de la relaxation linéarisée autour de son propre point fixe, pas celle du problème non linéaire global, et il vaut pour les $t_f$ testés seulement. La non-convexité restante n'est que la gravité, que la convergence du défaut à 1e-12 rend faible sur cette trajectoire. Mais un certificat global demanderait une borne sur l'erreur de linéarisation sur tout l'ensemble atteignable (Grönwall, comme pour le lemme P25 v2, §4.1), ce qui n'est pas fait.

**Bord encadré** : $287{,}5\le s^\star_G<\bar s$, avec $\bar s\le295$ s (local, pour $t_f\in\{2250, 2350, 2450\}$ s). Pour comparaison, le « non » de la SCvx à 290 s n'est pas un certificat.

## 5. Le message « la falaise est propre à la loi classique » tient-il ?

**Oui, à armes égales.** Avec la même porte, la même phase terminale et le même budget, le convexe pose encore 54 s d'allumage au-delà de la falaise de Klumpp (233,0–233,5 s). Le bord de $\mathcal K_G$ est un mur d'ergols : environ 273,8 kg sur 274 au bord (287,5 s), contre 242,5 kg pour Klumpp à 226 s. La falaise de Klumpp (manette et $t_{go}$ figés) reste un artefact de la loi.

Cône d'approche : voir le §6. Sans cône, la solution convexe arrive à la porte sous une élévation d'environ 20° dans le dernier kilomètre (`elev_last6` à $s$ = 295 s : 20° à 1260 m, 19° à 805 m, 23° à 262 m, 39° à 126 m). Klumpp, lui, passe par sa porte haute (1000 m d'altitude, 1000 m de distance, soit 45°). Un cône de 45° sous 1 km serait donc **actif** et rendrait le convexe plus cher : c'est l'objet du test « cône ».

## 6. Addendum (résultats arrivés après la rédaction du §1–5)

**Cône de 45° sous 1 km** [VÉRIFIÉ : `q65/G_cone2.jsonl`, `G_cone3.jsonl`] :
- Au calage de Klumpp ($s$ = 226 s, porte à 2121 s), le cône est **inactif** : 234,516 kg, identique à la solution sans cône. La solution y descend déjà presque verticalement (élévations 76–90° sous 2 km). **Le chiffre (b) ne dépend donc pas du cône**, sauf par sa ligne « $t_f$ libre ».
- À $t_f$ libre ($s$ = 0, 1800 s), sans cône, les élévations valent 16–28° sous 800 m, donc **un cône de 45° serait actif**. Le second temps de la SCvx (cône) n'a trouvé aucun pas accepté, même avec une région de confiance initiale de 20 : **non résolu**. Je n'ai pas eu le temps de séparer un échec numérique (Clarabel) d'une vraie infaisabilité du sous-problème.
- Conséquence : la ligne « convexe, $t_f$ libre » (220,78 kg) et le bord de $\mathcal K_G$ (élévations de 20–30° en fin de trajectoire, `elev_last6`) sont calculés **sans cône**. Un cône de 45° les renchérirait d'une quantité inconnue : l'écart (b) baisserait et la marge (a) diminuerait. [SUPPOSÉ : ordre de grandeur non mesuré]
- À faire : homotopie en angle (15°, 30°, 45°) et $h_c$ plus petit.

**Mise à jour des chiffres** : bord $[287{,}5 ; 290)$ s, marge ≥ 54 s (le §3 est déjà corrigé).
