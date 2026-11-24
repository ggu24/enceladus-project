# Notations du papier v0.4 — collisions restantes et choix (Théoricien, 24 nov. 2026, cycle 1)

Méthode : liste de tous les symboles en `$…$` du papier v0.3 (`2026-11-23/cycle4/reviewer/PAPIER_IAC_v0_3.md`, extraction `grep -o '\$[^$]*\$' | sort | uniq -c`) + symboles de mes §4 et §6 v4, confrontés à la note `docs/maree-saturne-modele-dynamique.md` (table l. 13–48, qui fait foi) et à la table de `ROADMAP.md` (l. 100–215) [VÉRIFIÉ : lecture des trois]. Les §4 et §6 de ce dossier appliquent déjà ces choix.

## 1. Collisions trouvées (dans v0.3 ou entre v0.3 et §4/§6)

| # | Symbole | Objets en conflit | Où | Gravité |
|---|---|---|---|---|
| 1 | $g_E=GM/R^2$ | dans la note, $M$ = Saturne, $m$ = Encelade : « $GM/R^2$ » est la gravité **de Saturne** à la distance $R$ ; et $g_0$ de la note (= $Gm/R^2$) heurte le $g_0$ de l'Isp (9,80665) | v0.3 l. 53 ; code `descent.py` l. 27 | **erreur de lettre** à corriger |
| 2 | $m$ | masse d'Encelade (note) / masse du lander (code, §4) | §4 éq. (1), §6 ($\omega_G$) | importante |
| 3 | $a$ | distance Saturne–Encelade (note) / toutes les accélérations du §9 ($a$, $a_{zc}$, $a_{\text{net}}$, $a_{\text{req}}$, $\bar a$) et $\bar a_k$ (§4, §6) | §4 éq. (2)–(3) | importante |
| 4 | $\mu$ | paramètre de masse du CR3BP (note) / marge libérée $\mu_j$ (ROADMAP, 15 nov.) | §4 éq. (3) et §6 | importante |
| 5 | $w$ | vitesse de descente $w=-v_z$ (§9) / commande $w=[u,\sigma]$ (code, `descent.py` l. 5) / demi-largeurs $w_r,w_v$ et poids $w_g$ | §9, §4 | importante |
| 6 | $N$, $D$ | dans la preuve de la Prop. 3 : $N=w^2-v_{\text{fb}}^2$, $D=h-h_{\text{fb}}$ / nombre d'intervalles $N$, $N_b$ ; vecteur Encelade→Saturne $\vec D$ (note) ; défauts $D_k$ (§6) | v0.3 l. 206 | moyenne |
| 7 | $\varepsilon$ | Prop. 3 (iii) : fraction non réalisée de la commande / rapport marée-gravité (note) / budget de risque | v0.3 l. 204 | moyenne |
| 8 | $H_G$ | « 2 m » sous lesquels le filet descend quoi qu'il arrive / indice $G$ = porte (50 m) dans $x_G$, $r_G$, $v_G$ | v0.3 l. 195 | moyenne (lecteur : « G = gate ») |
| 9 | $\Gamma$ | débit tenu $m\sigma$ (code `Gamma`) / fonction de commutation du PMP | §4 (corrigé) | corrigé en $\Psi_k$ |
| 10 | $L$ | unité de longueur du code / latence (P25 v2) / opérateur $L_j$ (lemme v2) / $L_H$ | §6 latence | corrigé en $L_c$ |
| 11 | $\Delta$ | rayon de trust region / écarts $\Delta r$, $\Delta v$, $\Delta x$, $\Delta u$ | §4, §6 | faible : $\Delta$ seul = rayon, $\Delta$ + objet = écart (à dire une fois) |
| 12 | µg | « 100 µg » : $g$ = 9,80665 m/s² ($g_\oplus$), pas $g_E$ | v0.3 l. 37, 144 | faible, préciser |
| 13 | $C$ | rotation site → synodique / constante de Jacobi (ROADMAP) | §4 ; §2 si Jacobi y entre | faible si Jacobi absente |
| 14 | $P$ | covariance EKF / projecteur horizontal | §4 (corrigé : projecteur écrit $I-\hat e_3\hat e_3^\top$) | corrigé |
| 15 | numérotation | « Lemma 1 » du filet (§9) / test de faisabilité (§6, avant lui) ; « prop. 3 » du lemme v2 / « Proposition 3 » du filet | §6, §9 | corrigé (§6 : Lemma 1, Prop. 1–2, Cor. 1 ; §9 : **Lemma 2**, Prop. 3) |

