# P63 — ordre de grandeur attendu de la surconsommation d'une loi à poussée fixe (Théoricien, cycle 3, 17 nov. 2026)

Pour l'Ingénieur (tâche (a), `mc_p63.py`). Question : quelle surconsommation est *physiquement inévitable* pour une loi qui tient la poussée à $(1-\beta)\bar a$ et ne commande que la direction, par rapport au profil optimal max–balistique–max du convexe ? Cela sert à juger si un résultat P63 est loyal.

Sigles : MC (Monte-Carlo), SCvx (programmation convexe séquentielle), CR3BP (problème restreint à trois corps). Notations : $\bar a$ = accélération de poussée maximale $T_{\max}/m$, $\beta$ = réserve de poussée, $\dot m$ = débit à pleine poussée.

**Nouveaux symboles** (locaux à cette note) :
- $t_1, t_c, t_2$ : durées de l'arc 1 à pleine poussée, de l'arc balistique et de l'arc 2 à pleine poussée de l'optimum ;
- $s$ : retard d'allumage le long de l'arc balistique, compté depuis l'allumage nominal du convexe (c'est le `p63ign` de l'Ingénieur) ;
- $t_{\min}(s)$ : temps minimal pour atteindre la cible depuis l'état balistique en $s$, avec $\lVert a\rVert\le(1-\beta)\bar a$ ;
- $n$ : rapport poussée/poids local $\bar a/g$.

## 1. Données du nominal NRHO L2

Toutes vérifiées par lecture de `nominal_NRHO_L2.pkl` (le même que `cycle2/theoricien`, $\beta=0$, 40 intervalles de 45 s, cible $x_N=0$ de `seq.brake`) [VÉRIFIÉ : script en ligne, sortie recopiée ci-dessous].

- Allumage : $h=38{,}7$ km, $\lvert v\rvert=209$ m/s ($v_h\approx190$ m/s, $v_z=-88{,}5$ m/s), $m=2994{,}6$ kg.
- Ergols de freinage optimaux : $211{,}34$ kg, soit $\Delta v=v_e\ln(2994{,}6/2783{,}3)=265{,}5$ m/s, avec $v_e=I_{sp}g_0=3628$ m/s. Cela fait $211{,}34/\dot m=1534$ s de pleine poussée, avec $\dot m=T_{\max}/v_e=0{,}1378$ kg/s.
- Profil des gaz (`W[:,3]/abar`) :
  - nœuds 0–2 à 1 (arc 1, $t_1\approx133$ s) ;
  - nœuds 3–7 à moins de 0,005, et nœud 8 à 0,127 (arc balistique, $t_c\approx265$ s) ;
  - nœuds 9–39 à 1 (arc 2, $t_2\approx1395$ s).
- Rôle de l'arc 1 : il fait passer $v_z$ de $-88$ à $-69$ m/s en haute altitude. Pendant l'arc balistique, $v_h>v_c=169$ m/s, donc la force centrifuge freine la descente.
- Rapport poussée/poids : $n=1{,}47$ à l'allumage et $1{,}58$ en fin de freinage ($g=GM/R^2=0{,}1135$ m/s²). C'est très faible : les pertes par gravité dominent tout.

## 2. Ordres de grandeur analytiques

**(i) Brûler à travers l'arc balistique** (même allumage que l'optimum, poussée fixe jusqu'à la porte). Les ergols valent $\dot m(1-\beta)(t_1+t_c+t_2)$ contre $\dot m(t_1+t_2)$ pour l'optimum :
$$\Delta m\approx\dot m\big[(1-\beta)\,t_c-\beta\,(t_1+t_2)\big]=0{,}1378\,(0{,}97\cdot265-0{,}03\cdot1534)\approx29\ \text{kg}\quad(+14\ \%),$$
et 37 kg (+17 %) à $\beta=0$. L'excédent de $\Delta v$, environ $(1-\beta)\bar a\,t_c\approx43$ m/s, doit être gaspillé en orientation (poussée non alignée) pour tenir la cible. C'est le coût d'une loi qui ne choisit pas son allumage.

