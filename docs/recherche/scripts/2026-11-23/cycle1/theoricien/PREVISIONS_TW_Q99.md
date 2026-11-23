# Prévisions T/W (Q96) et mécanisme du filet (Q99) — Théoricien, 23 nov. 2026, cycle 1

Écrit **avant** tout résultat de l'Ingénieur à 400 N / 1000 N. Horodatage et sha256 : `PREVISIONS_TW_Q99.sha256` (même dossier).
Scripts : `filet1d.py` (canal vertical du filet, 1-D), `tw_pred.py` (bilans T/W). Calcul léger, `nice -n 19`, aucun MC.

Notations du ROADMAP réutilisées : $N_0$ (T/W), $\beta_j$, $\beta^\star$, $\delta$, $\hat\delta$, $\delta_{\max}$ (déf. du 19 nov.), $\nu$, $T_{\max}$, $g$.
Nouveaux symboles : voir la fin.

## 0. Données d'entrée (sources)

- Nominal L2 (homotopie) : désorbitation 5,439 kg, freinage 211,335 kg [VÉRIFIÉ : sorties nominales des scripts du 16–22 nov., `grep fuel_brake`] ; d'où $\Delta v$ de freinage = 265,6 m/s (Isp 370 s, $m$ = 2994,6 → 2783,2 kg).
- TB = 1800 s, 40 intervalles de 45 s, replanifications 4, 8, …, 36, 38 [VÉRIFIÉ : `mc_term_TR.py` l. 38 et l. 279].
- Porte : $h_g$ = 50 m, $V_G$ = 1 m/s [VÉRIFIÉ : `mc_term_TR.py` l. 69, `hg=0.050`, `vg=0.001` km].
- Profil $\beta^\star$ : 2,995 % jusqu'au nœud 24, puis 2,31 / 1,60 / 0,81 / 0 % aux nœuds 28 / 32 / 36 / 38 [VÉRIFIÉ : `pilote/code/bstar.json`].
- Filet utilisé : `fb38=5` [VÉRIFIÉ : `pilote/run_pil.sh` l. 5], donc `terminal_pv(..., retarget=True, desc=True)` [VÉRIFIÉ : `mc_final_vert2.py` l. 477].
- Sensibilité de l'ergol à $t_f$ : 2,5 kg / 60 s, soit $k$ = 0,054 m/s par seconde ≈ 0,48 $g$ [source : `QUESTIONS.md` l. 74 ; mesure ancienne, configuration à confirmer].

## 1. (B) Q99 — mécanisme : la loi du filet plafonne la décélération verticale nette à 0,04 m/s²

### 1.1 La loi (citations)

`mc_final_vert2.py`, `terminal_pv`, appelé avec `desc=True` :
- l. 236 : tant que le véhicule est « occupé » (rattrapage horizontal), consigne de descente $v_{dz}(h)=\mathrm{clip}((h-40)/40,\,0,\,2)$ m/s ;
- l. 238 : $a_s = k_v(-v_{dz}\,\hat u_h - v_s + \dots)$, $k_v$ = 0,3 s⁻¹ ;
- l. 242 : **`if desc: uz = gz + clip(uz - gz, -azc, azc)`**, `azc = 0.04` (l. 223, en m/s² après le facteur 1e3) ;
- l. 243 : `uz = clip(uz, -umax, umax)`.

L'accélération verticale nette commandée est donc bornée par
$$a_{\text{net}}=\min\bigl(a_{zc},\;T_{\max}/m-g\bigr),\qquad a_{zc}=0{,}04\ \text{m/s}^2 .$$
À 500 N et $m\approx$ 2780 kg, $T_{\max}/m-g\approx$ 0,066 m/s² : **c'est $a_{zc}$ qui borne**, à 60 % de l'autorité disponible. La marge d'arrêt de Q99, $h-v_z^2/(2(T_{\max}/m-g))$, utilise la mauvaise décélération : c'est pourquoi elle est positive (+27 à +144 m) chez des filets qui échouent.

