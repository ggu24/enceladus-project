# Ce qui manque au papier d'application n° 1 — v1 (Reviewer, nuit du 18 nov. 2026, cycle 1, ~02:30 CET)

*Mise à jour de `docs/recherche/scripts/2026-11-17/cycle3/reviewer/MANQUES_PAPIER.md` (copie intégrale de la v0 : `MANQUES_PAPIER_v0_copie.md`, même dossier ; la liste classée n° 1–12 et ses justifications y restent valables, je ne les recopie pas). Sources : journal `2026-11-17.md` (§ cycle 3), `$SCRATCH/cycle1/` à 02:20–02:45 (rien de chiffré encore ce soir hormis Q56 sur une graine), `CODE_REVIEW.txt` et `PROTOCOLE_COMPARAISON.md` (même dossier). Statuts : **FAIT**, **EN PARTIE**, **EN COURS**, **OUVERT**.*

Sigles : MC (Monte Carlo), EKF (filtre de Kalman étendu), CP (Clopper-Pearson), IAC (International Astronautical Congress), JGCD (Journal of Guidance, Control, and Dynamics). Notations : $\beta^\star$, $\nu_j$, $h_{\min}$, $r_h$ (table de ROADMAP.md).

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