**(ii) Effet de la réserve seule sur les pertes par gravité.** Freinage horizontal à altitude tenue, de 190 m/s à 0, à pleine poussée :
$$\Delta v=\int_0^{V}\frac{dv}{\sqrt{1-\big((g-v^2/r)/a\big)^2}}.$$
Ce modèle donne 219,2 m/s à $n=1{,}47$, contre 221,9 m/s avec $0{,}97\,a$. En fin de freinage ($n=1{,}58$), il donne 213,8 contre 215,9 m/s. Une réserve de 3 % coûte donc **+2 à 3 m/s, soit environ +1 %, soit 2 kg** [VÉRIFIÉ : quad scipy, sortie ci-dessous].

Les deux lois (convexe et P63) paient ce coût si elles ont la même réserve. Il ne doit donc pas apparaître dans l'écart apparié.

En phase verticale, la sensibilité est bien plus forte : $\Delta v=V\,n/(n-1)$, ce qui donne 3,12 à $n=1{,}47$ et 3,34 à $0{,}97n$ (+7 %). Une loi qui arrive à la porte avec une composante verticale à annuler à poussée réduite paie donc environ 7 % sur cette composante.

**(iii) Allumage choisi au mieux.** Une loi à poussée fixe a pour ergols $\dot m(1-\beta)t_b$. Le mieux qu'elle puisse faire depuis l'allumage $s$ est la durée de combustion **minimale**, $t_b=t_{\min}(s)$.

La commande temps-minimal est à pleine poussée sur tout l'arc, donc réalisable à poussée fixe : c'est une **borne inférieure atteignable** à la discrétisation près.

Cette borne est calculée numériquement au §3 avec le SCvx du code : bisection sur l'horizon de `seq.brake`, avec borne de poussée $(1-\beta)T_{\max}$.

## 3. Calcul : borne inférieure loyale $\dot m(1-\beta)\,t_{\min}(s)$

Script : `p63_bound.py` (nice 19). Sorties : `P63_BOUND.jsonl` et `log_P63.txt` (référence $\beta=0$, TB = 1800 s : 211,335 kg, identique au nominal, dans `log_P63_ref.txt`). Bisection à 31 s près (4 pas) ; faisable = `seq.brake(...)['feas']`, c'est-à-dire $\nu<10^{-6}$, écart à la cible < 50 m et < 0,5 m/s, rejeu non linéaire.

$\beta=0{,}03$, débit à poussée fixe $(1-\beta)\dot m=0{,}1337$ kg/s. Optimum de référence (convexe, $\beta=0$, allumage $s=0$, TB = 1800 s) : 211,34 kg.

| allumage $s$ (s) | $t_{\min}(s)$ encadré (s) | ergols à poussée fixe (kg) | écart à 211,34 kg |
|---|---|---|---|
| 0 | [1737,5 ; 1768,8] | 232,2 – 236,4 | +9,9 à +11,9 % |
| 100 | [1600 ; 1700] (2 pas seulement) | 213,9 – 227,2 | +1,2 à +7,5 % |
| 200 | [1581,3 ; 1600,0] | 211,4 – 213,9 | **+0,0 à +1,2 %** |
| 300 | infaisable même avec 1800 s | — (crash) | — |
| 400 | infaisable même avec 1700 s | — (crash : trop tard pour s'arrêter) | — |

Les lignes $s=100$ et $s=300$ viennent de `log_P63_100.txt` et `log_P63_300.txt` (calcul lancé après coup, grille grossière). « Infaisable » signifie ici que le SCvx (40 itérations) ne trouve pas de solution avec $\nu<10^{-6}$. Ce pourrait être aussi un défaut de convergence [SUPPOSÉ] ; c'est toutefois corroboré par le crash de `P63_nom_ign300` de l'Ingénieur.

**Lecture.** Le profil max–balistique–max de l'optimum est presque entièrement dû à l'**heure d'arrivée imposée** (TB = 1800 s depuis l'allumage nominal). Avec un allumage libre, une loi à poussée fixe 0,97 ā qui s'allume environ 200 s plus tard atteint la cible pour environ 212–214 kg, soit au plus +1,2 % sur l'optimum à pleine poussée [VÉRIFIÉ : `P63_BOUND.jsonl`].

Avec un T/W d'environ 1,5, l'optimum en ergols à temps libre est quasi temps-minimal. La poussée fixe n'a donc presque **aucun coût intrinsèque** si l'allumage est bien choisi. En revanche, elle coûte +10 à +12 % si l'on garde l'allumage du convexe, et elle est infaisable si l'on s'allume 400 s trop tard.

