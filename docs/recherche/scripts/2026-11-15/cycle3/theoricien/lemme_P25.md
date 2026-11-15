# Lemme P25 : faisabilité garantie d'une replanification (Théoricien, nuit du 15 nov. 2026, cycle 3)

**Notations** (repo : $S_x$, $\Delta_j$, $\beta_j$, $\rho$, $x_G$). Nouveaux symboles : $\delta=(\delta r,\delta v)$, $\mu_j$, $w_r$, $e_N$, $T$, $\omega$, $\gamma_T$.

**Cadre.** On replanifie au nœud $j$, sur l'horizon $[t_j,t_N]$ de durée $T=t_N-t_j$.
- La **référence** $(\bar x,\bar u)$ est le plan issu de la replanification précédente $j'$ ($j'=j-4$, ou $j'=36$ pour $j=38$). Elle vérifie la contrainte de poussée $\lVert\bar u_k\rVert\le(1-\beta_{j'})\rho_k$, le plancher et la boîte terminale. Son état terminal vaut $\bar x_N=x_G+e_N$.
- Le **saut d'estimé** vaut $\delta=\hat x_j-\bar x_j$.
- Le **sous-problème** convexifié au nœud $j$ impose :
  - la dynamique linéarisée ZOH autour de $\bar x$ ;
  - $\lVert u_k\rVert\le\sigma_k\le(1-\beta_j)\rho_k$ ;
  - le plancher aux nœuds $j<k<N$ ;
  - $x_N\in x_G+\{\lVert r\rVert_\infty\le w_r,\ \lVert v\rVert_\infty\le w_v\}$ (porte dure : $w=0$) ;
  - la trust region $\lVert S_x^{-1}(x_k-\bar x_k)\rVert_\infty\le\Delta_j$.

**Marge d'autorité.** $\mu_j:=\min_{k\ge j}\,(\beta_{j'}-\beta_j)\,\rho_k$. C'est la **différence** des réserves (correction du Reviewer, cycle 2). Avec $\beta$ décroissant linéairement, $\mu_j=0{,}03\,\rho\,(j-j')/40$. Avec $\beta$ constant, $\mu_j=0$.

## Énoncé

On suppose :
- **(i)** **Dynamique.** Sur l'horizon, la dynamique linéarisée est celle d'un double intégrateur plus un gradient de gravité $G(t)$, avec $\lVert G\rVert\le\omega^2$ et $\omega=\sqrt{2GM/R^3}\approx9{,}5\cdot10^{-4}$ s⁻¹. La variation de masse due à la correction est négligée dans $\rho_k$ : elle est d'ordre $\alpha\,m\,\mu T$, soit un effet relatif < 10⁻³. On note $N-j$ pair, pour que deux paliers de durée $T/2$ tombent sur des nœuds.
- **(ii)** **Trust region.** $\Delta_j\ \ge\ \max_t\lVert S_x^{-1}\Delta x(t)\rVert_\infty$, avec $\lVert\Delta r(t)\rVert_\infty\le\lVert\delta r\rVert_\infty+t\lVert\delta v\rVert_\infty+\mu_jt^2/2$ et $\lVert\Delta v(t)\rVert_\infty\le\lVert\delta v\rVert_\infty+\mu_jt$.
- **(iii)** **Plancher.** $\bar h_k-h_{\text{plancher}}\ \ge\ \lVert\delta r\rVert_\infty+T\lVert\delta v\rVert_\infty+\mu_jT^2/2$ pour $j<k<N$.

Avec $\tilde w_r:=w_r-\lVert e_N^r\rVert_\infty$ (marge de boîte restante autour de la référence) et $\gamma_T:=e^{\omega T}-1$, si
$$\frac{4\,(\lVert\delta r\rVert_\infty-\tilde w_r)_+}{T^2}+\frac{3\,\lVert\delta v\rVert_\infty}{T}\ \le\ \frac{\mu_j}{\sqrt3\,(1+\gamma_T)},$$
alors le sous-problème admet un point admissible avec une commande virtuelle $\nu=0$.

## Preuve, par construction

