# Marée de Saturne et choix du modèle dynamique autour d'Encelade

Pourquoi le 2 corps ne suffit pas autour d'Encelade, d'où viennent les équations de Hill et du CR3BP (Circular Restricted Three-Body Problem), et à partir de quand on peut négliger Saturne. Les chiffres viennent de `simulation/perturbations.py` et des deux scripts de `simulation/scripts/` (constantes de Boone, ASR 2026, Table 1).

**À retenir**
- Ce qui agit sur le vaisseau, c'est la marée de Saturne (différence d'attraction entre le vaisseau et Encelade), pas son attraction brute. Elle vaut 1,24 % de la gravité d'Encelade au sol sur l'axe Saturne–Encelade et 0,62 % au pôle Sud, et croît en $r^3$.
- Il n'existe aucun seuil universel en pourcentage. Le vrai critère est l'erreur de position accumulée sur la durée de la phase : $\Delta r = \tfrac12\,k\,n^2 r\,t^2$, soit 2,5 m en 1 min et 250 m en 10 min au sol.
- Le problème de Hill est le CR3BP zoomé autour d'Encelade : il garde toute la physique à 3 corps et ne perd que des termes en $r/a \lesssim 0{,}5\,\%$ de la marée.
- Le 2 corps n'est défendable que pour les dernières minutes de la descente. Comme la marée est linéaire en position, la garder ne coûte rien dans un guidage convexe.

