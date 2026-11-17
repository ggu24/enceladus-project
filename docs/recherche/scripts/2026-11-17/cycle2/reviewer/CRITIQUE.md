# Critique croisée du cycle 2 : Reviewer, nuit du 17 nov. 2026 (écrite de 04:31 à 04:45, heure de Paris)

Rapports lus : `$SCRATCH/cycle2/{ingenieur,experimentateur,theoricien,veille}/RAPPORT.md`. J'ai aussi lu `theoricien/lemme_P25_v3.md` (Prop. 6 et §4.6), `ana_extra.txt` et `LAM_L2.jsonl`, `experimentateur/FB5F_L2.jsonl` et `AIM1_L2_{A,B}.jsonl`, ainsi que `ingenieur/EG_*.jsonl`. Trois calculs courts ont été relancés en `nice -n 19` : la couverture des états forcés, Fisher, et `stats2.py aim` à n = 188.

Sigles : MC (Monte Carlo), CP (Clopper-Pearson), RTI (Real-Time Iteration), $t_{go}$ (temps restant), T/W (rapport poussée/poids). Notations : celles du Théoricien ($w_G$, $S_{x,r}$, $S_{x,v}$, $\tau_k$, $\lambda$).

## (1) Prop. 6 du Théoricien : « $\nu_{36}$ du confirmatoire = défaut d'exactitude de la pénalité $\ell_1$, pas une infaisabilité »

**Jugement : VÉRIFIÉ pour l'énoncé, PLAUSIBLE pour la conséquence. Utilité 5.**

- **Calcul.** Je l'ai refait. Avec $\nu_k=\epsilon s\,e_{3+i}$ et la commande inchangée, la masse ne bouge pas. Au premier ordre, l'écart terminal varie de $\epsilon S_{x,v}\tau_k$ en position et de $\epsilon S_{x,v}$ en vitesse, d'où $\Delta J=\lambda\epsilon\,[1-w_G(S_{x,v}\tau_k/S_{x,r}+\eta)]$. Avec $w_G=0{,}1$ et $S_{x,v}/S_{x,r}=0{,}1\ \text{s}^{-1}$, on trouve bien $\tau_k>110$ s (ou 90 s si $\eta=+1$). L'argument est correct à trois conditions, toutes énoncées par le Théoricien :
  - (a) l'écart à la porte $d_r$ n'est pas nul à l'optimum sans $\nu$ ;
  - (b) aucune contrainte d'état n'est active le long de la perturbation ;
  - (c) on reste au premier ordre, avec $|d_{r,i}|>\epsilon S_{x,v}\tau_k$.
- **Contrôle empirique.** Il est cohérent avec la prédiction : le rapport vaut 1,25 à 1,45 au nœud 36, et $\nu_{36}$ s'effondre dès un facteur 1,3 à 1,6 sur le poids de $\nu$ (`LAM_L2.jsonl`, 4/4 graines). Au nœud 38, le rapport est ≤ 0,55 et $\nu\le6\cdot10^{-10}$ pour tout FAC. Le certificat confirme : $\mathcal E_{36}$ est faisable dans 10/10 cas (`ana_extra.txt`).
- **Objection 1 : « artefact » ne veut pas dire « inoffensif ».** $\nu$ est virtuel : le plan suppose un saut de vitesse qui n'aura pas lieu. Le défaut se retrouve donc dans la replanification suivante. On mesure $|\delta v_{38}|$ = 0,12 à 0,22 m/s, contre une médiane de 0,036 m/s sans $\nu_{36}$, avec une corrélation de 0,83 (`ana_extra.txt`). Ce saut arrive au nœud 38, où la pénalité est exacte et où une infaisabilité serait réelle.
  - J'ajoute un fait [VÉRIFIÉ : FINAL_*.jsonl] : les 4 tirages du confirmatoire où $h_{\min}$ < 30 m (L2 279 et 388, P3 402 et 207) comprennent 3 tirages à $\nu_{36}>10^{-3}$ (279, 402, 207).
  - La graine 279, celle du $h_{\min}$ le plus bas en L2 (23,8 m), fait partie des 4 graines de `LAM_L2`.
  - Le papier doit donc dire : « défaut du coût, aux conséquences dynamiques réelles mais bornées (0 échec sur 460) ».