1. **Saut résiduel.** On pose, composante par composante, $\delta r'=\operatorname{sign}(\delta r)\,(|\delta r|-\tilde w_r)_+$ et $\delta v'=\delta v$. La boîte absorbe donc $\delta r-\delta r'$, de module ≤ $\tilde w_r$ par axe. La vitesse est corrigée en entier : un résidu de vitesse $\epsilon_v$ dériverait de $T\epsilon_v$ en position. C'est l'erreur de la version du cycle 2, où un terme en $(\cdot)_+$ portait aussi sur $\delta v$. Le test L2 a montré cette erreur : 4 à 17 cas « prédits faisables » s'y révèlent infaisables.
2. **Correction sur deux paliers.** Pour le double intégrateur, on prend l'accélération $a_1$ sur $[t_j,t_j+T/2]$ et $a_2$ sur $[t_j+T/2,t_N]$, avec
   $$a_1=-\tfrac{4\,\delta r'}{T^2}-\tfrac{3\,\delta v'}{T},\qquad a_2=\tfrac{4\,\delta r'}{T^2}+\tfrac{\delta v'}{T}.$$
   On vérifie que $\Delta v(T)=\delta v'+(a_1+a_2)T/2=0$ et que $\Delta r(T)=\delta r'+T\delta v'+a_1\tfrac{3T^2}{8}+a_2\tfrac{T^2}{8}=0$. Par l'inégalité triangulaire, $\max(\lVert a_1\rVert_\infty,\lVert a_2\rVert_\infty)\le 4\lVert\delta r'\rVert_\infty/T^2+3\lVert\delta v\rVert_\infty/T$. On a donc $\lVert a_i\rVert_2\le\sqrt3\,\lVert a_i\rVert_\infty$.
3. **Poussée.** On prend $u_k=\bar u_k+a_{i(k)}$ et $\sigma_k=\lVert u_k\rVert$. Alors $\sigma_k\le\lVert\bar u_k\rVert+\lVert a\rVert_2\le(1-\beta_{j'})\rho_k+\mu_j\le(1-\beta_j)\rho_k$ : la poussée est admissible, et la relaxation $\lVert u\rVert\le\sigma$ est serrée par construction.
4. **Gravité (Grönwall).** Avec le gradient, l'écart $\Delta x$ suit $\dot{\Delta r}=\Delta v$, $\dot{\Delta v}=G\Delta r+\Delta a$. Le résidu terminal dû à $G$ est borné par $\gamma_T$ fois la norme de la correction. Une correction amplifiée de $(1+\gamma_T)$, résolue sur la dynamique exacte, existe : c'est le même argument de rang sur la matrice de commandabilité à deux paliers, qui est inversible et à $\gamma_T$ près de celle du double intégrateur. D'où le facteur $(1+\gamma_T)$ dans la condition. Ordre de grandeur : $\gamma_T$ = 0,19 à $T$ = 180 s, 0,09 à 90 s. **[Esquisse : la constante exacte demande d'écrire l'inverse perturbé ; c'est la seule étape non rédigée en entier.]**
5. **Contraintes d'état.** La trajectoire $\bar x+\Delta x$ reste dans la trust region par (ii) et au-dessus du plancher par (iii). Son état terminal vaut $\bar x_N+(\delta r-\delta r',\ 0)$, qui appartient à la boîte. Le point est admissible avec $\nu=0$. ∎

## Remarques

- **Condition suffisante, non nécessaire.** Sur les traces E_orb (porte dure), le lemme ne garantit que 5 des 739 replanifications observées faisables, quand on prend $\lVert\delta v\rVert$ égal à l'erreur d'estimé. Il est très conservateur, parce qu'il impose la même correction à tous les axes et néglige la rotation de poussée.
- **Ce qu'il explique.** À poussée maximale ($\lVert\bar u\rVert=(1-\beta_{j'})\rho$), seule la *libération* de réserve $\beta_{j'}-\beta_j$ donne de l'autorité. Une réserve constante n'en donne aucune (mesuré au cycle 2 : 13/20 contre 19/20). Une porte dure aux nœuds 36 et 38 ne tolère que des sauts de l'ordre du mètre.
- **Boucle fermée.** Le lemme n'est pas prouvable ici : un filtre de Kalman produit des sauts gaussiens, donc non bornés. On n'a que $P(\text{faisable au nœud }j)\ge P\big(g_j(\delta_j)\le\mu_j/(\sqrt3(1+\gamma_T))\big)$, avec $g_j$ le membre de gauche, convexe en $\delta$. Voir `RAPPORT.md` (L3).
