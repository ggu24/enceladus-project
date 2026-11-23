# Théoricien, cycle 3 (23 nov. 2026) — score des prévisions, condition d'échec latéral, Lemma 1 + Prop. 3 finales

Entrées : `cycle2/ANA_FBV_sortie.txt`, `cycle2/ANA_paires.csv`, `cycle2/ingenieur/code/FBV_*.jsonl`, `cycle2/theoricien/{LEMME_FILET.md, PREVISIONS_PILOTE_FBV.md}`, `docs/recherche/scripts/2026-11-23/cycle1/experimentateur/marge_azc_sortie.txt` + les 5 jsonl du 21–22 qu'il lit.
Scripts (ce dossier) : `cond_laterale.py` → `cond_laterale_sortie.txt` ; `fbv_stationnaire.py` → `fbv_stationnaire_sortie.txt`. Lecture seule, aucun appel au simulateur.
Intégrité des prévisions : `sha256sum -c PREVISIONS_PILOTE_FBV.sha256` → 5/5 OK (haché à 03:07, analyse à 04:26) [VÉRIFIÉ].

**Point de critère (important).** Mes prévisions du cycle 2 comptent les échecs avec le champ `ok` des jsonl (site **vrai**, $r_h<100$ m), comme leur base v3 (PREVISIONS §0). L'analyse de l'Ingénieur appelle « principal » le critère au site **cartographié** (`rh_map_m`). Les deux comptes diffèrent : bras A″ 35 échecs (`ok`) contre 12 (principal) ; bras `fbv` sur les filets 2 contre 0 [VÉRIFIÉ : comptage python de `ok`, `why`, `fb38`]. Je score sur `ok` (le critère prévu) et je donne les deux.

## 1. Score des prévisions T1–T13

