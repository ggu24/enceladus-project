# Protocole de comparaison loyale « loi classique de type Klumpp (Apollo P63) » contre « chaîne convexe »

*Reviewer, nuit du 18 nov. 2026, cycle 1, écrit à 02:20–02:35 (heure de Paris). À lire par l'Expérimentateur (PREREG) et l'Ingénieur (code). Avocat du diable : chaque choix est suivi de ce qu'un relecteur JGCD en dirait.*

Sigles : MC (Monte Carlo), EKF (filtre de Kalman étendu), CP (Clopper-Pearson), RTI (Real-Time Iteration), SOCP (problème conique du second ordre), TIG (instant d'allumage). Notations : $\beta$ (réserve de poussée), $\beta^\star$ (profil de réserve, `bstar.json`), $h_{\min}$ (hauteur vraie minimale du freinage), $r_h$ (écart horizontal au contact), $T_{\max}$ (poussée maximale). Nouveaux symboles (signalés) : $\kappa_{\mathrm{sat}}$ (*) seuil de saturation de la manette en fraction de $(1-\beta)T_{\max}$ ; $\Delta m$ (*) différence d'ergols appariée $m_{\mathrm{P63}} - m_{\mathrm{cvx}}$.

Sources du code : `docs/recherche/scripts/2026-11-17/cycle3/ingenieur/mc_final_v4.py` (ci-après v4) et `mc_p63.py` (ci-après p63), numéros de ligne de la copie du dépôt [VÉRIFIÉ : lecture].

---

## A. Ce qui doit être IDENTIQUE entre les deux lois (non négociable)

| # | Élément | Règle | État dans le code d'hier | Ce que dirait un relecteur JGCD |
|---|---|---|---|---|
| A1 | Script hôte, nominal, options | Même fichier importé (v4, sans modification), même nominal `nom_L2`, même chaîne d'options `C` (scénario B, `kappa=1.5 nav=ekf soft=1 br bv wg htrn ptrn smap=40 smapz=60 ebias=1`), même `bstar.json`, mêmes sha256 consignés | OK : p63 importe v4 (p63 l. 20) | « Même banc d'essai » : point fort, à écrire explicitement |
| A2 | Désorbitation | **Non simulée dans le MC pour les deux** : le MC part de l'état nominal au début du freinage `nom['xi']`, dispersé par `SC['sr']` = 300 m, `SC['sv']` = 0,3 m/s (v4 l. 275 ; p63 l. 99–100 ; `mc_term_TR.py` l. 24). La loi classique n'a **pas** droit à une autre désorbitation ni à une autre orbite d'approche | OK | « La dispersion à l'entrée du freinage est-elle représentative d'une désorbitation exécutée sous erreurs ? » : limite commune, à déclarer, ne biaise pas la comparaison |
| A3 | Allumage | Les deux lois reçoivent l'estimé au même instant $t_0$. Le convexe peut « attendre » (aucune poussée minimale, $\sigma \ge 0$). La loi classique a donc droit à un arc balistique avant TIG, **mais** TIG doit être soit (i) une constante gelée avant le MC, soit (ii) calculé à bord à partir de l'**estimé** seul (algorithme d'allumage de Klumpp, Fig. 11, NOTES_P63 §6), jamais à partir du vrai. Choix (i) ou (ii) écrit dans le PREREG. Recommandation : (ii) si la fenêtre d'allumage du nominal reste de l'ordre de 3 s (journal du 17, l. 282) : une constante gelée avec une fenêtre de 3 s face à 0,3 m/s de dispersion échouerait pour une raison étrangère à la loi | p63 : (i) seulement, `tig = t0 + P63IGN` (l. 114) | (i) avec fenêtre de 3 s : « homme de paille ». (ii) : fidèle à Apollo ; le relecteur demandera le temps de calcul de l'algorithme d'allumage : le compter dans le temps de guidage |
| A4 | EKF | Même `F.MEAS`, mêmes $P_0$, $Q$, biais d'accéléromètre et de carte, mêmes instants de mesure $t_0 + 45k$. Aligner le pas de la loi classique sur ces instants (`dtq = min(dtq, tnext - tt)`, 1 ligne) | p63 l. 117–122 : mesures prises jusqu'à 2 s (20 s en balistique) après l'instant prévu (CODE_REVIEW L5 du 17, **non corrigé**) | Petit, mais visible à la lecture du code : à corriger, c'est gratuit |
| A5 | Tirages | Mêmes flux : `rng` (dispersion, seed $1000\,s + i$), `rn` (navigation), `rm` (carte) ; appariement **exact** sur état vrai initial, $e_0$, biais de carte et d'accéléromètre. Le flux `rn` est ensuite consommé à des cadences différentes (pas de 2 s contre pas du convexe) : bruits de processus **non appariés** | OK pour l'initial (p63 l. 97–106 = v4 l. 273–297) | Acceptable si écrit : « apparié sur les conditions initiales et la carte, pas sur la réalisation des bruits ». Variante plus propre (facultative) : bruit indexé par instant de mesure |
| A6 | Réserve de poussée | **Primaire : même profil** $\beta^\star(t)$ que le convexe, indexé sur les mêmes instants de nœud $t_j$ ; saturation à $(1-\beta^\star(t))T_{\max}$. Secondaire (rapporté aussi) : $\beta$ constant 0,02995 | p63 : constant (l. 115, l. 124) : la loi classique n'a jamais les 3 % que le convexe récupère en fin de freinage (L3 du 17) | Sans A6 primaire : « avantage de 3 % de poussée au convexe ». Avec : loyal (même marge, Han et al. 2024 §V.B) |
| A7 | Masse | Connue exactement par les deux (`xh[6] = xn_[6]`, p63 l. 155 ; même hypothèse dans v4) | OK, commun | Artéfact commun, à déclarer (MANQUES n° 12), ne biaise pas |
| A8 | Porte et phase terminale | Même porte $X_G$ (30 m, 0,5 m/s), même `M.terminal` (même `kp`, même `HOVER`) sous la porte | OK (p63 l. 112, 163) ; `kp` : p63 lit `kw.get('kp', 0.02)`, CMD passe `kp=0` : vérifier que v4 lit la même valeur | Point fort : seul le freinage diffère |
| A9 | Filet de repli `fb38=5` | Le convexe le garde (fait partie de la configuration finale). La loi classique n'a pas de $\nu$, donc pas de déclencheur : rapporter **le nombre de déclenchements du filet** côté convexe et les succès convexes **avec et sans** les tirages où il a servi | p63 n'a aucun repli | « Le convexe a une roue de secours, pas le classique » : seule réponse honnête, montrer que le filet ne décide pas du résultat (0 déclenchement attendu, à vérifier) |
| A10 | Critère | **Même script de statistiques** (`stats3.py` ou successeur) sur les mêmes champs : critère principal = contact réussi ET $h_{\min}$ > 10 m ET $r_h$ carte < 100 m (`rh_map_m`) ; secondaire = site vrai ; ergols ≤ 274 kg au total. Toute exception = échec | p63 émet les mêmes champs (l. 168–174) ; `ok` interne juge le site vrai (comme v4 l. 409) | OK si le critère principal n'est pas `ok` |
| A12 | Durée du freinage (ajout 02:28) | Le convexe a $t_b$ = 1800 s **fixe** (`mc_term_TR.py` l. 3 et 39) ; la loi classique a un $t_{go}$ libre (cubique du jerk). Asymétrie **en faveur du classique** sur les ergols : la déclarer, et la mesurer avec la référence « convexe $t_f$ libre » (ANGLE b) sur le nominal | p63/klumpp : $t_{go}$ libre | « Vous comparez un optimum à heure imposée à une loi à heure libre » : il faut le chiffre de l'ANGLE (b) à côté |
| A13 | Nominal (ajout 02:28) | La branche A (`final/mc_final.py`) et la loi classique (qui importe v4) n'utilisent pas le même code de ciblage de désorbitation (`autonomy.targeting` contre copie de `o9.target`) ; contrôle exigé : $\max\lvert x^{\mathrm{nom}}_K - x^{\mathrm{nom}}_A\rvert$ < 1e-12 | **FAIT 02:45** : nominaux identiques (écart max 0,0 sur `xi`, `t`, `X`, `W`), `terminal`/`step_dense` identiques [VÉRIFIÉ : `CODE_REVIEW.txt` P-ID] | sinon l'appariement initial n'est plus exact |
| A11 | Modèle de vérité et intégrateur | Même `M.step_dense` (vérité) ; même gravité de bord pour l'estimé (`model.f` au point estimé) | OK | — |

## B. Ce que la loi classique a le droit de régler, et où

1. **Paramètres réglables** (liste fermée, à recopier dans le PREREG) : cible haute (hauteur, recul, vitesses, accélération : `p63h p63d p63vz p63vh p63az`), jerk cible ou $K_J$ (`p63jz`), seuil de saturation $\kappa_{\mathrm{sat}}$ et hystérésis éventuelle, bascule et gel (`p63sw p63frz`), TIG ou paramètres de l'algorithme d'allumage, pas de guidage `p63dt`. **Pas** le droit de changer : EKF, porte, phase terminale, réserve (A6), critère.
2. **Où** : nominal sans bruit (`p63nav=perfect p63disp=0`, ciblage hors ligne, fidèle à Klumpp Fig. 22) puis graines **900–929 uniquement** (900–909 déjà vues hier en exploration P63 : à dire). Aucune graine 730–789 ne doit être lue avant le gel. Aucune graine 0–729 non plus (elles ont servi à valider le convexe ; les réutiliser pour régler le classique mélangerait les ensembles).
3. **Gel** : `P63_CONFIG.txt` (ligne de commande complète, sha256 de `mc_p63.py`, de v4 et de `bstar.json`, heure) écrit **avant** le premier tirage 730–789 ; joindre la liste de **toutes** les configurations essayées sur 900–929 (nombre et résultat). Un relecteur JGCD qui voit « 17 configurations essayées » doit pouvoir le lire chez nous plutôt que le deviner.
4. **Budget de réglage déclaré** : le convexe a été réglé sur plusieurs nuits (graines 0–729), la loi classique sur ~2 nuits. Le papier doit le dire ; c'est la critique la plus probable (« effort de réglage asymétrique »). Ce n'est pas réparable ce soir ; c'est déclarable.
5. **Règle d'arrêt pré-écrite** : si la loi ne pose pas le nominal (critère ANGLE (a)) à l'heure H fixée dans le PREREG, **pas de MC apparié**, et le papier écrit « loi classique non réglée dans le temps imparti », sans aucun chiffre d'ergols. Si elle pose le nominal mais échoue sur 900–929, on peut lancer le MC apparié (le résultat « la loi classique échoue sous navigation EKF » est un résultat), mais on ne règle plus après avoir vu une seule paire.

## C. Chiffres à rapporter (tableau unique, les deux lois côte à côte)

| Quantité | Définition | Pourquoi |
|---|---|---|
| Succès principal et secondaire | $k/N$ par loi, borne CP unilatérale à 90 % | 60/60 donne seulement 96,2 % à 90 % ($0{,}1^{1/60}$) : **le MC apparié ne démontre pas de fiabilité**, il compare. Le dire |
| Discordances | table 2×2 (les deux réussissent / seul l'un / aucun), test exact de McNemar sur les paires discordantes | seule manière loyale de comparer les succès appariés ; avec 0–2 discordances, conclure « pas de différence détectable », pas « équivalent » |
| Ergols appariés | $\Delta m$ moyenne et médiane, IC 90 % (t apparié et bootstrap des paires), sur les paires où **les deux** se posent ; nombre de paires exclues et pourquoi ; ergols des échecs à part | sinon biais de survie : la loi qui échoue sur les cas difficiles paraît économe |
| Référence d'optimum | une seule : convexe $t_f$ libre $\beta = 0$ (≈ 211,3 kg) **et** nominal convexe à $t_f$ imposé (216,774 kg), écart des deux lois à chacune, sur le nominal sans bruit | Klumpp se compare à un optimum sous la même contrainte de manette (16 kg, ~0,24 %, NOTES_P63 §1) : préciser laquelle on utilise |
| $h_{\min}$ | min, 5e centile, médiane ; nombre < 10 m | marge de sécurité, critère principal |
| $r_h$ carte et site vrai | médiane, max, fraction < 100 m | le site vrai est limité par le biais de carte (commun aux deux) : la différence entre lois doit apparaître sur la carte |
| Porte | erreurs de porte position/vitesse (`gate_err_m`, `gate_err_v`) ; le classique ne peut pas annuler l'excès de poussée à module saturé (L6 du 17) | explique les écarts au contact |
| Durée de poussée | `t_burn_s`, instant de reprise de manette, durée à manette modulée | diagnostic : un écart d'ergols vient-il de la loi ou du $t_{go}$ choisi ? |
| Temps de calcul | médiane et max **par appel de guidage** (pas le `cpu` total), même machine, même charge (un cœur, `nice` identique), algorithme d'allumage compris | le classique doit gagner largement ; si le convexe est à 0,3 s par replanification, l'écrire à côté |
| Déclenchements du filet | côté convexe | A9 |

## D. Ce qu'un relecteur JGCD dirait de l'ensemble (avocat du diable)

- « Votre loi classique n'est pas Apollo » : vrai par construction (pas de zone interdite 65–93 %, seuil 75–80 % au lieu de 57 % car T/W = 1,47, repère plan sur un arc de ~46° contre ~16°). Réponse : appeler la loi « guidage quadratique de type Apollo (Klumpp 1974, éq. 7 et 12) avec saturation et ciblage hors ligne », lister les écarts dans un tableau. Ne pas écrire « Apollo P63 ».
- « Vous avez choisi la contrainte la plus défavorable » : la loi à poussée strictement fixe d'hier en est l'exemple ; c'est pourquoi B1 inclut la manette modulée.
- « Le classique perd parce que le $t_{go}$ est mal choisi » : rapporter `t_burn_s` et la reprise de manette (C).
- « 60 paires ne prouvent rien sur la fiabilité » : d'accord ; la fiabilité vient des 290/230 tirages du convexe ; la comparaison porte sur les ergols, les marges et le temps de calcul.
- « Le convexe a été réglé sur les mêmes cas que ceux où il est évalué » : non, 730–789 sont neuves pour les deux. Le dire avec les sha256.

## E. Points ouverts que je ne tranche pas (à décider par l'Expérimentateur dans le PREREG, avant le premier tirage)

1. TIG gelé (i) ou à bord (ii) (A3).
2. Réserve $\beta^\star(t)$ primaire (A6) : je recommande oui.
3. Taille : 60 paires (730–789) si le temps le permet, 30 au minimum (critère ANGLE) ; arrêter **à un nombre fixé d'avance**, jamais sur un résultat.

---

## F. Mise à jour à 02:45 (heure de Paris), après la Veille (Steinfeldt 2008, Johnson 2020, Calkins 2022) et les premiers tirages K sous EKF

Sources : `../veille/RAPPORT.md` (affirmations 1–14, sections citées par la Veille ; je n'ai pas relu les PDF moi-même : chaque renvoi ci-dessous hérite du statut de lecture de la Veille, dont **Steinfeldt lu par WebFetch seulement**) ; `../ingenieur/X_r.jsonl`, `X_d088.jsonl`, `N_d*.jsonl` [VÉRIFIÉ : lecture, `CODE_REVIEW.txt` K14–K15] ; `../experimentateur/final/FINAL_L2_730_789.jsonl` (branche A, 50 tirages à 02:43) [VÉRIFIÉ : script].
Nouveaux symboles (signalés) : $m_{q}$ (*) quantile $q$ des ergols totaux d'une loi sur le MC ; $M_{274}$ (*) marge au budget, $274\ \mathrm{kg} - m_{0{,}99}$ ou $274 - \max$ ; $\eta_{\mathrm{ign}}$ (*) demande estimée à l'allumage, en fraction de $(1-\beta)T_{\max}/m$ (option `p63igm=demand` de l'Ingénieur).

### F1. Métriques : la moyenne appariée seule ne suffit pas

- **Leçon de Calkins 2022** (tableau 8, d'après la Veille, affirmation 11) : la loi la moins chère au nominal (E-guidance, 1885 m/s) est la plus chère à $\Delta v + 3\sigma$ (1940 m/s contre 1904 m/s), et l'écart passe à −17 % en navigation basse. Le classement dépend du quantile **et** de la navigation.
- **Ce que nos premiers chiffres montrent déjà** [VÉRIFIÉ : lecture des jsonl, exploratoire, 5 tirages K seulement] : nominal K 230,0–230,2 kg, mais sous EKF 242–249 kg (900, 901 sous deux déclencheurs d'allumage), soit +12 à +19 kg d'un coup. L'écart entre lois se creuse sous navigation : cela, la moyenne appariée le voit ; mais la **dispersion** de K (falaise d'allumage, K10) gonfle surtout la queue.
- **Décision recommandée (à écrire dans l'amendement K avant le 1er tirage K)** :
  1. **Primaire ergols** : $\Delta m$ appariée moyenne, IC 90 % (t et bootstrap), sur les paires où les deux lois se posent (inchangé, PREREG secondaire (i)).
  2. **Co-primaire de marge** : par loi, $m_{0{,}9}$ et $\max$ (avec 60 tirages, $m_{0{,}99}$ n'est pas estimable : ne pas l'annoncer) et la marge $M_{274} = 274 - \max$ ; plus le **nombre d'échecs « ergols »**. Pour la comparaison, différence des quantiles 90 % avec IC bootstrap **par paires** (rééchantillonner les graines, pas chaque branche séparément).
  3. **Pas de quantile 99,75 % à la Johnson** (tableau 3–4, 3000 cas) : à 60 tirages, c'est le maximum observé, à dire comme tel.
- Avocat du diable : un relecteur dira « vos 60 tirages ne disent rien des queues ». Réponse honnête : le quantile 90 % et le max sont **descriptifs** ; la seule affirmation de queue défendable est « aucun dépassement du budget sur N tirages » (borne CP).

### F2. Allumage commun ou optimisé par loi (leçon de Johnson 2020)

- Johnson 2020 (§II.A, tableaux 3–4, d'après la Veille, affirmation 7–8) : environ **1 t** des ~1,3 t d'écart moyen entre TAPDG et FP2DG vient de l'allumage choisi par UPG, pas de la forme de la loi ; le PDI de TAPDG est réglé « through trial and error ».
- Chez nous l'effet est le même et **mesuré** : sur le nominal, les ergols de K passent de 248,9 kg (allumage 220 s) à 225,3 kg (233 s) (`CODE_REVIEW.txt` K10), soit 1,2–2,8 kg/s ; le convexe, lui, « choisit » son allumage (arc balistique libre dans le problème, poussée $\ge 0$).
- **Ce qu'il faut pour séparer ciblage et loi** :
  - (i) **Allumage optimisé par loi, calculé à bord sur l'estimé** (primaire) : c'est la comparaison opérationnelle ; K a droit à un algorithme d'allumage sur l'estimé (`p63igm=range` ou `demand`), réglé sur 900–929 seulement. Le convexe garde son allumage implicite.
  - (ii) **Allumage commun** (secondaire, diagnostic) : rejouer A et K avec le **même** instant d'allumage vrai… n'a pas de sens pour le convexe (il n'allume pas à un instant fixé) ; la version faisable est l'inverse : **K avec l'allumage « oracle »** (tir 1-D sur l'état vrai, *hors bord*, signalé comme fuite volontaire) sur les mêmes graines. L'écart K(bord) − K(oracle) = coût du ciblage sous navigation ; K(oracle) − A = coût de la loi. 30 tirages suffisent pour cette décomposition, en exploratoire.
  - Sans (ii), on ne peut **pas** écrire « le convexe économise X % grâce à sa formulation » : on peut seulement écrire « la chaîne convexe, allumage compris ».
- Avocat du diable : (ii) avec oracle n'est pas une loi volable ; c'est un **contrôle**, comme UPG l'est chez Johnson (UPG est volable, notre oracle non : le dire).

### F3. Loyauté et citabilité : liste de contrôle mise à jour (à cocher dans FIGE.txt)

| # | Exigence | État à 02:45 |
|---|---|---|
| L1 | Même banc d'essai (nominal, EKF, vérité, phase terminale, tirages initiaux) | **FAIT** [VÉRIFIÉ : `CODE_REVIEW.txt` P-ID] |
| L2 | Équations de Klumpp exactes (éq. 7, 12) | **FAIT** [VÉRIFIÉ : K11] |
| L3 | Routine de manette avec saturation puis reprise ; écarts déclarés (seuil 78 %, pas d'hystérésis, pas de zone interdite, pas de trim 26 s) | FAIT dans le code, **déclaration à écrire** |
| L4 | Allumage calculé à bord sur l'estimé, réglé sur 900–929 seulement, **30 tirages finis avant le gel** | **EN COURS** : 3 + 2 tirages exploratoires, 1 échec (902, saturation jusqu'à la porte) |
| L5 | Réserve : même profil $\beta^\star(t)$ (A6) ou déclaration de l'asymétrie | **NON FAIT** (D1) : déclarer |
| L6 | Durée de freinage : convexe à $t_b$ = 1800 s fixe contre $t_{go}$ libre pour K (A12) | à déclarer ; asymétrie en faveur de K |
| L7 | Effort de réglage déclaré (nombre de configurations essayées par loi, graines) | **à compter** : ~14 + 8 + 3 nominaux ce soir, ~17 hier |
| L8 | Prévision K écrite avant le 1er tirage K (signe de $\Delta m$, succès attendus) | **NON FAIT** |
| L9 | Code publié (sha256) et nom honnête : « Apollo-type explicit guidance (Klumpp 1974, eqs. 7 and 12) with throttle saturation and range/demand-triggered ignition » | à faire ; `guid='p63'` à renommer |

### F4. Positionnement face à Steinfeldt 2008 et Johnson 2020

- **Steinfeldt et al. 2008** (AIAA 2008-6216, §III.A, III.E, tableau 2, d'après la Veille, WebFetch seulement) : Apollo « modifiée » quadratique par axe, **sans contrainte de poussée maximale ni saturation** (affirmation 3), navigation **idéale** (affirmation 1), ratio d'optimalité 0,36 (AIAA) ou 0,43 (rapport SSDL) contre 0,93–0,99 pour le SOCP.
  - Ce qu'on peut écrire : « Unlike [Steinfeldt 2008], whose Apollo-type law had no thrust bound and ideal navigation, our classical baseline saturates the throttle and flies on the same EKF estimate as the convex chain. »
  - Ce qu'on ne doit pas écrire : un ratio du type « 0,36 » pour Apollo comme référence de ce que coûte une loi classique ; et « first comparison » (Steinfeldt **est** une comparaison classique/SOCP dans un même MC ; Calkins 2022 met la navigation dans la boucle pour une loi explicite). La nouveauté défendable est la **conjonction** : loi classique saturée et ciblée + loi convexe + EKF non linéaire dans la boucle + MC apparié pré-enregistré + CR3BP. Toujours **[SUPPOSÉ]** tant que Lu & Callan 2023 et Ridderhof 2021 ne sont pas lus.
  - Réserve de citation : Steinfeldt n'est pas lu en texte intégral au sens du CONTEXTE ; les deux versions divergent sur le SOCP (0,93 contre 0,99). Citer la version AIAA, avec « as reported in ».
- **Johnson, Sostaric & Lu 2020** (NTRS 20200000240, lu en entier par la Veille) : précédent le plus solide d'un « Apollo réglable contre loi plus moderne » en MC, −11,5 % d'ergols moyens, **sans navigation** (§IV).
  - Notre position : (a) même famille de lois (TAPDG ~ Apollo réglable) mais avec navigation ; (b) nous **reprenons leur leçon** et séparons allumage et loi (F2) ; (c) leur MC de 3000 cas donne des queues que nos 60 paires ne donnent pas : ne pas se mesurer à eux sur ce terrain.
  - Ordre de grandeur à ne pas sur-interpréter : notre +6,8 % (nominal K à marge 123 s) ou ~+10 % (K sous EKF, 5 tirages) vs leurs −11,5 % : véhicules, gravité et contraintes différentes.
- **Calkins 2022** : précédent « navigation dans la boucle + loi explicite au pôle Sud » en LinCov ; notre MC non linéaire est distinct. Leur leçon (le classement dépend de la navigation) justifie de rapporter **en plus** une variante « navigation parfaite » pour les deux lois sur les mêmes graines (diagnostic, 30 tirages, exploratoire) : si l'écart change de signe ou d'ordre, c'est le résultat le plus intéressant de la comparaison.

### F5. Ce que je recommande pour CETTE nuit (avocat du diable, sans complaisance)

1. **Pas de MC K confirmatoire cette nuit** : la configuration change encore à 02:45 (`p63igm=demand` ajouté), 5 tirages d'exploration dont 1 échec, pas de prévision, pas de FIGE.txt. Un K lancé après 02:50 aurait au mieux ~25–30 paires avant 03:12 [SUPPOSÉ : ~25 s par tirage K] avec un réglage non validé : **exploratoire**, et il « brûlerait » les graines 730–789 pour la loi K.
2. Utiliser la fin de nuit pour finir 900–929 avec la configuration candidate (une seule) et écrire FIGE.txt + prévision ; le MC apparié 730–789 la nuit du 19 (les sorties A sont déjà là : l'appariement par graine reste valide si le banc d'essai ne change pas, sha256 à l'appui).
3. Ajouter au PREREG K : la décomposition F2 (ii) et la variante navigation parfaite F4, **étiquetées exploratoires**.