### 1.2 Condition d'arrêt vertical (nécessaire, et suffisante à la couche limite près)

Canal vertical : $\dot h=v_z$, $\dot v_z=\mathrm{clip}(k_v(-v_{dz}(h)-v_z),\,-a_{\text{net}},\,a_{\text{net}})$.
Critère de succès : $|v_z|\le v_{\text{td}}$ = 1,5 m/s au contact (`mc_final_vert2.py` l. 482).

- **Nécessaire** (car $|\dot v_z|\le a_{\text{net}}$) :
$$v_{z,0}^2\;\le\;v_{\text{td}}^2+2\,a_{\text{net}}\,h_0 \quad\Longleftrightarrow\quad |v_{z,0}|\le v^\star(h_0)=\sqrt{v_{\text{td}}^2+2a_{\text{net}}h_0}.$$
- **Suffisante** à $a_{\text{net}}/k_v$ = 0,13 m/s près : tant que $|v_z|>v_{dz}(h)+a_{\text{net}}/k_v$, la commande est saturée à $+a_{\text{net}}$, et la trajectoire suit exactement la parabole de freinage ; si celle-ci atteint $v_{\text{td}}$ au-dessus du sol, la loi passe ensuite en stationnaire à 40 m puis descend à $V_G$.

À $h_0$ = 390 m : $v^\star$ = 5,78 m/s. **Le seuil empirique −5,8 m/s est ce $v^\star$ évalué à l'altitude typique du nœud 38.** Le « mélange » observé entre −5,8 et −5,4 m/s s'explique par la dépendance en $h_0$ (360–410 m donnent $v^\star$ = 5,57–5,91 m/s).

### 1.3 Vérification sur les 20 filets de `q99_sortie.txt` [VÉRIFIÉ : `filet1d.py`]

| | issue observée $v_z$ | prédit par $v^\star(h_0)$ |
|---|---|---|
| Échecs en $v_z$ (6 : 3222, 3214, 3273, 3128, 3277, 3182) | contact −2,0 à −3,6 m/s | 6/6 échecs ; $v_{\text{td}}$ prédit à ≤ 0,36 m/s près (ex. 3222 : −3,57 prédit, −3,54 observé ; durée 79,3 s contre 79,7 s) |
| Succès (13) | contact ≈ −1 m/s | 13/13 succès |
| 3187 (échec) | $v_z$ −1,06 m/s **(conforme)**, échec par $v_h$ = 0,92 m/s | succès vertical prédit : **échec latéral, pas vertical** |

- 20/20 issues verticales correctes, y compris 3182 ($v_z$ −5,78 m/s à 367 m, $v^\star$ = 5,63) que la règle « −5,8 m/s » classait mal.
- Contrôle de cohérence : sur les échecs, $\Delta v_z/t_{\text{term}}$ = 0,040 m/s² (3222 : 3,20 m/s en 79,7 s ; 3214 : 2,92 en 73,4 s) : la décélération réalisée est exactement $a_{zc}$ [VÉRIFIÉ : `q99_sortie.txt`].
- **Écart à la règle du 22** : la condition n'est pas « $v_z\le-5{,}8$ » mais « $v_z^2>v_{\text{td}}^2+2a_{\text{net}}h$ ». Le mécanisme « vitesse latérale » n'explique qu'un cas (3187), qui échoue par $v_h$, et non par $v_z$.
- Hypothèses du jouet : véhicule « occupé » pendant toute la descente, biais d'estime $e_b$ et déficit $\delta$ négligés, $g$ constant. Le déficit réduit $a_{\text{net}}$ d'environ $\delta(g+a_{zc})$, soit −0,003 m/s² à $\delta$ = 2 % [SUPPOSÉ : premier ordre].

### 1.4 Pourquoi les filets du nœud 38 sont près du seuil : l'état au nœud 38 vient de l'arc final saturé