| # | Prévu | Observé | Verdict |
|---|---|---|---|
| T1 | 30 filets [20–43] | 25 | **tenue** |
| T2 | 14 échecs du filet en vz/vh [7–23] | 12 (13 avec `ok`, dont 5352 en `rh` seul) | **tenue** |
| T3 | 33 échecs totaux [22–46], ≈ 18 `rh` sans filet | 35 au critère `ok` (22 `rh` sans filet + 13 filets) ; 12 au critère principal | **tenue** au critère prévu ; la phrase du Reviewer « tous par le filet » est vraie au site cartographié, fausse au site vrai |
| T4 | ≥ 80 % des échecs du filet avec `vz` ; ≈ 1/10 en `vh` seul | 10/12 = 83 % avec `vz` ; 2/12 sans `vz` (5131 vh+rh, 5221 vh) | **tenue** (2/12 et non 1/10 pour la seconde partie) |
| T5 | 2 échecs `fbv` sur L1 [0–4] | 2 au critère `ok` (5352 `rh`, 5072 `rh`) ; 0 au principal | **tenue** |
| T6 | canaux `fbv` : `rh` ≈ 1,5 concordants ; vz ≈ 0,3 ; aucun vz si $s_0<7{,}0$ | 2 `rh` (5352 concordant, 5072 non : échec vz en A″) ; 0 vz ($s_0\le 6{,}53$) ; 0 vh | **tenue** (1 concordant sur 2 au lieu de ≈ 1,5) |
| T7 | ergols max `fbv` 267 kg [262–273] | 257,5 kg (5273) | **fausse** (sous l'intervalle) |
| T8 | P(≥ 1 dépassement 274 kg) = 0,08 | 0 dépassement | **tenue** (compatible ; peu informatif) |
| T9 | P(H3) = 0,93 ; b ≈ 13, c ≈ 0–1 | H3 acceptée, b = 12, c = 0, p = 2,4·10⁻⁴ | **tenue** |
| T10 | $\lvert v_z\rvert$ au contact `fbv` 0,3–1,05 m/s | 0,93–1,04 sur 24 filets ; **0,04** sur 5072 | **partielle** (5072 : contact pendant le stationnaire, plus lent que prévu) |
| T11 | $v_h$ au contact `fbv` ≤ 0,2 m/s | ≤ 0,083 sur 24 ; **0,290** sur 5072 | **fausse** (de justesse, par 5072) |
| T12 | $t_{\text{term}}$ médiane 440 s ; max 560–650 s | médiane 370,9 s ; max 522,4 s (5273) | **fausse** (modèle §3.3 trop lent de ≈ 70 s) |
| T13 | contrôles L2 à filet : 0 ou 1 | 0 | **tenue** |

Bilan : 9 tenues, 1 partielle, 3 fausses (T7, T11, T12 : toutes sur la **durée/ergols du stationnaire** et sur 5072, pas sur le canal vertical). Réfutations listées au §2 des prévisions : aucune déclenchée (0 vz `fbv`, 0 vh `fbv`, 22 échecs `rh` sans filet présents) [VÉRIFIÉ : `ANA_FBV_sortie.txt` + comptage `ok`].
Sources des chiffres observés : `ANA_FBV_sortie.txt` (T1, T2, T4, T8, T9, T13, T7), comptage python des jsonl (T3, T5, T6, T10, T11, T12 ; `td.t_term` des 25 filets du bras `fbv`).

## 2. Les échecs $v_h$ à marge verticale positive : condition latérale 2-D

### 2.1 Mécanisme (lu dans les `fbtrace` du bras A″)
- Pendant le freinage à plafond fixe, la commande est saturée **en norme** ($u/u_{\max}$ = 1,000) et la verticale vaut $g+a_{zc}$ : l'horizontale reçoit $a_h=\sqrt{u_{\max}^2-(g+a_{zc})^2}$ = 0,0924–0,0934 m/s² [VÉRIFIÉ : `cond_laterale_sortie.txt`, colonne `ah`, première ligne de chaque `fbtrace`].
- $v_h$ s'annule à $t_{\text{can}}=v_{h,0}/a_h$ ≈ 68–76 s (5131 : $v_h$ = 0,21 m/s à 76 s ; 5221 : 0,05 à 67,5 s), **bien avant** la fin du freinage vertical ($w_0/a\approx$ 140 s). Ensuite le reciblage remet $v_h$ vers la consigne $k_{\text{pos}}\hat r_h$ (l. 237) : 5131 dérive à 258 m du site cartographié et touche à $v_h$ = 2,78 m/s = $k_{\text{pos}}\times$ 278 m ; 5221 touche à 0,66 m/s avec $\hat r_h$ ≈ 54 m [VÉRIFIÉ : `fbtrace` de 5131, 5221 ; `td`, `rh_map_m`].
- La descente verticale ne passe à $V_G$ que si le véhicule n'est plus « occupé » (l. 238–240) : occupé et sous 40 m, la consigne est $v_{dz}=0$, c'est-à-dire un **stationnaire**. Un filet qui n'atteint pas le stationnaire avant le sol touche donc pendant le freinage, occupé, avec la $v_h$ du reciblage. 5131 et 5221 touchent à $w$ = 1,30 et 1,02 m/s (vertical admissible) mais sans jamais s'être arrêtés.

Conclusion : la marge à $v_{\text{td}}$ est la mauvaise marge dès que la cible horizontale n'est pas atteinte. Il faut compter l'arrêt jusqu'à $w=0$.

### 2.2 Condition (filet à plafond fixe)
Avec $a_{\text{net}}=a_{zc}-\delta^+(g+a_{zc})$, $\delta^+=\max(\delta,0)$ (voir 2.4), $H_G$ = 2 m (sous 2 m la consigne est $V_G$ quoi qu'il arrive, l. 240) :
$$h_s=h_0-\frac{w_0^2}{2a_{\text{net}}}\qquad(\text{altitude d'arrêt complet}).$$
- **(S) stationnaire atteint** si $h_s\ge H_G$. En marge à $a_{zc}$ : $m_{a_{zc}}\ge H_G+v_{\text{td}}^2/(2a_{zc})$ ≈ **30,1 m**, et non 0.
- Si $h_s<H_G$ : contact pendant le freinage à $w_{\text{td}}=\sqrt{w_0^2-2a_{\text{net}}h_0}$, au temps $t_{\text{td}}=(w_0-w_{\text{td}})/a_{\text{net}}$. Échec vertical si $w_{\text{td}}>v_{\text{td}}$. **Échec latéral** si $\lvert t_{\text{td}}-t_{\text{can}}\rvert>v_{h,\text{tol}}/a_h$ (≈ 5,4 s) et, quand $t_{\text{td}}>t_{\text{can}}$, $k_{\text{pos}}\hat r_h(t_{\text{td}})>v_{h,\text{tol}}$, c.-à-d. $\hat r_h>$ 50 m.
- Bande d'échec latéral « pur » : $0<m_{a_{\text{net}}}<H_G+v_{\text{td}}^2/(2a_{\text{net}})$, c.-à-d. le contact se fait à vitesse verticale admissible, mais avant tout arrêt.

### 2.3 Tests [VÉRIFIÉ : `cond_laterale_sortie.txt`]
| Ensemble | Critère | Issues classées | Erreurs |
|---|---|---|---|
| 25 paires A″ | (S) avec $a=a_{zc}$ | **25/25** | — (mais 5006 classé « vh » alors qu'il échoue en vz) |
| 25 paires A″ | (S) avec $a_{\text{net}}$ | 24/25 ; canal vertical **25/25** | 5053 : prédit sans stationnaire ($h_s$ = −13,8 m), observé OK |
| 43 filets connus | (S) avec $a=a_{zc}$ | 42/43 | 3187 ($h_s$ = +2,5 m, à la frontière) |
| 43 filets connus | (S) avec $a_{\text{net}}$ | 42/43 ; canal vertical **43/43** | 3187 désormais classé (δ = +1,2 % → $h_s$ = −16 m) ; 3176 prédit en échec, observé OK |
| 68 filets | « échec $v_h$ ⇒ pas de stationnaire » | **20/20** échecs $v_h$ sans stationnaire | 0 échec (de tout canal) parmi les 38 filets qui atteignent le stationnaire |

- Les deux exceptions (5053, 3176) ne s'arrêtent pas mais réussissent par géométrie : contact tardif ($t_{\text{td}}-t_{\text{can}}$ ≈ 37–46 s) à $w\approx$ 0,9–1,0 m/s. 5053 n'est plus occupé dès 76,5 s, car la dérive de l'annulation l'amène à $\hat r_h<$ 20 m (`busy` = 0 dans `fbtrace`, $\hat r_h$ = 13 m au contact). 3176 touche à 0,34 m/s avec $\hat r_h$ = 73 m : le suivi proportionnel de la consigne n'est pas fini. La forme diagnostique (avec $\hat r_h$ au contact) classe les 25 paires sauf 5006 (canal latéral) [VÉRIFIÉ].
- Résumé : sur 68 filets, **le stationnaire est nécessaire et presque suffisant** pour le succès. Il y a 0 échec parmi les 38 filets qui s'arrêtent, et 2 succès chanceux parmi les 30 qui ne s'arrêtent pas (critère $a_{\text{net}}$). Il est observé (post hoc), pas démontré : le canal horizontal n'est pas couvert par le lemme.
- Les 3 erreurs de la marge à $a_{zc}$ : 5006 (marge +0,5 m) est une erreur de $a$ (δ = +1,0 % → $a_{\text{net}}$ = 0,0385 m/s², marge −14,4 m, échec vz prédit) ; 5131 (+6 m) et 5221 (+15 m) se trouvent dans la bande sans stationnaire $0<m<30$ m. Même lecture pour l'erreur du cycle 1 : 3187 (+30,6 m, δ = +1,2 %).

### 2.4 Sous-produit : δ > 0 n'est pas compensé dans le filet
La décélération réalisée sur les 40 premières s (`fbtrace`) vaut $a_{zc}$ pour δ < 0, mais $a_{zc}-\delta(g+a_{zc})$ pour δ > 0 (5006 : 0,0385 contre 0,0385 prédit ; 5089 : 0,0371 contre 0,0371 ; 5053 : 0,0373 contre 0,0373) [VÉRIFIÉ : `cond_laterale_sortie.txt` dernière section]. Cause : `wcmd` (l. 128–132) divise par $1-\hat\delta$ puis plafonne **en norme** à $T_{\max}$. Quand la norme est saturée (horizontale active), la compensation est rabotée sur toutes les composantes, verticale comprise, et la priorité verticale ne tient plus qu'avant ce plafond [VÉRIFIÉ : lecture du code ; SUPPOSÉ : même effet dans `fbv` à pleine autorité, cohérent avec $a_{\text{phys}}=(1-\delta)u_{\max}-g$ de la colonne `aphys`].

## 3. Ce que prédit le lemme pour `fbv` sur ces paires
- $\max a_{\text{req}}(0)/a_{\text{phys}}$ = **0,931** (5072) < 1 sur les 25 filets. La marge physique +28,8 m vaut exactement $h_0-h_{\text{fb}}-(w_0^2-v_{\text{fb}}^2)/(2a_{\text{phys}})$ sur 5072 [VÉRIFIÉ : `fbv_stationnaire_sortie.txt` ; calcul à la main]. La Prop. 3 (i) s'applique donc partout : $w=v_{\text{fb}}$ est atteint au-dessus de 20 m. Mesuré : $h(w{=}v_{\text{fb}})\ge$ **22,4 m** (5072), 44–82 m ailleurs [VÉRIFIÉ].
- Sous $v_{\text{fb}}$, le plafond redevient $a_{zc}$, donc le stationnaire est à $h_{\text{hov}}\gtrsim h_{\text{fb}}-v_{\text{fb}}^2/(2a_{\text{net}})$ ≈ 7,5 m $>H_G$. Mesuré : $h_{\text{hov}}\ge$ **9,7 m** (5072), 32–44 m ailleurs. Par la condition (S), le lemme prédit **0 échec vz et 0 échec vh** sur les 25. Observé : 0 et 0. **Cohérent.**
- Ce que le lemme ne prédisait pas : le stationnaire n'est pas immobile. Sa vitesse de chute vraie est l'erreur d'estime $e_{v_z}$. 5072 tient à 9,7 m avec $e_{v_z}$ = +0,039 m/s et descend pendant 242 s ($9{,}7/0{,}039\approx$ 250 s). Il touche **encore occupé** à $v_h$ = 0,29 m/s et $r_h$ = 102 m (échec `rh` au site vrai). C'est la cause de T10, T11 et de 1 des 2 échecs `ok`. Condition de ce mode : $h_{\text{hov}}/\lvert e_{v_z}\rvert<$ durée du reciblage, et $k_{\text{pos}}\hat r_h>v_{h,\text{tol}}$ au contact. C'est un risque de **`fbv` à $a_{\text{req}}/a_{\text{phys}}\to1$** (arrêt bas) [VÉRIFIÉ sur 1 cas ; SUPPOSÉ en général].

## 4. Textes finals pour le §9 du papier (anglais)

> **Assumptions.** (A1) *Vertical channel only*: the horizontal channel is ignored, except through the vertical-priority allocation. (A2) *Perfect state*: the net uses the true altitude $h$, descent rate $w=-v_z>0$ and gravity $g$. (A3) *Constant thrust deficit* $\delta\in[0,1)$ on the net arc, and the commanded net acceleration is realised up to the deficit: $a=(1-\delta)\min(g+a_c,u_{\max})-g$, with $u_{\max}=T_{\max}/m$ non-decreasing in time (the mass decreases). Write $a_{\text{phys}}=(1-\delta)u_{\max}-g$ and $\underline a_{\text{phys}}=a_{\text{phys}}(t_0)$, which by (A3) is its minimum on the arc.
>
> **Lemma 1 (stopping bound, any law).** Under (A1)–(A3), let the net start at $(h_0,w_0)$ and suppose $a(t)\le\bar a_{\text{up}}$ on the arc. A touchdown with $w_{\text{td}}\le v_{\text{td}}$ requires
> $$w_0^2\le v_{\text{td}}^2+2\,\bar a_{\text{up}}\,h_0 .$$
> No law can exceed $\bar a_{\text{up}}=a_{\text{phys}}$. The fixed-cap net, $a_c\le a_{zc}$, cannot exceed $\bar a_{\text{up}}=a_{\text{net}}=\min\bigl(a_{zc}-\delta(g+a_{zc}),\,a_{\text{phys}}\bigr)$. For the fixed-cap net the bound is also attained, up to the boundary layer $a_{\text{net}}/k_v$: while $w>v_{dz}(h)+a_{\text{net}}/k_v$ the command is saturated and $w^2=w_0^2-2a_{\text{net}}(h_0-h)$ exactly.
>
> *Proof.* While $w>0$, $\mathrm d(w^2)/\mathrm dh=2a\le2\bar a_{\text{up}}$; integrate from $h_0$ to $0$. Under saturation $a=a_{\text{net}}$ and the inequality is an equality. $\square$
>
> **Proposition 3 (required-deceleration cap).** Under (A1)–(A3), let the net use $\bar a=\max(a_{zc},k_{\text{fb}}a_{\text{req}})$ with $a_{\text{req}}=(w^2-v_{\text{fb}}^2)/\bigl(2(h-h_{\text{fb}})\bigr)$ for $w>v_{\text{fb}}$ and $k_{\text{fb}}\ge1$. Along any trajectory with $h>h_{\text{fb}}$,
> $$\dot a_{\text{req}}=\frac{w}{h-h_{\text{fb}}}\,(a_{\text{req}}-a).\tag{$\ast$}$$
> (i) If the command is saturated and $a_{\text{req}}(t_0)\le\underline a_{\text{phys}}$, then $a\ge a_{\text{req}}$ along the arc, $a_{\text{req}}$ is non-increasing, and $w$ reaches $v_{\text{fb}}$ at an altitude no lower than $h_{\text{fb}}$.
> (ii) If $a_{\text{req}}(t_0)>a_{\text{phys}}$, the law brakes at full vertical authority until touchdown, which is the time-optimal vertical braking. Hence, up to the boundary layer, the net reaches $w_{\text{td}}\le v_{\text{td}}$ exactly when $w_0^2\le v_{\text{td}}^2+2a_{\text{phys}}h_0$: it attains the bound of Lemma 1 for every law.
> (iii) If only $a\ge(1-\varepsilon)\bar a$ is realised, (i) still holds for $\varepsilon\le1-1/k_{\text{fb}}$ ($1/3$ at $k_{\text{fb}}=1.5$).
>
> *Proof.* With $N=w^2-v_{\text{fb}}^2$ and $D=h-h_{\text{fb}}$: $\dot N=-2wa$ and $\dot D=-w$, which give $(\ast)$. (i) Saturation and $k_{\text{fb}}\ge1$ give $a\ge\min(a_{\text{req}},a_{\text{phys}})$. While $a_{\text{req}}\le\underline a_{\text{phys}}$ this is $a\ge a_{\text{req}}$, so $\dot a_{\text{req}}\le0$ and the inequality persists. $D\to0$ with $w>v_{\text{fb}}$ would force $a_{\text{req}}\to\infty$, a contradiction. (ii) $a_{\text{req}}>a_{\text{phys}}$ implies $\bar a>a_{\text{phys}}$, so $a=a_{\text{phys}}$ and $\dot a_{\text{req}}>0$; the state persists. Optimality follows from Lemma 1. (iii) Replace $a\ge\min(\bar a,a_{\text{phys}})$ by $a\ge(1-\varepsilon)k_{\text{fb}}a_{\text{req}}\ge a_{\text{req}}$. $\square$
>
> **Remark (what the statements do not cover).** (a) *Horizontal channel.* Vertical priority leaves $a_h=\sqrt{u_{\max}^2-(g+a)^2}$ to the horizontal channel: 0.093 m/s² at $a_{zc}$, zero at $a_{\text{phys}}$. In the simulations, a net that does not reach a hover before the ground, $h_0-w_0^2/(2a_{\text{net}})<2$ m, touches down while the horizontal retargeting is still active. Every lateral failure among the 68 nets we observed is of this type (20/20), and none of the 38 nets that reached a hover failed (post hoc, not proven). The relevant stopping margin is therefore taken to $w=0$, not to $v_{\text{td}}$. (b) *Estimation.* Under (A2) the hover is stationary. With a descent-rate estimation error $e_{v_z}$ it sinks at $\lvert e_{v_z}\rvert$, and a low hover ($h_{\text{hov}}\approx h_{\text{fb}}-v_{\text{fb}}^2/(2a_{\text{net}})$ when $a_{\text{req}}\to a_{\text{phys}}$) can touch down before retargeting ends (one case in 25). (c) *Thrust deficit.* (A3) assumes a constant $\delta$. In the simulator, a positive $\delta$ is not compensated once the thrust norm saturates, which is why $a_{\text{net}}$ carries $\delta^+$. (d) Neither statement bounds propellant or time (Proposition 4).

Note française : la Remarque (a) cite des chiffres post hoc. Si on la garde au §9, il faut l'étiqueter « exploratoire » comme la ligne [5] de l'analyse. « guarantee » n'apparaît nulle part [VÉRIFIÉ : relu].

## 5. Ce qui n'a pas marché
- Modèle « δ compensé » (`(g+a_zc)(1-δ)/(1-δ̂)-g`) : faux pour δ > 0 (il donne 0,040 au lieu de 0,0385 sur 5006). Remplacé par $a_{zc}-\delta^+(g+a_{zc})$ après lecture de `wcmd`.
- $a$ « observé sur 40 s » : inutilisable pour les filets lents (5394 : 0,0295), qui sortent de la saturation avant 40 s. Il ne sert qu'au contrôle des filets saturés.
- Prédiction de $v_h$ au contact par $\min(a_h\Delta t,k_{\text{pos}}r)$ : surestime (3176 : 0,70 prédit, 0,34 observé), car le suivi proportionnel n'est pas instantané. Le critère est un classifieur, pas une loi de $v_h$.
- Géométrie 2-D : la direction de $r_0$ par rapport à $v_{h,0}$ n'est pas dans les jsonl. Le cas 5053 (dérive qui finit sur le site) n'est donc pas prédictible depuis l'état au déclenchement.

## 6. Nouveaux symboles
| Symbole | Sens |
|---|---|
| $h_s$ | altitude d'arrêt complet à plafond fixe, $h_0-w_0^2/(2a_{\text{net}})$ (collision possible avec le $h_s$ = 20 m de la ligne `fbvh` du ROADMAP : ce dernier est noté $h_{\text{fb}}$ dans LEMME_FILET §6) |
| $H_G$ | altitude sous laquelle la consigne de descente vaut $V_G$ quel que soit l'état « occupé » (2 m, l. 240) |
| $a_h$ | autorité horizontale restante sous priorité verticale, $\sqrt{u_{\max}^2-(g+a)^2}$ |
| $t_{\text{td}}$ | instant de contact compté depuis le déclenchement |
| $v_{h,\text{tol}}$ | tolérance de $v_h$ au contact (0,5 m/s) |
| $\hat r_h$ | distance horizontale estimée au site cartographié (`rh_map_m`) |
| $e_{v_z}$ | erreur d'estime de $v_z$ ($\hat v_z-v_z$) dans le stationnaire |
| $h_{\text{hov}}$ | altitude du stationnaire du filet |
| $\delta^+$ | $\max(\delta,0)$ |
