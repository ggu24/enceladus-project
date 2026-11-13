# Veille B, cycle 5 : P18 face à Blackmore, Açıkmeşe & Carson 2012

## 1. Accès au texte original : échec (6 voies)
- SCL 61(8):863–870, doi:10.1016/j.sysconle.2012.04.010 ; ACC 2012 (Montréal), p. 5519–5525, doi:10.1109/ACC.2012.6314722 [VÉRIFIÉ : notice manuscript.isc.ac/Inventory/49/574138.htm].
- NTRS 20140001972 : API JSON lue, « no available downloads » ; `downloads/20140001972.pdf` -> 404 [VÉRIFIÉ : curl].
- JPL TRS hdl:2014/42802 : curl -> 403 du proxy ; WebFetch -> erreur serveur / permission non accordée.
- ResearchGate (copie déposée sur le profil de L. Blackmore, publication 261152546) : URL trop longue pour WebFetch, curl -> 403 ; fiche 257012565 : erreur côté site.
- Site de L. Blackmore (larsblackmore.com/publications.htm, /losslessconvexification.htm ; il héberge p. ex. `iee_tcst13.pdf`) : boucle de redirection https->http dans WebFetch ; curl en HTTP impossible (le proxy ne fait que HTTPS : 405).
- bibbase / MaRDI / zbMATH 1251.49039 : métadonnées seulement, pas de recension ni de PDF ; OpenAlex, Wayback, bib UW-ACL : permission non accordée.

## 2. Texte lu à la place
**malyuta2021tutorial** (déjà au registre, ne compte pas comme papier nouveau) : D. Malyuta, T. P. Reynolds, M. Szmuk, T. Lew, R. Bonalli, M. Pavone, B. Açıkmeşe, « Convex Optimization for Trajectory Generation », IEEE CSM 2022, arXiv:2106.09125, https://arxiv.org/pdf/2106.09125. Relu ici mot à mot : Partie I, Problème 6, Conditions 1–2 et Hyp. 1–2 (p. 6–7), puis § « Nonlinear Dynamics » (Problèmes 24–25, Condition 7, Th. 6, Cor. 1–2, p. 15–16), et l'encadré S14–S15. C'est le texte ouvert le plus proche : il ne cite que [46] = Blackmore et al. SCL 2012 pour ce résultat. On n'a pas trouvé de texte ouvert sur la LCvx non linéaire avec masse qui soit plus proche de [46]. Açıkmeşe & Blackmore 2011 est LTI.

Également consulté (résumé WebFetch, **pas lu en entier**) : **yang2025unified**, R. Yang, W. Wen, P. Yang, Z. Zhao, F. Huang, « Unified Sufficient Conditions for Exact Convex Relaxation of Nonconvex Optimal Control Problems », IEEE TAES 61(6):17924–17937, 2025, doi:10.1109/TAES.2025.3607718, PDF ouvert https://ira.lib.polyu.edu.hk/bitstream/10397/118404/1/Yang_Unified_Sufficient_Conditions.pdf. Le cadre est **linéaire** $\dot x=A(t)x+B(t)u+c$, avec un ensemble $U$ fixe (indépendant de $x$) et la relaxation $u\in\operatorname{co}U$. Exemple Mars (§VI) : la masse y est éliminée par un problème auxiliaire. Ce papier **ne couvre pas P18** [SUPPOSÉ : résumé seulement].