Si l'arc final (nœuds 38 → 40, $\tau$ = 90 s) est à décélération planifiée $a_p=(1-\beta)T_{\max}/m-g$ et finit sur la porte, alors
$$v_{38}\approx V_G+a_p\tau,\qquad h_{38}\approx h_g+V_G\tau+\tfrac12a_p\tau^2 .$$
À 500 N : $a_p$ = 0,061 m/s², $v_{38}$ = 6,5 m/s, $h_{38}$ = 386 m, et un filet à $a_{zc}$ toucherait à 3,3 m/s. C'est **exactement l'amas des échecs** (3214 : 370 m, −6,5 m/s, contact −3,58 m/s) [VÉRIFIÉ : comparaison au tableau 1.3 ; modèle jouet, arc supposé vertical].

Condition de rattrapage pour un filet déclenché sur l'arc nominal :
$$a_{\text{net}}\;\ge\;\frac{v_{38}^2-v_{\text{td}}^2}{2h_{38}}\;\approx\;a_p\Bigl(1-\frac{h_g}{h_{38}}\Bigr).$$
À 500 N : il faut 0,051 m/s², et $a_{zc}$ vaut 0,040 m/s². **Le filet est plus doux que le plan qu'il doit rattraper.** Remède simple (à pré-enregistrer à part, non testé) : $a_{zc}\ge$ 0,055 m/s² à 500 N (le cas le plus dur observé, 3222, demande 0,053 m/s²), en contrepartie d'une autorité horizontale réduite ($\sqrt{u_{\max}^2-u_z^2}$ passe d'environ 0,094 à 0,05 m/s²).

## 2. (A) Q96 — prévisions chiffrées pour 400 N et 1000 N

### 2.1 Loi d'échelle (énoncé vérifiable)

Pour absorber à temps-restant $\tau$ une erreur d'altitude $\Delta h$, l'accélération supplémentaire est $\Delta a=2\Delta h/\tau^2$. La réserve **absolue** nécessaire, $m\,\Delta a$, **ne dépend pas de $T_{\max}$**. En fraction :
$$\beta_{\text{nav}}(\tau)=\frac{2\Delta h}{N_0\,g\,\tau^2}\ \propto\ \frac1{N_0}.$$
C'est la borne 1-D du 16 nov., $\beta=(1-1/N_0)\Delta h/h$, avec $h=(N_0-1)g\tau^2/2$ sur un arc final saturé : le facteur $(1-1/N_0)$ croît, mais $h(\tau)$ croît comme $(N_0-1)$ [dérivation ; arc vertical supposé].

Pour un déficit de poussée $\delta$ non compensé, l'erreur de distance d'arrêt relative vaut $\delta N_0/(N_0-1)$. En la reportant dans la borne 1-D, on obtient
$$\beta_\delta=(1-1/N_0)\cdot\delta\,N_0/(N_0-1)=\delta,$$
**indépendant de $N_0$**. $\delta_{\max}$ (déf. du 19 nov., sans dimension) est inchangé au premier ordre à saturation égale.

| | 400 N | 500 N | 1000 N |
|---|---|---|---|
| $N_0$ (allumage / fin) | 1,17 / 1,27 | 1,47 / 1,58 | 2,94 / 3,17 |
| $1-1/N_0$ | 0,149 | 0,319 | 0,659 |
| $\beta_{\text{nav}}$ relatif à 500 N (même $\tau$) | ×1,26 | 1 | ×0,50 |
| $\beta_\delta$ | $\delta$ | $\delta$ | $\delta$ |
| Amplification $N/(N-1)$ (fin) d'un $\delta$ non compensé | 4,7 | 2,7 | 1,46 |
| $T_{\max}/m-g$ (fin) | 0,030 | 0,066 | 0,246 m/s² |
| $a_{\text{net}}$ du filet (avec $a_{zc}$ = 0,04) | **0,030** (borné par $T_{\max}$) | 0,040 | 0,040 |
| $v^\star$(390 m) du filet | 5,1 m/s | 5,8 m/s | 5,8 m/s |
| État nominal au nœud 38 (jouet 1.4) | 3,4 m/s, 248 m | 6,5 m/s, 386 m | **21,6 m/s, 1070 m** |
| $a_{\text{net}}$ requise par un filet au nœud 38 | 0,019 | 0,051 | **0,218** |

### 2.2 400 N (T/W 1,17)

- **P-400-1 (forte)** : avec TB = 1800 s, le nominal est **infaisable**. Raison : à 400 N, on brûle au plus 198,4 kg en 1800 s. Or tout plan faisable à 400 N l'est aussi à 500 N, donc consomme au moins le minimum à 500 N, 211,3 kg > 198,4 kg [VÉRIFIÉ : `tw_pred.py` ; SUPPOSÉ : 211,3 kg est le minimum global à 500 N, alors que SCvx ne donne qu'un optimum local]. Signature attendue : homotopie/SCvx avec $\nu\ne0$ persistant, ou échec du ciblage.
- **P-400-2** : durée de freinage minimale **≈ 2100–2600 s** (point central ≈ 2250 s, ≈ 50 intervalles de 45 s), soit **×1,15–1,45** et non ×3 (Q96, l. 524). La raison : le freinage est surtout horizontal ($V_{\text{eq}}\approx$ 120–180 m/s), et les pertes gravitaires n'en sont qu'une fraction [modèle : $\Delta v(t_b)=V_{\text{eq}}+k\,t_b$, $k$ = 0,054–0,081 m/s/s ; `tw_pred.py`].
- **P-400-3** : ergols de freinage **≈ 225–275 kg**, plus 5,4 kg de désorbitation, soit **230–282 kg** (point central ≈ 246 kg) contre la limite de 274 kg : **marginal, avec probablement moins de 30 kg de marge**. La marge 274 kg tombe de 57 kg (500 N) à 0–45 kg.
- **P-400-4** : décélération verticale nette en fin ≈ 0,030 m/s², 2,2 fois moins que 0,066 ; un $\delta$ non compensé est amplifié ×4,7 au lieu de ×2,7. Il y aura donc plus de déclenchements de `nurel` qu'à 500 N [SUPPOSÉ, non chiffré en MC].
- **P-400-5** : le filet est borné par $T_{\max}$ (0,030 < 0,04), mais l'état nominal au nœud 38 est plus doux (3,4 m/s à 248 m, besoin 0,019 m/s²). **Un filet déclenché sur l'arc nominal réussit verticalement à 400 N** (inversion par rapport à 500 N).