- **Objection 2 : le correctif est post hoc et n'a pas été testé en boucle fermée.** `LAM_L2` résout un seul sous-problème au nœud 36 ; ni $h_{\min}$, ni les ergols, ni l'erreur à la porte ne sont mesurés avec le facteur. Quand on rend $\nu$ plus cher, l'optimiseur peut payer en écart à la porte, $d_r$ grandit et la phase finale part de plus loin.
  - Il faut un MC sur des graines neuves (≥ 60, apparié à une référence relancée sur les mêmes graines), pré-enregistré, avec FAC = 2 pour $\tau_k>90$ s.
  - Critère : $\nu_{36}$ disparaît, $h_{\min}$ (q1 %) ne baisse pas, et $r_h$ carte ne se dégrade pas.
- **Conséquence pour « $\nu_{36}$ : 14 → 2 » (16 nov., V1 contre V1 + $\beta^\star$).** Ce chiffre ne peut plus servir de preuve de l'effet de $\beta^\star$ : il mêle des défauts du coût et des infaisabilités vraies. Le certificat n'a séparé les deux que sur 158 et 161, les 2 crashs V1, où $\mathcal E_{36}$ et $\mathcal E_{38}$ sont vraiment infaisables.
  - Il faut rejouer le certificat sur les 14 cas V1 de 120–189 avant de citer le chiffre. Cela prend environ 14 × 15 s, sans MC.
  - Le reste de la preuve de $\beta^\star$ est mince : 2 crashs sur 70 contre 0 sur 70, Fisher unilatéral p = 0,25 [VÉRIFIÉ : scipy]. Ce n'est pas significatif.
  - Le confirmatoire montre que la configuration **avec** $\beta^\star$ est fiable, pas que $\beta^\star$ est **nécessaire**.
  - Pour l'IAC, écrire « $\beta^\star$ fait partie de la configuration validée ; la réduction des crashs V1 est indicative (2/70 contre 0/70) ». Pour le JGCD, il faudrait un apparié V1 contre V1 + $\beta^\star$ sur au moins 230 graines neuves.
- **Pour le papier.** Ne plus présenter $\nu_{36}>10^{-3}$ comme un « indicateur de quasi-infaisabilité ». Il faut définir l'infaisabilité par le certificat (programme $\mathcal E_j$), pas par le seuil sur $\nu$.

## (2) Loi classique finale de l'Ingénieur (egtf=thr) : +88 kg, 0/10 au budget, porte manquée

**Jugement : les résultats sont VÉRIFIÉS (fichiers lus). Comme référence pour les ergols, c'est un homme de paille, même involontaire. Utilité 4 comme résultat négatif qualitatif, 1 comme chiffre d'ergols.**

- **Ordre de grandeur.** +88 kg, c'est environ +40 % d'ergols et environ 120 m/s de $\Delta v$ en plus ($I_{sp}g_0\ln(2783/2691)$ ≈ 3630 × 0,034) [VÉRIFIÉ : calcul]. Or Han, Jo & Ho 2024 (Tab. 3, lu en entier par la Veille) trouvent +4 à +11 % pour les lois classiques face à l'optimum. Un écart 4 à 10 fois plus grand signale une loi mal employée, pas une borne sur l'avantage du convexe.
- **Mécanisme probable** [SUPPOSÉ, cohérent avec les chiffres] : des pertes par gravité.
  - La règle « thr » freine à poussée quasi constante pendant 2395 s.
  - Le profil convexe est poussée max, vol balistique, puis poussée max (Ingénieur, aff. l. 59).
  - Avec $g\approx0{,}11$ m/s², environ 1100 s de poussée en plus coûtent à peu près 0,11 × 1100 ≈ 120 m/s, soit exactement l'écart observé.
  - Une loi à accélération linéaire en temps ne peut pas représenter une structure bang–coast–bang.