## 3. Énoncés exacts (d'après Malyuta et al., qui reprennent [46])
- **Problème 24** : $\min_{u,t_f} m(t_f,x(t_f))+\zeta\int_0^{t_f}\ell(g(u))\,dt$ ; (24b) $\dot x=f(t,x,u,g(u))$ ; (24c) $\rho_{\min}\le g(u)\le\rho_{\max}$, **bornes constantes** ; (24d) $x(0)=x_0$, $b(t_f,x(t_f))=0$. Le temps final est **libre** (minimisation en $t_f$). Le gabarit du Problème 6 précise : $\rho_{\min}>0$, $m$ convexe, $b$ affine, $g$ convexe.
- **Problème 25** (relaxation) : $\sigma$ remplace $g(u)$ **dans la dynamique** (25b), avec $\rho_{\min}\le\sigma\le\rho_{\max}$ et $g(u)\le\sigma$.
- **Condition 2** (éq. 8) : le vecteur $m_{\rm LCvx}=(\nabla_x m;\ \nabla_t m+\zeta\ell(\sigma(t_f)))$ et les colonnes de $B_{\rm LCvx}=(\nabla_x b^\top;\ \nabla_t b^\top)$ sont linéairement indépendants.
- **Condition 7** : la paire $\{\nabla_x f,\nabla_u f\}$ est totalement commandable sur $[0,t_f]$ pour toutes les trajectoires admissibles (selon les auteurs, « generally quite difficult to check »).
- **Th. 6** : la solution du Problème 25 est globalement optimale pour le Problème 24 sous les Conditions 2 et 7. Il faut un optimum global du Problème 25, qui reste non linéaire.
- **Cor. 1** : $f=(f_1(t,x),\ f_2(t,x,u))$, avec $\operatorname{null}\nabla_u f_2=\{0\}$ et $\operatorname{null}\nabla_{x_2}f_1=\{0\}$.
- **Cor. 2** : $f=(f_1(t,x,u),\ f_2(t,g(u)))$. La masse doit vérifier $\dot x_2=f_2(t,g(u))$, **sans dépendance en $x$**, tandis que $f_1$ peut dépendre de tout $x$, masse comprise. Il faut $b$ affine et $x_2(t_f)$ libre ($\nabla_{x_2}b=0$), puis $\operatorname{null}(M)=\{0\}$ avec $M=\big[(\nabla_u f_1)^\top;\ \tfrac{d}{dt}(\nabla_u f_1)^\top-(\nabla_u f_1)^\top(\nabla_{x}f_1)^\top\big]$ (éq. 28), et la Condition 2. Exemple S14 : fusée avec gravité non linéaire et traînée, $\dot m=-\alpha\lVert T\rVert$, qui donne S15 : $M=[0,\ m^{-1}I;\ m^{-1}I,\ M_{22}]$.
- **Réponse à la question posée** : la dynamique de masse autorisée est $\dot x_2=f_2(t,g(u))$, et non $f_2(t,x,g(u))$. **Aucun ensemble de commande dépendant de l'état** : (24c) a des bornes constantes. [VÉRIFIÉ sur le tutoriel, p. 15–16 ; SUPPOSÉ pour la fidélité au texte de SCL 2012, non lu.]