**Collisions de la table ROADMAP vérifiées absentes du papier** (aucune occurrence dans v0.3 ni dans §4/§6 v4) : $s$ (dilatation / $\hat D\cdot\vec r$ / décalage d'allumage), $\tau$ (temps normalisé, journaux des 11, 12, 14, $\tau_k$), $J$ (impulsion / coût), $k$ facteur de marée et pente de blow-down ($\kappa_b$), $R$ bruit de mesure ($R_y$), $\lambda_B$, $\lambda_b$, $\lambda_{\text{risk}}$, $\rho_E$, $\theta$, $\Phi_{\mathcal N}$, $\Phi_{\text{cov}}$, $D_s$, $\kappa$ de Frey [VÉRIFIÉ : grep sur v0.3 et sur les deux fichiers de ce dossier]. **Règle pour la suite** : le §4 *Navigation* (EKF) devra écrire $R_y$ pour la covariance de mesure, et le §2 $C_J$ pour la constante de Jacobi s'il la cite.

## 2. Notation choisie pour le papier (table à mettre en annexe ou en tête du §4)

| Symbol | Meaning | Remplace / note |
|---|---|---|
| $M_S$, $m_E$, $\mu$ | masses of Saturn and Enceladus, CR3BP mass parameter | note : $M$, $m$ ; $m$ réservé au lander |
| $a_{\text{SE}}$, $n$, $R$ | Saturn–Enceladus distance, mean motion, radius of Enceladus | note : $a$ ; $a$ réservé aux accélérations |
| $g_E=Gm_E/R^2$ | surface gravity of Enceladus, 0.1135 m/s² | v0.3 « $GM/R^2$ » ; note $g_0$ |
| $g_\oplus$ | standard gravity (Isp, µg) | code `G0` |
| $g$ | local gravity magnitude in the 1-D net analysis (§9) | inchangé |
| $(\xi,\eta,\zeta)$, $(x,y,z)$ | Enceladus-centred synodic axes, barycentric CR3BP coordinates | note |
| $C$, $\vec R_S$, $\hat e_{1,2,3}$ | site-to-synodic rotation, site position, site axes | `descent.py` |
| $\vec D$, $\vec\omega$ | Enceladus→Saturn vector, frame rotation | note |
| $x=[\vec r,\vec v,z]$, $z=\ln m$ | state in the site frame | `descent.py` l. 4 |
| $(\vec u,\sigma)$ | thrust acceleration and its slack, $\lVert\vec u\rVert\le\sigma$ | code `w` : **pas de lettre $w$ pour la commande** |
| $\Psi_k=m_k\sigma_k$ | held mass-flow variable | code `Gamma` (ROADMAP) |
| $\alpha=1/(I_{sp}g_\oplus)$ | mass-flow constant | `descent.py` l. 41 |
| $T$, $T_{\max}$ | thrust, maximum thrust | — |
| $\bar z_k$, $\bar a_k=T_{\max}e^{-\bar z_k}$ | reference $\ln m$, maximum thrust acceleration at the reference | ROADMAP |
| $\nu_k$, $\bar\nu$, $\lambda$ | virtual control, release threshold ($10^{-3}$), its weight ($10^3$) | ROADMAP |
| $S_x$ | state scaling | code |
| $\Delta$, $\Delta_j$, $\Delta_0$, $\kappa$ | trust-region radius, at replan $j$, floor, innovation gain | ROADMAP |
| $\rho$ | actual/predicted decrease ratio | ROADMAP ($\rho_E$ absent) |
| $\varsigma_k$ | relaxation slack $(\sigma_k-\lVert\vec u_k\rVert)/\bar a_k$ | nouveau (code `relax_gap`) |
| $\mathcal R$, $j$, $j'$, $j^+$, $\mathcal P_j$ | replan nodes, current/previous/next replan, convex subproblem | P25 v2 |
| $t_c$, $t_p$, $t_{\text{lead}}$, $t_b$, $N_b$, $h_p$ | ignition, periapsis time, lead, braking duration, intervals, periapsis altitude | ROADMAP |
| $x_G$, $w_r$, $w_v$, $w_g$, $v_G$ | gate state, box half-widths, $\ell_1$ weight, gate descent speed | ROADMAP ; $w$ seulement indicé |
| $h_{\text{floor}}$ | altitude floor (40 m) | nouveau ; code `HFLOOR` |
| $k_v$, $k_p$ | terminal velocity and position gains | ROADMAP |
| $\delta$, $\hat\delta$ | thrust deficit, its estimate | ROADMAP |
| $\beta_j$, $\beta^\star$ | reserve at replan $j$, allocated profile | ROADMAP |
| $f_j$ | planning fraction of $T_{\max}$, $\min(1-\beta_j,1-\hat\delta_j)$ | P25 v2 (code `TF`) |
| $\varphi$, $\varphi_r$ | fraction used by the reference / by the released plan's tail | nouveau (§6) |
| $\eta_j$ | thrust-acceleration margin released at replan $j$ | **remplace $\mu_j$** (collision CR3BP) |
| $\delta x_j$, $\delta x_j^{\text{eff}}$, $D_k$ | navigation jump, effective jump, reference defects | ROADMAP |
| $T_j$, $\omega_G$, $m_j(\cdot)$, $F_j$ | remaining horizon, gravity-gradient bound, minimal correction, feasibility probability | ROADMAP |
| $L_c$ | replanning latency | remplace $L$ de P25 v2 |
| (C) | release condition (§6) | — |
| $w=-v_z$ | descent rate (§9 only) | v0.3 ; seul $w$ non indicé du papier |
| $h_0$, $w_0$, $v_{\text{td}}$ | net start altitude and descent rate, touchdown speed limit | v0.3 |
| $a_{zc}$, $a_{\text{net}}$, $a_{\text{phys}}$, $\underline a_{\text{phys}}$, $\bar a_{\text{up}}$, $a_{\text{req}}$, $\bar a$ | net accelerations (§9) | v0.3 ; $\bar a$ seul (Prop. 3) vs $\bar a_k$ (§4) : indice obligatoire, garder |
| $k_{\text{fb}}$, $h_{\text{fb}}$, $v_{\text{fb}}$ | modified-net parameters | v0.3 |
| $\mathcal E=w^2-v_{\text{fb}}^2$, $\mathcal H=h-h_{\text{fb}}$ | auxiliaries of the Prop. 3 proof | **remplacent $N$, $D$** |
| $\epsilon_a$ | unrealised fraction of the net command, Prop. 3 (iii) | **remplace $\varepsilon$** |
| $h_s$, $h_{\text{lock}}$ | stopping altitude of the net, altitude below which the net descends regardless (2 m) | **$h_{\text{lock}}$ remplace $H_G$** |
| $\underline p_{90}$, $H_{\text{stop}}$ | CP lower bound, hard-stop time | v0.3 |

## 3. Modifications à faire dans le texte v0.3 (pour le Reviewer)

1. l. 53 : « $g_E = GM/R^2 = 0.1135$ m/s² » → « $g_E = Gm_E/R^2 = 0.1135$ m/s² ».
2. l. 37, 144 : « 100 µg » → « 100 µg (g = 9.80665 m/s²) » au premier emploi.
3. l. 184–188 : « Lemma 1 » → « Lemma 2 » (et toutes les références « Lemma 1 » du §9, l. 196, 203, 206).
4. l. 195–196 : $H_G$ → $h_{\text{lock}}$.
5. l. 204 : $\varepsilon$ → $\epsilon_a$ (deux occurrences, (iii) et la preuve).
6. l. 206 : $N=w^2-v_{\text{fb}}^2$, $D=h-h_{\text{fb}}$, $\dot N$, $\dot D$, $D\to0$ → $\mathcal E$, $\mathcal H$.
7. l. 53 : « 150 N minimum thrust » : préciser qu'il n'est pas imposé par le planificateur des campagnes (voir `S4_GUIDANCE_FORMULATION.md`, note 3).

## 4. Manque n° 17 tranché (condition (S))

**Décision :** citer **24/25 avec $a_{\text{net}}$** comme seul chiffre du texte, parce que $a_{\text{net}}$ est la décélération effectivement réalisée (mesurée égale à la prédiction sur 5006, 5089, 5053), alors que le 25/25 avec $a_{zc}$ est juste pour une mauvaise raison (il classe 5006 dans le canal horizontal alors qu'il échoue en vitesse verticale) ; le 25/25 à $a_{zc}$ passe en commentaire source, et la Remarque (a) est étiquetée *exploratory*. <!-- src: 2026-11-23/cycle3/theoricien/NOTE_THEORICIEN_C3.md l. 49–50 (tableau : 25/25 a_zc avec 5006 mal classé ; 24/25 a_net, exception 5053, canal vertical 25/25), l. 57, l. 60 (décélération réalisée = a_zc − δ(g + a_zc) pour δ > 0 : 5006 0,0385 / 0,0385, 5089 0,0371 / 0,0371, 5053 0,0373 / 0,0373) [VÉRIFIÉ : lecture] -->

Phrase proposée pour v0.3 l. 196 (remplace « condition (S) classifies 42 of the 43 earlier activations and 24 of the 25 pilot activations (with $a_{zc}$ instead of $a_{\text{net}}$: 25 of 25) ») :
> « condition (S) classifies 42 of the 43 earlier activations and 24 of the 25 pilot activations; the exception (seed 5053) did not stop but drifted onto the site and touched down at about 1 m/s. »
<!-- src: NOTE_THEORICIEN_C3.md l. 50, 55 (5053 : contact à w ≈ 0,9–1,0 m/s, busy = 0 dès 76,5 s, r̂_h = 13 m) ; 42/43 dans les deux cas (exceptions 3187 / 3176) : l. 51–52 [REPRIS de v0.3 l. 196] -->
Et supprimer la note FR de v0.3 l. 198.