Remarques :
- **Falaise** : le minimum d'ergols (vers $s\approx200$ s sur la grille 0/100/200/300) est à moins de 100 s de la limite de faisabilité ($s=300$ infaisable). Sous dispersions, une loi à poussée fixe doit s'allumer avec une marge $\Delta s$, qui coûte environ $0{,}11\,\Delta s$ kg : par exemple, 50 s de marge coûtent environ 5 kg (+2,5 %). C'est un coût *intrinsèque* de la poussée fixe, que le convexe évite en modulant la poussée. Il est loyal de le compter.
- La fenêtre d'allumage faisable est étroite, de 0 à moins de 300 s. La dérivée $d\,\text{ergols}/ds$ vaut environ −0,11 kg/s entre 0 et 200 s. Un tir 1-D sur `p63ign` est donc indispensable, et sous dispersions la loi devra garder une marge sur $s$.
- Les cibles diffèrent : la borne utilise $x_N=0$ (cible de `seq.brake`), le MC la porte à 30 m / 0,5 m/s. L'écart attendu est petit devant les chiffres ci-dessus [SUPPOSÉ].
- La borne est **inférieure** : une loi réelle (quadratique, cible haute, $t_{go}$ recalculé, navigation EKF) paiera en plus ses pertes d'orientation.

**Conséquence pour le critère de (a).** Un P63 loyal devrait se situer à environ **+2 à +8 %** de l'optimum au nominal sans bruit, et un peu plus en MC à cause de la marge d'allumage : environ 1 % de poussée fixe et de réserve, plus quelques % de forme de loi. Un résultat à +10–15 % suggère un allumage trop tôt, comme le cas (i). Le critère « +5 à +25 % » de l'angle est donc indulgent dans sa partie haute.

## 4. Règle de loyauté proposée pour (a)

1. Un P63 loyal (même réserve $\beta$, allumage par tir 1-D) doit se situer **au-dessus** de la borne du §3 au même allumage, et pas beaucoup plus haut. L'écart à la borne mesure ce que coûtent la loi de guidage (quadratique de Klumpp, cible intermédiaire haute) et la navigation, pas la poussée fixe.
2. L'écart apparié au convexe a trois composantes :
   - la poussée fixe elle-même : borne du §3 moins l'optimum ;
   - le coût de la forme de la loi ;
   - le coût de la dispersion.

   Les deux dernières sont mesurées par le MC.
3. Signes d'un réglage non loyal :
   - **ergols de P63 > borne(s) + 10 kg au nominal sans bruit** : la loi brûle à travers un arc qu'elle aurait dû passer en balistique, comme le cas (i) : allumage trop tôt ou $t_{go}$ mal réglé ;
   - **crash** : allumage trop tardif ; il n'existe plus de trajectoire qui s'arrête avant le sol. C'est le cas de `ign600` (69 kg, crash) et de $s=400$ au §3 ;
   - `ign0` (274 kg, pas posé, $h_{\min}=618$ m) : la loi a brûlé environ $274/0{,}1337\approx2050$ s, soit 280 s de plus que $t_{\min}(0)\le1769$ s. C'est une loi de $t_{go}$ ou une cible haute mal réglée, pas la physique.
   - `ign300` (147 kg, crash) : cohérent avec le §3, où $s=400$ est infaisable. La limite de faisabilité se trouve entre 200 et 400 s ; voir $s=300$ dans le rapport.
4. Le critère de l'angle (« ergols dans +5 à +25 % de l'optimum ») est cohérent avec la borne : voir les chiffres du §3.

## Sorties brutes (vérification)
```
nominal : h=38666 m |v|=209.2 m/s, throttle [0.998 0.999 0.948 0.003 0.002 0.002 0.002 0.005 0.127 0.998 ... 1.], fuel brk 211.335
altitude tenue : m=2995 f=1.00 n=1.472 dv=219.2 ; f=0.97 n=1.427 dv=221.9 ; m=2783 f=1.00 n=1.583 dv=213.8 ; f=0.97 n=1.536 dv=215.9
mdot=0.1378 kg/s ; 211.34 kg <-> 1534 s ; burn-through (1-b)*1800-1533 s -> 29.3 kg ; beta=0 : 36.7 kg
```