![Marée de Saturne / gravité d'Encelade](figures/tidal_ratio.png)

## Notations

| Symbole | Signification |
|---|---|
| $M$, $m$ | masses de Saturne et d'Encelade |
| $\mu = m/(M+m)$ | paramètre de masse, $1{,}901\cdot10^{-7}$ |
| $a$ | distance Saturne–Encelade, 238 400 km (unité de longueur du CR3BP) |
| $n$ | moyen mouvement d'Encelade ; $1/n = 5{,}25$ h (unité de temps du CR3BP) |
| $R$ | rayon d'Encelade, 252,1 km |
| $g_0 = Gm/R^2$ | gravité de surface, 0,113 m/s² |
| $\vec X_S$, $\vec X_E$, $\vec X_v$ | positions inertielles de Saturne, d'Encelade et du vaisseau |
| $\vec r$, $r$, $h = r - R$ | position du vaisseau relative à Encelade, distance au centre, altitude |
| $\vec D$, $\hat D$ | vecteur Encelade → Saturne ($\lvert\vec D\rvert = a$) et sa direction |
| $s = \hat D\cdot\vec r$ | composante de $\vec r$ dirigée vers Saturne |
| $\theta$ | angle entre $\vec r$ et $\hat D$ |
| $(\xi, \eta, \zeta)$ | coordonnées synodiques centrées sur Encelade : $\xi$ à l'opposé de Saturne, $\eta$ le long de la vitesse orbitale, $\zeta$ normal au plan orbital |
| $(x, y, z)$ | coordonnées synodiques barycentriques du CR3BP (SEMpy, Boone) ; en unités CR3BP, $\xi = x - (1-\mu)$ |
| $r_1$, $r_2$ | distances adimensionnées à Saturne et à Encelade dans le CR3BP |
| $\vec\omega = n\,\hat\zeta$ | vitesse de rotation du repère synodique |
| $\vec\gamma_{\text{m}}$ | accélération de marée de Saturne |
| $k$ | 2 sur l'axe Saturne–Encelade, 1 dans le plan perpendiculaire (pôle Sud) |
| $\varepsilon$ | rapport $\lvert\vec\gamma_{\text{m}}\rvert / (Gm/r^2)$ |
| $\ell$, $P_\ell$ | degré et polynôme de Legendre |
| $L_H = a\,\mu^{1/3}$ | longueur de Hill, 1371 km |
| $r_H$, $r_{\text{SOI}}$, $r_C$ | rayons de Hill, de Laplace et de Chebotarev |
| $t$ | durée d'un arc |
| $t_{\text{dyn}} = \sqrt{r^3/Gm}$ | temps dynamique d'Encelade ; $n_{\text{orb}} = 1/t_{\text{dyn}}$ |
| $\Delta r(t)$, $\Delta v(t)$ | écarts de position et de vitesse entre deux modèles |
| $\Delta r_{\text{tol}}$ | tolérance de position |
| $\vec r_{\text{site}} = (r_1, r_2, r_3)$, $d$ | position dans le repère du site ($r_3$ vers le haut), distance horizontale au site |
| $\vec R_S$, $\vec a_E$, $\vec a_{\text{lin}}$ | position du site, gravité d'Encelade, sa linéarisation au site |
| $\tau_{\text{LK}}$ | temps caractéristique de Lidov-Kozai |
| $e$ | excentricité |
| $J_2$ | coefficient d'aplatissement |
| $\bar\rho_a$, $\rho_E$ | masse de Saturne étalée sur une sphère de rayon $a$, densité d'Encelade |

## 1. Équation exacte du mouvement relatif à Encelade

**Hypothèses (celles du CR3BP).** Trois points matériels ; vaisseau de masse négligeable ; Encelade sur une orbite circulaire de rayon $a$ et de vitesse angulaire $n$ autour du barycentre (en réalité $e = 0{,}0047$).

**Newton dans le repère inertiel** (origine au barycentre) :

$$\ddot{\vec X}_v = -GM\frac{\vec X_v - \vec X_S}{\lvert\vec X_v - \vec X_S\rvert^3} - Gm\frac{\vec X_v-\vec X_E}{\lvert\vec X_v - \vec X_E\rvert^3}, \qquad \ddot{\vec X}_E = -GM\frac{\vec X_E - \vec X_S}{\lvert\vec X_E-\vec X_S\rvert^3}$$

**Mouvement relatif.** Avec $\vec r = \vec X_v - \vec X_E$ et $\vec D = \vec X_S - \vec X_E$, on a $\vec X_v - \vec X_S = \vec r - \vec D$, et la soustraction donne, sans approximation :

$$\ddot{\vec r} = -\frac{Gm}{r^3}\vec r + GM\left[\frac{\vec D - \vec r}{\lvert\vec D-\vec r\rvert^3} - \frac{\vec D}{a^3}\right]$$

Le premier terme est le 2 corps. Le crochet est l'attraction de Saturne sur le vaisseau moins celle qu'elle exerce sur Encelade : c'est la formule standard de perturbation de 3e corps des propagateurs d'orbite (Montenbruck & Gill, *Satellite Orbits*, chap. 3 ; Vallado), la même que pour la Lune et le Soleil sur un satellite terrestre. Pour $\vec r = 0$ le crochet est nul : l'attraction brute de Saturne (0,67 m/s², six fois $g_0$) ne compte pas, parce qu'Encelade et le vaisseau tombent ensemble vers Saturne.

## 2. Linéarisation : la marée

Avec $s = \hat D\cdot\vec r$ :

$$\lvert\vec D - \vec r\rvert^2 = a^2(1+u), \qquad u = -\frac{2s}{a} + \frac{r^2}{a^2}, \qquad (1+u)^{-3/2} \approx 1 - \tfrac32 u \;\Rightarrow\; \lvert\vec D - \vec r\rvert^{-3} \approx \frac{1}{a^3}\left(1 + \frac{3s}{a}\right)$$

En gardant le premier ordre en $r/a$, les $\vec D$ s'annulent :

$$\vec\gamma_{\text{m}} = \frac{GM}{a^3}\big(3s\,\hat D - \vec r\big)$$

La 3e loi de Kepler ($n^2a^3 = G(M+m)$) donne $GM/a^3 = (1-\mu)\,n^2 \approx n^2$. Dans les axes $(\xi,\eta,\zeta)$, $\hat D = -\hat\xi$ et $s = -\xi$, d'où :

$$\vec\gamma_{\text{m}} = n^2\,(2\xi,\; -\eta,\; -\zeta)$$

La marée étire le long de l'axe Saturne–Encelade ($k=2$) et comprime dans le plan perpendiculaire ($k=1$), donc au pôle Sud. Elle est **linéaire en position**. L'erreur de la linéarisation est le terme suivant, en $\tfrac32\,r/a$ relatif : 0,16 % au sol (vérifié dans `tests/test_perturbations.py`).

**Version Legendre.** $\dfrac{GM}{\lvert\vec D-\vec r\rvert} = \dfrac{GM}{a}\displaystyle\sum_{\ell\ge0}\left(\frac{r}{a}\right)^\ell P_\ell(\cos\theta)$ :
- $\ell=0$ : constante, aucune force ;
- $\ell=1$ : champ uniforme, égal à l'accélération d'Encelade, qui s'annule dans le mouvement relatif (c'est le $-\vec D/a^3$) ;
- $\ell=2$ : $\dfrac{GM}{2a^3}(3s^2-r^2)$, dont le gradient est exactement $\vec\gamma_{\text{m}}$ : le terme quadrupolaire, celui des marées océaniques ;
- $\ell\ge3$ : corrections relatives en $r/a$.

## 3. Le rapport marée / gravité d'Encelade

$$\varepsilon = \frac{\lvert\vec\gamma_{\text{m}}\rvert}{Gm/r^2} = k\,\frac{n^2r^3}{Gm} = \frac{k}{\mu}\left(\frac{r}{a}\right)^3, \qquad r_\varepsilon = a\left(\frac{\varepsilon\,\mu}{k}\right)^{1/3}$$

