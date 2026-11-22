# Portée et hypothèses du papier IAC 2027 (Théoricien, 22 nov., cycle 2)

Une page. Pour chaque hypothèse : ce qu'elle suppose, sa source, et ce que coûterait de la lever. Les coûts sont mes estimations [SUPPOSÉ], sauf mention contraire. Les heures de calcul supposent 2 cœurs et environ 20 s par tirage. La phrase R.7 du gabarit (`GABARIT_RESULTATS_v3.md` l. 124) reste le texte de portée du papier ; ce tableau la complète et ne la remplace pas.

| # | Hypothèse | Source | Effet attendu si on la lève | Coût pour la lever |
|---|---|---|---|---|
| 1 | Biais d'accéléromètre de 100 µg **fixe dans le repère de navigation** (plateforme stabilisée), cohérent avec le prior du filtre | R.7 ; Q90 | Défavorable : biais lié au boîtier, 300 µg le long de la poussée, 4/20 contre 18/20 (exploratoire) | Filtre `bframe=4` (prêt, testé sur jouet) + vérité 3 axes présente en vol balistique (à coder) + pilote 60 + confirmatoire ≈ 3 h de calcul ; **c'est le verrou principal** |
| 2 | TRN active dès 30 km, $\sigma=\max(20\text{ m},0{,}005h)$ | `run_mc.sh:6` ; Q95 | TRN à 5 km : incertitude de $\hat\delta$ au nœud 16 multipliée par 1,6 (jouet) ; premier saut de TRN au nœud 25, juste avant la libération de $\beta^\star$ | Réallouer $\beta^\star$ pour $h_{\text{TRN}}$ = 5 km, puis un pilote de 30 (bras `b` prêt, ≈ 20 min) ; un confirmatoire si on veut l'écrire comme résultat |
| 3 | $\beta^\star$ alloué sur le nominal L2, réutilisé pour P3 | R.7 | P3 : 224/230 sous A″ le 21 | Allouer par orbite (calcul hors ligne, quelques minutes) ; le bloc P3 du v3 mesure déjà l'effet |
| 4 | Débit proportionnel à la poussée réelle (`dmf=1`) | R.7 | Neutre à favorable (un Isp gratuit si faux) | Aucun : c'est l'hypothèse physique honnête |
| 5 | **Replanification instantanée** (latence $L$ = 0) | `TEMPS_CALCUL.txt` l. 72 | Avec compensation : test de faisabilité ×1,8 en position au nœud 38 si $L$ = 23 s, ≤ ×1,02 aux latences mesurées au sol (≤ 0,95 s) | Retard d'un pas sur le plan appliqué et compensation par prédiction : une option de code (≈ 1 h), puis 30 tirages ; à faire si la cible embarquée est un processeur durci de type RAD750 |
| 6 | T/W = 1,47 (500 N, 3000 kg, $g$ = 0,1135) | E-b (Expérimentateur, cycle 1) | 400 N : décélération nette ÷ 3,4, seuil de déficit environ ÷ 2–3 ; faisabilité du plan initial non vérifiée | Refaire allumage, porte et $\beta^\star$ par T/W, puis balayage 400 / 1000 N (≈ 15 min minimum, ≈ 3 h complet, E-c) |
| 7 | Dynamique **3-DoF** : poussée orientable instantanément, pas d'attitude | cadre du papier | Une vitesse de rotation finie retarde la latérale (mécanisme du filet, `FILET_LATERAL.md`) ; une borne d'inclinaison resserrerait le cône | Contrainte de pointage convexe (cône sur $u$, en LCvx) : facile ; vrai 6-DoF : hors IAC |
| 8 | Gravité : CR3BP Saturne–Encelade + gradient au site ; $g$ du code = $GM/R^2$ = 0,1135 (`tw_sortie.txt`) ; présence de $J_2$ dans la dynamique du freinage [SUPPOSÉ : à vérifier dans le code] | note `maree-saturne-modele-dynamique.md` ; (H1) du lemme v2 | $J_2$ et marée au pôle : +1,3 % de $g$ (0,1150 contre 0,1135, `tw_sortie.txt`), soit environ 1 point de T/W | Terme $J_2$ dans la dynamique (une ligne) et un rejeu de 30 tirages ; à faire, car l'écart est de l'ordre du déficit étudié |
| 9 | Terrain sphérique ($h_{\min}$ au-dessus d'une sphère) ; altimètre sur sphère | ROADMAP, manque 2 | Relief : réduit la marge $h_{\min}$ et biaise l'altimètre | Relief simplifié + état d'échelle d'altimètre (Q74) : une nuit |
| 10 | Biais de carte TRN constant, 40 m horizontal et 60 m vertical (`smap`, `smapz`) | `run_mc.sh:6` | Le biais horizontal est quasi inobservable (18 nov.) ; une erreur de carte qui croît avec $h$ n'est pas modélisée | Modèle de carte $\propto h$ (option), 30 tirages |
| 11 | Déficit $\delta$ constant, uniforme sur [−2 ; +2] % | gabarit S1 | Un déficit qui dérive (blow-down) ou des tirs pulsés de type SLIM ne sont pas couverts | Profil $\delta(t)$ (option `dtab` étendue) + estimateur à marche aléatoire ; ≈ 2 h de code et de test |
| 12 | Facteur d'échelle et désalignement de l'IMU absents | lemme 0″ (le facteur d'échelle est colinéaire à $\delta$) | Second ordre (0,01–0,1 % sur $\hat\delta$) [SUPPOSÉ] | À citer seulement |
| 13 | Plage de manette $[T_{\min},T_{\max}]$ = [150 ; 500] N, sans dispersion de $T_{\min}$ | `tw_sortie.txt` | Arc singulier gratuit jusqu'à $\chi$ = 0,4 | Question à Tomohiro (Q70, Q71, Q76) |
| 14 | Prior et bruits du filtre cohérents avec la vérité (pas de mauvais réglage) | lemme 0′ | Prior trop étroit : 19/30 à 100 µg | Strate de mauvais réglage (le 20 nov. en donne déjà) ; à citer |
| 15 | Seuil $\bar\nu=10^{-3}$, pénalité $\lambda$ = $10^3$, au plus 3 itérations RTI | code l. 407 ; (Hλ) | Si $\lambda$ est sous le seuil de pénalité exacte, $\nu>\bar\nu$ peut venir de la linéarisation | Vérifier $\lVert y^\star\rVert_\infty<\lambda$ sur les plans enregistrés (`dumpcert`), sans simulation nouvelle |
| 16 | Une seule porte ; pas de redirection de site (*divert*) | cadre | lishkova2024 traite le divert ; nous non | Hors IAC |

## Ce que le relecteur JGCD demandera d'abord (mon ordre)

1. Le point 1 (strapdown), parce que c'est la classe d'IMU réaliste d'ENCORE.
2. Le point 8 ($J_2$ au pôle), parce que l'écart de 1,3 % sur $g$ est de l'ordre du déficit étudié et qu'il est gratuit à lever.
3. Les points 5 et 7 (latence, attitude), parce que le mécanisme du filet est en fin de freinage, là où ces effets comptent le plus.
4. Le point 2 (TRN), parce qu'il change $\beta^\star$ et la couverture de P25.
