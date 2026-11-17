# Critique croisée, cycle 2 : Théoricien (nuit du 17 nov. 2026, écrite de 04:44 à 05:00, heure de Paris)

Lus en entier : `ingenieur/RAPPORT.md`, `experimentateur/RAPPORT.md`, `reviewer/RAPPORT.md`, `reviewer/EG_REVIEW.md`, et les passages de `veille/RAPPORT.md` sur Han et al. 2024 (l. 6, 20–22, 53, 73). Aucun nouveau MC. Trois calculs de moins de 30 s en `nice -n 19` : profil de poussée du nominal (pickle), décomposition des erreurs d'aimmap sur les jsonl, marge d'arrêt vertical du filet. Leurs sorties sont recopiées ci-dessous.

Verdicts : **V** vérifié, **P** plausible (non contredit, non vérifié), **F** faux. U = utilité pour le papier, de 1 à 5.

Sigles : PMP (principe du maximum de Pontryagin), EG (E-guidance), GT (gravity turn), ZEM/ZEV (Zero-Effort Miss / Velocity), MMSE (estimateur à erreur quadratique moyenne minimale).

Notations : $\Gamma$ est la variable de relâchement de la norme de poussée (Açıkmeşe & Ploen 2007, $\lVert T_c\rVert\le\Gamma$, $\rho_1\le\Gamma\le\rho_2$) ; c'est notre $\sigma$ (`mc_term_TR.py`, `ss`), avec $\rho_1=0$ et $\rho_2=(1-\beta_j)T_{\max}$. Les nouveaux symboles sont signalés au fil du texte.

## (1) Loi classique de l'Ingénieur (EG, $t_{go}$ « plus grand $T$ tel que $|a_0|\ge0{,}9\,T_{\max}/m$ », +88 kg)