- **Retarder l'allumage n'y change rien.** Les essais `EG_ign300/500/700` donnent 330, 386 et 423 kg, mais avec la même règle « thr ». Ce test ne dit donc rien d'une vraie phase balistique suivie d'un freinage final guidé.
- **Porte manquée dans 10/10 cas** (15,9 à 146,7 m, 0,98 à 2,76 m/s) : la loi sature jusqu'à $T<60$ s et n'a plus d'autorité. C'est aussi un indice d'emploi hors domaine.
- **Comment Han et al. aident à cadrer.**
  - Ils donnent une **règle de loyauté** reprenable telle quelle dans un pré-enregistrement : même marge de poussée, $t_{go}$ calculable à bord, paramètres des concurrents tirés de leurs propres papiers, aucun cas exclu.
  - Ils donnent un **ordre de grandeur attendu** (+4 à +11 %).
  - Leur **domaine** est la phase terminale seule, sur Mars, à T/W ≈ 1,88 et sans navigation. Ils ne couvrent donc pas le freinage depuis le périapse.
  - La comparaison défendable est par conséquent une **comparaison de la phase terminale** : depuis un état commun en début du dernier arc à poussée max (ou depuis 1 à 2 km d'altitude), convexe contre ZEM/ZEV et contre la loi par gravity turn, avec la même marge, la même porte et le même EKF.
  - Pour le freinage complet, la seule loi classique honnête est phasée : balistique, puis allumage calculé, puis E-guidance ou polynomiale d'Apollo dans le dernier arc.
- **Ce qu'il faut écrire dans le papier (IAC)**, sans chiffre de gain :
  > « A single-phase E-guidance law started from the same ignition state either violates the thrust bound and impacts the surface (minimum-propellant or fixed time-to-go), or, with a near-constant-throttle time-to-go rule, lands without crash in 10 paired draws but exceeds the propellant budget (≈ 310 kg vs 274 kg) and misses the gate. At T/W = 1.47 the propellant-optimal profile is burn–coast–burn, which a single polynomial law cannot represent. A phased classical baseline is left to future work. »
  - Ne **pas** écrire « le convexe économise 88 kg ».
  - Pour le JGCD, la comparaison terminale à la Han et la loi phasée sont indispensables.

## (3) Filet forcé, 60/60, déclenchement entre 172 et 301 m : ma réserve « états plus faciles » tient-elle encore ?

**Jugement : réserve LARGEMENT LEVÉE pour l'altitude, MAINTENUE en partie. Utilité 4.**

- **Ce qui est vérifié** [`FB5F_L2.jsonl`, calcul ad hoc] :
  - 26/60 déclenchements forcés ont lieu à $h\le236$ m (borne haute des déclenchements naturels du 16), et 11/60 à $h\le210$ m (médiane naturelle). Les quartiles sont 172 / 222 / 244 / 266 / 301 m.
  - $v_z$ va de −4,1 à −1,8 m/s et $v_h$ de 8,4 à 11,5 m/s, ce qui couvre les 5 états naturels.
  - Pour chacun des 5 états naturels, le plus proche voisin forcé, dans l'espace ($h$/50 m, $v_z$, $v_h$), est à une distance de 0,31 à 0,80. Exemple : naturel 201 m / −2,80 / 10,74 contre forcé 204 m / −2,62 / 10,50.
  - Dans le sous-ensemble à $h\le236$ m : 0 crash, contact avec $|v_z|\le1{,}05$ m/s et $v_h\le0{,}11$ m/s, $h_{desc}$ ≥ 39,7 m.
  - Mon objection du PREREG2_REVIEW reposait sur le jeu V1 du 16 (forcés entre 236 et 295 m). Avec la configuration finale, les états du nœud 38 descendent plus bas : la plage est maintenant couverte.
- **Ce qui reste.**
  - (i) La borne utile est conditionnelle : 0/26 dans la zone basse donne P(crash | activation à $h\le236$ m) ≤ 8,5 % à 90 % ; sur les 60 tirages, H&B donne ≤ 3,8 %. « Filet validé » est un verdict au sens de la règle pré-enregistrée (0 crash sur ≥ 50) ; le papier doit donner la borne, pas le mot.
  - (ii) Les états naturels sont **infaisables** pour le convexe ($\nu_{38}>10^{-3}$) et consomment davantage : ergols finaux de 232 à 245 kg, contre 221 à 237 kg en forcé. La couverture porte sur ($h$, $v_z$, $v_h$), pas sur la masse ni sur l'infaisabilité. La loi du filet (P66 à priorité verticale) ne dépend pas de la faisabilité convexe, donc c'est acceptable, mais il faut l'écrire.
  - (iii) L'erreur de navigation reste gelée pendant le filet (jusqu'à 246 s mesurées) et le sol est une sphère : c'est une limite à déclarer.
  - (iv) Le surcoût de +2,83 kg vient d'une comparaison non appariée. Rejouer 440–499 sans forçage donnerait l'apparié et 60 tirages confirmatoires de plus.