## 4. Résultat nouveau : changement de temps $d\tau=\rho(m)\,dt$
Hypothèses : (H2) $\rho>0$ et $C^1$ sur $[m_{\rm dry},m_0]$. La dynamique est **autonome** : site en rotation synchrone dans le repère synodique du CR3BP [VÉRIFIÉ : `simulation/descent.py:8,103`]. Le temps final $t_f$ est **libre**. Posons $u'=T/\rho(m)$, avec $\lVert u'\rVert\le1$. En temps $\tau$ :
$$\frac{dr}{d\tau}=\frac{v}{\rho(m)},\qquad \frac{dv}{d\tau}=\frac{g(r,v)}{\rho(m)}+\frac{u'}{m},\qquad \frac{dm}{d\tau}=-\alpha\lVert u'\rVert .$$
- Avec $x_1=(r,v)$ et $x_2=m$, on a $f_1(x,u')$ et $f_2=-\alpha\,g(u')$ : **c'est exactement la forme du Cor. 2**. La borne devient constante ($\sigma\le1$). La relaxation $\lVert u'\rVert\le\sigma\le1$, $dm/d\tau=-\alpha\sigma$ est celle de P18, avec $\Gamma=\rho\sigma$. Le $\tau_f$ libre correspond au $t_f$ libre, et le coût $-m(\tau_f)$ reste terminal.
- **Calcul de $M$** : $\nabla_{u'}f_1=[0;\ I/m]$. Comme $dm/d\tau=-\alpha\lVert u'\rVert$, on a $\tfrac{d}{d\tau}(\nabla_{u'}f_1)^\top=[0,\ \alpha\lVert u'\rVert m^{-2}I]$. D'autre part, $(\nabla_{u'}f_1)^\top(\nabla_{x_1}f_1)^\top=[I/(m\rho),\ (\partial g/\partial v)^\top/(m\rho)]$. D'où
$$M=\begin{bmatrix}0 & I/m\\ -I/(m\rho) & \alpha\lVert u'\rVert m^{-2}I-(\partial g/\partial v)^\top/(m\rho)\end{bmatrix},$$
qui est inversible puisque $m,\rho>0$. Donc $\operatorname{null}M=\{0\}$ [calcul à la main, à relire]. Le produit n'a de sens qu'avec $\nabla_{x_1}f_1$ (dimensions), d'où notre lecture de (28).
- **Condition 2** : $m_{\rm LCvx}=(0,\dots,0,-1;\ 0)$ a sa seule composante non nulle sur $m$, tandis que les colonnes de $B_{\rm LCvx}$ sont $e_r,e_v$. Ils sont indépendants : la condition est vérifiée.
- $m(t_f)\ge m_{\rm dry}$ n'est pas « $x_2(t_f)$ libre ». Mais si l'optimum sans cette contrainte la respecte (ce qui est notre cas : 215–220 kg consommés sur 274 kg), il est optimal pour le problème contraint.
- **Conséquence** : pour $t_f$ libre et une dynamique autonome, P18 est un **corollaire direct** du Cor. 2 de [46], **sans l'hypothèse (H3) $\rho'\ge0$**. Dans le PMP en temps $\tau$, la dépendance en $m$ passe dans $f_1$ ; elle disparaît quand $p_1\equiv0$, et $p_m$ est alors constant.
- **Contrôle direct en temps $t$** (confirme le point précédent) : si $t_f$ est libre, on a $H\equiv0$. Avec $p_r=p_v\equiv0$, on obtient $H=\Gamma(p_0-\alpha p_m)$. En un instant où $\Gamma>0$, on a donc $p_m=p_0/\alpha$. La fonction constante $p_m\equiv p_0/\alpha$ résout $\dot p_m=\rho'\max(0,\alpha p_m-p_0)$, dont le second membre est lipschitzien. Par unicité, $p_m(t_f)=p_0/\alpha=-\nu$, d'où $p_0=\nu=0$ et des multiplicateurs tous nuls, ce qui est absurde. Ce raisonnement marche **quel que soit le signe de $\rho'$**. L'étape 2 de `notes/preuve_P18.md` n'utilise pas $H\equiv0$ ; (H3) n'y sert que pour $t_f$ **fixé**.

## 5. Ce qui reste hors du Cor. 2 (extension réelle, d'une demi-page)
1. **$t_f$ fixé, ou dynamique non autonome** : le temps $t$ doit devenir un état de $x_1$, donc $n_1=7>2m=6$ et $M$ (de taille 6×7) a un noyau non trivial. Le Cor. 2 ne s'applique plus, et la Condition 7 non plus, puisque $m$ n'est pas commandé par $u'$. L'argument de signe de P18 (avec H3) est alors la vraie extension.
2. **$\rho_{\min}=0$** chez nous, alors que le gabarit exige $\rho_{\min}>0$ (Problème 6). Il faut une ligne d'adaptation [SUPPOSÉ : non vérifié dans [46]].
3. **$I_{sp}(m)$** : $dm/d\tau=-\alpha(m)\lVert u'\rVert$ dépend de $x_2$, donc on sort du Cor. 2. Le §5.2 de P18 reste nécessaire.
4. **Multi-tirs** avec $\rho_j$ couplé à $m(\tau_j)$ : contraintes internes, hors du gabarit. Le §5.1 de P18 reste nécessaire.
5. Fidélité de la reformulation du tutoriel au texte de SCL 2012 : non vérifiée.

## Verdict
- Cas du cycle 5 ($t_f$ libre, CR3BP autonome, un tir, $I_{sp}$ constant) : **corollaire direct** du Cor. 2 de Blackmore et al. 2012, via $d\tau=\rho(m)dt$. Il tient en une remarque avec citation, et (H3) est superflue.
- Cas $t_f$ fixé, multi-tirs couplés ou $I_{sp}(m)$ : extension d'une demi-page, déjà écrite dans `notes/preuve_P18.md`.
- Aucune phrase de nouveauté n'est défendable.
