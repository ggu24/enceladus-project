# Feuille de route

*Réécrite le 10 nov. 2026 (journal : `journal/2026-11-10.md`). L'historique est dans les journaux.*

Sigles : LCvx (Lossless Convexification), SCvx (Successive Convexification), PTR (Penalized Trust Region), SDP (Semidefinite Programming, ici pour le covariance steering), LTI / LTV (Linear Time-Invariant / Time-Varying), CR3BP (Circular Restricted Three-Body Problem), NRHO (Near-Rectilinear Halo Orbit), STM (State Transition Matrix), MC (Monte Carlo), ZEM/ZEV (Zero-Effort-Miss / Zero-Effort-Velocity).

## Où on en est

| Brique | État | Où |
|---|---|---|
| Dynamique de descente dans le repère du site, conversions CR3BP ↔ site | fait | `simulation/descent.py` |
| Pas discrets LTI (LCvx) et LTV (SCvx, SDP) ; `constraint_params` accepte désormais des descentes > 6 h | fait (corrigé le 10 nov.) | `autonomy/steps.py` |
| LCvx Encelade rejoué dans la dynamique complète | exemple | `autonomy/lcvx_example.py` |
| SCvx impulsionnel de Tomohiro, validé sur Ryugu | fait | `autonomy/scvx/`, `autonomy/ryugu/` |
| **SCvx apoapse → repos au pôle Sud, CR3BP exact, $T_{\min} = 0$, 4 orbites de Boone** : converge, 221–243 kg, rejeu < 6 cm | [À CONSOLIDER] | `autonomy/apoapsis_scvx.py` |
| Vitesse au sol fixée par la constante de Jacobi (≈ 227 m/s NRHO/halo, 208 m/s butterfly) | script | `simulation/scripts/jacobi_ground_speed.py` |

## Ce qu'on sait depuis le 10 nov.

