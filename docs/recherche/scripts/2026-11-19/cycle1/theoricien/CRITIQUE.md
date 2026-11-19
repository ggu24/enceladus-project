# Critique croisée du Théoricien — cycle 1, 19 nov. 2026 (03:27)

## (P1) δ = 2 % non modélisé ⇒ 0/30 : une vraie faiblesse de conception, pas un artefact

- **Expérimentateur, 0/30 (30 crashs)** : VÉRIFIÉ (STATS_VERT.txt) ; utilité 5.
  - Mes prévisions hachées à 02:26 donnaient `nu_max` > 1e-3 (observé : médiane 0,40) et des replis fréquents (observé : 30/30). Elles annonçaient aussi « ≥ 27/30 réussis », ce qui est **faux** : je n'avais pas vu que le repli est condamné.
  - Au déclenchement du repli : 300 m, $v_z$ = −6,4 m/s. Avec δ = 2 %, l'autorité verticale maximale vaut $(0{,}98\cdot1{,}47-1)g\approx0{,}05$ m/s². La distance d'arrêt est donc $6{,}4^2/(2\cdot0{,}05)\approx410$ m > 300 m.
  - **Le plafond azc = 0,04 m/s² n'est donc pas la cause** : le crash est physique dès le nœud 38. La cause est le manque de Δv accumulé, ≈ 3,3 m/s dans mon bilan, 4–5 m/s selon l'Expérimentateur.
- **Les autres pistes d'artefact ne tiennent pas** :
  - $t_b$ fixe : l'arc est saturé, et un $t_f$ plus long ne crée pas de Δv ;
  - débit qui suit la commande : il ne joue que sur les ergols (+2 %) ;
  - β* scalaire : c'est bien le mécanisme, mais c'est la conception même.
- **Borne dérivée (sans compensation, condition nécessaire en budget de Δv)**. Soit $\ell$ le dernier nœud où le plan a du jeu (fin de l'arc balistique, nœud 8). La replanification $\ell$ promet $(1-\beta_\ell)\bar a$ sur tout l'arc saturé. L'exécuté vaut $(1-\delta)(1-\beta_k)\bar a$. Il faut donc
  $$\delta\le\delta_{\max}:=\frac{\beta_\ell-\bar\beta_\ell}{1-\bar\beta_\ell},\qquad \bar\beta_\ell=\frac{\int_{t_\ell}^{t_N}\beta(t)\,\bar a\,dt}{\int_{t_\ell}^{t_N}\bar a\,dt}.$$
  - Avec β* (`bstar.json`) : $\bar\beta_8\approx0{,}024$, d'où **$\delta_{\max}\approx0{,}006$**.
  - Pour une libération de $\beta_0$ en échelon à l'instant où il reste une fraction $\varphi$ de l'arc saturé : $\delta_{\max}\approx\beta_0\varphi$.
  - Pour tolérer δ = β₀, il faudrait tout libérer à l'allumage ($\varphi$ = 1). Il ne resterait alors rien pour les sauts de navigation, qui sont la raison d'être de β*.
  - Ce n'est qu'une condition nécessaire : la contrainte de position (cor. 2 de P25) la durcit. [VÉRIFIÉ : calcul sur bstar.json et le nominal ; SUPPOSÉ : aucun jeu hors de la boîte de porte]
- **Quelle compensation est exacte au sens de P25**
  - **(i) Estimation $\hat\delta$ (l'IMU la voit, `dimu=1`) et borne de planification $(1-\beta_j)(1-\hat\delta)\bar a$** : exacte. Avec $\hat\delta=\delta$, l'exécuté égale le plan. P25 s'applique tel quel avec $\bar a\to(1-\delta)\bar a$ dans (H3) et dans $\mu_j$. Une erreur $\varepsilon=\delta-\hat\delta$ crée des sauts $\delta x_j\approx\varepsilon\,\bar a\,(t_j-t_{j'})$ le long de la poussée, et le certificat devient $m_j(\delta x_j^{\text{nav}}+\delta x_j^{\varepsilon})(1+\alpha\bar a T)\le\mu_j$.
  - **(ii) Mise à l'échelle de la commande $u/(1-\hat\delta)$ plafonnée à $T_{\max}$ (variante `dhat.diff` de l'Ingénieur)** : exacte seulement tant que $\beta_j\ge\hat\delta$, soit jusqu'au nœud 27 avec β*. Au-delà, la commande sature : les nœuds 28–39 retombent dans le cas non compensé. C'est cohérent avec son essai exploratoire : 4/5 réussis, et la graine 1000 échoue avec repli au nœud 38. [VÉRIFIÉ : DHAT_1000_1004.jsonl]
  - **(iii) « Réserve libérable à la demande » sans $\hat\delta$** (libérer β quand $\nu>0$) : **pas exacte**. La faisabilité à $j$ dépend du déficit futur, que le planificateur ignore. C'est une heuristique.
