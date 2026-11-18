# Ce qui manque au papier d'application n° 1 — v1.1 (Reviewer, nuit du 18 nov. 2026, cycle 1, ~02:30 CET, mis à jour 02:50 et 03:15)

*Mise à jour de `docs/recherche/scripts/2026-11-17/cycle3/reviewer/MANQUES_PAPIER.md` (copie intégrale de la v0 : `MANQUES_PAPIER_v0_copie.md`, même dossier ; la liste classée n° 1–12 et ses justifications y restent valables, je ne les recopie pas). Sources : journal `2026-11-17.md` (§ cycle 3), `$SCRATCH/cycle1/` à 02:20–02:45 (rien de chiffré encore ce soir hormis Q56 sur une graine), `CODE_REVIEW.txt` et `PROTOCOLE_COMPARAISON.md` (même dossier). Statuts : **FAIT**, **EN PARTIE**, **EN COURS**, **OUVERT**.*

Sigles : MC (Monte Carlo), EKF (filtre de Kalman étendu), CP (Clopper-Pearson), IAC (International Astronautical Congress), JGCD (Journal of Guidance, Control, and Dynamics). Notations : $\beta^\star$, $\nu_j$, $h_{\min}$, $r_h$ (table de ROADMAP.md).

## 0 bis. Mise à jour 03:15 CET : le MC apparié K a tourné (critique croisée)

