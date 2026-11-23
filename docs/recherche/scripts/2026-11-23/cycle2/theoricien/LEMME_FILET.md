# Lemme du filet (arrêt vertical), ce que garantit `fbv`, borne d'ergols, et tableau des antériorités — Théoricien, 23 nov. 2026, cycle 2

Code lu : `docs/recherche/scripts/2026-11-23/cycle1/experimentateur/code/mc_final_vert2.py` (copie patchée avec `fbv`) ; les numéros de ligne ci-dessous sont ceux de **ce** fichier (l'appel du filet y est l. 491, contre l. 477 dans la copie du pilote du 21).
Scripts de vérification (même dossier que ce fichier) : `filet1d_fbv.py` → `filet1d_fbv_sortie.txt` ; `verif_identite.py` → `verif_identite_sortie.txt`.
Notations du ROADMAP réutilisées : $T_{\max}$, $g$, $\delta$, $\beta_j$, $\beta^\star$, $\nu$, $\hat\delta$, $a_{zc}$, $a_{\text{net}}$, $k_v$, $v_{dz}(h)$, $v_{\text{td}}$, $v^\star(h)$, $V_G$ (porte). Nouveaux symboles : §6.

## 0. La loi, telle que codée (citations)

- Paramètres : `terminal_pv(..., kv=0.3, ..., desc=False, ad=0.05, azc=0.04)` (l. 227) ; appelé avec `retarget=True, desc=True, tmax=700` par le filet `fb38=5` (l. 491). Options `fbv`, `fbvk=1.5`, `fbv0=1.0`, `fbvh=20` (l. 202).
- « Occupé » (`busy`) tant que la distance horizontale au site visé dépasse 20 m ou que l'écart de vitesse horizontale à la consigne dépasse 0,2 m/s (l. 238). Consigne horizontale $\min(k_{\text{pos}}r_h,\sqrt{2a_dr_h},10)$ m/s vers le site, $k_{\text{pos}}$ = 0,01 s⁻¹, $a_d$ = 0,05 m/s² (l. 237).
- Consigne de descente : $v_{dz}(h)=\mathrm{clip}((h-40)/40,0,2)$ m/s si occupé et $h\ge2$ m, sinon $V_G$ = 1 m/s (l. 234, 240).
- Commande proportionnelle $a_s=k_v(\ldots)$ (l. 242) ; composante verticale nette écrêtée à $[-a_{zc},\,\bar a]$ autour de la gravité estimée (l. 250), avec $\bar a=a_{zc}$ si `fbv=0`, et sinon (l. 247–249)
  $$\bar a=\max\bigl(a_{zc},\;k_{\text{fb}}\,a_{\text{req}}\bigr),\qquad a_{\text{req}}=\frac{\hat v_z^2-v_{\text{fb}}^2}{2\max(\hat h-h_{\text{fb}},1)}\quad\text{si }\lvert\hat v_z\rvert>v_{\text{fb}} ,$$
  calculé sur l'état **estimé** ($\hat x=x+e_b$, l. 232, 248).
- **Priorité verticale** : $u_z$ est écrêté à $u_{\max}=T_{\max}/m$, puis l'horizontale reçoit au plus $\sqrt{u_{\max}^2-u_z^2}$ (l. 252–253). Plancher de poussée $T_{\min}$ ensuite (l. 255).
- Critère de succès : posé, $h_{\min}>0$, $\lvert v_z\rvert\le$ 1,5 m/s, $v_h\le$ 0,5 m/s, $r_h<$ 100 m, ergols ≤ 274 kg (l. 496).

Le canal vertical est donc, en notant $w=-v_z>0$ la vitesse de descente et en négligeant l'erreur d'estime :
$$\dot h=-w,\qquad \dot w=-a,\qquad a=(1-\delta)\min\bigl(g+a_c,\,u_{\max}\bigr)-g,\qquad a_c=\mathrm{clip}\bigl(k_v(w-v_{dz}(h)),\,-a_{zc},\,\bar a\bigr).$$
On note $a_{\text{phys}}=(1-\delta)u_{\max}-g$ l'autorité verticale nette physique (≈ 0,066 m/s² à 500 N, $m\approx$ 2784 kg, $\delta=0$ ; 0,062 à $\delta$ = +2 %) [VÉRIFIÉ : `ana_fbv_sortie.txt`, « plafond net (T_max vertical) med 0.0661 »].

## 1. Énoncés (anglais, pour le papier)

> **Setting.** During the safety net, the vertical channel obeys $\dot h=-w$, $\dot w=-a$, where $w=-v_z$ is the descent rate and $a$ the realised net upward acceleration. The commanded net acceleration is a saturated proportional law $a_c=\mathrm{clip}(k_v(w-v_{dz}(h)),-a_{zc},\bar a)$ with a descent-rate set-point $v_{dz}(h)\le 2$ m/s, vertical priority, and $a=(1-\delta)\min(g+a_c,u_{\max})-g$. Let $a_{\text{phys}}=(1-\delta)u_{\max}-g$.
>
> **Lemma 1 (necessary condition, any law).** If $a(t)\le\bar a_{\text{up}}$ on the net arc, a touchdown with $w_{\text{td}}\le v_{\text{td}}$ from $(h_0,w_0)$ requires
> $$w_0^2\le v_{\text{td}}^2+2\,\bar a_{\text{up}}\,h_0 .$$
> In particular no law can do better than $\bar a_{\text{up}}=a_{\text{phys}}$, and the fixed-cap net cannot do better than $\bar a_{\text{up}}=a_{\text{net}}=\min\bigl(a_{zc}-\delta(g+a_{zc}),\,a_{\text{phys}}\bigr)$.
>
> *Proof.* While $w>0$, $\mathrm d(w^2)/\mathrm dh=2w\dot w/\dot h=2w(-a)/(-w)=2a\le2\bar a_{\text{up}}$, so $w_{\text{td}}^2\ge w_0^2-2\bar a_{\text{up}}h_0$. $\square$
>
> **Lemma 2 (sufficiency, fixed cap, up to the boundary layer).** Let $\bar a=a_{zc}$. While $w>v_{dz}(h)+a_{\text{net}}/k_v$, the command is saturated and $w^2=w_0^2-2a_{\text{net}}(h_0-h)$ exactly. Hence if $w_0^2\le v_{\text{td}}^2+2a_{\text{net}}h_0$, either the arc reaches the ground saturated with $w_{\text{td}}\le v_{\text{td}}$, or it enters the boundary layer $w\le v_{dz}(h)+a_{\text{net}}/k_v$; inside it, under the tracking assumption $\lvert\dot v_{dz}\rvert\le a_{\text{net}}$, touchdown occurs at $w_{\text{td}}\le V_G+a_{\text{net}}/k_v$ (= 1.13 m/s $<v_{\text{td}}$). The condition of Lemma 1 is thus necessary and sufficient up to a tolerance $a_{\text{net}}/k_v$ (0.13 m/s).
>
> **Proposition 3 (required-deceleration cap, `fbv`).** Let $\bar a=\max(a_{zc},k_{\text{fb}}a_{\text{req}})$ with $a_{\text{req}}=(w^2-v_{\text{fb}}^2)/(2(h-h_{\text{fb}}))$ and $k_{\text{fb}}\ge1$. Along any trajectory with $h>h_{\text{fb}}$,
> $$\dot a_{\text{req}}=\frac{w}{h-h_{\text{fb}}}\,\bigl(a_{\text{req}}-a\bigr).\tag{$\ast$}$$
> (i) *Sufficiency.* If the command is saturated and $a_{\text{req}}(0)\le\underline a_{\text{phys}}$ (the smallest $a_{\text{phys}}$ on the arc), then $a\ge a_{\text{req}}$ for all $t$, $a_{\text{req}}$ is non-increasing, and $w$ reaches $v_{\text{fb}}$ at an altitude $\ge h_{\text{fb}}$. If moreover $k_{\text{fb}}a_{\text{req}}\le a_{\text{phys}}$ and $k_{\text{fb}}a_{\text{req}}\ge a_{zc}$, then $a_{\text{req}}(t)=a_{\text{req}}(0)\,\bigl((h-h_{\text{fb}})/(h_0-h_{\text{fb}})\bigr)^{k_{\text{fb}}-1}$.
> (ii) *Completeness.* If $a_{\text{req}}(0)>a_{\text{phys}}$, then $\bar a\ge a_{\text{phys}}$, the law brakes at full vertical authority, and by $(\ast)$ $a_{\text{req}}$ keeps increasing, so it stays at full authority: this is the time-optimal vertical braking. Hence, up to the boundary layer $\bar a/k_v$, **the `fbv` net achieves $w_{\text{td}}\le v_{\text{td}}$ if and only if $w_0^2\le v_{\text{td}}^2+2a_{\text{phys}}h_0$**, i.e. it attains the bound of Lemma 1 for every law.
> (iii) *Robustness margin.* If the realised deceleration is only $a\ge(1-\varepsilon)\bar a$ (thrust deficit, error in the estimated $\hat h,\hat w,\hat g$), (i) still holds provided $\varepsilon\le1-1/k_{\text{fb}}$, i.e. $\varepsilon\le1/3$ for $k_{\text{fb}}=1.5$. With $k_{\text{fb}}=1$ the stopping arc is exactly marginal ($a_{\text{req}}$ constant).
>
> *Proof.* Write $a_{\text{req}}=N/(2D)$, $N=w^2-v_{\text{fb}}^2$, $D=h-h_{\text{fb}}$; then $\dot N=-2wa$, $\dot D=-w$, and $\dot a_{\text{req}}=(\dot ND-N\dot D)/(2D^2)=(w/D)(a_{\text{req}}-a)$. (i) Saturation gives $a=\min(\bar a,a_{\text{phys}})\ge\min(a_{\text{req}},a_{\text{phys}})$ since $k_{\text{fb}}\ge1$; if $a_{\text{req}}\le a_{\text{phys}}$ then $a\ge a_{\text{req}}$, so $\dot a_{\text{req}}\le0$ and $a_{\text{req}}\le a_{\text{req}}(0)\le\underline a_{\text{phys}}$ is preserved. If $D\to0$ with $w>v_{\text{fb}}$, $a_{\text{req}}\to\infty$: contradiction. With $a=k_{\text{fb}}a_{\text{req}}$, $\mathrm da_{\text{req}}/\mathrm dD=(k_{\text{fb}}-1)a_{\text{req}}/D$. (ii) If $a_{\text{req}}>a_{\text{phys}}$ then $k_{\text{fb}}a_{\text{req}}>a_{\text{phys}}$ so $a=a_{\text{phys}}$ and $\dot a_{\text{req}}>0$. Below $h_{\text{fb}}+1$ the code uses $\max(h-h_{\text{fb}},1)=1$, so $\bar a\ge a_{\text{phys}}$ there too. Full-authority braking is optimal by Lemma 1. (iii) Replace $a\ge\min(\bar a,a_{\text{phys}})$ by $a\ge(1-\varepsilon)k_{\text{fb}}a_{\text{req}}\ge a_{\text{req}}$. $\square$

**Remark (what `fbv` does not guarantee).** (a) *Horizontal authority.* With vertical priority, the horizontal channel receives $\sqrt{u_{\max}^2-(g+a)^2}$: 0.093 m/s² at $a=a_{zc}$, 0.074 at 0.05, 0.046 at 0.06 and 0 at $a_{\text{phys}}$. With $k_{\text{fb}}=1.5$, any state with $a_{\text{req}}\ge a_{\text{phys}}/1.5\approx0.044$ m/s² is braked with **zero** horizontal authority, so $v_h$ is frozen during the braking and the vehicle drifts by $\approx v_{h,0}t_b$. (b) *Propellant and time*: no bound from the law itself (Proposition 4). (c) *Stopping altitude.* The stop is aimed at $h_{\text{fb}}=20$ m, below the 40 m hover set-point; the hover then holds whatever altitude it reaches (set-point $v_{dz}=0$ below 40 m while busy). (d) *Position*: $r_h$ is with respect to the mapped site; a map bias passes through unchanged.

> **Proposition 4 (propellant of the net).** Let $c_e=I_{sp}g_0$, $m_0$ the mass at trigger, $t_{\text{term}}$ the net duration and $V_h=\int\lVert u_h\rVert\,\mathrm dt$ the horizontal velocity budget. Then
> $$\frac{m_{\text{td}}}{c_e}\Bigl(g\,t_{\text{term}}+w_0-w_{\text{td}}\Bigr)\;\le\;\Delta m_{\text{net}}\;\le\;\frac{m_0}{c_e}\Bigl(g\,t_{\text{term}}+w_0-w_{\text{td}}+V_h\Bigr).$$
> The gravity term dominates: $m_0g/c_e\approx0.087$ kg/s (hover), against $T_{\max}/c_e=0.138$ kg/s at full thrust. The vertical braking itself costs at most $(m_0/c_e)w_0\approx5$ kg; the rest is hover time. The budget is kept iff $t_{\text{term}}\lesssim t_b+\bigl(274-m_{\text{trig}}-\dot m_{\max}t_b\bigr)/\dot m_{\text{hov}}$, i.e. ≈ 680 s for $m_{\text{trig}}$ = 205 kg, with the measured average hover rate $\dot m_{\text{hov}}\approx$ 0.096 kg/s (horizontal thrust included).
>
> *Proof.* $\Delta m=\int\lVert T\rVert/c_e$, $\lVert u\rVert\le u_z+\lVert u_h\rVert$ and $\lVert u\rVert\ge u_z$; $\int u_z\,\mathrm dt=\int(g+a)\,\mathrm dt=g\,t_{\text{term}}+w_0-w_{\text{td}}$ (true dynamics, $u_z>0$). $\square$

**Corollary (surcharge of `fbv` on a net that both laws recover).** The time of the net is roughly $t_{\text{term}}\approx t_b+t_{\text{can}}+\tau_r\ln(r_1/r_{\text{busy}})+h_d/V_G$, with $\tau_r=1/k_{\text{pos}}$ = 100 s, $r_{\text{busy}}$ = 20 m and $r_1$ the distance to the site once $v_h$ is cancelled. The fixed-cap net cancels $v_h$ during braking and drifts by $\approx v_{h,0}^2/(2a_h)$; `fbv` drifts by up to $\approx v_{h,0}t_b$. Hence
$$\Delta m_{\text{fbv}}-\Delta m_{\text{orig}}\;\lesssim\;\frac{m_0g}{c_e}\,\tau_r\ln\frac{2a_ht_b}{v_{h,0}}\;\approx\;0.087\times100\times\ln\frac{2\cdot0.093\cdot90}{6}\;\approx\;9\ \text{kg}.$$
[model; observed +4.8 kg (3219) and +7.4 kg (3166)]

## 2. Vérifications (notes françaises)

1. **Identité $(\ast)$ et solution en puissance** [VÉRIFIÉ : `verif_identite_sortie.txt`, dérivée numérique à 6·10⁻¹¹ près sur 200 états ; intégration RK4 à 10⁻¹² près pour $k_{\text{fb}}$ = 1 ; 1,5 ; 2]. Avec $k_{\text{fb}}$ = 1,5 depuis l'état de 3214 (370 m, 6,5 m/s), $w$ = 1,2 m/s est atteint à 37 m ; avec $k_{\text{fb}}$ = 1, à 24 m (arc marginal).
2. **Complétude (ii) sur le canal 1-D de la loi codée** (consigne $v_{dz}$, couche limite, $\delta$) : la plus grande vitesse rattrapée par `fbv` coïncide avec la borne physique de Lemma 1 à **0,01 m/s près** pour $h_0$ = 150–600 m, à $\delta$ = 0 et $\delta$ = +2 % (ex. 370 m : 7,15 contre 7,15 m/s ; 6,96 contre 6,96 à +2 %) ; la loi d'origine coïncide avec sa borne à $a_{\text{net}}$ (5,64 m/s à 370 m) [VÉRIFIÉ : `filet1d_fbv_sortie.txt`]. La tolérance $a/k_v$ ne coûte donc rien en pratique sur ces états.
3. **Hypothèse de suivi du Lemma 2** : sur 40–120 m, $\lvert\dot v_{dz}\rvert=w/40$ atteint 0,053 m/s² > $a_{zc}$ : l'hypothèse n'est pas tenue à la lettre, mais le jouet montre que l'effet est sous 0,01 m/s [VÉRIFIÉ : point 2 ; SUPPOSÉ : vrai aussi en 3-DoF, soutenu par 42/43 filets classés par la marge, `cycle1/experimentateur/marge_azc_sortie.txt`].
4. **Rejeux** : sur 3214, `fbv` sature à $a_{\text{phys}}$ (fraction utilisée 1,00, $u_z/u_{\max}$ = 1,000), $v_h$ reste à 6,03 m/s jusqu'à 200 m — c'est la Remarque (a) ; sur les rejeux à $a_{\text{req}}$ plus faible (3187, 3219), la fraction tombe à 0,62–0,65 [VÉRIFIÉ : `cycle1/experimentateur/ana_fbv_sortie.txt`].
5. **Borne d'ergols, contrôle sur 3214 (écart levé à 03:17)** : `fuel_brk` = `ld.m0 - exp(xt[6])` à la sortie de la boucle de freinage, c.-à-d. au déclenchement du filet (`2026-11-21/cycle4/pilote/code/mc_final_vert2.py` l. 465 ; `break` dès `TRIG` l. 458), et `fuel` = même formule au contact (l. 480), avec `m0` = 3000 kg (`simulation/descent.py` l. 34) : **les deux incluent déjà les 5,44 kg de désorbitation**. Mon erreur : je les retranchais une seconde fois. Coût vrai du filet de 3214 : 254,60 − 204,97 = **49,6 kg** en 478,8 s. Bornes de la Prop. 4 : basse 45,8 kg ($m_{	ext{td}}$ = 2745 kg), haute ≥ 51,3 kg ($m_0$ = 2795 kg, $V_h\ge v_{h,0}$ = 6,03 m/s) : **la mesure est entre les deux** [VÉRIFIÉ : lecture du code et calcul]. Débit moyen du stationnaire (horizontale comprise) : (49,6 − 11,9)/393 = 0,096 kg/s. Coûts corrigés des 9 rejeux `fbv` : 36,0–55,9 kg (3187 : 36,0 ; 3222 : 55,9 ; 3277 : 55,7).
6. **Modèle de durée** (corollaire) : 3219 sans `fbv` : annulation ≈ 77 s, dérive ≈ 278 m, $t_{\text{term}}$ prédit ≈ 370 s, observé 372,0 s ; 3214 avec `fbv` : prédit ≈ 480–504 s, observé 478,8 s [VÉRIFIÉ : calcul à la main sur les jsonl ; modèle grossier, direction de $r_0$ ignorée]. Il surestime de 3–4 kg les ergols de 3214 et 3222.
7. **Prédiction post hoc (graine vue, à tester si l'on veut)** : 1513 (chaîne P3 du 21 ; $r_h$ = 921 m au déclenchement, 215,2 kg déjà consommés) serait **à la limite** du budget avec `fbv` (modèle à 0,096 kg/s, recalé de −2,4 kg sur 3214 : ≈ 274 kg) ; 1148 (L2, 593 m, 208,6 kg) resterait à ≈ 265 kg. (Version de 03:11 : 220,6 kg et 273–277 kg, faux par double comptage de la désorbitation.) Le risque d'ergols du filet relevé est donc un risque de **filets déclenchés loin du site**, pas de filets rapides.

**Réponse courte à la question posée.** Oui : si $a_{\text{req}}\le T_{\max}/m-g$ au déclenchement (plus précisément $\le(1-\delta)T_{\max}/m-g$ sur tout l'arc), $\max(a_{zc},1{,}5\,a_{\text{req}})$ arrête la descente avant $h_{\text{fb}}$ (Prop. 3 (i)), avec une marge de 33 % sur la décélération réalisée (iii) ; et si $a_{\text{req}}$ dépasse l'autorité, la loi freine à fond, ce qu'aucune loi ne bat (ii). Le facteur 1,5 n'ajoute pas d'autorité : il achète de la robustesse et avance l'arrêt (37 m au lieu de 24 m sur 3214), **au prix de l'autorité horizontale**, nulle dès que $a_{\text{req}}\ge$ 0,044 m/s². Le coût en ergols est presque entièrement du stationnaire ($\approx$ 0,087 kg/s) ; le surcoût de `fbv` sur un filet que les deux lois rattrapent est borné par ≈ 9 kg (modèle) ; le vrai risque est la durée de rattrapage horizontal, qui croît comme $\tau_r\ln r_1$.

## 3. Tableau pour le §2 du papier : quoi est relâché, quand, quelle garantie

| | **A‴ (ce papier)** | **Ménou, Bourgeois & Petit 2022** | **Blackmore, Açıkmeşe & Scharf 2010** | **Açıkmeşe, Carson & Bayard 2011** |
|---|---|---|---|---|
| Problème | descente propulsée 3-DoF, SCvx replanifié + EKF, CR3BP Saturne–Encelade | guidage d'un étage réutilisable par QP en ligne | descente propulsée Mars, LCvx (SOCP) | MPC robuste pour systèmes « incrementally conic » (cité pour les *control margins*) |
| Ce qui est gardé en réserve a priori | **fraction de poussée $\beta_j$** dans chaque plan nominal, profil $\beta^\star$ décroissant (allocation à budget fixe) | marge sur les **paramètres** (éq. 11), jamais libérée | rien (un seul plan) | **marges de commande fixes** (resserrement des contraintes) [SUPPOSÉ : papier non lu ; d'après Ridderhof, thèse §1.1.1 p. 6, réf. [34]] |
| Ce qui est relâché | la réserve de poussée $\beta_j$ (`nurel`) : l'autorité rendue au plan | site $\Delta z_f$ et incidence $\Delta\alpha_{\max}$ en norme $\ell_1$ (cascade de LP lexicographiques) ; **débit moteur non négociable** | la **cible** (repli « minimum landing error ») | rien en ligne [SUPPOSÉ] |
| Quand | si le contrôle virtuel du SCvx $\nu>10^{-3}$ (détection d'infaisabilité) à la replanification $j$ | si la pénalité optimale $P^\star>0$ (QP infaisable) | si la cible est inatteignable (premier SOCP infaisable) | jamais : la marge est permanente [SUPPOSÉ] |
| Garantie | faisabilité de $\mathcal P_{j+1}$ sous sauts d'estimé et déficit bornés (P25, certificat $m_j$) ; filet relevé : arrêt vertical ssi physiquement possible (Prop. 3) ; mesuré par MC pré-enregistré | aucune faisabilité récursive ; cas « premier LP infaisable » non traité (Rem. 8) | optimalité du repli (deux SOCP, LCvx) ; pas de boucle fermée | faisabilité récursive et stabilité robuste [SUPPOSÉ : propriétés usuelles du MPC robuste à contraintes resserrées ; à vérifier à la lecture] |
| Source | `P25_SECTION_v3.md`, `QUESTIONS.md` Q101 | journal du 23, §3 (menou2022aas, menou2022rb, lus en entier via WebFetch) | `blackmore2011tb` (Tech Brief NPO-46647, lu) ; JGCD 2010 complet non lu | **non lu** ; seule source : NOTES_RIDDERHOF.md l. 162–163 et 201 |

**Phrase anglaise proposée (§2)** :
> *Prior art differs in what is withheld and what is released. Blackmore et al. relax the target when it is unreachable; Ménou et al. negotiate mission parameters while thrust is never negotiated; robust MPC (Açıkmeşe et al. 2011, as cited by Ridderhof) keeps fixed control margins that are never released [to be checked against the paper]. Chain A‴ withholds a decreasing thrust reserve from every replan and releases it only when the SCvx virtual control flags infeasibility; the terminal safety net is the only component whose stopping property we prove separately (Lemma 1, Proposition 3).*

Note française : la colonne Açıkmeşe 2011 est entièrement [SUPPOSÉ] tant que le papier n'est pas lu (rang 2 de `MANQUES_ENVOI_v1_6.md`) ; ne pas l'envoyer en l'état.

## 4. Où cela va dans le papier
- §3 (méthode) : une phrase sur la loi du filet et $a_{zc}$ (factuelle) ; Lemma 1 en encadré.
- §9 (discussion) : Prop. 3 et la Remarque, **post hoc**, avec le résultat du pilote pré-enregistré si H3 tient ; Prop. 4 : publiable comme borne (écart levé, §2 point 5).

## 5. Ce qui n'a pas marché
- `sympy` absent : identité vérifiée numériquement seulement.
- Version de 03:11 : écart de 1,6 kg sur la Prop. 4, dû à mon double comptage de la désorbitation (levé, §2 point 5).

## 6. Nouveaux symboles (à ajouter au ROADMAP)

| Symbole | Sens |
|---|---|
| $w$ | vitesse de descente $-v_z>0$ (local au lemme ; évite $s$, en collision) |
| $a_{\text{phys}}$ | autorité verticale nette physique $(1-\delta)T_{\max}/m-g$ (distinct de $a_{\max}$ du 17 nov., qui est $T_{\max}/m$) |
| $\underline a_{\text{phys}}$ | minimum de $a_{\text{phys}}$ sur l'arc du filet |
| $a_c$, $\bar a$ | accélération nette commandée par le filet, sa borne montante ($a_{zc}$ ou $\max(a_{zc},k_{\text{fb}}a_{\text{req}})$) |
| $a_{\text{req}}$ | décélération nécessaire pour atteindre $v_{\text{fb}}$ à $h_{\text{fb}}$ : $(w^2-v_{\text{fb}}^2)/(2(h-h_{\text{fb}}))$ (`fbv`, l. 249) |
| $k_{\text{fb}}$, $v_{\text{fb}}$, $h_{\text{fb}}$ | paramètres de `fbv` : 1,5 ; 1,0 m/s ; 20 m (`fbvk`, `fbv0`, `fbvh` ; $k$ seul est en collision) |
| $\varepsilon$ (local) | défaut relatif de décélération réalisée tolérée par la Prop. 3 (iii) — collision avec $\varepsilon_{\text{risk}}$ si sorti du lemme |
| $c_e$ | vitesse d'éjection $I_{sp}g_0$ (3628 m/s) ; évite $c$, en collision |
| $\dot m_{\max}$, $\dot m_{\text{hov}}$ | débits à pleine poussée (0,138 kg/s) et en stationnaire (≈ 0,087 kg/s) |
| $V_h$ | budget de vitesse horizontale du filet $\int\lVert u_h\rVert\,\mathrm dt$ |
| $t_{\text{term}}$, $t_{\text{can}}$ | durée du filet ; durée d'annulation de $v_h$ (pas $t_c$, qui est l'allumage dans le ROADMAP) |
| $\tau_r$, $k_{\text{pos}}$, $r_{\text{busy}}$, $r_1$ | constante de temps du reciblage $1/k_{\text{pos}}$ (100 s), gain (0,01 s⁻¹), rayon « occupé » (20 m), distance au site après annulation de $v_h$ |
| $m_{\text{trig}}$, $m_{\text{td}}$ | ergols consommés au déclenchement ; masse au contact |