| Affirmation | Verdict | U | Preuve / objection |
|---|---|---|---|
| « Le profil optimal est pleine poussée – balistique – pleine poussée » | **V** (structure) | 4 | **PMP** : en gravité uniforme et sans contrainte d'état active, le co-état de vitesse est affine en temps, $p_v(t)=c_1-c_2t$, donc $\lVert p_v(t)\rVert$ est la racine d'un trinôme, une fonction convexe de $t$. La fonction de commutation $\lVert p_v\rVert/m-\alpha p_m$ (avec $p_m$ monotone) ne franchit son seuil qu'au plus deux fois. Donc $\Gamma^\star\in\{\rho_1,\rho_2\}$ avec au plus 2 commutations, max–min–max (Açıkmeşe & Ploen 2007 ; Lu 2018, JGCD [SUPPOSÉ : cités de mémoire, non relus]). Ici $\rho_1=0$, donc l'arc min est balistique. **Vérifié sur le nominal L2** (`nominal_NRHO_L2.pkl`, $\Gamma/\bar a$ par intervalle de 45 s) : 1,00 / 1,00 / 0,95, puis 0,002–0,005 sur 5 intervalles, 0,13, puis **1,00 sur les 31 derniers intervalles** (405 → 1800 s). Poussée quasi rétrograde : $-\hat u\cdot\hat v$ = 0,97 → 0,82. Réserve : au voisinage du sol, gradient de gravité et plancher peuvent ajouter des arcs ; ce n'est pas observé sur le nominal. |
| « Un profil linéaire en temps ne peut pas le suivre, d'où +88 kg » | **P / à moitié juste** | 4 | L'explication de la **forme** est juste. EG ($u=a_0+a_1\tau$) est l'optimum en **énergie** $\int\lVert u\rVert^2$ : il étale la poussée au lieu de la saturer. **Elle n'explique pas le chiffre.** Le premier arc max du nominal ne dure que 135 s (environ 22 m/s) : l'optimum est en fait « balistique puis pleine poussée jusqu'à la porte », profil qu'une loi à poussée fixe peut suivre. Bilan en $\Delta v$, avec $v_e=I_{sp}g_0$ = 3,63 km/s, m0 = 3000 kg, et désorbitation d'environ 5,4 kg retranchée : convexe 211 kg ⇒ $\Delta v\approx$ 265 m/s, soit environ 35 intervalles à $\bar a\approx0{,}167$ m/s² ; EG 303 kg ⇒ 386 m/s, soit 2 400 s à $\approx0{,}9\,\bar a$. **L'excès de 120 m/s est presque entièrement du temps de poussée en plus** (≈ 1 000 s), c'est-à-dire des pertes par gravité. À T/W 1,47, environ 68 % de la poussée verticale sert à porter le poids, et chaque seconde de freinage en trop coûte jusqu'à $g$ = 0,11 m/s. Or la règle « plus grand $T$ » **maximise par construction** la durée du freinage. Le chiffre de +88 kg mesure ce choix de $t_{go}$, pas la famille linéaire. |
| Retarder l'allumage aggrave (330–423 kg) | **V** (fichiers) ; **interprétation manquante** | 3 | Contre-intuitif : pour l'optimum, retarder l'allumage revient à allonger l'arc balistique, ce qui est bon jusqu'au « dernier instant ». Que EG empire indique que le défaut est dans la direction et le $t_{go}$ (ZEM gelé à $g$ constant sur 2 400 s, Coriolis retiré), pas dans le point d'allumage. Il faut donc corriger la loi avant de balayer l'allumage. |
| +88 kg = « borne haute du gain » | **V** (c'est l'aveu de l'Ingénieur) | 5 | Le chiffre ne doit **pas** entrer dans le papier comme gain du convexe. Ordre de grandeur loyal attendu : Han et al. 2024 (Tab. 3, lu en entier par la Veille) donnent +4 à +11 % pour les lois classiques et +2,6 à +3,9 % pour GT. Rapporté à nos 211 kg de freinage, cela fait **+5 à +25 kg** [SUPPOSÉ : transposition martienne → Encelade]. |

**Quelle loi classique serait loyale à T/W 1,47 ?** L'optimum est presque « balistique puis pleine poussée ». La référence loyale est donc une loi **à poussée fixe dont on ne commande que la direction**, avec un **allumage choisi à bord** :

1. **Freinage de type Apollo P63, à poussée fixe** [SUPPOSÉ : Klumpp 1974 non lu].
   - Module : $\lVert u\rVert=(1-\beta)\bar a$, avec la **même réserve** $\beta$ que le convexe (règle de loyauté de Han et al. §V.B, telle que rapportée par la Veille). Direction : celle de la loi de ciblage (quadratique d'Apollo, ou EG).
   - $t_{go}$ : on le résout pour que **le module demandé égale le module disponible**. C'est la condition de l'option `thr` de l'Ingénieur, mais à appliquer avec le **plus petit** $T$ admissible, en ajoutant une **cible intermédiaire haute** (high gate, environ 500 m à 2 km au-dessus du site avec une vitesse descendante) qui joue le rôle de contrainte d'altitude implicite. C'est ce qui manquait à `thrmin`, qui s'écrase à −50/−86 m.
   - Allumage : par tir 1-D (sécante sur $t_{ign}$) pour que la phase à poussée fixe finisse à la cible haute, au lieu d'imposer `nom['xi']`.
2. **Variante simple et défendable : gravity turn à poussée fixe** depuis l'allumage choisi par tir, puis ZEM/ZEV (éq. 56 de Han et al.) ou GT sous la porte des 30 m. Le GT impose une poussée rétrograde, et le nominal convexe est à 0,82–0,97 de rétrograde : c'est presque la même direction. Le $\beta$ de Han et al. (Prop. 2, $\beta>1$) vaut 1,25 à l'allumage avec $C_\beta$ = 0,85 (calcul de la Veille), donc admissible.
3. **Hypothèse à tester** (et non à supposer) : avec 1 ou 2, l'écart d'ergols tombe sous 10 %. L'avantage du convexe se jouerait alors sur la robustesse (tenue de la porte : aujourd'hui EG manque la porte 10/10 ; $h_{\min}$ ; saturations) plus que sur les ergols. Pré-enregistrer le réglage sur des graines d'exploration, comme le demande le Reviewer.

**Objection au Reviewer (EG_REVIEW §2.3)** : la gravité gelée n'est pas la cause principale. Sur 38 km d'altitude, $g$ varie de $(R/(R+h))^2$ : 1 − (252/290,8)² ≈ 25 %. C'est notable pour le choix de $t_{go}$, mais secondaire devant la règle « plus grand $T$ ».

## (2) aimmap=1 : gain carte −3,3 m, site vrai dégradé

Calcul sur 210 paires (FINAL_L2 contre AIM1_L2_A+B, graines 210–419 ; champs `td.rh`, `rh_map_m`, `bh_err_m`, `bh_hat_m`, `bmap_h_m`) [VÉRIFIÉ : script python en ligne, sortie ci-dessous] :

| bras | site vrai méd. | carte méd. | corr(vrai, $\lvert b-\hat b\rvert$) | corr(vrai, $\lvert b\rvert$) | corr(carte, $\lvert\hat b\rvert$) |
|---|---|---|---|---|---|
| aimmap=0 | 49,0 m | 21,1 m | **0,83** | 0,77 | **0,41** |
| aimmap=1 | 51,0 m | 17,7 m | 0,74 | **0,85** | **0,02** |

médianes : $\lvert b-\hat b\rvert$ 44,3 m ; $\lvert\hat b\rvert$ 13,8 m ; $\lvert b\rvert$ 50,0 m.

**Interprétation** (V sur les corrélations, P sur le modèle linéaire). On note $e=r-\hat r$ ; nouveau symbole, horizontal. La mesure TRN ne voit que $r+b$, donc seule la **somme** $\hat r+\hat b$ est bien estimée, et $e\approx\hat b-b$.
- **aimmap=0** vise $\hat r=0$. Erreur au site vrai $\approx\lvert e\rvert=\lvert b-\hat b\rvert$, environ 44–49 m : c'est le « ~47 m » de l'Expérimentateur, juste. Erreur carte $\approx\lvert r+b\rvert=\lvert\hat b\rvert$, plus la dispersion de guidage.
- **aimmap=1** vise $\hat r+\hat b=0$. Erreur carte $\approx$ résidu de navigation seul, d'où la corrélation 0,02 avec le biais. Erreur au site vrai $\approx\lvert b\rvert$ (corrélation 0,85).
- Le gain carte attendu est la part $\lvert\hat b\rvert$ retirée en quadrature : $\sqrt{21{,}1^2-17{,}7^2}=11{,}5$ m, contre $\lvert\hat b\rvert$ médian de 13,8 m. **Cohérent.**
- Le site vrai se dégrade peu (+2 m), parce que $\hat b$ est petit : le biais horizontal est **faiblement observable**, et $\hat b$ ne capte qu'environ 14 m sur 50.

**Ce qu'il faut viser.** Chaque bras est le choix MMSE pour son propre critère, puisque l'EKF est cohérent (NEES). On n'a donc pas d'amélioration gratuite, mais un front de Pareto : viser $\hat r+\lambda\hat b=0$, avec $\lambda\in[0,1]$ (nouveau symbole), le parcourt.
- **Critère carte (principal)** : aimmap=1 est le bon choix. Le plancher de 17,7 m n'est plus de la navigation : c'est la **dispersion du guidage** (boîte $w_r$ = 30 m, phase V1 à `kp=0` sans tenue horizontale). Le levier suivant est donc `kp>0` ou une boîte plus petite, pas le filtre.
- **Critère site vrai** : aucun choix de visée ne fait mieux que $\lvert b-\hat b\rvert$. Il faut rendre $b$ observable : une référence absolue (amers d'orbite rattachés aux éphémérides, ou un a priori de carte plus serré ; ebs = 20 m réduit l'erreur, mais avec un NEES de 15,8). C'est une question de mission, pas de guidage.
- U = 4. Pour le papier : une phrase et l'équation $e\approx\hat b-b$ expliquent les deux critères et la figure 1(b) du Reviewer (corrélation 0,77 avec $\lvert b_h\rvert$).

## (3) Filet fb38=5 forcé, 60/60 : que dit le lemme v3 ?

| Point | Verdict | U | Commentaire |
|---|---|---|---|
| Le lemme couvre-t-il le filet ? | **Non, hors de sa portée** | 4 | Le lemme et le certificat portent sur la faisabilité du sous-problème convexe $\mathcal P_j$. Le filet **abandonne** $\mathcal P_{38}$ pour une loi de retour (`terminal_pv` : reciblage, descente, palier à 40 m). Aucune de nos preuves ne parle de sa sûreté. « Validé 60/60 » est une affirmation **empirique** sur les états testés. |
| Ce que le lemme apporte quand même : le **déclencheur** | **V** | 5 | Proposition 6 : la pénalité est exacte au nœud 38 ($\tau\le45$ s, rapport ≤ 0,55), donc « $\nu_{38}>10^{-3}$ » **est** un indicateur fiable d'infaisabilité de $\mathcal P_{38}$. Dans `CERT_V1_158_161.jsonl`, $\mathcal E_{38}$ est infaisable exactement quand $\nu_{38}$ = 1,06/1,15e-2. En revanche, un déclencheur au nœud 36 (fb38=2) se déclencherait à tort sur l'artefact de pénalité : 10/230 dans le confirmatoire, tous faisables sans $\nu$ (§5.3 du lemme v3). **À écrire** : fb38=5 (nœud 38 seul) est le bon choix pour une raison démontrée, pas seulement empirique. |
| Les états forcés sont-ils représentatifs ? | **Non (objection principale)** | 5 | J'appuie la réserve du Reviewer. Les déclenchements forcés partent d'états où $\mathcal E_{38}$ est **faisable** (configuration finale : $\nu_{38}\le10^{-9}$ partout). Les déclenchements naturels partent d'états où il est **infaisable**, avec saut endogène $\delta v_{38,z}\approx$ 0,59 m/s (graines 158/161 en V1) et plus bas (200–236 m contre 172–301 m). |
| Marge d'arrêt vertical | **V** (calcul) ; **critère proposé** | 5 | Distance d'arrêt 1-D : $d=v_z^2/(2(a_{\max}-g))$, avec $a_{\max}=T_{\max}/m\approx0{,}180$ m/s² ($m\approx2\,780$ kg) et $g=GM/R^2=0{,}1135$ m/s², soit $a_{\max}-g=0{,}066$ m/s² (nouveau symbole $d$). Sur les 60 forcés (`FB5F_L2.jsonl`) : $v_z$ entre −1,8 et −4,1 m/s, $d\le127$ m, **marge $h-d-40$ m ≥ 102 m** [VÉRIFIÉ]. **Mais** un déclenchement à 200 m ne laisse plus de marge dès que $\lvert v_z\rvert\ge\sqrt{2\cdot0{,}066\cdot160}=4{,}6$ m/s. À T/W 1,47 sur Encelade, la distance d'arrêt (≈ 7,5 m par (m/s)²) est **le** risque du filet. Les 60 forcés ne l'ont pas approché (max 4,1 m/s, à 172 m ou plus). |

**Recommandation.**
- Écrire « filet sûr depuis les états typiques du nœud 38 ; condition suffisante 1-D : $h_{trig}-h_{palier}\ge v_z^2/(2(a_{\max}-g))$ ». On pourra la démontrer pour la phase verticale de `terminal_pv` si la poussée verticale disponible est réservée ; la preuve n'est pas faite ce cycle.
- Test forcé ciblé sur les états durs : rejouer en fb38=5 les graines V1 à $\nu_{36}$ élevé, ou injecter $\delta v_{38,z}$ ∈ [0,5 ; 1] m/s, et rapporter la marge $h-d-40$ m par tirage.

## Corrections à mon propre travail
- L'Expérimentateur signale que mon `cert_run.py` (nice 10, environ 17 min) a ralenti ses flux (tirages à 30–40 s au lieu de 14 s). La consigne du coordinateur m'avait attribué ce run (nice 10, 1 processus), mais COMMUN.md réserve les longs MC à l'Expérimentateur. J'aurais dû le lancer en `nice -n 19`. C'est noté.
- Le Reviewer observe que 3 des 4 tirages à $h_{\min}<30$ m sont des tirages à $\nu_{36}>10^{-3}$. Cela se relie à la proposition 6 : le $\nu_{36}$ de vitesse verticale (0,10–0,21 m/s, 7 cas sur 10) est un $\Delta v$ vertical **acheté par le plan** que la trajectoire vraie ne reçoit pas. Le plan et le vol vrai divergent alors verticalement jusqu'au nœud 38. C'est une piste plausible pour la queue de $h_{\min}$ [SUPPOSÉ : je n'ai pas vérifié le signe de $\nu_{36,z}$, ni testé le lien ; le correctif « poids de $\nu$ ×2 » devrait le supprimer].
