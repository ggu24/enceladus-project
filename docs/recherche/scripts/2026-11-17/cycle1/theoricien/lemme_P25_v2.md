# P25 — Faisabilité d'une replanification RTI sous réserve de poussée décroissante (v2)

Théoricien, nuit du 17 nov. 2026, cycle 1. Remplace `scripts/2026-11-15/cycle3/theoricien/lemme_P25.md` (esquisse du 15). Rédigé pour la sous-section P25 du papier ; les preuves sont complètes sauf mention [SUPPOSÉ].

Sigles : RTI (Real-Time Iteration : une itération convexe par replanification), SCvx (programmation convexe séquentielle), ZOH (bloqueur d'ordre zéro), EKF (filtre de Kalman étendu), MC (Monte-Carlo), LTV (linéaire à temps variable).

## 0. Notations

Notations du repo conservées : $\beta_j$, $\Delta_j$, $S_x$, $x_G$, $w_r$, $w_v$, $e_N^r$, $\tilde w_r$, $\mu_j$, $q_j$, $F_j$, $r_j$, $B_0$, $\lambda_B$, $\hat x$, $\bar x_j$, $\alpha$ (inverse de la vitesse d'éjection, $\dot m=-\alpha\lVert T\rVert$), $n$ (moyen mouvement, $\vec\omega=n\hat\zeta$), $N_0$, $\Delta h$.

**Changements par rapport à l'esquisse du 15** (à reporter dans ROADMAP) :
- $\rho_k$ (accélération de poussée maximale) devient $\bar a_k := T_{\max}e^{-\bar z_k}$ : $\rho$ est déjà le rapport de réduction du SCvx (collision).
- $\gamma_T$ est **redéfini** : l'ancien $e^{\omega T}-1$ n'était pas démontré (étape 4 de l'esquisse) ; le nouveau est $\gamma_T := e^{2\chi_T}-1$ (§3).

**Nouveaux symboles** : $T_j=t_N-t_j$ (horizon restant ; noté $T$ quand $j$ est fixé — collision avec la poussée $T$ de la note, à écrire $T_j$ dans le papier) ; $\omega_G^2$ (borne du gradient de gravité) ; $\chi_T$ (taille de la perturbation en coordonnées réduites) ; $\xi$, $\alpha_i$ (état et accélérations réduits ; $\alpha_i$ indicé, distinct de $\alpha$ sans indice) ; $\Phi_j$, $L_j$ (applications d'état et de commande à deux paliers) ; $D_k$ (défaut dynamique de la référence) ; $\delta^{\text{eff}}$ ; $\tilde w_v$ ; $m_j(\delta)$ (correction minimale) ; $g_j(\delta)$ (borne explicite) ; $\tilde y_i$ (innovation de l'EKF ; $\nu$ est pris par la commande virtuelle) ; $K_i$ (gain de Kalman — collision avec $K$ « itérations SCvx », local à ce texte) ; $\Sigma_j$ (covariance du saut).

## 1. Cadre

Freinage discrétisé sur $t_0<\dots<t_N$ ($N=N_b=40$, pas $45$ s, `mc_term_TR.py:31`). On replanifie aux nœuds $j\in\{4,8,\dots,36,38\}$ ; $j'$ désigne la replanification précédente.

À la replanification $j$, le code (`mc_ekf.py:163-168`, `mc_term_TR.py:55-86`) résout le sous-problème convexe $\mathcal P_j$ :
- condition initiale $x_j=\hat x_j$ ;
- dynamique affine ZOH linéarisée autour de la référence $(\bar x,\bar u)$ : $x_{k+1}=A_kx_k+B_k[u_k;\sigma_k]+c_k+\nu_k$ ;
- $\lVert u_k\rVert\le\sigma_k\le(1-\beta_j)\,\bar a_k\,(1-(z_k-\bar z_k))$, avec $z=\ln m$ ;
- plancher linéarisé aux nœuds $j<k<N$ ;
- boîte terminale dure $\lvert r_N-r_G\rvert\le w_r$, $\lvert v_N-v_G\rvert\le w_v$ composante par composante (repère du site ; `soft=1` garde la boîte dure et ajoute la pénalité $\ell_1$) ;
- trust region $\lVert S_x^{-1}(x_k-\bar x_k)\rVert_\infty\le\Delta_j$.

On dit que $\mathcal P_j$ est *faisable sans commande virtuelle* s'il admet un point avec $\nu\equiv0$.

Le **saut** est $\delta=(\delta r,\delta v):=\hat x_j-\bar x_j$, exprimé dans le repère du site.

## 2. Hypothèses

- **(H1) Modèle linéarisé.** Sur $[t_j,t_N]$, l'écart à la référence suit le modèle LTV continu
  $$\dot{\Delta r}=\Delta v,\qquad \dot{\Delta v}=G(t)\Delta r-2[\vec\omega\times]\Delta v+\Delta a,$$
  avec $\lVert G(t)\rVert_2\le\omega_G^2:=2GM/R^3+3n^2$. Cette borne couvre le gradient de la masse ponctuelle (valeurs propres $(2,-1,-1)\,GM/r^3$, avec $r\ge R$) et le terme de marée + centrifuge du modèle de Hill (norme $3n^2$). Elle est atteinte au sol : $\omega_G=9{,}53\cdot10^{-4}$ s⁻¹.

  $A_k,B_k$ sont la discrétisation ZOH exacte de ce modèle. $N-j$ est pair, si bien que deux paliers de durée $T/2$ tombent sur des nœuds (vrai pour $j\in\{4,\dots,36,38\}$).

  [SUPPOSÉ : les termes d'ordre supérieur de la masse dans $A_k$ sont négligés ; $\omega_G$ et $2n$ VÉRIFIÉS par `calc_p25.py`.]

- **(H2) Référence dynamiquement cohérente** *(trou identifié le 16)*. La référence vérifie exactement la dynamique de $\mathcal P_j$ :
  $$D_k:=\bar x_{k+1}-(A_k\bar x_k+B_k[\bar u_k;\bar\sigma_k]+c_k)=0\quad\text{pour } j\le k<N.$$
  Comme $c_k$ est construit pour que le modèle affine soit exact au point de linéarisation, (H2) équivaut à : $\bar x$ est une trajectoire du modèle non linéaire ZOH sous $\bar u$.

  **Ce n'est pas le cas dans le code.** `sub` renvoie l'état de la solution convexe (`mc_term_TR.py:86`, `xx.value`), qui sert de référence à la replanification suivante (`mc_ekf.py:164`). Cet état vérifie la dynamique linéarisée autour de l'*ancienne* référence, plus $\nu_{j'}$. On a donc $D_k=O(\lVert x-\bar x^{\text{old}}\rVert^2)+\nu_{j'}$, ce qui est non nul dès que $\nu_{j'}\neq0$. [VÉRIFIÉ : lecture du code]

  La proposition 3 traite le cas $D\ne0$.

- **(H3) Poussée.** La référence vérifie $\lVert\bar u_k\rVert\le\bar\sigma_k\le(1-\beta_{j'})\bar a_k$, avec $\bar z_k$ égal au point de Taylor des deux sous-problèmes $j'$ et $j$, et $\beta_j<\beta_{j'}$. On pose $\mu_j:=(\beta_{j'}-\beta_j)\min_{j\le k<N}\bar a_k=r_j\,\min_k\bar a_k$.

- **(H4) Boîte.** $\bar x_N=x_G+e_N$, avec $\tilde w_r:=w_r-\lVert e_N^r\rVert_\infty\ge0$ et $\tilde w_v:=w_v-\lVert e_N^v\rVert_\infty\ge0$.

- **(H5) Trust region et plancher (marges).** La correction construite plus bas engendre un écart $\Delta x(t)$. On suppose :
  - $\Delta_j\ge\max_t\lVert S_x^{-1}\Delta x(t)\rVert_\infty$ ;
  - $\bar h_k-h_{\text{plancher}}\ge\lVert\Delta r(t_k)\rVert_2$ pour $j<k<N$ (plancher linéarisé, de gradient unitaire).

  Le corollaire 2 donne une borne explicite de $\Delta x$.

- **(H6) (version probabiliste seulement) Saut exogène et gaussien.** $\delta_j\sim\mathcal N(0,\Sigma_j)$ avec $\Sigma_j\succ0$, et la loi de $\delta_j$ ne dépend pas du profil $\beta$.

## 3. Énoncés

**Coordonnées réduites.** On pose $\tau=(t-t_j)/T\in[0,1]$, $\xi=(\Delta r,\,T\Delta v)\in\mathbb R^3\times\mathbb R^3$ et $\alpha_i=T^2a_i$ (accélération du palier $i\in\{1,2\}$). On munit $\mathbb R^6$ de la norme $\lVert\xi\rVert_\star:=\max(\lVert\xi_1\rVert_2,\lVert\xi_2\rVert_2)$, et de même pour $\alpha=(\alpha_1,\alpha_2)$.

Pour la dynamique de (H1) en coordonnées réduites, on note $\Phi_j=\Phi(1,0)$ la transition et $L_j\in\mathbb R^{6\times6}$ l'application $\alpha\mapsto\xi(1)$ depuis $\xi(0)=0$, avec $\alpha_1$ sur $[0,\tfrac12]$ et $\alpha_2$ sur $[\tfrac12,1]$. On note $\Phi^0,L^0$ les mêmes objets pour le double intégrateur ($G=0$, $\omega=0$).

**Correction minimale.** On définit le problème convexe
$$m_j(\delta):=\min_{\alpha,\;d,\;e}\ \frac{\lVert\alpha\rVert_\star}{T^2}\quad\text{s.c.}\quad \Phi_j\,\xi_0+L_j\alpha=(d,\,Te),\ \ \lVert d\rVert_\infty\le\tilde w_r,\ \lVert e\rVert_\infty\le\tilde w_v,\qquad \xi_0=(\delta r,T\delta v).$$

### Lemme 1 (certificat calculable)

Sous (H1)–(H5), si
$$m_j(\delta)\,(1+\alpha\,\bar a_{\max}T)\le\mu_j,$$
alors $\mathcal P_j$ est faisable sans commande virtuelle.

De plus, $m_j$ est **convexe** en $\delta$.

### Corollaire 2 (forme explicite)

On pose $\chi_T:=\omega_G^2T^2+2nT$ et $\gamma_T:=e^{2\chi_T}-1$, et on suppose $14\gamma_T<1$. Composante par composante ($i=x,y,z$ du repère du site), on définit
$$\delta v'_i=\operatorname{sign}(\delta v_i)\,(\lvert\delta v_i\rvert-\tilde w_v)_+,\qquad s_i=\big(\lvert\delta r_i+T(\delta v_i-\tfrac12\delta v'_i)\rvert-\tilde w_r\big)_+,$$
$$g_j(\delta):=\frac{\big\lVert\big(T\lvert\delta v'_i\rvert+4s_i\big)_{i}\big\rVert_2}{T^2}.$$
Alors
$$m_j(\delta)\ \le\ \frac{g_j(\delta)+14\gamma_T\max(\lVert\delta r\rVert_2,\,T\lVert\delta v\rVert_2)/T^2}{1-14\gamma_T}.$$
Avec $w_v=0$, on a $g_j\le\lVert 4(\lvert\delta r_i\rvert-\tilde w_r)_++3T\lvert\delta v_i\rvert\rVert_2/T^2$, qui est la statistique du 15 en norme 2 : la v2 n'est jamais moins bonne que l'esquisse.

L'écart construit vérifie, pour tout $t$ :
$$\lVert\Delta r(t)\rVert_2\le2e^{2\chi_T}\big(\max(\lVert\delta r\rVert_2,T\lVert\delta v\rVert_2)+T^2\mu_j\big),\qquad \lVert\Delta v(t)\rVert_2\le\frac{2e^{2\chi_T}}{T}\big(\cdots\big),$$
ce qui rend (H5) vérifiable.

### Proposition 3 (référence non cohérente)

Si (H2) est remplacée par des défauts $D_k\neq0$, le lemme 1 et le corollaire 2 restent vrais en remplaçant $\delta$ par
$$\delta^{\text{eff}}:=\delta+\sum_{k=j}^{N-1}\Phi(t_j,t_{k+1})\,D_k,$$
c'est-à-dire les défauts ramenés au nœud $j$ par la transition inverse.

### Proposition 4 (version probabiliste)

Sous (H1)–(H6), on a $P(\mathcal P_j\text{ faisable sans }\nu)\ge F_j(r_j)$, avec
$$F_j(r):=P\big(m_j(\delta_j)\,(1+\alpha\bar a_{\max}T)\le r\,\min_k\bar a_k\big).$$
Pour un risque $\varepsilon_{\text{risk}}$, la libération
$$r_j\ \ge\ q_j(1-\varepsilon_{\text{risk}})$$
garantit la faisabilité avec probabilité au moins $1-\varepsilon_{\text{risk}}$, où $q_j(p)$ est le quantile d'ordre $p$ de $m_j(\delta_j)(1+\alpha\bar a_{\max}T)/\min_k\bar a_k$. Dans le modèle linéaire-gaussien de l'EKF,
$$\delta_j=\sum_{i\in(j',j]}\Phi(t_j,t_i)K_i\tilde y_i,\qquad \Sigma_j=\sum_{i}\Phi K_iS_iK_i^\top\Phi^\top,$$
où les $\tilde y_i\sim\mathcal N(0,S_i)$ sont les innovations, blanches. Les sauts de deux replanifications distinctes portent sur des fenêtres d'innovations disjointes : ils sont indépendants. On a alors $P(\text{toutes faisables})\ge\prod_jF_j(r_j)$, sous la réserve que la référence elle-même dépend des sauts passés (voir §4.5).

### Proposition 5 (allocation à budget fixe)

Sous (H6), chaque $r\mapsto F_j(r)$ est log-concave sur $[0,B_0]$. Le programme
$$\max_{r\ge0}\ \sum_{j\in\mathcal J}\log F_j(r_j)\quad\text{s.c.}\quad\sum_{j\in\mathcal J}r_j\le B_0$$
est donc convexe (objectif concave séparable, contraintes polyédrales). Tout maximum local est global, et les conditions de KKT s'écrivent : $\lambda_B\in\partial(\log F_j)(r_j)$ si $r_j>0$, et $\sup\partial(\log F_j)(0)\le\lambda_B$ sinon.

## 4. Preuves

### 4.1 Lemme de Grönwall pour (H1)

En coordonnées réduites, $\xi'=(A^0+E(\tau))\xi+\tilde B\alpha(\tau)$, avec
$$A^0=\begin{pmatrix}0&I\\0&0\end{pmatrix},\qquad E=\begin{pmatrix}0&0\\T^2G&-2T[\vec\omega\times]\end{pmatrix},\qquad \tilde B=\begin{pmatrix}0\\I\end{pmatrix}.$$

Comme $\lVert[\vec\omega\times]\rVert_2=n$ :
$$\lVert E\xi\rVert_\star=\lVert T^2G\xi_1-2T[\vec\omega\times]\xi_2\rVert_2\le\chi_T\lVert\xi\rVert_\star.$$
Par ailleurs $\Phi^0(\tau,s)\xi=(\xi_1+(\tau-s)\xi_2,\ \xi_2)$, donc $\lVert\Phi^0(\tau,s)\rVert_\star\le1+(\tau-s)\le2$.

La variation des constantes donne
$$\Phi(\tau,s)=\Phi^0(\tau,s)+\int_s^\tau\Phi^0(\tau,\sigma)E(\sigma)\Phi(\sigma,s)\,d\sigma.$$
D'où $\lVert\Phi(\tau,s)\rVert_\star\le2+2\chi_T\int_s^\tau\lVert\Phi(\sigma,s)\rVert_\star d\sigma$, et par le lemme de Grönwall $\lVert\Phi(\tau,s)\rVert_\star\le2e^{2\chi_T(\tau-s)}$. En réinjectant :
$$\lVert\Phi(\tau,s)-\Phi^0(\tau,s)\rVert_\star\le\int_s^\tau 2\chi_T\cdot2e^{2\chi_T(\sigma-s)}d\sigma=2\big(e^{2\chi_T(\tau-s)}-1\big)\le2\gamma_T.\tag{G1}$$

Comme $(L-L^0)\alpha=\int_0^1(\Phi-\Phi^0)(1,\sigma)\tilde B\alpha(\sigma)d\sigma$ et $\lVert\tilde B\alpha(\sigma)\rVert_\star\le\lVert\alpha\rVert_\star$ :
$$\lVert L_j-L^0\rVert_\star\le2\gamma_T,\qquad\lVert\Phi_j-\Phi^0\rVert_\star\le2\gamma_T.\tag{G2}$$

### 4.2 Le double intégrateur

Pour le double intégrateur, $L^0\alpha=\big(\tfrac38\alpha_1+\tfrac18\alpha_2,\ \tfrac12(\alpha_1+\alpha_2)\big)$. L'application est inversible, d'inverse $(p,q)\mapsto(4p-q,\ 3q-4p)$, donc $\lVert(L^0)^{-1}\rVert_\star\le7$. On vérifie directement que $\Phi^0(1,0)\xi_0=(\delta r+T\delta v,\,T\delta v)$.

On cherche $\alpha^0$ tel que $\Phi^0\xi_0+L^0\alpha^0=(d,Te)$. Avec $p=\delta r+T\delta v-d$ et $q=T(\delta v-e)$, on obtient $\alpha^0_1=-(4p-q)$ et $\alpha^0_2=-(3q-4p)$.

**Choix centré** (par axe) :
- $e_i=\operatorname{clip}(\delta v_i,\tilde w_v)$, donc $q_i=T\delta v'_i$ ;
- $d_i=\operatorname{clip}\big(\delta r_i+T\delta v_i-\tfrac12T\delta v'_i,\ \tilde w_r\big)$, donc $p_i=\tfrac12q_i+\operatorname{sign}(\cdot)\,s_i$.

Alors $\lvert4p_i-q_i\rvert=\lvert q_i\pm4s_i\rvert$ et $\lvert3q_i-4p_i\rvert=\lvert q_i\mp4s_i\rvert$, tous deux $\le T\lvert\delta v'_i\rvert+4s_i$. D'où $\lVert\alpha^0\rVert_\star\le T^2g_j(\delta)$.

Le centrage $p=q/2$ minimise $\max(\lvert4p-q\rvert,\lvert4p-3q\rvert)$ à $q$ fixé.

**Le choix centré n'est pas optimal.** Quand $d$ sature, la vitesse terminale libre de la boîte peut aussi compenser un résidu de position. Avec $\lvert\delta v_i\rvert<\tilde w_v$ et $s_i>0$, prendre $q_i=2s_i$ donne $\max=2s_i$ au lieu de $4s_i$.

Le $m_j$ exact, calculé par un SOCP par tirage avec `cvxpy`/Clarabel sur 300 sauts 3-D à $T$ = 180 s, vaut :
- **0,50 × $g_j$ en médiane** (min 0,50, max 0,80), avec 0 cas où $g_j<m_j$ ;
- **0,30 × la statistique du 15 en médiane**.

[VÉRIFIÉ : `check_g.txt` (1)-(2)] Le certificat exact $m_j$ est donc à préférer, y compris pour la couverture.

Comparaison à l'esquisse : avec $\tilde w_v=0$, $s_i\le(\lvert\delta r_i\rvert-\tilde w_r)_++\tfrac12T\lvert\delta v_i\rvert$, d'où la majoration annoncée au corollaire 2.

### 4.3 Correction pour la dynamique vraie (preuve du corollaire 2)

On cherche $\alpha$ tel que $\Phi_j\xi_0+L_j\alpha=(d,Te)$, avec les mêmes $(d,e)$. En soustrayant l'équation de $\alpha^0$, on obtient $L_j\alpha=L^0\alpha^0-(\Phi_j-\Phi^0)\xi_0$, soit
$$\big(I+(L^0)^{-1}(L_j-L^0)\big)\alpha=\alpha^0-(L^0)^{-1}(\Phi_j-\Phi^0)\xi_0.$$
Par (G2), $\lVert(L^0)^{-1}(L_j-L^0)\rVert_\star\le14\gamma_T<1$. La série de Neumann donne alors l'existence de $\alpha$ et
$$\lVert\alpha\rVert_\star\le\frac{\lVert\alpha^0\rVert_\star+14\gamma_T\lVert\xi_0\rVert_\star}{1-14\gamma_T}.$$
Ce point est admissible pour $m_j$, d'où le corollaire après division par $T^2$.

**Remarque.** Le résidu porte sur le saut **entier** $\xi_0$, pas sur la partie $\delta r'$ hors boîte. Avec gravité, la partie « absorbée par la boîte » dérive elle aussi. C'était une erreur de l'esquisse du 15. Son effet est d'ordre $2\gamma_T\tilde w_r$ sur le résidu, et il n'a pas été rechiffré sur le test du 16 [SUPPOSÉ : faible devant le conservatisme du reste].

**Bornes d'état.** On a $\xi(\tau)=\Phi(\tau,0)\xi_0+\int_0^\tau\Phi(\tau,\sigma)\tilde B\alpha$, donc $\lVert\xi(\tau)\rVert_\star\le2e^{2\chi_T}(\lVert\xi_0\rVert_\star+\lVert\alpha\rVert_\star)$, et $\lVert\alpha\rVert_\star\le T^2\mu_j$ sous la condition du lemme. D'où les bornes de $\Delta r$ et $\Delta v$ du corollaire.

### 4.4 Admissibilité dans $\mathcal P_j$ (preuve du lemme 1)

Soit $(\alpha,d,e)$ optimal pour $m_j(\delta)$. On pose :
- $u_k=\bar u_k+a_{i(k)}$, avec $a_i=\alpha_i/T^2$ ;
- $\sigma_k=\lVert u_k\rVert_2$ (la relaxation $\lVert u\rVert\le\sigma$ est serrée par construction) ;
- $x_k=\bar x_k+\Delta x(t_k)$, et $\nu\equiv0$.

On vérifie chaque contrainte.

1. **Dynamique.** Par (H2), $\bar x$ vérifie la dynamique affine. Par linéarité, $x=\bar x+\Delta x$ la vérifie aussi, avec $\nu=0$ : (H1) et la ZOH exacte sur des paliers constants qui tombent sur les nœuds font que $\Delta x(t_k)$ suit exactement $A_k,B_k$.

   La composante masse de l'écart vaut $z_k-\bar z_k=-\alpha\sum_{i<k}(\sigma_i-\bar\sigma_i)\Delta t$. Comme $\lvert\sigma_i-\bar\sigma_i\rvert\le\lVert a\rVert$, on a $\lvert z_k-\bar z_k\rvert\le\alpha T\lVert a\rVert$.

   Le couplage de la masse dans $A_k$ (accélération $\propto e^{-z}$) est d'ordre $\alpha T\lVert a\rVert\cdot\lVert\bar u\rVert$ ; il est négligé [SUPPOSÉ ; < 1 % de $\lVert a\rVert$ pour $T\le1620$ s].

2. **Poussée.** On a
   $$\lVert u_k\rVert\le(1-\beta_{j'})\bar a_k+\lVert a\rVert\le(1-\beta_j)\bar a_k\big(1-\alpha T\lVert a\rVert\big)\le(1-\beta_j)\bar a_k\,(1-(z_k-\bar z_k)).$$
   La deuxième inégalité est vraie dès que $\lVert a\rVert(1+(1-\beta_j)\alpha\bar a_kT)\le(\beta_{j'}-\beta_j)\bar a_k$, ce qu'implique $m_j(1+\alpha\bar a_{\max}T)\le\mu_j$.

   Ordre de grandeur : $\alpha\bar a T$ = 0,009 à $T$ = 180 s et 0,08 à 1620 s, avec $\alpha=1/(370\cdot9{,}81)$.

3. **Boîte.** $x_N=\bar x_N+(d,e)=x_G+e_N+(d,e)$. Par (H4) et $\lVert d\rVert_\infty\le\tilde w_r$, $\lVert e\rVert_\infty\le\tilde w_v$, chaque composante est dans la boîte.

4. **Plancher et trust region.** Par (H5).

Donc $\mathcal P_j$ admet un point avec $\nu=0$. ∎

**Convexité de $m_j$.** $L_j$ est inversible : c'est vrai pour $L^0$, et pour $L_j$ par (G2) dès que $14\gamma_T<1$ ; plus généralement on le vérifie numériquement (§5.2). On a alors $\alpha=L_j^{-1}((d,Te)-\Phi_j\xi_0)$, affine en $(\delta,d,e)$. L'objectif $\lVert\alpha\rVert_\star$ est une norme d'une fonction affine, donc conjointement convexe en $(\delta,d,e)$. La minimisation partielle d'une fonction conjointement convexe sur un convexe (la boîte en $(d,e)$) donne une fonction convexe de $\delta$ (Boyd & Vandenberghe, §3.2.5) [SUPPOSÉ : cité de mémoire, livre non relu ; le résultat est standard].

### 4.5 Preuve des propositions 3 à 5

**Proposition 3.** Avec des défauts, la référence vérifie $\bar x_{k+1}=A_k\bar x_k+B_k\bar w_k+c_k+D_k$. On cherche $x$ avec $\nu=0$, et l'écart $x-\bar x$ vérifie
$$\Delta x_{k+1}=A_k\Delta x_k+B_k\Delta w_k-D_k.$$
Pour que $\Delta x_N=(d,e)$, il faut que $\Phi(t_N,t_j)\delta-\sum_k\Phi(t_N,t_{k+1})D_k+L\alpha=(d,e)$, c'est-à-dire, après multiplication par $\Phi(t_j,t_N)$, la même équation avec $\delta^{\text{eff}}$. (Le signe dépend de la convention de $D_k$, sans effet sur les normes.) ∎

Lecture : un résidu $\nu_{j'}$ de la replanification précédente devient un **saut endogène** au nœud $j$. C'est la forme analytique de l'observation du 16 (A3 du Théoricien, cycle 1 : $\lVert\delta v_{38}\rVert_\infty>0{,}1$ m/s exactement quand $\nu_{36}>10^{-3}$).

Cela explique aussi pourquoi la boîte isotrope de 70 m n'a rien changé : agrandir $\tilde w_r$ n'aide pas si $\delta^{\text{eff}}$ est dominé par un défaut de vitesse, qui dérive en position de $T\,\delta v^{\text{eff}}$. [SUPPOSÉ : défauts non tracés ; à mesurer dans le MC.]

**Proposition 4.**
- L'événement $\{m_j(\delta_j)(1+\alpha\bar a_{\max}T)\le\mu_j\}$ est inclus dans « $\mathcal P_j$ faisable sans $\nu$ » par le lemme 1. L'inégalité de probabilités en découle, et la contrainte sur le quantile en est la réécriture.
- Expression du saut : dans le modèle linéaire, la référence $\bar x$ et l'estimé propagé $\hat x^-$ suivent la même dynamique sous la même commande. Entre $j'$ et $j$, l'écart $\hat x-\bar x$ ne change donc qu'aux mises à jour, d'où $\hat x_i^+-\hat x_i^-=K_i\tilde y_i$. Le saut au nœud $j'$ est absorbé dans le plan $j'$ par construction, puisque $x_{j'}=\hat x_{j'}$.
- Les innovations d'un filtre de Kalman optimal sont blanches et gaussiennes ; elles sont indépendantes sur des fenêtres disjointes, d'où l'indépendance des $\delta_j$.
- Le produit $\prod F_j$ suppose aussi que $\tilde w_r$, $\tilde w_v$, $\bar a_k$ et les marges de (H5) ne dépendent pas des sauts passés. C'est le cas empiriquement pour $e_N^r$, nul sur 800 replanifications (Théoricien, 16 nov., cycle 1, A10), mais pas en général [SUPPOSÉ].
- À défaut, la borne de Boole $P(\text{toutes})\ge1-\sum_j(1-F_j)$ ne demande aucune indépendance. ∎

**Proposition 5 (Prékopa).**

*Théorème utilisé* (Prékopa 1973 ; énoncé dans Saumard & Wellner 2014, Th. 3.3, arXiv:1404.5886, §3.1.3) : si $p$ est log-concave sur $\mathbb R^{m+n}$, alors la marginale $q(y)=\int_{\mathbb R^m}p(x,y)\,dx$ est log-concave.

L'énoncé est vérifié dans la revue (définitions §2, Th. 3.3) ; la revue n'a pas été lue en entier, et l'article de Prékopa reste inaccessible (403 le 16).

*Application.* Fixons $j$ et $c:=\min_k\bar a_k/(1+\alpha\bar a_{\max}T)>0$. On pose
$$p(r,\delta)=\mathbf 1_{[0,B_0]}(r)\ \mathbf 1_{K}(r,\delta)\ \varphi_{\Sigma_j}(\delta),\qquad K=\{(r,\delta):m_j(\delta)\le c\,r\}.$$

Vérification des hypothèses :
- (a) $K$ est convexe : c'est le sous-niveau de la fonction convexe $(r,\delta)\mapsto m_j(\delta)-cr$ (§4.4). $\mathbf 1_K$ et $\mathbf 1_{[0,B_0]}$ sont donc log-concaves.
- (b) $\varphi_{\Sigma_j}$ est log-concave : $\log\varphi$ est une quadratique concave puisque $\Sigma_j\succ0$. Si $\Sigma_j$ est singulière, on se restreint à son support affine ; l'argument est le même.
- (c) Un produit de fonctions log-concaves est log-concave.
- (d) $p$ est intégrable, de masse ≤ $B_0$ ; normalisée, c'est une densité log-concave.

La marginale vaut $q(r)=F_j(r)$ sur $[0,B_0]$, qui est donc log-concave. La somme séparable de fonctions concaves sur un polyèdre est un programme convexe. ∎

*Où les hypothèses tombent :*
- (i) **Exogénéité (H6)**, au nœud 38 dès que $\nu_{36}\ne0$ : par la proposition 3, $\delta^{\text{eff}}_{38}$ dépend de $\beta_{36}$, et la loi du saut dépend de $r$.
- (ii) **Statistique utilisée.** Il faut une statistique convexe en $\delta$. C'est le cas de $m_j$, de la statistique du 15, et de la majoration du corollaire 2 si l'on remplace $g_j$ par sa forme non centrée. En revanche, la forme **centrée** $g_j$ **n'est pas convexe** : le seuillage $\delta v'$ entre dans une valeur absolue, et le test du point milieu en 1-D échoue sur 4077 paires sur 20 000 [VÉRIFIÉ : `check_g.txt` (3)]. L'allocation doit donc utiliser $m_j$ (un petit programme convexe par tirage), ou accepter une log-concavité seulement empirique.
- (iii) **$F_j$ empirique.** Elle est en escalier ; sa log-concavité n'est qu'approchée. Dans le cas jouet, la dérivée seconde discrète maximale de $\log F$ vaut $+3\cdot10^{-4}$ (bruit d'échantillonnage) [VÉRIFIÉ : `calc_p25.txt`].

## 5. Ce que valent les constantes (calculs `calc_p25.py`, sortie `calc_p25.txt`)

### 5.1 Grönwall

| nœud $j$ | $T$ (s) | $\chi_T$ | $\gamma_T$ | $14\gamma_T$ | facteur exact (calc (b)) |
|---|---|---|---|---|---|
| 4 | 1620 | 2,56 | 165 | 2309 | 0,346 |
| 28 | 540 | 0,322 | 0,90 | 12,7 | 0,038 |
| 32 | 360 | 0,156 | 0,37 | 5,1 | 0,017 |
| 36 | 180 | 0,0485 | 0,10 | 1,43 | 0,0048 |
| 38 | 90 | 0,0169 | 0,034 | **0,48** | 0,0022 |

[VÉRIFIÉ : `calc_p25.txt` (a), (b)]

**Le corollaire 2 n'est applicable qu'au nœud 38** ($14\gamma_T<1$). La borne de Grönwall est démontrée, mais trop grossière d'un facteur 100 environ : la constante 7 de $(L^0)^{-1}$ et le facteur 2 de $\Phi^0$ se multiplient.

Le **lemme 1 n'a pas ce défaut**. Le certificat $m_j$ se calcule avec les vraies matrices $A_k,B_k$ du RTI (6×6, un QP minuscule). Dans un modèle à coefficients constants (gradient au sol plus Coriolis), l'écart relatif exact entre la correction vraie et celle du double intégrateur, $\lVert L^{-1}\Phi-(L^0)^{-1}\Phi^0\rVert/\lVert(L^0)^{-1}\Phi^0\rVert$ en coordonnées réduites, vaut **0,5 % au nœud 36 et 3,8 % au nœud 28**. L'ancien facteur $(1+\gamma_T)=1{,}19$ à $T=180$ s surestimait donc l'effet de la gravité d'un facteur 40, sans être démontré.

[VÉRIFIÉ : `calc_p25.txt` (b) ; SUPPOSÉ : représentativité du modèle à coefficients constants (orientation $\vec\omega$ approchée)]

**Recommandation pour le papier.** Énoncer le lemme 1 (certificat exact) comme résultat principal. Le corollaire 2 sert d'illustration qualitative et de borne au nœud 38. Le test exact du 16 (0 faux « faisable » sur 800) doit être refait avec $m_j$ et les $A_k,B_k$ du code : sans le facteur $(1+\gamma_T)$, la couverture passait de 11 à 59 sur 392, et avec la tolérance $w_v$ de 55 à 84.

### 5.2 Tolérance en vitesse de la boîte

La forme centrée exploite $w_v$ = 0,5 m/s. Dans le cas jouet 1-D (§6), la médiane de l'exigence aux nœuds 32 à 38 tombe à **0** : le saut médian est absorbé par la boîte seule. Avec la statistique du 15, elle vaut 0,22 / 0,34 / 0,37 % [VÉRIFIÉ : `calc_p25.txt` (c)].

En 3-D, cela reste à mesurer sur les traces : refaire `l2_exact.py` avec $g_j$ ou $m_j$.

## 6. Positionnement par rapport à Leung & Kolmanovsky (2023)

Référence : J. Leung, I. V. Kolmanovsky, « Time-distributed optimization for shrinking horizon MPC », IFAC-PapersOnLine 56-2 (2023) 9429–9435. Lu en entier, `papiers/1-s2.0-S2405896323005876-main.pdf`, 7 p.

**Leur résultat.**
- Cadre : système LTI $x_{k+1}=Ax_k+Bu_k+d_k$, contraintes d'entrée seules (Hyp. 1–2), coût quadratique avec $Q\succ0$ et $P$ solution de Riccati (Hyp. 3), ensemble terminal remplacé par une pénalité $\lambda F$ (§2, éq. 3), état mesuré.
- La marge $\beta$ porte sur la fonction valeur : $V_N(x_0)\le\ell+(N-1)\gamma+\lambda\alpha-\beta$ (Hyp. 11).
- **Th. 15** : pour toute suite décroissante $\beta_k\to0$ avec $\beta_k\le(N-k)\gamma$, si $\lVert w_k\rVert\le\bar w_k=\rho_k^{-1}\big(\bar V_{k+1}^{1/2}-[\bar V_{k+1}-(\beta_k-\beta_{k+1})]^{1/2}\big)$, alors $x_N\in\Omega$.
- **Rem. 17** : la somme des $\Delta\beta_k$ vaut $\beta$, donc tolérer plus à un pas, c'est tolérer moins ailleurs (leur Fig. 1 compare trois profils choisis à la main).
- Outil : le Lemme 5, qui dit que $\sqrt V$ est lipschitzienne en norme $W_k$, repris de Liao-McPherson et al. (2021).

**Ce qui est transposé** (à citer comme tel) : le mécanisme « une marge décroissante, sa *libération* entre deux pas absorbe une perturbation », et l'arbitrage de budget de la Rem. 17.

**Ce qui est nouveau ici.**
1. **Grandeur de la marge.** Elle porte sur la contrainte de poussée et non sur la fonction valeur. Le certificat (lemme 1) s'obtient par construction explicite, sans propriété lipschitzienne de $V$. Il vaut pour un coût en ergols ($\ell_1$) sans coût d'état, cas où le Th. 15 est **inapplicable** : avec $Q=0$, on a $\gamma=\alpha\lambda^P_{\min}(Q)=0$, donc $\beta_k\in(0,(N-k)\gamma]$ est vide. Le Lemme 5 suppose en outre un coût quadratique.
2. **Contraintes d'état et terminales dures** (boîte, plancher, trust region), contre des contraintes d'entrée seules chez eux. Système LTV non linéaire linéarisé, avec gravité et Coriolis.
3. **Le trou (H2) et la proposition 3.** Dans un RTI, la référence n'est pas une trajectoire exacte ; ses défauts deviennent des sauts endogènes. Chez eux, l'erreur d'optimisation $e_k$ joue un rôle voisin ($w_k=d_k+B\Xi e_k$, éq. 10), mais elle est supposée bornée, pas engendrée par la marge elle-même.
4. **Version probabiliste.** Le saut est l'innovation de l'EKF, gaussienne donc non bornée ; on obtient une garantie en probabilité par quantile et une indépendance entre nœuds par blancheur des innovations. Chez eux, la perturbation est bornée et l'état mesuré (Hyp. 18).
5. **Allocation optimisée.** Le profil $\beta^\star$ est la solution d'un programme log-concave (proposition 5, Prékopa), là où ils comparent des profils fixés.
6. **Résultat négatif chiffré** : 37 % de réserve pour une garantie à 95 % par nœud (Théoricien, 16 nov., cycle 1, A4).

## 7. Comparaison demandée : la marge de Leung & Kolmanovsky donnerait-elle une allocation comparable à $\beta^\star$ ?

**Réponse courte : non.** La transposition directe est inapplicable à notre coût ; un cas jouet où elle s'applique ne certifie presque rien.

**(a) Analytique.**
- **Applicabilité.** Notre coût est $-100\,(z_N-z_0)+\lambda\lVert\nu\rVert_1+J_g$ (`mc_term_TR.py:81`), sans coût d'état : $\gamma=0$ et le Th. 15 ne s'applique pas. Il faudrait ajouter un coût de suivi $\lVert x-x_G\rVert_Q^2$, ce qui change la trajectoire et n'est plus l'optimum en ergols.
- **Sens de variation.** En 1-D vertical, pour une descente optimale en ergols (chute puis pleine poussée), la valeur vaut $V=\sqrt{\bar a/(\bar a-g_E)}\sqrt{v^2+2g_Eh}$. Elle ne dépend que de l'énergie mécanique et **décroît** quand l'estimé révèle que le véhicule est plus bas, alors que c'est la direction dangereuse : la marge sur $V$ ne mesure pas la distance à l'infaisabilité. [VÉRIFIÉ : algèbre ci-dessous]

  Dérivation : on rejoint la courbe d'arrêt $h_s=v_s^2/(2(\bar a-g_E))$ par conservation de l'énergie, $v_s^2=(v^2+2g_Eh)(\bar a-g_E)/\bar a$, puis $\Delta v=\bar a\,v_s/(\bar a-g_E)$. Chez eux, cette information est portée par $\lambda F$ : le niveau $\Upsilon$ n'approche l'ensemble atteignable que pour $\lambda$ grand (Th. 10).
- **Loi d'échelle.** Notre exigence croît comme $1/T^2$ (autorité $\mu T^2$). Celle de L&K est $\Delta\beta\approx2\sqrt{\bar V}\,\lVert w\rVert_{W}$, avec $W_k$ le bloc d'état du coût condensé (coût de la réponse libre), qui *décroît* avec $T$ hors terme $\lambda P$. Les deux allocations n'ont donc pas de raison d'être proportionnelles.

**(b) Cas jouet 1-D vertical** (`calc_p25.py` (c), (c′)).
- Modèle : double intégrateur vertical, pas de 45 s, nœuds 28, 32, 36, 38.
- Sauts gaussiens : $\sigma$ tirés des $q_{95}$ du KF du 16 divisés par 2,39 ; nœud 32 interpolé, corrélation $h$–$v$ ignorée [SUPPOSÉ].
- Boîte 30 m / 0,5 m/s, budget 3 %.

| méthode | libérations aux nœuds 28 / 32 / 36 / 38 | parts du budget | $F_j$ |
|---|---|---|---|
| lemme v2 (centré, $w_v$) | 0,84 / 0,96 / 1,14 / 0 % | 0,29 / 0,33 / 0,39 / 0 | 0,997 / 0,995 / 0,984 / 0,998 |
| statistique du 15 ($w_v=0$) | 0,53 / 0,62 / 0,90 / 0,95 % | 0,18 / 0,21 / 0,30 / 0,32 | 0,97 / 0,95 / 0,92 / 0,91 |
| $\beta^\star$ du 16 (3-D, rappel) | 0,69 / 0,71 / 0,79 / 0,81 % | 0,23 / 0,24 / 0,26 / 0,27 | — |
| L&K, Th. 15 (4 jeux de poids $Q,R,\lambda$) | — | — | **≤ 0,022 par nœud**, même en libérant toute la marge admissible $(N-j)\gamma$ au seul nœud $j$ |

[VÉRIFIÉ : `calc_p25.txt`]

La ligne « lemme v2 » utilise la borne $g_j$, qui est non convexe et vaut au moins $m_j$. C'est donc un résultat conservateur ; le $F_j$ empirique y reste log-concave au bruit près. Avec $m_j$, les exigences seraient environ divisées par 2 (§4.2).

Pourquoi L&K donne si peu : la tolérance $\bar w$ est plafonnée par $\sqrt{\bar V}-\sqrt{\bar V-(N-j)\gamma}$, et elle ne vaut que 0,11 à 0,13 fois la médiane de $\lVert w\rVert_W$ pour tous les poids essayés. Avec $\lambda=10^3$, la probabilité tombe à 0. Leur garantie n'atteint pas le régime de nos sauts de navigation.

La forme du profil (croissant vers la fin pour nous) n'est même pas comparable, puisque $F^{LK}$ reste quasi nul pour tout budget.

**Conclusion pour le papier.** La comparaison naturelle est un paragraphe, pas une expérience. On cite L&K pour le mécanisme, puis on explique en trois phrases pourquoi leur certificat ne s'applique pas (coût sans état, sens de la valeur, échelle) et on donne le chiffre jouet.

La borne 1-D $\beta(h)=(1-1/N_0)\Delta h/h$ du 16 est un troisième point de comparaison, non refait ici : il faut l'altitude nominale aux nœuds 28 à 38, non relue.

## 8. Cohérence des notations (table de ROADMAP.md)

| symbole | collision | proposition |
|---|---|---|
| $\rho_k$ (esquisse du 15 : accélération max) | $\rho$ = rapport SCvx ; $\rho_E$ = densité (note) ; $\rho_k=\lambda_{\max}(W_k)^{1/2}$ chez L&K | $\bar a_k$ |
| $\lambda_B$ | déjà distinct de $\lambda$ (commande virtuelle) ; mais $\lambda$ chez L&K = poids terminal | garder $\lambda_B$ ; écrire $\lambda_{\text{LK}}$ pour L&K |
| $\beta$ | réserve de poussée (nous) / marge de valeur (L&K) | écrire $\beta^{\text{LK}}_k$ pour la leur |
| $\gamma_T$ | $\gamma$ de L&K (borne basse du coût d'étage) ; $\gamma$ angle de visée (13 nov.) | garder $\gamma_T$ (indice obligatoire), **redéfini** $e^{2\chi_T}-1$ |
| $\kappa$ | gain de trust region (14 nov.) ; constante de Newton (Frey) ; $\kappa(H)$ conditionnement chez L&K | non utilisé ici ; $\kappa_b$ déjà réservé au blow-down |
| $\nu$ | commande virtuelle (nous) ; $\nu_k=\lVert W^{1/2}B\rVert$ chez L&K | innovation notée $\tilde y_i$ |
| $\alpha$ | $1/(I_{sp}g_0)$ (nous) ; niveau de $\Omega$ chez L&K ; champ du capteur (13 nov.) | $\alpha_i$ indicé pour les accélérations réduites (à renommer $\hat a_i$ si gênant) |
| $\Omega$ | potentiel CR3BP / ensemble terminal L&K | $\Omega_{\text{LK}}$ |
| $T$ | poussée (note) / horizon | $T_j$ dans le papier |
| $K_i$ | $K$ = itérations SCvx | $K_i$ indicé, local |
| $\delta$ | saut d'estimé (P25) **et** déficit relatif de poussée (12 nov., table) | **collision réelle** : renommer le saut $\delta x_j$ ou $\boldsymbol\delta_j$ |
| $\varepsilon_{\text{risk}}$ | conforme à la table | — |

Nouveaux symboles à ajouter : $\bar a_k$, $T_j$, $\omega_G$, $\chi_T$, $\gamma_T$ (redéfini), $\xi$, $\alpha_i$, $\Phi_j$, $L_j$, $D_k$, $\delta^{\text{eff}}$, $\tilde w_v$, $m_j$, $g_j$, $\tilde y_i$, $K_i$, $S_i$, $\Sigma_j$.