| | Valeur |
|---|---|
| Marée au sol, axe ($2n^2R$) | $1{,}41\cdot10^{-3}$ m/s² |
| $\varepsilon$ au sol, axe / pôle | 1,24 % / 0,62 % |
| $\varepsilon = 1\,\%$ (axe) | 18 km **sous** la surface |
| $\varepsilon = 5\,\%$ / 10 % / 100 % (axe) | $h$ = 149 / 253 / 836 km |
| Orbites de Boone | $h$ de 30 à 1074 km |

**Forme en densités.** Au sol, $\varepsilon = 2\,\bar\rho_a/\rho_E$ avec $\bar\rho_a = 3M/(4\pi a^3)$ : la taille de la lune ne compte pas, seulement la proximité de la planète et la densité de la lune. Encelade cumule les deux (4 rayons de Saturne, 1,61 g/cm³) : $2\times10{,}0/1610 = 1{,}24\,\%$.

| Constantes approximatives | Lune | Titan | Ganymède | Europe | Encelade | Phobos |
|---|---|---|---|---|---|---|
| $\varepsilon$ au sol (axe) | 0,0015 % | 0,008 % | 0,04 % | 0,1 % | 1,2 % | 20 % |
| $r_H/R$ | 35 | 20 | 12 | 8,8 | 3,8 | 1,5 |

**En fonction de la position du vaisseau** (`simulation/scripts/gravity_vs_saturn.py`) :