### 2.3 1000 N (T/W 2,94), $\beta^\star$ gelé

- **P-1000-1 (forte)** : avec TB inchangé, les ergols de freinage sont **≤ 211,3 kg**, par inclusion des ensembles faisables [SUPPOSÉ : optimum global]. Point central 175–205 kg : la solution LCvx tend vers « pleine poussée / roue libre / pleine poussée », et les pertes gravitaires baissent.
- **P-1000-2** : nombre de nœuds à poussée planifiée ≥ 0,99 $(1-\beta_j)T_{\max}$ : **13–20 sur 40** (contre 30 à 500 N ; QUESTIONS.md l. 386).
- **P-1000-3 ($\beta^\star$ gelé)** : à 3 % de 1000 N (30 N), $\beta^\star$ est **≈ 2 fois trop conservateur** pour la part navigation ($\propto 1/N_0$), **juste dimensionné** pour la part déficit ($\beta_\delta=\delta$) ; les arcs en roue libre ajoutent une marge de temps. Prévision : `nurel` se déclenche sur **≤ 20 %** des graines (contre 148/390 = 38 % ; `P25_SECTION_v3.md`), et il n'y a aucun échec de cause P25 [SUPPOSÉ].
- **P-1000-4 (forte, la plus utile)** : si l'arc final est saturé, l'état au nœud 38 est ≈ 20 m/s à ≈ 1 km. Un filet à $a_{zc}$ = 0,04 m/s² ne peut pas l'arrêter : il faudrait 0,22 m/s². Contact prédit ≈ 19–20 m/s, après ≈ 50 s de filet. **Tout filet déclenché au nœud 38 à 1000 N échoue en $v_z$**, sauf si $a_{zc}$ est mis à l'échelle ($a_{zc}\gtrsim0{,}9\,a_p$). Les filets seront peut-être rares (P-1000-3), mais chacun sera un échec. **À vérifier d'abord sur le nominal** (sans MC) : $v_z$ et $h$ au nœud 38.
  - Réfutation : si le nominal 1000 N n'est pas saturé sur 38–40 (porte, cône `gk`, plancher), $v_{38}$ est plus faible et P-1000-4 ne s'applique pas.
