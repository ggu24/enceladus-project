# P18 — Convexification sans perte (LCvx) avec une borne de poussée dépendant de la masse

Théoricien, cycle 4, nuit du 12 nov. 2026. Statut : esquisse de preuve rédigée, **relue par le Reviewer au cycle 4** (encadré ci-dessous), à valider par Aug et Tomohiro. Les références au
principe du maximum avec contraintes mixtes sont citées de mémoire [SUPPOSÉ]. Sigles : LCvx (*lossless convexification*),
PMP (principe du maximum de Pontryagin), A&P (Açıkmeşe & Ploen 2007, JGCD 30(5)).


> **Relecture du Reviewer (cycle 4, 12 nov. 2026)** — Étapes 1 et 2 justes ; PMP (§3), adjoint et transversalité justes ; à écrire explicitement : le cas $p_0 = \nu = 0$ (alors $p_m \equiv 0$ par unicité, tous les multiplicateurs nuls) ; ajouter que $\rho$ est lipschitzienne et l'ensemble de vitesse compact. **Le « contre-exemple heuristique » du §4 pour $\rho' < 0$ est trompeur** : par le théorème de relaxation (Filippov–Ważewski, Warga, Gamkrelidze ; cité de mémoire), l'ensemble relaxé $\{\lVert T\rVert \le \Gamma \le \rho(m)\}$ est l'enveloppe convexe de $\{\lVert T\rVert = \Gamma \le \rho(m)\}$, donc en temps continu la **valeur** du problème relaxé égale celle du problème d'origine quel que soit le signe de $\rho'$ ; l'hypothèse $\rho' \ge 0$ ne sert qu'à l'**atteinte**. Aucun contre-exemple numérique trouvé (double intégrateur 1-D, borne décroissante ou croissante, 60 nœuds : écart nul). Le §5.1 (multi-tirs) est plausible mais à détailler (états $m_s^{(j)}$ constants par tir). **Conclusion** : un lemme de section, corollaire court d'Açıkmeşe & Ploen 2007 ; le seul angle encore ouvert est le temps discret (Luo, Spada & Açıkmeşe : jusqu'à $n_x - 1$ nœuds lâches).

## 1. Problème

État $x = (r, v, m)$, $r, v \in \mathbb R^3$ (repère du site, tournant), $m > 0$. Commande : poussée $T \in \mathbb R^3$.

$$\dot r = v,\qquad \dot v = g(r, v) + \frac{T}{m},\qquad \dot m = -\alpha(m)\,\lVert T\rVert ,$$

où $g(r,v)$ regroupe la gravité d'Encelade (point-masse + $J_2$), la marée de Saturne, Coriolis et centrifuge ($g$ est $C^1$,
affine en $v$), et $\alpha(m) = 1/(I_{sp}(m)\,g_0) > 0$ ($\alpha$ constant dans le cas de base, §5 pour $I_{sp}(m)$).