## (4) aimmap=1 : gain carte de −3,3 m, site vrai dégradé

`stats2.py` relancé à 04:32 sur **n = 188** paires (les flux continuent) [VÉRIFIÉ] :

| | carte : médiane / p99 / max | site vrai : médiane / p99 / max | site vrai < 100 m |
|---|---|---|---|
| aimmap=0 | 21,1 / 55,5 / 74,0 m | 48,2 / 126,9 / 137,7 m | 177/188 |
| aimmap=1 | 17,8 / 46,8 / 53,8 m | 50,1 / 133,3 / 142,8 m | 172/188 |

- Carte : différence appariée médiane de −3,5 m, Wilcoxon p = 3e-7.
- Site vrai : différence médiane de +2,1 m, Wilcoxon p = 0,0013. McNemar donne 5 discordances, toutes contre aimmap=1, p = 0,0625.
- Principal : 188/188 dans les deux bras. $h_{\min}$ et ergols sont inchangés.

**Recommandation : ne pas adopter aimmap=1 dans la configuration du papier. Utilité 3.**

1. La prévision pré-enregistrée réussit, mais l'effet sur la carte est petit (−3,5 m de médiane, soit 3 % du seuil de 100 m). Le critère principal ne bouge pas : il est à 100 % dans les deux bras.
2. Le prix est payé au site vrai, dans le même sens et du même ordre (+2,1 m, 5 succès perdus). On échange un critère contre l'autre. Le mécanisme est cohérent : viser $-\hat b$ revient à viser le site vrai décalé de l'erreur d'estimation du biais (bh_err ≈ 47 m) [SUPPOSÉ : mécanisme].
3. Le confirmatoire (230 + 230) a été fait avec aimmap=0. Changer de configuration imposerait un nouveau confirmatoire, pour un gain sans effet sur le critère principal.
4. Dans le papier : une phrase et une ligne de table, du type « aiming at the map site trades 3.5 m of map-frame accuracy for 2.1 m of true-site accuracy (paired, n = 210) ». Le choix dépend de la définition du site (question 1 à Aug). Le levier réel pour le site vrai est la qualité de l'estimation du biais de carte, pas le point visé.
5. innov_max est plus grand sur toutes les paires non nulles (0/118), mais de +0,003 seulement : c'est significatif et négligeable, à ne pas commenter.

## Synthèse pour le coordinateur

- **À écrire** :
  - $\nu_{36}$ est un défaut du coût aux conséquences réelles mais bornées ;
  - l'infaisabilité se définit par le certificat $\mathcal E_j$ ;
  - $\beta^\star$ est « dans la configuration validée », sans être « nécessaire » ;
  - le filet a 0 crash sur 60 tirages forcés, couvrant les états naturels en ($h$, $v_z$, $v_h$), avec des bornes CP ;
  - la loi classique fournit un résultat négatif qualitatif, sans chiffre de gain en ergols ;
  - on garde aimmap=0.
- **À faire (nuit du 18)** :
  - certificat sur les 14 cas V1 du 16 (court) ;
  - MC pré-enregistré du correctif de poids de $\nu$ sur graines neuves ;
  - comparaison terminale à la Han, ou loi classique phasée ;
  - 440–499 sans forçage.