![Gravité d'Encelade vs Saturne en fonction de la position](figures/gravity_vs_saturn.png)

- À gauche, les accélérations elles-mêmes. La gravité d'Encelade décroît en $1/r^2$, la marée croît en $r$ ; elles se croisent à 836 km d'altitude, juste au-delà de L1/L2. L'attraction brute de Saturne (0,67 m/s², 5,9 $g_0$) est tracée pour mémoire : elle ne joue aucun rôle dans le mouvement relatif.
- À droite, le rapport exact $\lvert\vec\gamma_{\text{m}}\rvert/(Gm/r^2)$ dans le plan $(\xi,\zeta)$, qui contient Saturne et le pôle Sud. Les contours sont allongés selon $\zeta$ : à distance égale, la marée vaut deux fois plus sur l'axe Saturne–Encelade qu'au-dessus des pôles. Le long de la NRHO L2, le rapport passe de 0,88 % au périapse à 114 % à l'apoapse.

## 4. Repère tournant : Hill, CR3BP et 2 corps

Encelade est en rotation synchrone : le repère qui tourne à $n$ avec elle est aussi le **repère lié à sa surface** (l'ACAF, Asteroid-Centered Asteroid-Fixed, des papiers de Tomohiro). Avec $\vec\omega = n\hat\zeta$ constant :

$$\ddot{\vec r}_{\text{inertiel}} = \ddot{\vec r} + 2\vec\omega\times\dot{\vec r} + \vec\omega\times(\vec\omega\times\vec r)$$

d'où Coriolis $2n(\dot\eta, -\dot\xi, 0)$ et centrifuge $n^2(\xi,\eta,0)$. Les trois modèles de `simulation/perturbations.py` ne diffèrent que par la marée :

| Modèle | Équations dans $(\xi,\eta,\zeta)$ |
|---|---|
| 2 corps (repère lié) | $\ddot\xi - 2n\dot\eta = n^2\xi - \dfrac{Gm}{r^3}\xi$, $\quad\ddot\eta + 2n\dot\xi = n^2\eta - \dfrac{Gm}{r^3}\eta$, $\quad\ddot\zeta = -\dfrac{Gm}{r^3}\zeta$ |
| Hill (= 2 corps + $\vec\gamma_{\text{m}}$) | $\ddot\xi - 2n\dot\eta = 3n^2\xi - \dfrac{Gm}{r^3}\xi$, $\quad\ddot\eta + 2n\dot\xi = -\dfrac{Gm}{r^3}\eta$, $\quad\ddot\zeta = -n^2\zeta - \dfrac{Gm}{r^3}\zeta$ |
| CR3BP exact | équations ci-dessous, translatées de $x = \xi + 1 - \mu$ |

Coriolis et centrifuge ne viennent ni de Saturne ni d'un effet physique de la rotation d'Encelade : ce sont des forces d'inertie dues à la rotation du **repère** choisi (attaché à la surface, donc tournant à $n$). Dans un repère centré sur Encelade dont les axes ne tournent pas par rapport aux étoiles, elles n'apparaissent pas ; c'est alors la direction de Saturne qui tourne, et la marée dépend du temps. Même un modèle 2 corps écrit dans le repère de la surface les garde.

> [!note] 1,24 % ou 1,87 % ?
> Sur l'axe, marée plus centrifuge font $3n^2r$, soit 1,87 % au sol (2,6 % au périapse des NRHO, à 30 km). C'est le total du modèle de Hill, mais la centrifuge existe déjà dans le 2 corps en repère lié. Ce que Saturne ajoute vraiment, c'est $2n^2r$ : **1,24 %**.

**Sphère de Hill.** Équilibre sur l'axe ($\dot{} = 0$, $\eta=\zeta=0$) : $3n^2\xi = Gm/\xi^2$, d'où $r_H = (Gm/3n^2)^{1/3} = a(\mu/3)^{1/3} = 950{,}5$ km. Dans le CR3BP complet (SEMpy), L1 est à 949,2 km et L2 à 951,7 km : l'asymétrie est le terme $\ell=3$ négligé par Hill.

**CR3BP** (origine au barycentre, unités $a$, $1/n$, $M+m$ ; Saturne en $(-\mu,0,0)$, Encelade en $(1-\mu,0,0)$, comme Boone et `eqm_6_synodic` de SEMpy) :

$$\ddot x - 2\dot y = x - \frac{(1-\mu)(x+\mu)}{r_1^3} - \frac{\mu(x-1+\mu)}{r_2^3}, \qquad \ddot y + 2\dot x = y - \frac{(1-\mu)\,y}{r_1^3} - \frac{\mu\,y}{r_2^3}, \qquad \ddot z = -\frac{(1-\mu)\,z}{r_1^3} - \frac{\mu\,z}{r_2^3}$$

**Du CR3BP à Hill.** Avec $x = 1-\mu+\xi$, $y = \eta$, $z = \zeta$ petits, $r_1 = \lvert(1+\xi,\eta,\zeta)\rvert$ et $r_1^{-3}\approx 1-3\xi$ :
- en $x$ : $(1-\mu+\xi) - (1-\mu)(1+\xi)(1-3\xi) \approx 3\xi$ ;
- en $y$ : $\eta - (1-\mu)\,\eta\,(1-3\xi) \approx 0$ ;
- en $z$ : $-(1-\mu)\,\zeta \approx -\zeta$.

Les constantes s'annulent parce qu'Encelade est en équilibre sur son orbite circulaire (c'est l'annulation de $\ell=1$) : on retrouve Hill avec $n=1$ et $Gm=\mu$. Hill = CR3BP près d'Encelade, à la limite $\mu\to0$ et $r \ll a$.

**Hill n'a aucun paramètre.** En unités $L_H = (Gm/n^2)^{1/3} = a\mu^{1/3}$ et $1/n$ :

$$\ddot\xi - 2\dot\eta = 3\xi - \frac{\xi}{r^3}, \qquad \ddot\eta + 2\dot\xi = -\frac{\eta}{r^3}, \qquad \ddot\zeta = -\zeta - \frac{\zeta}{r^3}$$

La seule chose qui distingue une lune d'une autre est sa taille $R/L_H$ : 0,020 pour la Lune, 0,079 pour Europe, **0,184** pour Encelade. Et $\varepsilon_{\text{sol}} = 2\,(R/L_H)^3 = 1{,}24\,\%$ : Encelade est grosse par rapport à sa propre sphère de Hill.

**Pourquoi les études d'astéroïdes prennent Hill.** Pour un astéroïde, $\mu\sim10^{-20}$ : en CR3BP adimensionné, $1-\mu$ vaut exactement 1 en double précision et le modèle est inutilisable, alors que Hill reste exact à $10^{-9}$ près. Pour Encelade ($\mu = 1{,}9\cdot10^{-7}$) les deux marchent, et le choix est une question de commodité.

## 5. Les sphères classiques

Aucune n'est définie par un seuil en pourcentage (voir la revue de 2022 sur la SOI terrestre).

| Limite | Formule | Définition | Altitude | $\varepsilon$ (axe) à la frontière |
|---|---|---|---|---|
| Chebotarev | $r_C = a\sqrt\mu$ | attractions brutes égales | −148 km (sous la surface) | sans objet |
| SOI de Laplace | $r_{\text{SOI}} = a\,\mu^{2/5}$ | même perturbation relative vue d'Encelade et vue de Saturne | 236 km | $2\mu^{1/5}$ = 9 % |
| Hill | $r_H = a(\mu/3)^{1/3}$ | points L1/L2, limite de capture | 698 km | 67 % (100 % avec la centrifuge) |

La frontière de Laplace vient de $\frac{1}{\mu}\left(\frac{r}{a}\right)^3 = \mu\left(\frac{a}{r}\right)^2$. Le rapport à cette frontière, $2\mu^{1/5}$, vaut 83 % pour la Lune, 24 % pour Europe et 9 % pour Encelade : ce n'est pas un seuil. Ces sphères disent où Encelade domine, pas où Saturne devient négligeable.

## 6. Ce que fait la littérature

- **Boone, Sánchez & Lizy-Destrez** : CR3BP ; Hill jugé pas assez simple pour être préféré ; $J_2$ testé et jugé peu important en conception préliminaire.
- **Fantino, Salazar & Alessi** : CR3BP, $r_H = 948{,}7$ km ; orbites quasi polaires instables ; ~65 % des trajectoires d'un transfert d'exemple impactent ou sortent de la sphère de Hill.
- **Russell & Lara** : orbites stables à long terme seulement vers 200 km et ~65° d'inclinaison.
- **Salazar et al.** (CR3BP avec $J_2$) : le $J_2$ d'Encelade compte surtout près de la surface ; $J_2 = 2{,}5\cdot10^{-3}$ (JPL, Campbell & Anderson 1989), la même valeur que Boone.
- **Définition dynamique de la SOI terrestre (2022)** : erreurs tolérées après rencontre < 9 % sur le demi-grand axe et < 15 % sur l'excentricité ; meilleur rayon de raccord des patched conics entre 1,2 et 3 $r_H$ (Amato et al. 2017). À 1,2–3 $r_H$, la perturbation dépasse 67 %, et les patched conics marchent quand même parce qu'un survol y passe très peu de temps.

Aucun papier sur Encelade ne fait du 2 corps autour d'elle, sauf comme courbe de référence. Ma synthèse, à présenter comme telle et non comme un standard : moins de ~0,01 %, le 2 corps passe sans discussion (Lune) ; entre 0,01 et 1 %, 2 corps acceptable sur des arcs courts ; au-delà de ~1 %, la littérature inclut le 3e corps. Encelade est à ~1 % au sol.

## 7. Le critère qui compte : la durée

**Une erreur d'accélération s'intègre deux fois.** Même état initial, deux modèles qui ne diffèrent que par $\vec\gamma_{\text{m}}$ : $\ddot{\Delta r} = \gamma_{\text{m}}$ avec $\Delta r(0) = \dot{\Delta r}(0) = 0$, donc pour un arc court

$$\Delta v(t) = k\,n^2r\,t, \qquad \Delta r(t) = \tfrac12\,k\,n^2 r\,t^2 \quad\Longrightarrow\quad \frac{\Delta r}{r} = \tfrac12\,k\,(n\,t)^2 = \tfrac12\,\varepsilon\left(\frac{t}{t_{\text{dyn}}}\right)^2$$

La masse d'Encelade disparaît : l'erreur relative ne dépend que de $n\,t$. Et $\varepsilon = k\,(n\,t_{\text{dyn}})^2$ n'est que le carré du rapport de deux temps caractéristiques. Le rapport seul ne dit rien : c'est $\varepsilon\times(t/t_{\text{dyn}})^2$ qui compte.

| Au sol, sur l'axe | 1 min | 2 min | 10 min | 25 min ($t_{\text{dyn}}$) | 1 h |
|---|---|---|---|---|---|
| $\Delta v$ | 8,5 cm/s | 17 cm/s | 0,85 m/s | 2,1 m/s | 5,1 m/s |
| $\Delta r$ | 2,5 m | 10 m | 254 m | 1,6 km | 9,1 km |

À l'envers, $t_{\max} = \sqrt{2\,\Delta r_{\text{tol}}/(k\,n^2r)}$ : 38 s pour 1 m, 2 min pour 10 m, 6 min pour 100 m, 20 min pour 1 km.

**Limites de la formule.** Elle suppose $\gamma_{\text{m}}$ constant et une erreur qui n'interagit avec rien. Elle casse quand $t \sim t_{\text{dyn}}$ (25–30 min près de la surface), parce que la gravité d'Encelade réagit à l'erreur ($\ddot{\Delta r} \approx \Delta r/t_{\text{dyn}}^2 + \gamma_{\text{m}}$), et quand $t \sim 1/n$, parce que la direction de Saturne tourne.

**Régime séculaire.** Sur des jours, la partie périodique de la marée se moyenne ; la partie séculaire fait croître l'excentricité des orbites inclinées (Lidov-Kozai) jusqu'à l'impact, avec $\tau_{\text{LK}} \sim n_{\text{orb}}/n^2$ : environ 2 jours à 50 km d'altitude (ordre de grandeur, sans préfacteur).

**Vérification numérique** (`simulation/scripts/model_error.py`) :

![Erreur de modèle en fonction de la durée](figures/model_error.png)

| Cas | 2 corps vs CR3BP | Hill vs CR3BP |
|---|---|---|
| Chute libre depuis 30 km au-dessus du pôle Sud | 1,42 m à 1 min, 144 m à 10 min ; impact 3,3 s plus tard (799,1 s au lieu de 795,8 s) | 2,5 mm à 1 min, 0,25 m à 10 min |
| NRHO L2 de Boone depuis le périapse | 1,43 m à 1 min, 6,6 km à 1 h, 520 km à 6 h | 12 m à 1 h, 2,9 km à 6 h |
| Orbite circulaire polaire à 50 km | 3,0 m à 1 min, 7,7 km à 1 h ; jamais d'impact | impact à 68,05 h, à 13 s près du CR3BP |

- Aux temps courts, la formule tombe juste ($k=1$ au pôle, $k=2$ sur l'axe).
- Après $t_{\text{dyn}}$, l'erreur grandit plus vite que $t^2$ sur la NRHO (amplification par la dynamique) et oscille sur l'orbite circulaire, qui finit par s'écraser en 68 h dans le CR3BP (2,8 jours, cohérent avec $\tau_{\text{LK}}$) alors qu'elle tourne indéfiniment en 2 corps.
- L'écart Hill–CR3BP reste sous 1 % de l'écart 2 corps–CR3BP dans les trois cas : Hill capture la physique.

**En temps dynamiques** (`simulation/scripts/error_vs_tdyn.py`). On met la durée en unités de $t_{\text{dyn}}$ et l'erreur relative divisée par $\varepsilon$ ($k=2$) : la formule devient $\dfrac{\Delta r/r_0}{\varepsilon} = \dfrac{k}{4}\left(\dfrac{t}{t_{\text{dyn}}}\right)^2$, sans aucun paramètre du cas.

![Erreur 2 corps vs CR3BP en fonction de t / t_dyn](figures/error_vs_tdyn.png)

- À gauche, l'erreur brute : à $t/t_{\text{dyn}}$ égal, elle dépend de l'altitude (via $\varepsilon\,r_0$).
- À droite, normalisée : tant que $t < t_{\text{dyn}}$, tous les cas tombent exactement sur $\tfrac12(t/t_{\text{dyn}})^2$ (départ sur l'axe, $k=2$) ou $\tfrac14(t/t_{\text{dyn}})^2$ (départ au-dessus du pôle, $k=1$). À $t = 0{,}1\,t_{\text{dyn}}$, on lit 0,0050 et 0,0025 pour toutes les altitudes (vérifié dans `tests/test_perturbations.py`).
- Au-delà de $t_{\text{dyn}}$, la dynamique prend le relais : sur les orbites circulaires, l'erreur normalisée oscille et reste commune aux trois altitudes jusqu'à ~3 $t_{\text{dyn}}$ ; sur la NRHO, elle grandit plus vite que $t^2$. L'orbite polaire à 250 km s'écrase dans le CR3BP après 19,5 $t_{\text{dyn}}$ (23 h).
- Conséquence pratique : le bon chronomètre pour juger si l'on peut ignorer Saturne est $t_{\text{dyn}}$, pas l'heure. Un arc de $0{,}1\,t_{\text{dyn}}$ (3 min à 30 km d'altitude) donne une erreur de $0{,}005\,\varepsilon\,r_0$ sur l'axe, soit ~25 m (12 m au-dessus du pôle).

**Application aux phases d'atterrissage** (durées à recaler sur le scénario) :

| Phase | Durée typique | Erreur si on ignore Saturne | Verdict |
|---|---|---|---|
| Descente terminale | 1–2 min | 2–10 m | 2 corps défendable |
| Descente propulsée depuis le périapse de la NRHO (Near-Rectilinear Halo Orbit) | ≳ 20 min | ~1 km | marée nécessaire |
| Coast NRHO → périapse | ~6 h | des centaines de km | CR3BP obligatoire |
| Phase orbitale | jours | instabilité | CR3BP obligatoire |

Pour la descente propulsée : ~200 m/s à freiner au périapse ; avec le T/W (rapport poussée/poids) de 1,5 d'ENCORE, la poussée donne ~0,17 m/s², donc ≳ 20 min.

**En boucle fermée.** Si le guidage est re-résolu toutes les quelques secondes, la marée non modélisée devient une perturbation corrigée par la boucle : ça coûte $\Delta v \approx 2$ m/s sur 20 min. La durée qui compte est alors l'intervalle pendant lequel on fait confiance au modèle sans corriger. Mais la trajectoire planifiée, qui fixe les contraintes (cône de descente, budget de propergol), doit être juste sur toute la descente.

## 8. Ce que fait Tomohiro, et comment le transposer

- **Ryugu (IAC 2023)** : descente en 2 corps perturbé (ellipsoïde + SRP, Solar Radiation Pressure) dans l'ACAF ; marée solaire négligée car le vaisseau est à ~2 km pour $r_H \approx 75$ km. Hill sert seulement à calculer l'orbite de départ, la PTO (Periodic Terminator Orbit), dans l'ANH3BP (Augmented Normalized Hill 3-Body Problem : Hill Soleil–astéroïde + SRP).
- **Apophis** : changement de modèle selon la phase. ANH3BP loin de la surface (du largage depuis le vol stationnaire à 5 km jusqu'à ~100 m d'altitude), 2 corps ACAF près de la surface ; découpage justifié par les Fig. 2 et 3 (comparaison des accélérations). La figure en tête de cette note est la version Encelade.
- **Ce qui se transpose** : sur Encelade, ACAF et repère de Hill sont le même repère (rotation synchrone) ; passer du 2 corps à Hill, c'est ajouter $n^2(2\xi,-\eta,-\zeta)$, sans changer de coordonnées.
- **Ce qui ne se transpose pas** : le seuil. À 100 m sur Apophis, le Soleil est vraiment négligeable ; sur Encelade, la marée fait encore ~1 % au sol.
- **Choix retenu (réunion du 15 oct. 2026)** : CR3BP. En pratique : CR3BP comme modèle de vérité (NRHO de Boone et SEMpy sont en CR3BP), tout écrit dans le repère du site ; marée exacte dans le SCvx, et Hill dans le LCvx, où il est de toute façon ce qu'on obtient en linéarisant (§9).

## 9. Modèle de marée dans le LCvx et le SCvx

**Ce que chaque méthode fait de la dynamique.** Le LCvx résout un seul problème convexe ; la preuve « lossless » exige une dynamique linéaire (Açıkmeşe & Ploen 2007, Blackmore et al. 2010), donc le modèle est linéarisé une fois, au site (`lcvx_steps`). Le SCvx relinéarise à chaque itération autour de la trajectoire courante ; à convergence, la solution vérifie le modèle non linéaire mis dans `f` (Malyuta et al. 2022 ; `zoh_ltv`, exact sur la référence).

**Dans notre dynamique, seule la gravité d'Encelade est non linéaire.** Coriolis ($-2\vec\omega\times\dot{\vec r}$), centrifuge ($-\vec\omega\times(\vec\omega\times\vec r)$) et marée de Hill sont linéaires : le LCvx les représente exactement. Linéariser la marée exacte au site redonne Hill à 0,16 % de la marée près (§2). Dans un LCvx, le choix CR3BP / Hill n'existe donc pas.

**Erreur de la gravité linéarisée au site.** Position par rapport au site $\vec r_{\text{site}} = (r_1, r_2, r_3)$ ($r_3$ : hauteur au-dessus du plan tangent, $d = \sqrt{r_1^2+r_2^2}$ : distance horizontale), site en $\vec R_S = R\,\hat e_3$, $X_i = r_i/R$ :

$$\frac{\vec a_E}{g_0} = -\frac{(X_1,\;X_2,\;1+X_3)}{\left(X_1^2+X_2^2+(1+X_3)^2\right)^{3/2}}, \qquad \frac{\vec a_{\text{lin}}}{g_0} = \left(-X_1,\;-X_2,\;-1+2X_3\right)$$

où $\vec a_{\text{lin}} = \vec a_E(\vec R_S) + \frac{Gm}{R^3}\left(3\hat e_3\hat e_3^\top - I\right)\vec r_{\text{site}}$. Au deuxième ordre (Taylor de $\vec a_E$ autour de $\vec R_S$) :

$$\frac{\vec a_E - \vec a_{\text{lin}}}{g_0} \approx \frac{1}{R^2}\left(3r_1r_3,\;\; 3r_2r_3,\;\; \tfrac32\left(d^2 - 2r_3^2\right)\right), \qquad \frac{\lvert\vec a_E - \vec a_{\text{lin}}\rvert}{g_0} \approx \frac{3}{2R^2}\sqrt{d^4 + 4r_3^4}$$

soit $3(r_3/R)^2$ à la verticale (exact : $(1+u)^{-2} - (1-2u)$, $u = r_3/R$) et $\tfrac32(d/R)^2$ à l'horizontale.

| $d$ (km) | $r_3$ (km) | Ordre 2 | Exact | Marée | Écart Hill – CR3BP |
|---|---|---|---|---|---|
| 0 | 2 | 0,019 % | 0,019 % | 0,63 % | 0,0010 % |
| 0 | 5 | 0,118 % | 0,115 % | 0,63 % | 0,0010 % |
| 0 | 10 | 0,472 % | 0,448 % | 0,65 % | 0,0011 % |
| 0 | 30 | 4,25 % | 3,66 % | 0,70 % | 0,0012 % |
| 10 | 0 | 0,236 % | 0,236 % | 0,62 % | 0,0010 % |
| 100 | 30 | 24,0 % | 18,5 % | 0,85 % | 0,0013 % |

En % de $g_0$, site au pôle Sud, sans $J_2$ (`simulation/scripts/linearization_error.py`). L'ordre 2 est fiable à quelques % près jusqu'à ~10 km, puis surestime.

- L'erreur atteint 0,1 % de $g_0$ à $r_3$ = 4,7 km (verticale) ou $d$ = 6,5 km (horizontale). Pour fixer les idées : 0,1 % de $g_0$ pendant 5 min, c'est ~5 m d'écart ($\tfrac12 a t^2$).
- Elle dépasse la marée elle-même (0,62 %) au-delà de $r_3$ = 11,8 km ou $d$ = 16,3 km : au-delà, modéliser la marée dans un LCvx n'a plus de sens.

| | LCvx | SCvx |
|---|---|---|
| Linéarisation | une fois, au site | à chaque itération, autour de la trajectoire courante |
| La solution obéit | au modèle linéarisé au site | au modèle non linéaire mis dans `f` |
| CR3BP ou Hill | même chose (écart ~0,001 % de $g_0$) | Hill = approximation qui reste dans le plan (~1 m sur 20 min de freinage) |
| Erreur dominante | la gravité linéarisée (tableau ci-dessus) | la discrétisation |
| Domaine | descente terminale (quelques km du site) | toute la descente depuis la NRHO |

Dans le SCvx, la marée exacte ne coûte rien de plus (jacobienne $GM(3\hat d\hat d^\top - I)/d^3$, `_tide_gradient_syn`) et garde le guidage cohérent avec la vérité, SEMpy, Boone et la décision du 15 oct.

## 10. Ce qui n'est pas modélisé

- **Excentricité d'Encelade** ($e = 0{,}0047$) : Boone montre que ses orbites tiennent en éphémérides réelles.
- **$J_2$ d'Encelade** : au pôle, correction radiale $3J_2(R/r)^2$ = 0,75 % au sol avec la valeur de Boone (0,0025), du même ordre que la marée. Si on garde la marée pour l'atterrissage, il faut garder $J_2$. La valeur Cassini (Iess et al. 2014) est plus élevée : à vérifier.
- **$J_2$ de Saturne** : décale L1/L2 de ~0,8 km (Salazar et al.).
- **Autres lunes** : négligeables selon Fantino et al.
- **Soleil** : marée ~$2\cdot10^{-10}\,g_0$ et SRP ~$10^{-9}\,g_0$ pour un lander de quelques tonnes, négligeables à 9,5 UA.

## 11. Code

| Fichier | Rôle |
|---|---|
| `simulation/perturbations.py` | Formules (marée exacte et linéaire, $\varepsilon$, sphères, critère de durée, $\tau_{\text{LK}}$) et les trois modèles (2 corps, Hill, CR3BP centré sur Encelade) avec un propagateur SEMpy ; toutes les constantes viennent de `saturn_enceladus_cr3bp()` |
| `simulation/boone.py` | Les 4 orbites de la Table 5 de Boone recorrigées avec SEMpy, état au périapse |
| `simulation/scripts/tidal_ratio.py` | Figure $\varepsilon(h)$ et chiffres clés → `docs/figures/tidal_ratio.png` |
| `simulation/scripts/model_error.py` | Erreur de modèle en fonction de la durée → `docs/figures/model_error.png` |
| `simulation/scripts/gravity_vs_saturn.py` | Accélérations en fonction de l'altitude et carte du rapport dans le plan $(\xi,\zeta)$ → `docs/figures/gravity_vs_saturn.png` |
| `simulation/scripts/error_vs_tdyn.py` | Erreur 2 corps vs CR3BP en fonction de $t/t_{\text{dyn}}$ → `docs/figures/error_vs_tdyn.png` |
| `simulation/scripts/linearization_error.py` | Erreur de la gravité linéarisée au site (LCvx) vs marée, tableau du §9 |
| `tests/test_perturbations.py` | Rapport au sol, terme $\ell=3$, $r_H$ vs L1/L2 de SEMpy, Hill ≈ CR3BP, dérive à 60 s, superposition en temps dynamiques |

```bash
python simulation/scripts/tidal_ratio.py
python simulation/scripts/model_error.py
python -m pytest -q
```

## Sources

- Boone, Sánchez Cuartielles & Lizy-Destrez, [Catalog and Characterization of Science Orbit Configurations for an Enceladus Orbiter](https://arxiv.org/html/2510.12421v1)
- Fantino, Salazar & Alessi, [Design and performance of low-energy orbits for the exploration of Enceladus](https://ar5iv.labs.arxiv.org/html/2002.01672)
- Salazar et al., [Science orbits in the Saturn-Enceladus CR3BP with oblate primaries](https://arxiv.org/pdf/2004.04708)
- Russell & Lara, [On the design of an Enceladus science orbit](https://investigacion.unirioja.es/documentos/5da053492999523b6cbf6958?lang=en)
- [A dynamical definition of the sphere of influence of the Earth](https://arxiv.org/pdf/2205.09340)
- Araujo et al., [Sphere of influence and gravitational capture radius: a dynamical approach](https://repositorio.unesp.br/handle/11449/42361)
- Ishizuka et al., [6-DoF Autonomous and Robust Guidance for Asteroid Landing (IAC 2023)](https://iafastro.directory/iac/paper/id/76133/summary/) et [Feasibility analysis of a cubesat landing on Apophis prior to the Earth close approach (IAC 2025)](https://iafastro.directory/iac/paper/id/95797/summary/)
- Montenbruck & Gill, *Satellite Orbits*, chap. 3 ; Vallado, *Fundamentals of Astrodynamics and Applications*