- Avec 500 N pour 3 t (T/W = 1,47 en gravité d'Encelade, plutôt **bas** : Apollo LM ≈ 1,8), un freinage dure ~25 min et parcourt 130–190 km. Il commence donc ~15 min **avant** le périapse ; partir *du* périapse est infaisable.
- Le coût est fixé par l'énergie de l'orbite (Jacobi), presque pas par le point de départ : l'apoapse coûte une désorbitation de 2–4 m/s et ~6 h de vol balistique de plus, et donne la marge de phasage.
- Le LCvx linéarisé au site n'est valable qu'à $d \lesssim$ 5–7 km du site (erreur de gravité < 0,1 % de $g_0$). Le freinage principal demande un SCvx (dynamique LTV le long de la trajectoire).
- Toute contrainte écrite dans le plan tangent du site (glide slope classique, $r_3 \ge 0$) est fausse pour une descente longue : il faut l'altitude sphérique linéarisée (conservative).

## Prochaines étapes, par priorité

1. **Libérer $t_c$ et $t_b$** (début et durée du freinage) par une dilatation du temps par phase (patron SeCO / CT-SCvx), ou au minimum un balayage fin. *Pourquoi* : aujourd'hui l'optimum dépend de la grille ; désaccord ouvert sur 10–40 kg à gagner (`QUESTIONS.md` Q4). C'est la condition pour parler d'« optimal » dans le papier.
2. **Glide slope sphérique + vitesse verticale terminale bornée**, puis revérifier le lossless avec ces contraintes d'état actives et l'altitude entre les nœuds (contraintes en temps continu). *Pourquoi* : l'approche actuelle est rasante (< 50 m du sol plusieurs minutes), irréaliste ; et c'est là que l'argument « sans perte » peut casser.
3. **Balayage du point de désorbitation le long de l'orbite** (apoapse → quelques min avant le périapse) pour les 4 orbites. *Pourquoi* : montrer que le coût est plat (Jacobi) est l'argument propre « pourquoi partir de l'apoapse ».
4. **Sourcer ENCORE** ($T_{\max}$, Isp, $m_0$, budget 274 kg) : papiers dans `PAPIERS_A_TROUVER.md`. *Pourquoi* : tout le dimensionnement en dépend ; la consigne « vérifier $T_{\max}$ » reste ouverte.
5. **Boucle fermée et MC** : re-résolution à horizon fuyant, dispersions d'état initial et de navigation. *Pourquoi* : 1 cm/s d'erreur à l'apoapse donne 528 m au début du freinage (STM, cond $3{,}7\cdot10^9$) ; la correction en vol balistique est indispensable, et c'est le terrain naturel du SDP (covariance steering) et du MPC à poids réglés par RL qui intéresse Aug.
6. **Référence non convexe** (IPOPT via CasADi) et lois classiques (ZEM/ZEV, E-guidance) après la même désorbitation.

## Publiable ou non, pour l'IAC 2027

- **Contribution défendable** : un seul problème SCvx/PTR, en CR3BP exact, depuis les orbites de Boone jusqu'au repos au pôle Sud, avec des heures de vol balistique et des minutes de freinage ; argument de Jacobi pour le choix du point de désorbitation ; comparaison des 4 orbites. Précédent à citer : Konstantinidis (2019, Encelade, G-FOLD à $g$ constant sur 1–1,5 km) et SeCO (multi-phase, Terre).
- **Ce qui ne passera pas** : « lossless avec $T_{\min} = 0$ » comme contribution (connu, Wang 2026) ; LCvx au site sur des centaines de km ; résultats sans boucle fermée ni référence.
- **Ce qui manque** : étapes 1, 2, 5, 6 ci-dessus, et les sources ENCORE.

## Recommandation de direction

Rester sur **un seul SCvx/PTR à dilatation par phase** (balistique / freinage / éventuellement terminal), pas sur un enchaînement désorbitation + LCvx terminal : le LCvx ne couvre que les derniers km. Le terrain « théorie sous incertitude » qu'aime Aug est la phase balistique de 6 h (sensibilité énorme) : covariance steering ou MPC robuste pour les corrections de trajectoire, avec le SCvx comme nominal.

## Notations ajoutées par la recherche quotidienne

Les notations de `docs/maree-saturne-modele-dynamique.md` font foi. Nouveaux symboles :

| Symbole | Signification | Introduit le |
|---|---|---|
| $t_c$ | instant de début du freinage (fin du vol balistique) | 2026-11-10 |
| $t_b$ | durée de la phase de freinage | 2026-11-10 |
| $t_{\text{lead}}$ | avance du début du freinage sur le périapse naturel ($t_c = t_p - t_{\text{lead}}$) | 2026-11-10 |
| $t_p$ | instant du périapse naturel de l'orbite | 2026-11-10 |
| $N_b$ | nombre d'intervalles de la phase de freinage | 2026-11-10 |
| $\bar z_k$ | $\ln m$ de la référence (itéré précédent), point de Taylor de la borne haute | 2026-11-10 |
| $z_{0,k}$ | profil de référence de Taylor du LCvx, borné par $\ln m_{\text{dry}}$ | 2026-11-10 |
| $\Delta$ | rayon de la trust region (SCvx) | 2026-11-10 |
| $\lambda$ | poids de la pénalité de virtual control | 2026-11-10 |
| $a_T = T/m$ | accélération de poussée | 2026-11-10 |
| $C$ | constante de Jacobi ($C = 2\Omega - v^2$, unités CR3BP) | 2026-11-10 |
| $\Omega$ | potentiel effectif du CR3BP | 2026-11-10 |
| $v_{\text{sol}}$ | vitesse synodique balistique au sol au pôle Sud | 2026-11-10 |
| $\Gamma$ | fonction de commutation du PMP ($\lVert p_v\rVert + \alpha p_z$) | 2026-11-10 |
| $p_r, p_v, p_z$ | adjoints (PMP) | 2026-11-10 |
| $s$, $\tau$ (à venir) | dilatation du temps et temps normalisé — **collision** : $s$ désigne déjà $\hat D\cdot\vec r$ dans la note, voir `QUESTIONS.md` Q2 | 2026-11-10 |