Borne de poussée dépendant de la masse (blow-down d'un tampon, de Groot 1997 ; cycle 2) :

$$\lVert T\rVert \le \rho(m),\qquad \rho(m) = T_0\Big(1 - k\,\frac{m_s - m}{m_{\text{tank}}}\Big),\quad k \ge 0 ,$$

où $m_s$ est la masse au début du tir. On a $\rho'(m) = T_0 k / m_{\text{tank}} \ge 0$ : **la poussée maximale baisse à mesure
qu'on consomme**. Pas de poussée minimale ($T_{\min} = 0$, comme dans le code).

Problème $(P)$ : minimiser $\int_0^{t_f}\lVert T\rVert\,dt$ (ce qui revient à maximiser $m(t_f)$), avec $x(0)$ donné,
$r(t_f) = 0$, $v(t_f) = 0$, $m(t_f) \ge m_{\text{dry}}$, $t_f$ fixé ou libre.

Relaxation $(R)$ (A&P) : on introduit $\Gamma$ et on remplace la contrainte par

$$\lVert T\rVert \le \Gamma \le \rho(m),\qquad \dot m = -\alpha(m)\,\Gamma,\qquad \text{coût } \int_0^{t_f}\Gamma\,dt .$$

*Sans perte* signifie : toute solution optimale de $(R)$ vérifie $\lVert T(t)\rVert = \Gamma(t)$ presque partout, donc est
admissible et optimale pour $(P)$.

## 2. Hypothèses

- **(H1) Non-atteignabilité balistique** (hypothèse d'A&P) : l'arc balistique $T \equiv 0$ sur $[0, t_f]$ (pour tout $t_f$
  admissible si $t_f$ est libre) n'atteint pas $r = 0$, $v = 0$. C'est vrai pour notre freinage, qui part de 199 km du site à 208 m/s.
- **(H2) Borne positive** : $\rho(m) > 0$ sur $[m_{\text{dry}}, m_0]$, avec $\rho$ de classe $C^1$. Pour le blow-down :
  $k\,(m_s - m_{\text{dry}}) < m_{\text{tank}}$. Pour un tampon unique, cela donne $k < 1$.
- **(H3) Monotonie de la borne** : $\rho'(m) \ge 0$. C'est **l'hypothèse supplémentaire** par rapport à A&P, qui ont $\rho' = 0$.
- **(H4) Contraintes d'état pures** (altitude $\ge 0$, cône d'approche) actives seulement sur un ensemble de mesure nulle. Dans le
  code, l'altitude est imposée aux nœuds et n'est active qu'à $t_f$. Le cas d'arcs de contrainte d'état actifs relève de
  Harris & Açıkmeşe 2014 et n'est pas traité ici.
- **(H5) Qualification** : l'ensemble de commande $U(m) = \{(T,\Gamma) : \lVert T\rVert \le \Gamma \le \rho(m)\}$ est d'intérieur
  non vide grâce à (H2). On peut alors appliquer le PMP avec contraintes mixtes commande–état, avec un multiplicateur
  $\mu(t) \ge 0$ pour $\Gamma \le \rho(m)$ (Hartl, Sethi & Vickson, SIAM Review 1995) [SUPPOSÉ : référence de mémoire].

## 3. Conditions nécessaires (PMP) pour $(R)$

Hamiltonien sous forme de minimisation, avec $p_0 \ge 0$ (multiplicateur anormal possible) et adjoints $p_r, p_v, p_m$ :

$$H = p_0\Gamma + p_r^\top v + p_v^\top\Big(g(r,v) + \frac{T}{m}\Big) - \alpha(m)\,p_m\,\Gamma ,\qquad
\mathcal L = H + \mu\,(\Gamma - \rho(m)) .$$

Équations adjointes :

$$\dot p_r = -\Big(\frac{\partial g}{\partial r}\Big)^{\!\top} p_v,\qquad
\dot p_v = -p_r - \Big(\frac{\partial g}{\partial v}\Big)^{\!\top} p_v,\qquad
\dot p_m = \frac{p_v^\top T}{m^2} + \alpha'(m)\,p_m\,\Gamma + \mu\,\rho'(m) .$$

Transversalité ($r(t_f)$ et $v(t_f)$ fixés, donc $p_r(t_f)$ et $p_v(t_f)$ libres ; $m(t_f) \ge m_{\text{dry}}$ avec un
multiplicateur $\nu \ge 0$) :

$$p_m(t_f) = -\nu,\qquad \nu\,(m(t_f) - m_{\text{dry}}) = 0 .$$

Non-trivialité : $(p_0, p_r, p_v, p_m, \nu) \not\equiv 0$. Si $t_f$ est libre (dynamique autonome : CR3BP synodique), on a
aussi $H \equiv 0$.

Minimisation ponctuelle sur $U(m(t))$. À $\Gamma$ fixé, le minimum en $T$ sur $\lVert T\rVert \le \Gamma$ est atteint en
$T = -\Gamma\,p_v/\lVert p_v\rVert$ dès que $p_v \neq 0$. Il reste alors à minimiser $\Gamma\,S(t)$ sur $\Gamma \in [0, \rho(m)]$, avec
la fonction de commutation

$$S(t) = p_0 - \alpha(m)\,p_m - \frac{\lVert p_v\rVert}{m} ,\qquad \mu = \max(0, -S) .$$

**Conséquence** : $\lVert T\rVert < \Gamma$ n'est possible qu'aux instants où $p_v(t) = 0$.

## 4. Preuve du caractère sans perte (borne $\rho(m)$, $\alpha$ constant)

**Étape 1 (cœur d'A&P, indépendant de $\rho$).** Soit $E = \{t : p_v(t) = 0,\ \Gamma(t) > 0\}$ et supposons
$\operatorname{mes}(E) > 0$. La fonction $p_v$ est absolument continue ; sa dérivée est nulle presque partout sur son ensemble
de zéros. D'après l'équation de $\dot p_v$, on a donc $p_r = 0$ presque partout sur $E$. Il existe donc $t^\star$ tel que
$p_r(t^\star) = p_v(t^\star) = 0$. Le couple $(p_r, p_v)$ obéit à un système linéaire homogène (les coefficients sont
évalués le long de la trajectoire optimale) qui **ne fait pas intervenir $p_m$, $\mu$ ni $\rho$**. Par unicité,
$(p_r, p_v) \equiv 0$ sur $[0, t_f]$.

Ici $B = [0;\ I_3]$ : la poussée agit sur les trois composantes de la vitesse. La contrôlabilité dont A&P ont besoin est donc
automatique. Elle ne redevient une hypothèse que si la direction de poussée est contrainte (pointage).

**Étape 2 (non-trivialité : là où la borne intervient).** Avec $p_r = p_v \equiv 0$ :

$$\dot p_m = \mu\,\rho'(m),\qquad \mu = \max\big(0,\ \alpha p_m - p_0\big),\qquad p_m(t_f) = -\nu \le 0 .$$

*Affirmation : $p_m(t) \le -\nu$ pour tout $t$.* On a $\dot p_m \ge 0$ par (H3), et $p_m(t_f) = -\nu$. Donc
$p_m(t) \le p_m(t_f) = -\nu \le 0$ pour tout $t \le t_f$.

On en déduit $\alpha p_m - p_0 \le -\alpha\nu - p_0 \le 0$, donc $\mu \equiv 0$, puis $p_m \equiv -\nu$ et
$S \equiv p_0 + \alpha\nu \ge 0$.

- Si $p_0 + \alpha\nu > 0$ : $S > 0$ partout, donc $\Gamma \equiv 0$ et $T \equiv 0$. L'arc est balistique, ce qui contredit (H1).
- Si $p_0 = \nu = 0$ : tous les multiplicateurs sont nuls, ce qui contredit la non-trivialité.

Donc $\operatorname{mes}(E) = 0$ et $\lVert T\rVert = \Gamma$ presque partout. $\square$

**Où (H3) sert, et contre-exemple heuristique si elle tombe.** Si $\rho' < 0$ (la poussée maximale *croît* quand on
consomme), on a $\dot p_m = \mu\rho' \le 0$. Alors $p_m$ peut être positif avant $t_f$, $S$ peut devenir négatif avec
$p_v \equiv 0$, et la relaxation autorise « brûler sans pousser » ($\Gamma = \rho$, $\lVert T\rVert < \Gamma$). Physiquement,
c'est vidanger des ergols pour gagner de la poussée plus tard, ce qui peut réellement améliorer la faisabilité. La perte n'est
donc plus exclue. Je n'ai pas construit de contre-exemple numérique [SUPPOSÉ].

Avec le blow-down (H3 vraie), vidanger fait au contraire **baisser** la poussée future. La relaxation n'a donc aucun intérêt
à gaspiller, et c'est ce qu'exprime le signe de $\dot p_m$.

**Comparaison avec A&P ($\rho' = 0$).** On retrouve leur argument : $p_m$ est constant, puis on conclut par (H1).

## 5. Extensions

**5.1 Plusieurs tirs, tampons de capacité bornée (P14).** Pour le tir $j$ sur $[\tau_j, \tau_{j+1})$, on a
$\rho_j(m) = T_0\big(1 - k\,(m(\tau_j) - m)/m_{\text{tank}}\big)$ et la contrainte de tampon
$\psi_j = m(\tau_j) - m(\tau_{j+1}) - m_{\text{tank}} \le 0$, de multiplicateur $\eta_j \ge 0$. Les coasts imposés sont des
intervalles où $U = \{0\}$.

Les contraintes internes produisent des sauts de $p_m$ seulement : $+\eta_j$ en $\tau_j$, $-\eta_j$ en $\tau_{j+1}$, plus le
terme $\int_{\text{tir } j}\mu\,\partial\rho_j/\partial m(\tau_j)\,dt$ en $\tau_j$. L'étape 1 est inchangée, car aucun saut
ne touche $(p_r, p_v)$.

Étape 2, par récurrence arrière sur les tirs. Sur le tir $j$, on a $p_m \le -\nu - \eta_j \le 0$, donc $\mu \equiv 0$ et les
termes de couplage en $m(\tau_j)$ s'annulent. On obtient $S \ge p_0 + \alpha(\nu + \eta_j) \ge 0$.

- Si $\eta_j > 0$ : $S > 0$ sur le tir $j$, donc $\Gamma \equiv 0$ et la consommation de ce tir est nulle, ce qui contredit
  $\psi_j = 0$ (exclusion complémentaire, car $m_{\text{tank}} > 0$). Donc tous les $\eta_j$ sont nuls.
- On revient au §4 et (H1) conclut. **La preuve passe**, sans hypothèse supplémentaire.

**5.2 $I_{sp}$ dépendant de la pression, donc de $m$ : $\dot m = -\alpha(m)\Gamma$.** L'étape 1 est inchangée. À l'étape 2 :

$$\dot p_m = \alpha'(m)\,\Gamma\,p_m + \rho'(m)\max(0,\ \alpha(m) p_m - p_0) .$$

Le second membre est lipschitzien en $p_m$. Supposons qu'il existe $t$ avec $p_m(t) > 0$, et soit $t^\star$ le dernier zéro
de $p_m$ avant $t_f$ (si $\nu > 0$ ; si $\nu = 0$, on prend $t^\star = t_f$). La fonction $p_m \equiv 0$ résout l'équation
(car $\max(0, -p_0) = 0$), donc par unicité $p_m \equiv 0$ partout, ce qui contredit $p_m(t) > 0$. Donc $p_m \le 0$.

Sur l'ensemble où $p_m < 0$, on a $\mu = 0$ et $p_m(t) = -\nu\,\exp\!\big(-\int_t^{t_f}\alpha'\Gamma\big)$, qui garde le signe
de $-\nu$. On a donc $S = p_0 - \alpha(m) p_m \ge 0$, et la conclusion est la même via (H1). **La preuve passe** si
$\alpha(m) > 0$ et si $\alpha$ est $C^1$. Le signe de $\alpha'$ est sans importance.

**Ce qui casse pour $I_{sp}(m)$, c'est la convexité, pas la perte.** En variables $z = \ln m$, $u = T/m$, $\sigma = \Gamma/m$,
on a $\dot z = -\alpha(e^z)\,\sigma$. C'est bilinéaire en $(z, \sigma)$ : le problème discret n'est plus un SOCP (programme
conique du second ordre), il faut un SCvx (convexification successive).

## 6. Convexité de la borne en variables $(z, \sigma)$ (pour le discret)

$$\sigma \le \frac{\rho(e^z)}{e^z} = T_0\Big[\Big(1 - \frac{k\,m_s}{m_{\text{tank}}}\Big)e^{-z} + \frac{k}{m_{\text{tank}}}\Big] .$$

Cette contrainte est convexe **si et seulement si** $1 - k m_s/m_{\text{tank}} \le 0$, c'est-à-dire si $\rho$ extrapolée à
$m = 0$ est négative ($\rho(0) \le 0$, soit $k \ge m_{\text{tank}}/m_s$). Valeurs : $k \ge 0{,}091$ pour un tampon unique de 274 kg
à 3000 kg ; $k \ge 0{,}052$ pour 2 tirs de 150,7 kg.

Pour $k$ plus petit, y compris $k = 0$, on retrouve l'approximation de Taylor d'A&P, $e^{-z} \ge e^{-z_0}(1 - (z - z_0))$, qui
est conservative. En plusieurs tirs, $m_s = e^{z(\tau_j)}$ est variable. Le terme $-(k/m_{\text{tank}})\,e^{z(\tau_j) - z}$ est
concave, mais $e^{-z}$ est convexe : la contrainte n'est pas conjointement convexe, et il faut un SCvx.

## 7. Vérification numérique (cycles 2 et 3)

- **Tir unique**, $k = 0{,}2$ ou $0{,}4$ : $\max(\sigma - \lVert u\rVert)/\sigma \le 5\cdot10^{-4}$ (`cycle2/theoricien/bd_*.log`).
- **2 ou 3 tirs** : de $10^{-8}$ à $10^{-4}$ sur les nœuds qui poussent vraiment. Les écarts apparents de 2 à 5 % tombent sur des
  nœuds à environ 1 N, pour un gaspillage total de 2,8 g. C'est un artefact de tolérance (`cycle3/theoricien/mb_ll.py`).
- Ces mesures sont cohérentes avec la proposition. Elles ne testent pas (H3) violée.

## 8. Énoncé

**Proposition.** Sous (H1)–(H5), toute solution optimale de la relaxation $(R)$ avec $\lVert T\rVert \le \Gamma \le \rho(m)$,
$\rho$ de classe $C^1$, positive et **non décroissante en $m$**, vérifie $\lVert T\rVert = \Gamma$ presque partout. Le résultat
reste vrai :

- en plusieurs tirs, avec des contraintes de capacité par tir et un couplage de $\rho_j$ à $m(\tau_j)$ ;
- avec un débit $\dot m = -\alpha(m)\Gamma$, $\alpha > 0$ de classe $C^1$.

L'hypothèse ajoutée par rapport à A&P est $\rho' \ge 0$. La convexité exacte du problème discret en $(z, \sigma)$ demande en plus
$\rho(0) \le 0$ ; elle est perdue pour $I_{sp}(m)$ et pour le couplage multi-tirs.

**Nouveauté : à vérifier.** Une borne dépendant de l'état dans un résultat LCvx général (Malyuta, Yu, Elango, Açıkmeşe 2021, au
registre ; Harris & Açıkmeşe 2014 pour les contraintes d'état ; Kunhippurayil & Harris, LCvx avec bornes non convexes dépendant de
l'état [SUPPOSÉ : existence à vérifier]) couvre peut-être déjà ce cas. L'argument est court : au mieux une proposition de section.