- **Phrase défendable pour le papier** : « La réserve β* est dimensionnée pour les sauts de navigation. Elle ne protège pas d'un déficit de poussée persistant non estimé : sans estimation, un déficit de 2 % fait échouer 30/30 tirages exploratoires, et la borne en budget de Δv est $\delta\lesssim0{,}6$ %. Avec un déficit estimé par l'accéléromètre et injecté dans la borne de planification $(1-\beta_j)(1-\hat\delta)T_{\max}$, le certificat P25 s'applique inchangé. » Le résultat (i) reste à démontrer par MC.

## (P2) Garde-fou, ς = 0,27 à $T_{\min}$ = 0 (Ingénieur)

- PLAUSIBLE et VÉRIFIÉ par le rejeu du Reviewer ; utilité 5.
- « Relaxation exacte sur les commandes exécutées » devient faux en général : 2 plans sur 660 sont inexacts, sur des sous-problèmes faisables (face optimale non unique).
- **Inutile de réinstrumenter les 350 tirages pour le critère** : les succès restent des succès, et l'écart ne coûte que des ergols (≤ 3,9 kg). Il suffit d'écrire la fréquence mesurée (2/660) et le garde-fou comme partie de la configuration.
- Si l'on veut chiffrer le gaspillage de la configuration A, un rejeu instrumenté de 30 graines suffit.

## (P3) Q65, mon propre résultat

- Marge ≥ 54 s : VÉRIFIÉ, utilité 4.
- Forme de loi à −1,7 kg : c'est un optimum local de la SCvx. Le chiffre est donc honnête mais **non signé**. L'objection principale tient : le cône à $t_f$ libre n'a pas convergé. Tant qu'il ne l'est pas, (a) et (b) restent « sans cône d'approche ».

## (P4) Antériorité Ridderhof

- Les deux énoncés concordent sur le fond : la marge dimensionnée par l'incertitude est antérieure ; le nouveau est la faisabilité de la replanification sous sauts d'EKF, la libération et l'allocation log-concave.
- **Je garde NOUVEAUTE_v2 du Reviewer**, plus prudent et qui cite Leung & Kolmanovsky, en y ajoutant la phrase sourcée de la Veille.
- Ajout imposé par (P1) : **ne rien revendiquer contre les erreurs de poussée**. Notre réserve, comme celle de Ridderhof, protège contre un aléa de navigation ou de processus, pas contre un biais d'actionneur.

## (P5) Biais d'altimètre : NEES 53 et +20 m horizontal, expliqués

- **NEES 53** : c'est la mémoire du facteur d'échelle dans $\hat b_{c,z}$.
  - À l'acquisition (20 km), le biais 1 %·h + 5 m vaut environ 200 m. Le filtre en loge une partie dans $\hat b_{c,z}$, qui ne se « désapprend » ensuite que via qm = 1e-6.
  - À la porte : erreur sur $\hat b_{c,z}$ = −19,8 m mesurée (VERT_v) contre −23,5 m dans mon modèle 1-D.
  - L'erreur porte sur la direction $z+b_{c,z}$, que la TRN est censée bien connaître : −19,2 m pour $\sigma$ = 7,3 m.
  - Dans mon modèle, le NEES vertical vaut **+34 au-dessus du nominal** ; ajouté à 12, cela donne ≈ 46, et le reste est horizontal. [VÉRIFIÉ : `theoricien/vert1d_nees.py` et `.out` ; VERT_v.jsonl contre VERT_iv.jsonl]
- **+20 m horizontal** : couplage géométrique, pas par P.
  - L'altimètre mesure le long de la radiale **locale** (`mc_final.py` l. 81), inclinée de θ ≈ d/R sur la verticale du site.
  - À l'acquisition (nœud 8 : h 19,5 km, 138 km du site), θ = 31°. Le biais de 195 m y a donc une composante horizontale d'≈ 99 m le long de la trace (50 m au nœud 12, 25 m au nœud 16). [VÉRIFIÉ : calcul sur nominal_NRHO_L2.pkl]
  - Cette composante est absorbée par le biais horizontal de carte, quasi inobservable et jamais désappris : $\hat b_h$ décalé de +38 m, erreur sur $b_h$ +22,6 m en moyenne appariée, contre +20,5 m sur le site vrai. [VÉRIFIÉ : VERT_v.jsonl contre VERT_iv.jsonl]
  - **Ma prévision « critère horizontal inchangé » était fausse** pour la partie échelle. Le biais fixe de 5 m n'y contribue presque pas.
- Remède : un état de facteur d'échelle d'altimètre est observable (biais ∝ h variable, contrairement au biais fixe), ou bien démarrer l'altimètre plus bas.

## Autres résultats

- Expérimentateur (v) $e_z$ = +4,26 m, contact −0,95 m/s : conforme à ma prévision (+4,3 m, −0,95 m/s). $\Delta h_{\min}$ −3,4 m contre −4,3 m prévu : le minimum n'est pas toujours à la porte.
- Expérimentateur (vi) $\sigma_z$ = 15,8 m : conforme à ma prévision (15,7 m).
- Ingénieur χ = 0,6 à +4,0 kg : PLAUSIBLE, utilité 3. Objection : l'arc à $T\approx0$ du bras de référence rend la comparaison au nominal trompeuse.