- **P-1000-5** : marge d'arrêt « Q99 » $d=v_z^2/(2(a_{\max}-g))$ divisée par 3,7 à $v_z$ égal ; sans portée pour le filet, qui reste à $a_{zc}$.

### 2.4 Couverture P25

La couverture (fraction des replanifications où la réserve suffit à rendre $\mathcal P_j$ faisable) varie comme $\beta^\star/\beta_{\text{req}}$. Avec $\beta^\star$ gelé en fraction : couverture nav ×2 à 1000 N et ×0,8 à 400 N, couverture déficit inchangée. Prédiction ordinale : couverture(1000 N) ≥ couverture(500 N) ≥ couverture(400 N) [SUPPOSÉ].

## 3. (C) Remarque T/W proposée pour P25 (anglais, papier)

> *Thrust-to-weight scaling.* The reserve needed to absorb an altitude error $\Delta h$ with time-to-go $\tau$ is $m\,2\Delta h/\tau^2$ in absolute thrust, hence a fraction $\beta\propto 1/N_0$ of $T_{\max}$, whereas the fraction needed for a persistent thrust deficit $\delta$ is $\delta$ itself, independent of $N_0$. A reserve allocated as a fraction of $T_{\max}$ at $N_0=1.47$ is therefore conservative for navigation errors at higher thrust-to-weight ratio and adequate for thrust deficits. The terminal safety net, by contrast, must match the planned deceleration of the last saturated arc, $a_p(1-h_g/h_{38})$; with a fixed vertical acceleration cap it does not scale with $N_0$. [exploratory, toy derivation]

Phrase de portée à ajouter (R.7) : « All results are for $T_{\max}$ = 500 N ($N_0$ = 1.47); the net's vertical cap $a_{zc}$ = 0.04 m/s² was not re-tuned. »

## Nouveaux symboles (à ajouter au ROADMAP)

| Symbole | Sens |
|---|---|
| $a_{zc}$ | plafond de l'accélération verticale nette du filet `fb38=5` (`azc`, 0,04 m/s², `mc_final_vert2.py` l. 223) |
| $a_{\text{net}}$ | $\min(a_{zc},T_{\max}/m-g)$, décélération verticale disponible dans le filet |
| $v_{dz}(h)$ | consigne de descente du filet, $\mathrm{clip}((h-40)/40,0,2)$ m/s (l. 236) |
| $k_v$ | gain de vitesse du filet, 0,3 s⁻¹ |
| $v_{\text{td}}$ | vitesse verticale de contact admissible, 1,5 m/s |
| $v^\star(h)$ | $\sqrt{v_{\text{td}}^2+2a_{\text{net}}h}$, vitesse verticale maximale rattrapable par le filet depuis $h$ |
| $a_p$ | décélération verticale nette planifiée sur l'arc final, $(1-\beta)T_{\max}/m-g$ |
| $h_{38}, v_{38}$ | altitude et vitesse verticale au nœud 38 |
| $\tau$ | temps restant (s) |
| $\beta_{\text{nav}},\beta_\delta$ | parts de réserve pour une erreur d'altitude et pour un déficit |
| $V_{\text{eq}}, k$ | $\Delta v$ hors pertes gravitaires et taux de pertes gravitaires du modèle $\Delta v=V_{\text{eq}}+k\,t_b$ |
| $h_g$ | altitude de la porte (50 m ; `HG` dans le code) |
