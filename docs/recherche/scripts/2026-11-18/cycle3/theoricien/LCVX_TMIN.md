# Convexification sans perte avec poussée minimale non nulle dans notre chaîne SCvx

Théoricien, nuit du 18 nov. 2026, cycle 3, tâche (c). Maths en $…$. Tags : [VÉRIFIÉ : comment] / [SUPPOSÉ].

## 0. Nouveaux symboles (à ajouter à la table de ROADMAP.md)

| Symbole | Sens | Remarque |
|---|---|---|
| $\chi = T_{\min}/T_{\max}$ | fraction de poussée minimale (option `tmin=` de l'Ingénieur) | nouveau |
| $\underline a_k = \chi T_{\max} e^{-\bar z_k}$ | borne basse d'accélération de poussée au nœud $k$ | pendant de $\bar a_k$ (17 nov.) |
| $\varsigma_k = (\sigma_k - \lVert u_k\rVert)/\bar a_k$ | écart de relaxation au nœud $k$ (0 si exact) | nouveau ; c'est `relax_gap` / `gap` des scripts |
| $y_k$ | multiplicateur de la contrainte de dynamique $k$ du sous-problème | nouveau ($\lambda$ est déjà le poids de $\nu$) |
| $\pi_k = \lVert B_{u,k}^\top y_k\rVert / \lvert B_{\sigma,k}^\top y_k\rvert$ | primer discret normalisé (analogue de $\lVert p_v\rVert/\alpha$) : $\pi_k>1$ ⇒ pleine poussée, $\pi_k<1$ ⇒ borne basse | nouveau |
| $\dot m_{\max} = T_{\max}/(I_{sp} g_0)$ | débit à pleine poussée, 0,13780 kg/s | nouveau |
| $M_0^\star(t_f)$ | ergols de freinage optimaux à $T_{\min}=0$, horizon $t_f$ | nouveau |
| $t_f^{\rm deg}(\chi)$ | plus petit $t_f$ où le sous-problème devient « long horizon » (§3.3) | nouveau |
| $\rho_1, \rho_2$ | bornes de poussée d'Açıkmeşe & Ploen 2007 ($\rho_1 \equiv T_{\min}$, $\rho_2 \equiv T_{\max}$) | **collision** avec $\rho$ du SCvx et $\rho_E$ : n'apparaissent ici qu'en citation |

$\Gamma = \lVert p_v\rVert + \alpha p_z$ (fonction de commutation, table du 10 nov.) et $\Psi_k = m_k\sigma_k$ gardent leur sens.

## 1. Notre sous-problème, tel qu'il est codé

Sous-problème $k$ du SCvx (`seq.brake` et `mc_term_TR.sub`, copies de l'Ingénieur) [VÉRIFIÉ : lecture de `cycle3/ingenieur/seq.py` l. 60–75 et `mc_term_TR.py` l. 78–117] :

- état $x=(r,v,z)$, $z=\ln m$ ; commande $(u_k,\sigma_k)$ constante par intervalle, tenue en poussée ($T = m_k u_k$, $\Psi_k = m_k\sigma_k$, débit piloté par $\Psi_k$) ; dynamique CR3BP linéarisée par morceaux $x_{k+1} = A_k x_k + B_k(u_k,\sigma_k) + c_k + S\nu_k$, $A_k, B_k$ non constantes (STM de `zoh_holdT`) ;
- $\lVert u_k\rVert \le \sigma_k$, $\sigma_k \le (1-\beta_k)\bar a_k\,(1-\delta z_k)$, et, nouveau, $\sigma_k \ge \underline a_k(1-\delta z_k+\tfrac12\delta z_k^2)$, avec $\delta z_k = z_k - \bar z_k$ ;
- altitude linéarisée $\ge$ `HFLOOR` = 40 m à chaque nœud, porte en boîte au nœud final ($|\Delta r|\le 30$ m, $|\Delta v|\le 0{,}5$ m/s) pénalisée en $\ell_1$ (poids $w_g\lambda$), trust region $\lVert x - \bar x\rVert_\infty \le \Delta$, $z\ge \ln m_{\rm dry}$ ;
- coût $-100(z_N - z_0) + \lambda\lVert\nu\rVert_1 + J_g$, $t_f$ fixé.

Les deux bornes sur $\sigma$ sont des contraintes **mixtes état–commande** (elles dépendent de $z$). La borne basse au second ordre est convexe (cône du second ordre) ; comme $e^{-\delta}\le 1-\delta+\delta^2/2$ pour $\delta\ge 0$, elle est conservative pour $\delta z \ge 0$ et légèrement permissive pour $\delta z<0$ ; à convergence ($\delta z\to 0$) elle est exacte. La borne haute linéarisée est toujours conservative (tangente d'une fonction convexe) [VÉRIFIÉ : inégalités élémentaires].

## 2. Ce que disent les théorèmes

Sources lues cette nuit : Malyuta et al., tutoriel arXiv:2106.09125 (Part I, Th. 1–7 et Conditions 1–7), texte intégral par pdftotext ; Luo, Echigo & Açıkmeşe, arXiv:2410.09748v2, §2–5 ; les énoncés d'Açıkmeşe & Blackmore 2011, Blackmore et al. 2012, Harris & Açıkmeşe 2014 et Kunhippurayil et al. 2021 sont repris **via le tutoriel**, qui les cite (source secondaire, mais énoncés recopiés).

**T1. Açıkmeşe & Ploen 2007** (JGCD 30(5), 1353–1366). Changement de variables $\sigma=\Gamma/m$, $u=T_c/m$, $z=\ln m$ ; bornes $\rho_1 e^{-z_0}[1-(z-z_0)+(z-z_0)^2/2] \le \sigma \le \rho_2 e^{-z_0}[1-(z-z_0)]$, où $z_0(t)$ est la masse la plus basse possible. Ils montrent que la relaxation $\lVert u\rVert\le\sigma$ est sans perte pour l'atterrissage martien. [SUPPOSÉ : de mémoire, papier non relu cette nuit ; la forme des bornes est celle que le code cite en commentaire, `seq.py` l. 70.] Écart avec notre cas : leur $z_0(t)$ est une borne inférieure de $z$ (donc $\delta z\ge 0$ : borne basse conservative). Notre $\bar z_k$ est l'itéré de référence du SCvx (donc $\delta z$ de signe quelconque, §1).

**T2. Açıkmeşe & Blackmore 2011** (Automatica 47(2), 341–347, Th. 2) = Th. 1 du tutoriel. Le cadre : dynamique linéaire variant dans le temps (LTV) $\dot x = A(t)x + B(t)u + E(t)w$, $\rho_{\min}\le\sigma$, $g_0(u)\le\rho_{\max}$, $g_1(u)\le\sigma$, contrainte terminale affine. La relaxation est globalement optimale si **Condition 1** (paire $\{A(\cdot),B(\cdot)\}$ « totalement commandable » sur tout intervalle fini) et **Condition 2** ($m_{\rm LCvx}$ linéairement indépendant des colonnes de $B_{\rm LCvx}$, éq. 8) sont vérifiées. [VÉRIFIÉ : tutoriel, encadré « Condition 1 », « Condition 2 », « Theorem 1 », renvoi « [86, Theorem 2] » ; Luo et al. §2 cite le même théorème.]

**T3. Contraintes d'état convexes générales** (Açıkmeşe & Blackmore 2011, Cor. 4 ; tutoriel Th. 5 et Algorithme 1). La garantie tient seulement si la contrainte d'état est active à des **instants isolés**, jamais sur un intervalle. Si le coût est terminal pur ($\zeta=0$, par exemple l'erreur d'atterrissage minimale), il faut deux étapes : résoudre, puis re-résoudre en fixant l'état final et en minimisant $\int\sigma$. [VÉRIFIÉ : tutoriel, « Theorem 5 », « Algorithm 1 », encadré « Permissible State Constraint Activation ».]

**T4. Contraintes d'état linéaires** (Harris & Açıkmeşe, CDC 2013 ; Automatica 50(9), 2014) = Th. 3 du tutoriel. Une contrainte affine peut rester active sur des intervalles si la Condition 5 tient : le système dual restreint à chaque facette n'a pas de zéro de transmission. Cadre LTI, facettes fixes (Condition 4 pour les translations cycliques). [VÉRIFIÉ : tutoriel, « Condition 4 », « Condition 5 », « Theorem 3 ».]

**T5. Blackmore, Açıkmeşe & Carson 2012** (Syst. Control Lett. 61(8), 863–870) = Th. 6 du tutoriel. La dynamique non linéaire est permise : la relaxation est sans perte sous la Condition 2 et la Condition 7 (linéarisée totalement commandable le long de **toute** trajectoire faisable). Le Corollaire 1 traite la classe de type double intégrateur, où $\mathrm{null}(\nabla_u f_2)=\{0\}$ et $\mathrm{null}(\nabla_{x_2}f_1)=\{0\}$ ; le Corollaire 2 ajoute un état de masse épuisé par la poussée. Mais la dynamique n'est pas convexifiée : il faut résoudre globalement le problème relaxé non linéaire. [VÉRIFIÉ : tutoriel, « Condition 7 », « Theorem 6 », phrase « null(∇u f2) = {0} … Then Theorem 6 applies if Condition 2 holds », « Corollary 2 ».]

**T6. Kunhippurayil, Harris & Jansson 2021** (Automatica, contraintes annulaires) = Th. 7 du tutoriel. Cadre : LTI, $t_f$ **fixé**, état final fixé, sans Condition 2. La relaxation est optimale si la Condition 1 tient et si $t_f$ est compris entre le temps minimal et le temps qui minimise le coût. Pour un horizon plus long, une solution sans perte **existe** seulement. L'exemple du tutoriel (Fig. 10) montre l'échec juste après le temps optimal. [VÉRIFIÉ : tutoriel, « Theorem 7 » et paragraphe qui suit ; même conclusion dans la thèse `kunhippurayil2021thesis`, ch. 4, Th. 4.4, au registre.]

**T7. Luo, Echigo & Açıkmeşe 2025** (temps discret, ZOH, LTI, $t_f$ fixé) [VÉRIFIÉ : arXiv:2410.09748v2, pdftotext] :
- Th. 10 : le nœud $i$ est exact si $B^\top\eta_i^\star \ne 0$ ;
- Déf. 13 : on est dans le cas « long horizon » si $\sigma_i^\star=\rho_{\min}$ pour tout $i$ et si l'état final résout le problème 7 ; la cause typique est un horizon long ;
- Hyp. 14 : le problème est dit « normal » si ce n'est pas le cas ;
- Th. 20 : sous normalité et perturbation aléatoire infime de la dynamique, au plus $n_x-1$ nœuds sont violés (presque sûrement) ;
- Th. 23 : effet sur l'état final borné par $(n_x-1)C_0(e^{\lVert A_c\rVert t_f/N}-1)$ ;
- §5 : dichotomie sur une phase initiale à $\rho_{\min}$ pour traiter le long horizon.

**T8. Malyuta & Açıkmeşe 2020** (IFAC, commandes semi-continues, `malyuta2019` au registre) : avec un seul moteur rallumable, $\{0\}\cup[\rho_1,\rho_2]$ se relaxe en $0\le\sigma\le\rho_2$. Ce résultat justifie notre $T_{\min}=0$ antérieur ; il ne couvre pas $T_{\min}>0$ sans extinction, qui est le cas traité ici. [VÉRIFIÉ : ligne du registre LITTERATURE.md, lu en entier le 11 nov.]

Je ne connais pas de théorème d'Elango et al. propre à $T_{\min}>0$ en LCvx. Leurs travaux au registre (CT-SCvx, tubes de commandabilité) utilisent la LCvx sans l'étendre à ce cas. [SUPPOSÉ.]

## 3. Confrontation à notre cadre

### 3.1 L'argument local, qui tient sans aucune hypothèse globale

Au nœud $k$, $u_k$ n'apparaît que dans la dynamique et dans $\lVert u_k\rVert\le\sigma_k$. Les bornes en $\sigma$, la réserve $\beta_k$, la borne basse $\underline a_k$, l'altitude, la porte, la trust region et $\nu$ ne contiennent pas $u_k$ (seulement $x$, $\sigma$ ou $\nu$). La stationnarité en $u_k$ donne donc, exactement comme le Th. 10 de Luo : **si $B_{u,k}^\top y_k \ne 0$, alors $\lVert u_k\rVert=\sigma_k$**. L'argument vaut quels que soient $A_k$, $B_k$ (LTV, ZOH « poussée tenue »), $\beta_k$ et la forme des bornes [VÉRIFIÉ : dérivation, même preuve que Luo Th. 10 (cône normal de la boule $\lVert u\rVert\le\sigma$)]. Ce qui casse, ce sont les conditions **globales** qui garantissent $B_{u,k}^\top y_k\ne 0$.

Si $B_{u,k}^\top y_k = 0$, le coût ne dépend plus de $u_k$, et $\sigma_k$ se règle seulement par son effet sur la masse. Deux cas se présentent :
- (a) si l'effet de $\sigma_k$ sur le coût est une **perte** (ergols), $\sigma_k$ va sur sa borne basse $\underline a_k$, et $u_k$ est quelconque dans la boule : la solution n'est pas unique, et un solveur à points intérieurs (Clarabel) rend le centre analytique de la face optimale, donc **$\varsigma_k>0$ strictement** ;
- (b) si brûler de la masse fait **gagner** quelque chose ailleurs (alléger le véhicule augmente $\bar a_j = T_{\max}e^{-z_j}$ aux nœuds suivants, ce qui réduit $\nu$ ou la pénalité de porte), $\sigma_k$ monte jusqu'à sa borne haute sans poussée utile : c'est un **largage d'ergols**.

Avec $T_{\min}=0$ et le cas (a), $\sigma_k=0$ implique $u_k=0$ : l'exactitude est automatique (T8). Le cas (b) n'est pas exclu même avec $T_{\min}=0$ (§4.3).

### 3.2 Hypothèses : lesquelles tiennent, lesquelles cassent

| Hypothèse | Dans notre cadre | Verdict |
|---|---|---|
| Commandabilité (Cond. 1 / 7) | $v$ reçoit $u$ directement ($B_u$ de rang 3 sur $v$), $\dot r = v$ ; Coriolis et gradient de gravité CR3BP n'y changent rien (classe du Cor. 1 de T5). Le $\nu$ du SCvx, qui agit sur les 7 états, rend la commandabilité triviale | **tient** [VÉRIFIÉ : structure de `model.B()`, `model.f`] |
| Linéarité de la dynamique (T2, T6, T7) | sous-problème LTV affine ; le problème non linéaire n'est couvert que par T5 (sans garantie de résolution globale) | **tient pour le sous-problème**, pas pour la trajectoire non linéaire |
| LTI (T4, T6, T7) | $A_k$, $B_k$ varient (STM le long de la référence) | **casse formellement** ; Th. 20 de Luo (au plus $n_x-1 = 6$ nœuds) n'est qu'une heuristique pour nous [SUPPOSÉ] |
| Bornes de $\sigma$ indépendantes de l'état | $\underline a_k$, $\bar a_k$ dépendent de $z$ (mixtes) | **casse formellement** ; l'argument local §3.1 reste valable, mais le cas (b) (largage) devient possible |
| Normalité / Cond. 2 (transversalité) | $t_f$ fixé, masse finale libre, coût $-z_N$ : $p_z(t_f)=-1\ne 0$, et $(p_r,p_v)\equiv 0$ n'est possible qu'en « long horizon » (§3.3) | **tient** si le coût est dominé par les ergols (itéré convergé, $\nu=0$, porte inactive) ; **casse** quand $\lambda\lVert\nu\rVert_1$ ou $J_g$ dominent : on est alors dans le cas « $\zeta=0$ » de T3 (erreur minimale), qui demande l'Algorithme 1 |
| Contraintes d'état actives à des instants isolés (T3) | porte : nœud final seulement (isolé) ; plancher 40 m et altitude linéarisée : actifs sur les derniers nœuds (multiplicateurs aux nœuds 38–39 du nominal, `PRIMER.json`) ; trust region : active sur tout l'horizon aux premiers itérés | **tient** à convergence (les nœuds actifs sont à pleine poussée, $\pi_k>1$, donc loin d'un $B_u^\top y=0$) ; **casse** aux itérés où la trust region est saturée |
| $t_f$ entre temps minimal et temps optimal (T6) | horizon fixé à 1800 s, optimum vers 1760–1775 s (`TF_TABLE.txt`) : on est **au-delà** du temps optimal, sur la pente douce | hors du domaine garanti de T6 ; mais T6 vise l'état final entièrement fixé avec coût intégral, pas notre masse finale libre ; la garantie de T2 (Cond. 2 vérifiée) s'applique à la place, tant qu'on n'est pas en long horizon |

### 3.3 Symptômes attendus (à quoi ressemble un échec)

1. **Long horizon (Luo, Déf. 13 ; dernière phrase de T6)** : $\sigma_k = \underline a_k$ à **tous** les nœuds, $\varsigma_k>0$ partout, ergols $= \chi\,\dot m_{\max}\,t_f$ exactement. Toute solution relaxée coûte au moins $\max(M_0^\star(t_f), \chi\dot m_{\max}t_f)$, d'où une condition nécessaire :
$$\chi\,\dot m_{\max}\,t_f \;\ge\; M_0^\star(t_f).$$
   - Avec $M_0^\star(t_f)\approx 216{,}5 + 0{,}056\,(t_f-1900)$ kg (pente mesurée entre 1900 et 2400 s), on obtient $t_f^{\rm deg}(0{,}8) \ge 2032$ s, $t_f^{\rm deg}(0{,}5) \ge 8500$ s environ, et aucune dégénérescence pour $\chi\le 0{,}4$ (la pente $\chi\dot m_{\max} = 0{,}0551$ kg/s ne rattrape jamais 0,056 kg/s).
   - La dégénérescence demande en pratique $\chi$ proche ou au-dessus de la fraction de vol stationnaire $m g/T_{\max} \approx 0{,}68$ à l'allumage ($g = 0{,}1135$ m/s² [SUPPOSÉ : $GM = 7{,}211$ km³/s², $R = 252{,}1$ km], $m$ = 2994,6 kg), 0,63 à l'arrivée.
2. **Nœuds isolés** : $\varsigma_k>0$ sur quelques nœuds où le primer discret s'annule, nécessairement à $\sigma_k=\underline a_k$ (cas (a)). Au plus $n_x - 1 = 6$ nœuds en LTI générique (Luo, Th. 20) ; plus probable si le mouvement est presque plan et le primer presque colinéaire.
3. **Largage (cas (b))** : $\sigma_k$ à la borne haute $(1-\beta_k)\bar a_k$ avec $\lVert u_k\rVert$ nettement plus petit, aux itérés où $\nu\ne 0$, $J_g>0$ ou la trust region est saturée ; c'est l'analogue discret du cas « $\zeta=0$ » de T3.
4. **Contraintes d'état actives sur un intervalle** pendant un arc à la borne basse, par exemple un arc à poussée minimale qui « glisse » sur le plancher de 40 m : aucune garantie (T3) ; la Condition 5 de T4 n'est pas vérifiable chez nous (LTV, facettes changeantes).

### 3.4 Lien avec la courbe ergols($t_f$) et l'arc balistique (dérivation)

Le nominal à $T_{\min}=0$ suit le profil plein–balistique–plein : $\sigma/\bar a$ = 1,0, 1,0, 0,95, puis cinq nœuds à environ 0,002, un nœud à 0,13, puis plein jusqu'au sol [VÉRIFIÉ : `nominal_NRHO_L2.pkl`].

**Le primer discret au nominal** (`primer.py`, une résolution du sous-problème, 24 s) vaut $\pi_k = 1{,}000$ à $\pm 10^{-3}$ sur les nœuds 0–9, puis croît de 1,001 à 1,30 jusqu'au sol [VÉRIFIÉ : `PRIMER.json`, `primer_log.txt`]. Le premier tiers de l'horizon est donc un **arc singulier** ($\Gamma\approx 0$) : la façon de répartir la poussée sur ces nœuds est presque indifférente pour le coût. C'est pour cela que le balistique y est « mou » (valeurs résiduelles de 0,002 à 0,005, centre analytique du point intérieur) et que la courbe ergols($t_f$) est plate entre 1760 et 1800 s. Le primer reste loin de 0 ($\lVert B_u^\top y\rVert\approx 1{,}2\cdot10^3$ partout) : la relaxation est exacte même sur l'arc singulier.

**Conséquence avec $T_{\min}>0$.** L'arc balistique est interdit, il devient un arc à $\sigma=\underline a_k$ (profil max–min–max, structure d'Açıkmeşe & Ploen). Au premier ordre, le surcoût vaut
$$\frac{dM}{d\chi}\approx \sum_{k:\ \pi_k<1}\bar a_k\big(\lvert B_{\sigma,k}^\top y_k\rvert-\lVert B_{u,k}^\top y_k\rVert\big)\times\frac{m_N}{100},$$
soit environ 0,01 kg par unité de $\chi$, donc **quasi nul**. La poussée imposée sur l'arc singulier est compensée en raccourcissant le premier arc plein. Le surcoût ne devient sensible que lorsque $\chi\times$(longueur de l'arc singulier) dépasse l'impulsion précoce disponible : environ 3 nœuds-pleins, soit $\chi \gtrsim 0{,}35$ sur 9 nœuds.

**À $t_f$ fixé long**, on attend alors trois choses :
1. un arc à poussée minimale qui s'allonge avec $t_f$ ;
2. un surcoût $M(\chi,t_f)-M_0^\star(t_f)$ petit tant que l'arc est singulier, qui grandit quand l'arc cesse de l'être (aux deux bouts : près du mur, et à $t_f$ grand) ;
3. une pente douce à peine plus raide (au plus $\chi\dot m_{\max}$, puisque $0 \le 1-\pi_k \le 1$), puis, au-delà de $t_f^{\rm deg}(\chi)$, la dégénérescence en long horizon (§3.3, symptôme 1).

**Le mur** (temps minimal, pleine poussée partout) n'est pas déplacé par $T_{\min}$, qui n'agit pas sur une solution saturée en haut [SUPPOSÉ : non testé sous 1740 s].

## 4. Vérifications numériques

### 4.1 Balayage ($t_f$, $\chi$), freinage SCvx depuis l'allumage nominal L2

Script `tf_tmin.py`, $N=40$, chaque cas en moins de 1 min [VÉRIFIÉ : `TF_TMIN.jsonl`].

| $t_f$ (s) | $\chi$ | ergols freinage (kg) | $M_0^\star$ (kg) | surcoût | nœuds à $\underline a$ | $\max_k\varsigma_k$ | nœuds $\varsigma>10^{-4}$ |
|---|---|---|---|---|---|---|---|
| 1740 | 0,4 | 217,658 | 216,305 | +1,35 | 6 | $1{,}7\cdot10^{-7}$ | 0 |
| 1800 | 0,4 | 211,345 | 211,335 | +0,010 | 8 | $1{,}1\cdot10^{-6}$ | 0 |
| 1900 | 0,4 | 216,577 | 216,553 | +0,024 | 11 | $2{,}6\cdot10^{-6}$ | 0 |
| 2400 | 0,4 | 245,368 | 244,515 | +0,85 | 16 | $1{,}4\cdot10^{-6}$ | 0 |
| 1900 | 0,8 | 222,148 | 216,553 | +5,6 | 30 | $2{,}4\cdot10^{-7}$ | 0 |
| 2100 | 0,8 | 233,159 | — | — | 38 | $2{,}2\cdot10^{-6}$ | 0 |
| 2400 | 0,8 | **264,575** | 244,515 | +20,1 | **40/40** | **0,045** | **40/40** |

Les $M_0^\star$ à 1740, 1800 et 1900 s viennent de `cycle1/theoricien/TF_TABLE.txt` ; celui à 2400 s de ce balayage. Pour 1900 s et 0,8, le SCvx s'est arrêté au plafond de 25 itérations ($\nu = 5\cdot10^{-12}$). Pour 2400 s et 0,8, le plafond était de 18 itérations ; le coût atteint la borne inférieure absolue $\chi\dot m_{\max}t_f = 0{,}8 \times 0{,}13780 \times 2400 = 264{,}58$ kg, donc c'est l'optimum du relaxé. Le même cas à 60 itérations a dépassé 2 min (tué).

**Lecture** :
- Le cas $\chi = 0{,}8$, $t_f = 2400$ s reproduit exactement le long horizon de Luo (Déf. 13) : $\sigma\equiv\underline a$ partout, $\varsigma_k$ de 1,6 à 4,5 % de $T_{\max}$ sur les 40 nœuds, ergols $=\chi\dot m_{\max}t_f$ à 0,01 kg près. On a donc $2100 < t_f^{\rm deg}(0{,}8) \le 2400$ s, cohérent avec la borne nécessaire de 2032 s.
- Pour $\chi\le 0{,}4$, la relaxation reste exacte jusqu'à 2400 s, comme prédit.
- Le surcoût est minimal près de l'optimum et croît aux deux bouts. Près du mur (1740 s), l'arc à poussée minimale passe **avant** le premier arc plein, et non au milieu.

### 4.2 Nominaux de l'Ingénieur (1800 s, $\beta = 0$)

Source : `cycle3/ingenieur/nom_tmin.jsonl` [VÉRIFIÉ : lu].

| $\chi$ | 0 | 0,1 | 0,2 | 0,3 | 0,4 | 0,4 (lin.) | 0,6 | 0,8 |
|---|---|---|---|---|---|---|---|---|
| ergols freinage (kg) | 211,335 | 211,337 | 211,338 | 211,342 | 211,345 | 211,346 | 212,094 | 220,908 |
| $\max\varsigma_k$ | $1{,}0\cdot10^{-6}$ | $1{,}5\cdot10^{-6}$ | $8{,}8\cdot10^{-8}$ | $2{,}3\cdot10^{-6}$ | $1{,}1\cdot10^{-6}$ | $2{,}5\cdot10^{-6}$ | $5{,}7\cdot10^{-6}$ | $4{,}8\cdot10^{-6}$ |

- Le surcoût de 0,003 kg à 0,2 et de 0,010 kg à 0,4 confirme la prédiction du primer (0,01 kg par unité de $\chi$, avec un peu de second ordre).
- Le saut à 0,6 (+0,76 kg) et à 0,8 (+9,6 kg) marque l'épuisement de l'arc singulier, prédit à $\chi\gtrsim 0{,}35$ ; il est plus tardif que prévu, car les nœuds 10–12 ($\pi\approx 1{,}001$–1,002) sont eux aussi quasi singuliers.
- Exact partout ($\varsigma\le 6\cdot10^{-6}$, tolérance du solveur).

### 4.3 Boucle fermée (MC de l'Ingénieur, graines 960–989) et diagnostic nœud par nœud

**Commandes exécutées** [VÉRIFIÉ : `TMIN0.2_L2_960_989.jsonl` (30 tirages), `TMIN0.4_L2_960_989.jsonl` (11 tirages à 04:59)] :
- $\chi=0{,}2$ : 30/30 au critère, $\max\varsigma$ exécuté $=5{,}2\cdot10^{-6}$, aucune commande avec $\varsigma>10^{-3}$, $\lVert T\rVert/T_{\max}$ exécuté $\ge 0{,}2000$ ;
- $\chi=0{,}4$ : 11/11 à l'heure de la lecture, $\max\varsigma$ exécuté $= 1{,}4\cdot10^{-6}$, $\lVert T\rVert/T_{\max}$ exécuté $\ge 0{,}39999$.

**Mais** `gap_plan_max`, le maximum de $\varsigma$ sur **tous** les sous-problèmes résolus, vaut 0,60 à 0,95 dans **30/30** tirages (0,89 à 0,93 pour les 11 tirages à 0,4).

Diagnostic : j'ai rejoué la graine 962 (copie instrumentée, `mc/`, 18 s), avec un journal par sous-problème (`mc/glog962.jsonl`) [VÉRIFIÉ : résultat identique au MC, 223,138 kg contre 223,14, `gap_plan_max` = 0,9516] :
- le **seul** sous-problème non exact est le **premier itéré du SCvx initial** (depuis l'état estimé, avec le nominal $T_{\min}$ comme départ). On y lit $\nu_{\max}=1{,}5$, une trust region saturée à 98 %, $J_g = 0{,}35$, et $\varsigma>10^{-3}$ aux nœuds 1–8, avec $\sigma=0{,}97\,\bar a$ (borne haute, $1-\beta$) et $\lVert u\rVert/\bar a$ = 0,02 à 0,78. C'est le **largage (cas (b))** prédit au §3.3, symptôme 3 : le coût y est dominé par $\lambda\lVert\nu\rVert_1$ et $J_g$, pas par les ergols ;
- les 22 sous-problèmes suivants (itérés 2–12, puis toutes les replanifications, $N$ = 36 à 2) sont exacts ($\varsigma\le 3\cdot10^{-6}$), y compris ceux où la porte molle est active ($J_g$ jusqu'à 1,1 aux nœuds 38–39) et celui de la replanification $j=4$ où $\nu=5\cdot10^{-2}$.

Point important : la même graine avec $T_{\min}\approx 0$ (`tmin=1e-9`, nominal sans borne, `mc/glog962_t0.jsonl`) montre **le même** premier itéré non exact ($\varsigma_{\max}=0{,}88$, 7 nœuds, $\nu=1{,}5$, trust region à 96 %), puis l'exactitude partout ailleurs. **Le largage n'est donc pas causé par $T_{\min}$**. C'est une propriété des itérés dominés par les pénalités, déjà présente dans la chaîne A de référence. Il n'était pas mesuré jusqu'ici, car `GAPS` n'est rempli que si `tmin > 0`.

## 5. Conséquences pour le papier et recommandations

1. **Énoncé défendable** : « la relaxation est exacte ($\varsigma_k\le 6\cdot10^{-6}$) sur toutes les commandes exécutées et sur tous les plans convergés, pour $T_{\min}/T_{\max}\in\{0{,}2 ; 0{,}4\}$ ; elle ne l'est pas aux premiers itérés du SCvx tant que $\nu\ne 0$ ». Ne pas écrire que la LCvx est « garantie » : T2 et T7 supposent LTV ou LTI avec des bornes indépendantes de l'état, et T5 ne donne pas de solveur global.
2. **Garde-fou bon marché** : n'exécuter un plan que si $\max_k\varsigma_k<10^{-4}$ (sinon itérer, ou repli R2). Le simulateur `one_step_TG` brûle $\Psi_k=m_k\sigma_k$ en ne poussant que $m_k u_k$ : il « larguerait » physiquement les ergols d'un plan non exact. Un vrai moteur ne le peut pas, et ce cas n'a pas été rencontré en exécution (`gap_exec_max` ≤ $5\cdot10^{-6}$).
3. **Correctif si un plan exécuté devenait non exact** : l'Algorithme 1 du tutoriel (T3) consiste à re-résoudre en fixant l'état final obtenu et en minimisant $\sum\sigma_k$ seul. Il supprime le cas (b), puisque le largage n'a plus d'intérêt quand l'erreur est figée.
4. **Choix de $\chi$** : jusqu'à 0,4, le coût est négligeable (+0,01 kg au nominal), sans risque de long horizon. À 0,6 et au-delà, le coût est sensible, et la dégénérescence apparaît à $t_f$ long dès que $\chi\dot m_{\max}t_f\ge M_0^\star(t_f)$.
5. **Pertinence Encelade** : 4/5. ENCORE n'a pas de $T_{\min}$ publié [SUPPOSÉ]. Le résultat lève le manque n° 6 sur le plan théorique ; la robustesse en MC relève de l'Ingénieur.

## 6. Livrables

Tous dans `/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle3/theoricien/` :
- `LCVX_TMIN.md` (cette note) ;
- `primer.py`, `PRIMER.json`, `primer_log.txt` (primer discret) ;
- `tf_tmin.py`, `seq_tmin.py` (copie de la version patchée par l'Ingénieur), `TF_TMIN.jsonl`, `sol_tf*_f*.pkl` ;
- `mc/` (copie instrumentée : `mc_term_TR.py` avec journal `GLOG`, `glog962.jsonl`, `glog962_t0.jsonl`, `R962.jsonl`, `R962_t0.jsonl`) ;
- `dl/` (PDF et textes du tutoriel, de Luo 2025 et de Choi 2024).