| # | Manque | Statut | VÉRIFIÉ | FRAGILE |
|---|---|---|---|---|
| 1 | Loi classique dans le même MC | **FAIT (confirmatoire avec réserve)** | K gelée 02:55 (sha256 0d806a66… = `experimentateur/K/mc_klumpp.py` [VÉRIFIÉ : sha256sum]) ; A2 daté 02:57:07 avant le 1er tirage K 02:57:18 ; 60/60 contre 60/60, 0 discordance ; $d$ = +23,63 kg, IC 90 % [22,83 ; 24,44] ; marge au budget 22,1 contre 46,8 kg ; tous [VÉRIFIÉ : `STATS_K_FINAL.txt` relu, recalcul indépendant de $d$ = 23,630 kg sur les jsonl] | prévision K écrite **après** les stats de A (déclaré) ; 900–929 ont servi à trouver **et** à valider les correctifs ; réserve $\beta$ constante côté K ; `p63tgoc` hors Klumpp |
| 1-compta | Le champ `fuel` est-il le même ? | **OUI** | les deux : `fuel = ld.m0 - exp(xt[6])` **après** `M.terminal` (contact) (`final/mc_final.py` l. 247 ; `K/mc_klumpp.py` l. 209) ; même état de départ `nom['xi']` (masse 2994,56 kg, donc désorbitation 5,44 kg comprise des deux côtés, nominaux identiques) ; même `M.terminal` ; `fuel_brk` arrêté à la porte des deux côtés (l. 232 / l. 204) ; phase terminale 4,21 kg (A) contre 4,35 kg (K), 48,5 s des deux côtés ; $d_{\mathrm{brk}}$ = +23,49 kg [VÉRIFIÉ : script 03:05] | l'objection du Théoricien vise le nominal convexe hors MC, pas le MC apparié |
| 1-ign | Séparer allumage et loi | **EN PARTIE** | sur le nominal : 216,8 (A) → 230,0 (K au ras de la falaise) → 242,5 kg (K au seuil 0,88) : 13,2 + 12,5 kg (FIGE.txt, `K_r_232.7.jsonl`) | sous EKF non décomposé (contrôle « oracle » F2 (ii) non lancé) ; t_ign K de 196 à 246 s [VÉRIFIÉ : jsonl] |
| 1-root | `n_noroot` > 0 sur 59/60 tirages K | **à déclarer** | ≤ 4,7 % des pas, médiane 1,5 % [VÉRIFIÉ : jsonl] ; dans ces pas le $t_{go}$ est décompté (repli) | écart à Klumpp (Newton sans racine réelle non traité par Klumpp) : acceptable si chiffré **et** localisé (phase 1/2, $t_{go}$) ; non localisé ce soir |
| 8 | Temps de calcul | **OUVERT** | — | 8,8 s contre 20,7 s par tirage = cpu total sous charges différentes : inutilisable |
| 9 | Cumul L2 350 | **EN PARTIE** | 350/350 | C_L2 avec `mc_final_v2.py` (réserve de l'Expérimentateur) : diff à documenter |
| 11 | Q56 | **EN PARTIE, mieux étayé** | 4 graines : mêmes nœuds infaisables à poids uniforme et pondéré (synthèse) | Théoricien : formuler « ν préexistant », pas « ν déplacé » |

**Le +23,6 kg : minorant ou majorant ?** Pour « le coût de la forme de loi », c'est plutôt un **majorant** : (i) le seuil d'allumage 0,88 coûte +12,5 kg sur le nominal par rapport à la falaise (mais ce coût est le prix de la robustesse : une loi au ras de la falaise échouerait, voir 902) ; (ii) β constant (K) contre $\beta^\star(t)$ (A) favorise A [SUPPOSÉ : non chiffré] ; (iii) effort de réglage asymétrique favorise A. En sens inverse, $t_b$ fixe pour A favorise K de **≈ 1 kg au plus** (Théoricien : $t_f$ libre à β = 0,03 donne 212,4 kg, $t_b$ = 1800 s quasi optimal). Pour « le coût de cette loi classique, réglée robuste, volée sur l'estimé », c'est une **mesure** (IC étroit). Formulation : « the frozen Apollo-type implementation, with its robustness-driven ignition margin, used 23.6 kg more; on the nominal trajectory roughly half of the gap is that margin, so the gap attributable to the guidance law itself is likely closer to 10–13 kg » — la seconde moitié reste **[À CONSOLIDER]** tant que F2 (ii) n'a pas tourné.

**Avis révisé sur §2.3** : la comparaison classique n'est plus un puits de temps, elle est faite. Elle reste **secondaire** dans le papier (pas de différence de succès : 0 discordance), mais elle devient une vraie contribution chiffrée : « même fiabilité observée, +10,7 % d'ergols, marge au budget divisée par deux ». La sensibilité (n° 3) reste le manque le plus lourd.

## 0. Mise à jour 02:50 CET (après le redémarrage de 02:35) : ce qui est désormais couvert, et à quel degré

*Copie de la version de 02:40 : `MANQUES_PAPIER_v1_avant_reprise_copie.md`. Les §1–3 ci-dessous restent valables sauf là où ce §0 les corrige.*

| # | Manque | Nouveau statut | VÉRIFIÉ (comment) | FRAGILE (pourquoi) |
|---|---|---|---|---|
| 9 | Taille d'échantillon | **FAIT pour L2** (cumul pré-enregistré) | 730–789 : 60/60, cumul pré-enregistré L2 350/350, CP inf. 90 % = 99,34 % ; site vrai 329/350 ; 0 déclenchement du filet [`stats_k.py` exécuté 02:44] ; redémarrage neutre (rejeu isolé de la graine 765 identique, `REVIEW_PREREG.txt` R3) | campagnes pré-enregistrées séparément, cumul déclaré le 18 seulement ; P3 reste à 230 ; « à modèle juste » (n° 3, 7) |
| 1 | Loi classique dans le même MC | **EN COURS, plus avancé** ; aucune paire | équations de Klumpp exactes (éq. 7 et 12, écart 4e-15) ; aucune fuite vérité → estimé ; banc d'essai identique à A (nominal, EKF, vérité, phase terminale, tirages initiaux) [`CODE_REVIEW.txt` K11, F5, P-ID] ; nominal à profil de type Klumpp 230,0 kg (+6,1 % sur 216,8 kg) [`K_r_232.7.jsonl`] | sous EKF : 5 tirages d'exploration, 1 échec (902, saturation jusqu'à la porte), 242–249 kg (≈ +10 % sur A) ; configuration encore modifiée à 02:40 (`p63igm=demand`) ; pas de FIGE.txt ni de prévision ; réserve constante contre $\beta^\star$ (D1) ; seuil 78 % et pas d'hystérésis à déclarer |
| 1 bis | **Nouveau** : séparer allumage et loi | **OUVERT** | Johnson 2020 : l'essentiel des −11,5 % vient de l'allumage (Veille, aff. 7–8) ; chez nous 1,2–2,8 kg par seconde d'allumage sur le nominal [`CODE_REVIEW.txt` K10] | sans la décomposition (`PROTOCOLE_COMPARAISON.md` F2 (ii)), on ne peut attribuer l'écart à la formulation convexe |
| 1 ter | **Nouveau** : métrique de queue | **OUVERT** | Calkins 2022 : classement inversé entre nominal et $\Delta v + 3\sigma$ (tableau 8, Veille aff. 11) | à 60 tirages : quantile 90 % et max seulement, descriptifs (`PROTOCOLE` F1) |
| 2 | Énoncé de nouveauté | **EN PARTIE, mieux borné** | Steinfeldt 2008 (Apollo sans borne de poussée, navigation idéale) et Johnson 2020 (sans navigation) délimitent ce qui n'est **pas** nouveau ; Calkins 2022 : loi explicite + navigation en LinCov | Steinfeldt lu par WebFetch seulement, versions discordantes ; Lu & Callan 2023 et Ridderhof 2021 toujours non lus : aucune revendication « first » possible |
| 11 | Pièce théorique / Q56 | **EN PARTIE** | graine 190 : la pondération amplifie les infaisabilités 16–24, ne les crée pas (Q56.txt, REVIEW_PREREG P10) | une seule graine ; la suite Q56 (514, 521, 527) **n'a pas été relancée** après le redémarrage (REVIEW_PREREG R5) |
| 12 | Artéfacts | inchangé | masse connue et erreur d'estime gelée communes aux deux lois [`CODE_REVIEW.txt` F2, F3, F5] | toujours à déclarer |
| 3, 4, 5, 6, 7, 8, 10 | — | **inchangés** (OUVERT ou EN PARTIE) | — | n° 3 (sensibilité) reste, à mon avis, le manque le plus lourd pour la phrase « 99,3 % » ; n° 8 (temps de calcul) devient nécessaire si la loi classique entre dans le papier |

**Avocat du diable sur le n° 1, avec les chiffres de ce soir.** Le gain du convexe sur le nominal (~6 %) est petit et se décompose mal : une part vient de $t_b$ fixe contre $t_{go}$ libre (asymétrie **en faveur** de K, A12), une autre de la réserve constante (en faveur de A, D1), et sous navigation l'essentiel vient du ciblage d'allumage (K15, Johnson 2020). Le seul résultat qui changerait le papier est une **différence de succès** (≥ 5 discordances de même sens, McNemar exact) ; or le premier échec K (902) est exactement de ce type. Cela renforce, sans le trancher, l'intérêt de faire le MC apparié la nuit du 19, **après** gel sur 900–929 complètes. Ma recommandation §2.3 (comparaison classique conditionnelle, sensibilité promue) tient ; la règle d'arrêt « nuit du 19 » aussi.

## 1. Ce qui a bougé depuis la v0 (17 nov., 05:10) et ce qui reste fragile

| # | Manque | Statut au 18, 02:45 | Ce qui a bougé | Ce qui reste fragile |
|---|---|---|---|---|
| 1 | Loi classique dans le même MC | **EN COURS** (2e nuit) | Fin du cycle 3 du 17 : la loi à poussée **strictement fixe** ne pose pas le nominal (fenêtre d'allumage ~3 s) et Klumpp **module** la manette (journal 17, l. 280–284) ; ce soir, `mc_klumpp.py` ajoute la routine de manette (saturation à $(1-\beta)T_{\max}$ jusqu'à 78 %, puis modulée) et le $t_{go}$ par le jerk [VÉRIFIÉ : lecture, `CODE_REVIEW.txt` K1–K3] ; protocole de comparaison écrit (`PROTOCOLE_COMPARAISON.md`) | **Nominal posé à 02:23** (`ingenieur/K_g_0_3e-4.jsonl` : 256,08 kg, $h_{\min}$ 50 m, +18 % sur le nominal convexe) **mais avec un profil de manette inverse de Klumpp** (29 % à l'allumage, jamais saturé au début : `CODE_REVIEW.txt` K8) et 18 kg de marge au budget ; **à 02:35**, balayage fin de l'allumage : à 232,5 s, profil de type Klumpp (saturé, reprise 123 s avant la porte), 231,5 kg (+6,8 % sur le nominal convexe), mais fenêtre d'allumage utile ~5 s collée à une falaise (K10) ; défaut `p63tgo=mod` qui annule la manette (K4) ; réserve constante contre $\beta^\star$ (D1) ; TIG constant (D2). Tant qu'aucune paire n'a tourné : **aucun chiffre** |
| 2 | Énoncé de nouveauté | **EN PARTIE**, inchangé | — | Ridderhof & Tsiotras toujours non lus (proxy 403 sur NSF PAR) : rien sur la nouveauté de $\beta^\star$ |
| 3 | Sensibilité capteurs/filtre | **EN PARTIE**, inchangé | — | c'est désormais, à mon avis, le **manque le plus lourd pour la phrase « ≥ 99 % »** (voir §2) |
| 4 | Lander sourcé / T/W | **OUVERT** | — | seuil de manette à 78 % imposé par T/W = 1,47 (K3) : le lander sous-motorisé contraint aussi la loi classique ; un relecteur dira que la comparaison est faite dans le cas le plus défavorable aux lois classiques |
| 5 | IPOPT | **OUVERT** | ANGLE (b) : convexe $t_f$ libre comme référence unique, en cours chez un autre agent [SUPPOSÉ] | — |
| 6 | Poussée minimale | **OUVERT** | `mc_klumpp.py` a une borne basse 10 % $T_{\max}$, le convexe aucune (D3) | asymétrie à déclarer |
| 7 | Relief | **OUVERT** | — | limite n° 1 de la portée du 99 % |
| 8 | Temps de calcul | **OUVERT** | — | la comparaison classique en exige un chiffre unique par appel (PROTOCOLE C) |
| 9 | Taille d'échantillon | **EN PARTIE** | Cumul L2 290/290 (graines 190–419, 440–499) [VÉRIFIÉ : CONTEXTE.md, journal 17 l. 294], soit $0{,}1^{1/290}$ = 99,21 % à 90 % ; P3 230/230 (99,0 %) ; configuration corrigée L2 230/230 | le cumul L2 n'a pas été pré-enregistré comme cumul (journal 17, « Le débat ») : écrire les deux bornes séparées (230 : 99,0 % ; 60 : 96,2 %) et le cumul comme lecture secondaire |
| 10 | Butterfly | **OUVERT** | — | — |
| 11 | Pièce théorique | **EN PARTIE** | ANGLE (c) / Q56 lancé ce soir (Expérimentateur, graine 190, poids uniforme, einfo=2) : 1re sortie $r_h$ = 119 m, $h_{\min}$ = 42,5 m [VÉRIFIÉ : `experimentateur/log_q56.txt`] ; verdict Q56 pas encore écrit | Prop. 6 à énoncer avec $\Phi(t_N,t_{k+1})$ ; $c$ = 1,5 insuffisant au plan initial |
| 12 | Artéfacts | **EN PARTIE**, inchangé | masse connue exactement et erreur d'estime gelée : **communes** aux deux lois (CODE_REVIEW F2–F3), donc sans effet sur la comparaison | toujours à déclarer |

**Erreur de la v0 corrigée** : l'abstract v0 disait « free-final-time braking » ; le freinage a une durée **fixe** $t_b$ = 1800 s (`mc_term_TR.py` l. 3, 39) [VÉRIFIÉ : lecture]. Corrigé dans `ABSTRACT_IAC_v1.md` ; conséquence pour la comparaison : `PROTOCOLE_COMPARAISON.md` A12.

## 2. Avis franc : que doit viser le papier IAC, vu le temps restant (bilan le 26) ?

**Rappel du défaut** : le n° 1 a été pris par défaut (« Problème choisi » vide dans `CONSIGNES.md`), et l'angle des deux nuits est « fiabilité démontrée + comparaison classique ». Je fais l'avocat du diable contre ce cadrage.

### 2.1 Arguments contre « fiabilité démontrée + comparaison classique » comme titre

1. **La comparaison classique est un puits de temps à faible information.** Deux nuits, ~17 configurations à poussée fixe le 17 (journal) plus ~6 ce soir ; un nominal posé à 02:23 seulement, et avec un profil de manette qui n'est pas celui de Klumpp (`CODE_REVIEW.txt` K8) : il faudra encore le ciblage d'allumage pour mériter le nom. Même si elle pose ce soir, le résultat attendu (« le convexe consomme quelques % de moins et est plus robuste ») est ce que tout relecteur suppose déjà ; et une loi réglée par nous en deux nuits, sur un lander qui force un seuil de manette à 78 % (K3), sera lue comme un homme de paille quoi qu'on fasse (PROTOCOLE §D). Le gain d'acceptation à l'IAC est **moyen** (v0, tableau, ligne 1) ; il n'est décisif que pour un JGCD, qui n'est pas l'objectif du 26.
2. **« Fiabilité démontrée » est la phrase la plus attaquable du papier, pas la plus solide.** Le 99 % est démontré *à modèle juste* : sphère lisse (n° 7), filtre accordé exactement sur la loi des erreurs tirées (n° 3), lander sans source (n° 4). Un relecteur IAC lit « 99 % » et demande immédiatement « sous quelles hypothèses ? ». Sans sensibilité, la borne CP est exacte et la portée nulle.
3. **Le résultat le plus original n'est ni l'un ni l'autre** : c'est le diagnostic « la plupart des activations tardives de $\nu$ sont un artefact de la pénalité ℓ1 face à la porte molle (Prop. 6), séparable des vraies infaisabilités par un certificat convexe » (abstract v0 [8]), et la chaîne orbite CR3BP → sol elle-même. Ces deux points sont transférables à toute chaîne SCvx avec porte molle ; ils ne demandent pas de loi classique.

### 2.2 Arguments pour le garder (je les prends au sérieux)

- L'IAC sélectionne sur résumé et aime un chiffre : « 0 échec sur 290 + 230 tirages pré-enregistrés » est un titre lisible ; la Prop. 6 est de niche.
- La question « pourquoi du convexe ? » sera posée en session ; une phrase « comparée à un guidage quadratique de type Apollo dans le même MC » la désamorce, même avec 30 paires.

### 2.3 Recommandation

**Recentrer légèrement, sans changer de problème** : titre et contributions = (i) chaîne convexe orbite CR3BP → sol avec EKF dans la boucle, (ii) campagne MC pré-enregistrée **avec sa portée chiffrée par la sensibilité** (n° 3, au moins 3 cas : filtre mal accordé, perte d'altimètre, masse ±1 %), (iii) diagnostic $\nu$ / Prop. 6 / certificat. La loi classique devient un **résultat secondaire conditionnel**, avec une règle d'arrêt écrite maintenant :
- si `mc_klumpp.py` pose le nominal L2 **avant la fin de la nuit du 19** et ≥ 30 paires 730–789 tournent selon `PROTOCOLE_COMPARAISON.md`, on l'inclut (tableau unique, sans revendication de supériorité de fiabilité : 60/60 ne borne qu'à 96,2 %) ;
- sinon on l'abandonne pour l'IAC et on l'écrit en limite (« no comparison with a classical law »), sans aucun chiffre d'ergols des essais.

Ordre des nuits 19–25 que je propose à la place du plan v0 §2 : 19 = fin P63 (règle d'arrêt) + sensibilité n° 3 lancée ; 20 = sensibilité n° 3 terminée + temps de calcul unifié (n° 8) ; 21 = T/W / L4 (n° 4) ; 22 = relief minimal ou déclaration $h_{\min}$ relatif (n° 7) ; 23 = Ridderhof (n° 2) + Prop. 6 avec $\Phi$ ; 24–25 = écriture. IPOPT (n° 5), butterfly (n° 10) et 1000 tirages (n° 9) sortent du papier IAC.

**Mise à jour 02:36** : la loi pose maintenant le nominal avec un profil de type Klumpp à +6,8 % (K10). Cela affaiblit mon argument 2.1-1 (le puits de temps est presque refermé) sans changer la conclusion : il reste l'allumage à bord (fenêtre de 5 s), puis ≥ 30 paires ; c'est une nuit, pas plus. Si elle n'est pas finie au 19, on l'abandonne.

**Ce qui me ferait changer d'avis** : si la loi classique pose ce soir et que les 30 paires montrent une **différence de succès** (discordances ≥ 5 en faveur du convexe), la comparaison redevient un argument central ; une simple différence d'ergols, non.

## 3. Questions pour Aug

1. Le cadrage « fiabilité + comparaison classique » est-il le tien ou seulement le défaut du 17 ? Si c'est le défaut, valides-tu le recentrage du §2.3 (comparaison classique conditionnelle, sensibilité promue) ?
2. Règle d'arrêt de la loi classique (nuit du 19) : d'accord ?
3. Toujours ouvertes de la v0 : ENCORE ou L4 en principal ; site défini sur la carte ou en éphémérides.
