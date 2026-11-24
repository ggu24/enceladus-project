# Feuille de route

*Mise à jour le 24 nov. 2026, cycle 1 (journal : `journal/2026-11-24.md`). L'historique est dans les journaux des 17 au 24.*

Sigles : CR3BP (Circular Restricted Three-Body Problem), NRHO (Near-Rectilinear Halo Orbit), SCvx (Successive Convexification), LCvx (Lossless Convexification), MC (Monte Carlo), EKF (filtre de Kalman étendu), NEES (test de cohérence d'un filtre), CP (borne de Clopper-Pearson), IPOPT (Interior Point OPTimizer), MPC (Model Predictive Control), RL (Reinforcement Learning), T/W (rapport poussée/poids), IAC (International Astronautical Congress), JGCD (Journal of Guidance, Control, and Dynamics).

## Phase

**Exécution** (depuis le 17 nov., jusqu'au run du 25 ; bilan le 26). « Problème choisi » étant vide dans `CONSIGNES.md`, la nuit a pris **le n° 1 de `DECISION.md`** : papier d'application, chaîne convexe séquentielle des orbites de Boone au sol du pôle Sud, MC avec filtre, sous-section P25. Aug peut changer de choix à tout moment dans `CONSIGNES.md`.

## Le 24 nov. en bref (cycle 1)

- **Papier v0.4 « complet à relire »** : `scripts/2026-11-24/cycle1/reviewer/PAPIER_IAC_v0_4.md` (§1, §3 formulation, §4 navigation, §6 P25 v4, §10, tableau 8a, annexe A). Manquent : §2 (orbites de Boone, ΔV, F1), §5 ; passe de coupe (≈ 16 000 mots) ; retouches de la Veille dans §1 et les références.
- **Q103** : tableau à deux critères (C0–C3) recalculé depuis les jsonl, tous les chiffres reproduits ; **au site vrai, meilleure borne CP 93,1 %** (C2 L2 370/390) ; comparaisons appariées inchangées. Décision d'Aug attendue ; avis : critère pré-enregistré + site vrai à côté, et dire clairement dans l'abstract ce que mesure le 99 %.
- **C0 pas pré-enregistré au standard de C1–C3** (plan non haché, code haché après le 1er tirage) : §7 corrigé (Q105).
- **Q104** : `wvp` 8 → 9 sur 12 (gain à 5 mm/s du seuil), prédit par la borne d'arrêt à 0,02 m/s : documenter, ne pas adopter.
- **Nominal** : 216,8 kg partout (217,3 kg = grille du 11 nov., autre code).
- **Prop. 1** (§6) : un déficit estimé consomme la réserve ($\eta_j=[(\beta_{j'}-\hat\delta)^+-(\beta_j-\hat\delta)^+]\min\bar a_k$ ; nulle dès $\hat\delta\ge$ 0,81 % aux nœuds 36–38) ; zone muette du détecteur 2,6 % (Q107).
- Veille : iskender2026asr (marge fixe au pire cas, antériorité partielle), acikmese2007tb (mises à jour du modèle en ligne déjà prévues : `nurel` = combinaison) ; Açıkmeşe 2011 / Carson toujours bloqués.
- Figures `fig24_F2_chain.png`, `fig24_F6_H2_bw.png`, `fig24_F7_mechanism.png`.

## Le 23 nov. en bref (cycles 1–3)

- **RÉSULTAT (cycles 2–3) : pilote pré-enregistré du filet corrigé, H3 ACCEPTÉE** : graines neuves 5000–5399, chaîne A″ ; 25 filets, A″ + `fbv` 25/25 contre 13/25 (12 contre 0, McNemar $p=2{,}4\cdot10^{-4}$), 0 dépassement de 274 kg (max 257,5 kg), $v_h$ ≤ 0,29 m/s, 10/10 contrôles identiques, recalcul indépendant concordant. [PUBLIABLE] en §9 sous portée (paramètres choisis sur graines vues, A″, 500 N, $T_{\max}/m-g>a_{zc}$) ; la chaîne A‴ du papier garde le filet d'origine. Résultats : `scripts/2026-11-23/cycle3/reviewer/RESULTATS_FBV.md`.
- Échecs $v_h$ à marge verticale positive expliqués (reciblage pendant un freinage jamais arrêté ; condition (S), 25/25) ; $\delta>0$ non compensé dans le filet (`wcmd`, Q104). `fbv` sans effet à 400 N.
- Cycle 4 (exploratoire) : `fbv` 25/25 tient à $k_{\text{fb}}$ = 2 et $h_{\text{fb}}$ = 40 m, pas à $k_{\text{fb}}$ = 1 (23/25) ; papier v0.3 en un fichier : `scripts/2026-11-23/cycle4/reviewer/PAPIER_IAC_v0_3.md`.
- **Code de départ unique** : `scripts/2026-11-23/cycle3/ingenieur/PATCH_code_papier_v4.diff` (v3 + `fbtrace` + `fbv` + T/W + test `feas`), rejeux d'identité exacts.

- **Q99 tranchée (mécanisme)** : le filet du nœud 38 plafonne la décélération verticale nette à $a_{zc}$ = 0,04 m/s² (≈ 60 % de l'autorité à 500 N) ; marge d'arrêt à $a_{zc}$ : 42/43 filets classés (post hoc) ; rejeux instrumentés bit à bit. Filet corrigé `fbv` (post hoc) : 7/7 échecs d'A″ rattrapés + 4219 à 1000 N ; ergols jusqu'à 261 kg. [À CONSOLIDER] ; MC pré-enregistré à faire (Q100).
- **Q96 (T/W)** : 1000 N nominal 213,8 kg ; 400 N infaisable à 1800 s, 247,9 kg à 2400 s. MC A‴ réglage gelé : 1000 N 19/20 (crash par $a_{zc}$), 400 N 4/10 (ergols) : **le réglage ne se transporte pas en T/W**.
- **Nouveauté** : menou2022 (MINES/CNES) antériorité partielle de `nurel` (Q101) ; Blackmore 2010 à citer ; Açıkmeşe 2011 toujours le bloquant.
- **Clôture du v3** : co-critère (c) non tenu en P3-D (3/86), sans effet sur H1/H1′/H2′ (Q102). Papier v0.1 (§7, §8) en anglais : `scripts/2026-11-23/cycle1/reviewer/PAPIER_IAC_S7_S8_v0_1.md`.
- Défaut corrigé hors code de référence : `nominal()` cachait des nominaux infaisables (`scripts/2026-11-23/cycle1/ingenieur/xcrit/DIFF_feas.diff`).

## Le 22 nov. en bref (cycles 1–3)

- **RÉSULTAT : confirmatoire v3 de A‴ (= A″ + `nurel`) : H1 ACCEPTÉE (L2 390/390, borne CP 99,41 %), H1′ ACCEPTÉE (P3 230/230, 99,00 %), H2′ soutenue (7 contre 0 face à A″, p = 0,0078)** ; filets 0,5 % et 1,3 % ; $h_{\min}$ min 16,0 m ; ergols inchangés hors filets. [PUBLIABLE] sous portée déclarée (biais d'IMU plateforme stabilisée, TRN dès 30 km, $\beta^\star$ sur L2, latence nulle, 3-DoF) ; citer la campagne du 21 (H1 rejetée) au même niveau ; `nurel` conçu après elle. Résultats : `scripts/2026-11-22/cycle3/reviewer/RESULTATS_v3.md`, abstract v2.0 : `.../ABSTRACT_IAC_v2_0.md`.
- Exploratoires : `htrn=5` A‴ 59/60 contre A″ 54/60 (zone grise) ; pire temps d'appel 11,9 s au sol, solveur ≈ 4 % (discrétisation 68 %) ; (C) non tenue structurellement par `nurel` global ; filets d'A‴ en P3 à $\hat\delta$ surestimé (à examiner).

- **Confirmatoire v3 de A‴ (= A″ + `nurel=1e-3`) lancé à 02:18:53** selon `scripts/2026-11-21/cycle4/reviewer/PLAN_CONFIRMATOIRE_A3P_v3.md` (L2 3100–3489, bras A″ 3100–3299, P3 3500–3729 ; $H_{	ext{stop}}$ 06:35) ; pré-enregistrement et rejeux du défaut identiques dans `scripts/2026-11-22/confirmatoire/` ; gabarit des résultats haché à 02:28:31 (`GABARIT_RESULTATS_v3.md`). Résultat attendu au cycle 2.
- **T/W = 1,47 à la gravité d'Encelade** (500 N, 3000 kg) : bas, pas haut (Apollo LM ≈ 1,8 ; HLS 1,54 ; Argonaut 1,58) ; consigne cochée ; balayage reporté au 23 (patch `tmax=` nécessaire, Q96).
- **Temps de calcul** : médiane 0,28 s par replanification au sol (CVXPY + CLARABEL), pire appel non mesuré ; latence non simulée, à écrire dans la portée (Q97).
- **Sous-section P25 v1** écrite pour le papier (`scripts/2026-11-22/cycle1/theoricien/P25_SECTION_v1.md`) ; `nurel` local (prop. N) en perspective, pas piloté (Q98).
- 3 papiers lus (li2025throttle, zaragoza2025dhmpc, lishkova2024) : aucun n'estime le déficit en ligne ni ne traite l'infaisabilité par une règle de recouvrement.
- **Cycle 2** : futilité passée (0/100) ; kerrigan2000soft lu : le détecteur $\nu$ ne vaut que si $\lambda$ dépasse la norme duale des multiplicateurs (marge ×10 mesurée sur 5 sous-problèmes, (Hλ′)) ; **le filet échoue par $v_z$ au nœud 38 (≤ −5,85 m/s), pas par la vitesse latérale** (post hoc, Q99) ; P25 v2, portée (16 hypothèses ; la plus attaquable : attitude et désalignement de poussée), plan du papier, abstract v1.9, figures `fig22_F1/F3/F6` ; Açıkmeşe 2011 et thèse de Carson à déposer par Aug.

## Le 21 nov. en bref

- **Confirmatoire de A″ : H1 rejetée** (futilité pré-enregistrée, 3 échecs sur les 100 premiers tirages L2 ; 99/102, borne CP 93,6 %). **H2 confirmée** (A″ 30 contre A 1 sur 100 paires, p = 1,5e-8). Les 3 échecs passent par le filet du nœud 38 (9 filets sur 102). **P3 : 224/230, H1′ rejetée** (6 échecs, tous par le filet). Résultats : `scripts/2026-11-21/confirmatoire/RESULTATS_L2A.md`.
- **Cause (vérifiée dans ces graines, cycle 3)** : l'erreur d'estimation du biais d'IMU le long de la poussée passe dans $\hat\delta$ (IMU 31 µg : 0/5 filets ; oracle : 0/4 ; δ = 0 : 5/5, la panne existe sans déficit) ; précurseur reproduit hors échantillon sur P3 ; le plan n'utilise jamais la réserve $\beta_j$.
- **Remède `nurel`** (libérer $\beta_j$ quand $\nu>10^{-3}$) : 15/15 cas rattrapés (graines vues) ; **100/100 sans filet sur graines neuves** (pré-pilote 40 + pilote pré-enregistré 60 ; A″ **98/100** — corrigé le 22, on avait écrit 97/100 — 8 filets), ergols inchangés ; garantie P25 seulement sous la condition (C) ; [À CONSOLIDER] tant que le confirmatoire v3 n'est pas fait. Lemme A‴ (δ dans l'EKF + borne produit) pour la suite.
- **Portée** : notre biais « fixe dans le site » = plateforme stabilisée (Apollo) ; un strapdown (ENCORE) a un biais lié au boîtier, le cas dur (Q90).
- **Pour l'IAC** : centrer l'abstract sur H2 (A″ réduit les échecs sous déficit), « 99 % non démontré » ; un confirmatoire A‴ n'est possible qu'après une cause vérifiée et un pilote (2800–2859), règles dans `scripts/2026-11-21/cycle2/reviewer/REGLES_SUITE_ET_PREVISIONS.md`.

## Où on en est (20 nov., cycle 3)

| Brique | État | Verdict |
|---|---|---|
| Cumul confirmatoire, configuration A | L2 350/350 (≥ 99,34 % à 90 %, CP), P3 230/230, critère carte ; **à poussée nominale** (voir ligne suivante) | [PUBLIABLE] avec cette réserve |
| **Déficit de poussée non modélisé** (19 nov.) | sans remède : seuil ≈ 0,6–0,75 % (9/30 à 0,8 %, 0/30 à 1,5 %), sur-poussée de 1 % bénigne ; écarts réels : Apollo 14 +0,8 % (vol), SLIM 1σ ≈ 1,67 % (conception) | mécanisme [PUBLIABLE] |
| **Ablation de A″** (20 nov.) | la borne $\min(1-\beta_j,1-\hat\delta)T_{\max}$ seule donne **+9,6 m** de $h_{\min}$ [+7,4 ; +11,7] à 2 % ; RLS + gb + hsub : +1,0 m [−0,8 ; +2,8] ; SCvx déclenché : −0,46 kg ; taux inchangé (30/30 avec et sans borne) | [À CONSOLIDER] |
| **Sur-poussée sous A″** (20 nov.) | débit honnête `dmf=1` : 30/30 à −1 % et −2 %, −0,4 kg ; le −1,34 kg du 19 (A, −1 %) était un Isp gratuit | [À CONSOLIDER] |
| **Biais d'accéléromètre** (20 nov.) | indiscernable de $\delta$ par l'IMU seule ; 100 µg non couverts par le prior ($s_b$ ≈ 31 µg) : 19/30 ; 300 µg : 0/30 ; prior cohérent 100 µg : 10/10 ($h_{\min}$ 12,9 m) ⇒ **lemme 0′ : le prior de l'EKF doit couvrir le biais réel** ; $s_b$ à fixer (Q84) | mécanisme [À CONSOLIDER] |
| **Classe d'IMU** (20 nov., cycle 2) | IMU 100 µg cohérente (biais fixe dans le repère du site) : A et A″ 30/30 à $\delta$ = 0 ; biais 100 µg lié à la poussée, défavorable, $\delta$ = 2 % : A″ 29/30 (8/30 sous 20 m) ; 300 µg : 4/20 (biais qui tourne avec le véhicule, mal représenté par l'EKF) ; Apollo 11 : résidu 10–41 µg après calibration en vol | [À CONSOLIDER] |
| **Biais lié au véhicule** (20 nov., cycle 3) | cause de l'échec à 300 µg = modèle de biais fixe dans le site (T-site 18/20 contre 4/20) ; `bframe=1` : 9/10 contre 3/10 mais dégrade le cas facile (9/10 contre 10/10) ⇒ limite + exigence IMU pour l'IAC, filtre à 6 états de biais ensuite ; strate de stress (100 µg lié à la poussée) 30/30 ; NEES9 des cycles 1–2 corrigé (NEES6) | [À CONSOLIDER] |
| **Confirmatoire prêt** (20 nov., cycle 2) | plan v2 haché (`scripts/2026-11-20/cycle2/reviewer/PLAN_CONFIRMATOIRE_A2P_v2.md`) + amendement v2a (`cycle2/ingenieur/AMENDEMENT_v2a.md`) ; code `cycle2/ingenieur/CODE_CONFIRMATOIRE/` ; essai à blanc OK | — |
| **Remède A″** (19 nov., cycle 3) | borne $\min(1-\beta_j,1-\hat\delta)T_{\max}$ + commande compensée + filtre RLS + repli (b) conditionné : **30/30 à 2 %** ($h_{\min} \ge$ 24 m, +3,8 kg), **30/30 à 0,8 %** (+1,1 kg), −0,01 kg sans déficit (graines neuves 2000–2029) ; `dhat=1` seul : 28/30 ; A′ : 25/30 | [À CONSOLIDER] ; **confirmatoire à faire** |
| Certificat P25 de A″ (recalculé sous A″ le 20 sur 30 graines : $m_j$ indépendant de $\delta$, couverture 28–38 : 94,2 % à $\delta$ = 0, 70,0 % à 2 %) | 97,5 / 94,5 / 72,7 % des sauts des nœuds 28–38 à $\delta$ = 0 / 0,8 / 2 % ; **rien de certifié avant le nœud 28** ; C2 (+0,9 kg) rétablit 97,5 % jusqu'à 0,8 % (pas de MC) | [À CONSOLIDER] |
| Loi classique de Klumpp (MC apparié pré-enregistré, 60 paires) | 60/60 contre 60/60, Klumpp +23,6 kg [22,8 ; 24,4] ; à la porte (Q65) : K − convexe 21,8 kg au nominal, entièrement dû au calage ; marge d'allumage ≥ 54 s (sans cône) | [PUBLIABLE] / [À CONSOLIDER] |
| Garde-fou sur la relaxation | $\varsigma$ mesuré partout ; 2 plans refusés sur 660, dont 1 à $T_{\min}$ = 0 (3,9 kg sinon brûlés sans poussée) ; le repli (b), qui avait causé un crash sous déficit, est conditionné (corrigé sur 1021) ; rejeu des 60 graines confirmatoires sans garde-fou : 2 plans inexacts sur 660, critère inchangé | [À CONSOLIDER] |
| Voie verticale | biais d'altimètre : $e_z \approx b_a$ (inobservable avec $b_{c,z}$), NEES 53, +20 m au site vrai ; perte sous 2 km : 30/30, $h_{\min}$ min 15,7 m | [À CONSOLIDER] |
| Voie horizontale (18 nov.) | carte ×2, EKF ×2, TRN ×2 : 0 crash ; biais horizontal de carte quasi inobservable | [À CONSOLIDER] |
| Poussée minimale | gratuite jusqu'à $\chi$ = 0,4 au nominal (arc singulier) ; MC $\chi$ = 0,6 jusqu'au contact : 30/30, +4,0 kg ; limite $\chi < mg/T_{\max} \approx$ 0,62 | [À CONSOLIDER] |
| Antériorité | marge stochastique = Ridderhof & Tsiotras 2021 (lu via la thèse) ; estimation de poussée par l'IMU = Green & Lindberg 2018 ; guidage robuste à la masse et à l'Isp sans robustifier l'autorité = Gao et al. 2026 ; mécanisme de P25 ≈ leung2023tdo ; Açıkmeşe et al. 2011 à lire (Q72) ; contribution = la chaîne + MC pré-enregistré | énoncé v2 [À CONSOLIDER] |
| Scripts | configuration A : `scripts/2026-11-18/cycle3/experimentateur/final/` ; garde-fou + $T_{\min}$ : `scripts/2026-11-19/cycle1/ingenieur/garde.diff` ; voie verticale : `.../experimentateur/vert.diff`, `vert2.diff` ; $\hat\delta$ : `.../ingenieur/dhat.diff` ; A′ et `dhat=1` : `scripts/2026-11-19/cycle2/ingenieur/aprime.diff` ; **A″** : `scripts/2026-11-19/cycle3/ingenieur/adoublep.diff` (scripts `cycle3/ingenieur/work/`) | — |

## Ce qu'il faut pour un papier IAC 2027 (Reviewer, `scripts/2026-11-19/cycle1/reviewer/MANQUES_PAPIER_v1_4.md`)

0. **Déficit de poussée** : remède A″ trouvé et disséqué (20 nov. : ablation, sur-poussée, biais d'IMU ; C2 abandonné, `hsub=2` exclu, `gbt` = 1e-3) ; reste : fixer $s_b$ (test 100 µg cohérent, Q84), fusionner les patchs (`dtab`, `dumpcert`, `eu_ug`, `sbf_ug`), hacher le plan v1 (`scripts/2026-11-20/cycle1/reviewer/PLAN_CONFIRMATOIRE_A2P_v1.md`), puis le **confirmatoire** du 21 (Q81, Q85).
1. Énoncé de nouveauté (Açıkmeşe et al. 2011).
2. Relief du terrain ($h_{\min}$ au-dessus d'une sphère), altimètre sur ce relief.
3. Voie verticale : état d'échelle d'altimètre (Q74), aberrant +10σ.
4. Lander sourcé ou balayage de T/W ; temps de calcul embarqué ; butterfly ; cône à $t_f$ libre.
Retirés par le Reviewer : 1000 tirages, référence IPOPT.

## Recommandation et plan (à ajuster par Aug)

| Run | Travail |
|---|---|
| 19 (fait, cycle 1) | voie verticale, déficit de poussée (0/30), garde-fou, $\chi$ = 0,6, Q65 à la porte, Ridderhof lu |
| 19 (fait, cycle 2) | seuil sans remède, remèdes `dhat=1` / A′ / oracle, P25 avec $\hat\delta$, abstract v1.4 |
| 19 (fait, cycle 3) | A″ 30/30 à 2 % et 0,8 %, défauts corrigés, enveloppe bilatérale, rejeu $\varsigma$ des confirmatoires, certificat P25 de A″, abstract v1.5 |
| 20 (fait, cycle 1) | ablation (la borne donne la marge), sur-poussée 30/30, biais d'IMU (0/30 à 300 µg, expliqué par le prior du filtre), $m_j$ sous A″, C2 abandonné, plan v1, 4 papiers |
| 20 (fait, cycle 2) | IMU 100 µg cohérente (A, A″ 30/30), biais lié à la poussée (29/30 ; 300 µg : 4/20), code fusionné, plan v2 haché + amendement v2a, certificat sur 30 graines |
| 20 (fait, cycle 3) | test causal H10, `bframe` prototypé, strate de stress 30/30, P25 v3, abstract v1.7, checklist du 21 |
| 21 (fait, cycles 1–2) | confirmatoire : futilité, H1 rejetée, H2 confirmée ; diagnostic post hoc ; plan de vérification |
| 21 (ancien plan) | **confirmatoire** en suivant `scripts/2026-11-20/cycle3/reviewer/CHECKLIST_21.md` : plan v2 + amendement v2a (L2 390, P3 230, bras A 100 ; ≈ 3 h sur 2 cœurs), lancé depuis une copie de `CODE_CONFIRMATOIRE/` après `sha256sum -c` ; ensuite seulement : strate de stress exploratoire (≈ 60 graines, biais 100 µg lié à la poussée), plan haché à part |
| 21 (fait, cycle 3) | P3 (H1′ rejetée), test hors échantillon, vérifications (cause établie dans ces graines), `nurel` 40/40 en pré-pilote |
| 21 (fait, cycle 4) | pilote de `nurel` : 60/60, 0 filet (A″ 59/60, 7 filets) ; plan du confirmatoire v3 prêt (`scripts/2026-11-21/cycle4/reviewer/PLAN_CONFIRMATOIRE_A3P_v3.md`) |
| 22 (cycle 1, fait) | confirmatoire v3 lancé (fenêtre 4 h 15) ; gabarit haché ; T/W vérifié ; temps de calcul ; P25 v1 ; 3 papiers |
| 22 (cycles 2–3, fait) | **confirmatoire v3 : H1, H1′ acceptées, H2′ soutenue** ; `htrn=5` 59/60 ; pire temps 11,9 s ; P25 v3 ; abstract v2.0 ; figures `fig22_*` |
| 23 (cycle 1, fait) | T/W : nominaux 1000/400 N, MC de stress 19/20 et 4/10 ; Q99 tranchée ($a_{zc}$), `fbv` post hoc ; menou2022 ; clôture du v3 ; papier v0.1 |
| 23 (cycles 2–3, fait) | pilote pré-enregistré du filet corrigé : H3 acceptée (25/25 contre 13/25) ; condition (S) ; `fbv` nul à 400 N ; patch v4 ; abstract v2.1 |
| 24 (cycle 1, fait) | papier v0.4 (§1, §3, §4, §6, §10), tableau Q103 à deux critères, statut de C0 corrigé, Q104 documentée, nominal harmonisé, F2/F6/F7, 3 papiers |
| 24 (ancien plan) | partir du patch v4 ; écriture (§3, §8.6, §9 avec P7 et le lemme du filet) ; Q103 (critère) dans tous les tableaux ; Açıkmeşe 2011 si déposé ; option : sensibilité de `fbv` à $k_{\text{fb}}$ sur les 25 paires (exploratoire) |
| 23–24 | réserve, ou relief simplifié + état d'échelle d'altimètre (Q74) |
| 25 | §2 (orbites de Boone, ΔV, F1) et §5 ; retouches de la Veille (§1, références) ; passe de coupe vers la longueur IAC ; relecture du §4 navigation et de la preuve du lemme v2 ; abstract v2.3 avec Q103 |
| 24–25 (ancien plan) | écriture (ordre du Reviewer : §7, §2–4, §8.1–8.5, §1 en dernier), figure F2 (schéma), légende F1 |
| 26 | `BILAN.md` (plan : `scripts/2026-11-22/cycle2/reviewer/PLAN_BILAN_26.md`) |

Si une nuit tombe : sacrifier le relief en boucle fermée, jamais le déficit de poussée. À demander à Tomohiro / TUM : dispersion de poussée et plage de manette d'ENCORE (Q70, Q71, Q76). Pas de MPC + RL (`DECISION.md` §6). Convention : Clopper-Pearson unilatérale à 90 %.

## Notations ajoutées par la recherche quotidienne

Les notations de `docs/maree-saturne-modele-dynamique.md` font foi. Nouveaux symboles :

| Symbole | Signification | Introduit le |
|---|---|---|
| $t_c$ | instant de début du freinage (fin du vol balistique) | 2026-11-10 |
| $t_b$ | durée de la phase de freinage | 2026-11-10 |
| $t_{\text{lead}}$ | avance du début du freinage sur le périapse naturel ($t_c = t_p - t_{\text{lead}}$) | 2026-11-10 |
| $t_p$ | instant du périapse naturel de l'orbite | 2026-11-10 |
| $N_b$ | nombre d'intervalles de la phase de freinage | 2026-11-10 |
| $\bar z_k$ | $\ln m$ de la référence (itéré précédent), point de Taylor de la borne haute | 2026-11-10 |
| $z_{0,k}$ | profil de référence de Taylor du LCvx, borné par $\ln m_{\text{dry}}$ | 2026-11-10 |
| $\Delta$ | rayon de la trust region (SCvx) | 2026-11-10 |
| $\lambda$ | poids de la pénalité de virtual control | 2026-11-10 |
| $a_T = T/m$ | accélération de poussée | 2026-11-10 |
| $C$ | constante de Jacobi ($C = 2\Omega - v^2$, unités CR3BP) | 2026-11-10 |
| $\Omega$ | potentiel effectif du CR3BP | 2026-11-10 |
| $v_{\text{sol}}$ | vitesse synodique balistique au sol au pôle Sud | 2026-11-10 |
| $\Gamma$ | fonction de commutation du PMP ($\lVert p_v\rVert + \alpha p_z$) | 2026-11-10 |
| $p_r, p_v, p_z$ | adjoints (PMP) | 2026-11-10 |
| $s$, $\tau$ (à venir) | dilatation du temps et temps normalisé — **collision** : $s$ désigne déjà $\hat D\cdot\vec r$ dans la note, voir `QUESTIONS.md` Q2 | 2026-11-10 |
| $\Psi_k = m_k\sigma_k$ | débit « tenu » de la relaxation dans `zoh_holdT` (le code l'appelle `Gamma` ; $\Gamma$ est déjà la fonction de commutation) | 2026-11-11 |
| $\Phi$, $\Phi_k$ | STM de l'arc balistique complet, d'un segment $k$ | 2026-11-11 |
| $N_s$ | nombre de segments de l'arc balistique (pour la covariance) | 2026-11-11 |
| $P_0$ | covariance de l'état à l'apoapse | 2026-11-11 |
| $\sigma_{\delta v}$, $\sigma_{\delta r}$ | écarts-types de dispersion en vitesse et en position (indice obligatoire, distinct de la variable d'écart $\sigma_k$) | 2026-11-11 |
| $\rho$ | rapport réduction réelle / prédite du SCvx — **collision** avec $\rho_E$ (densité, note) ; voir `QUESTIONS.md` Q2 | 2026-11-11 |
| $\Delta V_{99}$ | $\Delta V$ de correction au 99e centile | 2026-11-11 |
| $\mathcal A$, $\mathcal A_\lambda$ | ensemble des états à $t_c$ que le freinage absorbe (ergols ≤ 274 kg) ; version en boucle fermée avec probabilité ≥ $\lambda$ | 2026-11-11 |
| $\Phi_{\mathcal N}^{-1}$ | quantile de la loi normale (distinct de la STM $\Phi$) | 2026-11-11 |
| $\sigma_1, \sigma_2, \sigma_3, \sigma_4$ | erreurs d'exécution de Gates : amplitude fixe / proportionnelle, pointage fixe / proportionnel (indices 1–4, distincts de $\sigma_k$) | 2026-11-11 |
| $t_f = t_c + t_b$ | instant d'arrivée au site | 2026-11-11 |
| $\Delta t_f$ | décalage de l'instant d'arrivée par rapport au nominal | 2026-11-11 |
| $\hat x$ | état estimé (navigation) | 2026-11-11 |
| $s$ (dans les journaux) | décalage de l'allumage — **collision** avec $s=\hat D\cdot\vec r$ de la note ; à renommer $\delta t_c$ dans le papier | 2026-11-11 |
| $g$ | gradient de l'ergol de freinage par rapport à $x(t_c)$ (multiplicateur dual) — distinct de $g_0$, $g_\oplus$ | 2026-11-11 |
| $\tau$ (journaux, cycle 5) | écart de $\Delta t_f$ à l'optimum nominal — **collision** avec le temps normalisé (Q2) | 2026-11-11 |
| $\delta$ | déficit relatif de poussée (poussée réelle = $(1-\delta)$ × commandée) | 2026-11-12 |
| $\bar\delta$ | déficit maximal à tolérer | 2026-11-12 |
| $\beta$, $\beta(t)$ | réserve de poussée du nominal : $\lVert T\rVert \le (1-\beta)T_{\max}$ | 2026-11-12 |
| $\tau$ (journal du 12) | instant de détection / re-résolution, compté depuis $t_c$ — **collision** avec le temps normalisé et le $\tau$ du cycle 5 du 11 ; à renommer $t_d$ dans le papier | 2026-11-12 |
| $J$, $J_{\text{past}}(\tau)$, $J_{\text{rem}}(\tau)$ | impulsion de freinage (N·s), totale, avant et après $\tau$ — **collision** avec le coût $J^*$ de C1 ; à renommer $I$ dans le papier | 2026-11-12 |
| $\bar\eta = J/(T_{\max}t_b)$ | fraction moyenne de poussée utilisée | 2026-11-12 |
| $\delta_{\text{imp}}(\tau)$, $\delta_{\max}(\tau)$ | déficit absorbable : borne nécessaire par impulsion, valeur vraie | 2026-11-12 |
| $N_t$ | nombre de tirs du freinage | 2026-11-12 |
| $m_{\text{tank}}$, $m_{s,j}$, $k$ | capacité d'un tampon, masse au début du tir $j$, pente du blow-down ($T_{\max} = T_0(1-k\,\Delta m/m_{\text{tank}})$) — **collision** : $k$ désigne aussi le facteur de marée (note) ; à renommer $\kappa_b$ dans le papier | 2026-11-12 |
| $\Delta c$ | durée minimale de coast imposée entre deux tirs | 2026-11-12 |
| $h_c$, $v_c$, $v_i$ | altitude et vitesse à la coupure moteur, vitesse d'impact après chute libre | 2026-11-12 |
| $\sigma_h$, $\sigma_v$ | écarts-types d'estimation de l'altitude et de la vitesse à la coupure | 2026-11-12 |
| $h_d$ | hauteur de divert (début du divert terminal) | 2026-11-13 |
| $k_c$ | instant (nœud) d'engagement sur un site | 2026-11-13 |
| $x_h$ | décalage latéral du lander au moment du relevé | 2026-11-13 |
| $\theta_t$ | inclinaison du vecteur poussée (= pointage du capteur lié au corps) ; écrit $\theta$ dans le journal du 13 — **collision** avec l'angle $\theta$ de la note | 2026-11-13 |
| $D_s$ | demi-distance entre deux sites candidats ; écrit $D$ dans le journal du 13 — **collision** avec $\vec D$ de la note | 2026-11-13 |
| $\varepsilon_{\text{risk}}$ | budget de risque d'une contrainte de chance ; écrit $\varepsilon$ dans les journaux — **collision** avec $\varepsilon$ de la note | 2026-11-13 |
| $\sigma_{\text{rel}}$ | erreur de position relative au site dans la carte lidar (distincte de l'erreur de navigation absolue) | 2026-11-13 |
| $\lambda_{\text{risk}}$ | prix d'un échec dans un coût pénalisé (distinct de $\lambda$ du virtual control) | 2026-11-13 |
| $K$ | nombre d'itérations SCvx avant troncature | 2026-11-13 |
| $\Phi_{\text{cov}}$ | rapport de couverture d'un relevé au nadir, $(D_s+\rho_{\text{ld}})/(\rho_{\max}\tan(\alpha/2))$ (distinct de la STM $\Phi$) | 2026-11-13 |
| $\Pi$ | nombre d'autorité $aD_s/\bar v^2$ (inspecter peut battre « garder deux sites » seulement si $\Pi > 2$) | 2026-11-13 |
| $\rho_{\max}$ | portée utile du lidar pour un danger de taille $d_h$ : $d_h\sin\gamma/(k_{px}\iota)$ | 2026-11-13 |
| $d_h$, $k_{px}$, $\iota$, $N_{px}$, $\gamma$, $\alpha$ | taille de danger, pixels requis pour le détecter, IFOV, pixels sur le côté de l'empreinte, angle de visée sur le sol, champ du capteur | 2026-11-13 |
| $\rho_{\text{ld}}$, $\bar v$, $a$, $h_R$, $p_h$ | rayon d'empreinte du lander, vitesse moyenne de descente, autorité latérale, dernière altitude où un site reste atteignable, prior « site dangereux » | 2026-11-13 |
| $h_p$ | altitude du périapse ciblé par la désorbitation, au-dessus du site | 2026-11-13 |
| $t_{f,0}$ | instant d'arrivée nominal de la chaîne séquentielle (le coût n'en dépend que par lui) | 2026-11-13 |
| $\tau$ (journal du 14) | déphasage de l'orbiteur relais par rapport au lander sur l'orbite de Boone (h) — **collision** avec le temps normalisé et les $\tau$ des 11–12 ; à renommer $\delta t_o$ dans le papier | 2026-11-14 |
| $\Lambda_0$, $\Lambda_i$ | matrice d'information de l'état à l'apoapse et à l'allumage | 2026-11-14 |
| $H_k$, $R$ (journal du 14) | jacobienne et covariance du bruit de mesure au nœud $k$ — **collision** : $R$ est aussi le rayon d'Encelade ; à renommer $R_y$ dans le papier | 2026-11-14 |
| $c$, $s$ (journal du 14) | direction de la contrainte de chance sur la covariance et sa borne — **collision** avec $s$ de la note ; local au journal | 2026-11-14 |
| $q = R_E + h_p$ | rayon du périapse ciblé (profil de chute) | 2026-11-14 |
| $\sigma_{h_p}$ | écart-type de l'altitude du périapse balistique prédite à l'allumage | 2026-11-14 |
| $h_{\text{TRN}}$ | altitude à laquelle la TRN atteint le niveau de connaissance du scénario A | 2026-11-14 |
| $\Delta_j$, $\Delta_0$, $\kappa$ | trust region de la replanification $j$, valeur plancher, gain sur l'innovation — **collision** : $\kappa$ est aussi une constante de Newton chez Frey et al. ; $\Delta$ est déjà le rayon de trust region (cohérent) | 2026-11-14 |
| $\bar x_j$ | référence propagée à la replanification $j$ (distincte de $\hat x_j$, l'estimé) | 2026-11-14 |
| $r_x$ | rayon de saut d'état sous lequel la RTI reste stable (Frey et al. 2024, Th. 6) | 2026-11-14 |
| $v_{\max}$ | vitesse d'impact admissible (jambes) | 2026-11-14 |
| $H^*$ | hauteur de coupure maximale à vitesse d'impact $v_{\max}$ : $(v_{\max}^2 - v_c^2)/(2g)$ | 2026-11-14 |
| $h_{\text{alt}}$ | altitude à partir de laquelle l'altimètre fournit des mesures | 2026-11-15 |
| $\sigma_{\text{carte}}$ | écart-type du biais de la carte de référence de la TRN (biais corrélé, distinct du bruit de mesure TRN) | 2026-11-15 |
| $\mathcal S$ | région de perturbation de Buerger & Cannon 2025 (équivalent de notre trust region) ; local au journal du 15 | 2026-11-15 |
| $\mu_j$ | marge d'accélération de poussée libérée au nœud $j$ par rapport au plan de référence : $(\beta_{j-4}-\beta_j)\rho$ avec la réserve décroissante | 2026-11-15 |
| $w_r$, $w_v$ (alias $B_r$, $B_v$) | demi-largeurs de la porte en boîte (30 m, 0,5 m/s) | 2026-11-15 |
| $w_g$ | poids de la pénalité ℓ1 sur l'écart à la porte (relatif à $\lambda$) | 2026-11-15 |
| $k_p$ | gain de rappel horizontal de la loi verticale sous la porte ($k_p$ = 0 : atterrir où l'on est) | 2026-11-15 |
| $\gamma_T$ | facteur de correction de gravité (Grönwall) dans le lemme de faisabilité | 2026-11-15 |
| $e_N^r$, $\tilde w_r$ | écart terminal de la référence dans la boîte, demi-largeur effective $w_r - \lVert e_N^r\rVert$ | 2026-11-15 |
| $q_j$ | quantile de la statistique du saut d'estimé au nœud $j$ (contrainte de chance sur la faisabilité) | 2026-11-15 |
| $F_j(r)$ | probabilité que le lemme garantisse le nœud $j$ quand on libère la réserve $r$ | 2026-11-16 |
| $r_j = \beta_{j'} - \beta_j$ | libération de réserve au nœud $j$ | 2026-11-16 |
| $B_0$ | budget total de réserve de l'allocation à budget fixe | 2026-11-16 |
| $\lambda_B$ | multiplicateur de la contrainte de budget (écrit $\lambda$ dans le rapport du Théoricien du 16 — **collision** avec $\lambda$ du virtual control) | 2026-11-16 |
| $\beta^\star$ | profil de réserve obtenu par l'allocation log-concave à budget fixe | 2026-11-16 |
| $N_0$ | T/W (rapport poussée/poids à la gravité d'Encelade) dans la borne 1-D $\beta(h)=(1-1/N_0)\Delta h/h$ | 2026-11-16 |
| $\Delta h$ | décalage d'altitude révélé par une correction de navigation | 2026-11-16 |
| $b$, $b_h$, $b_z$ | biais de carte tiré par graine (horizontal, vertical) | 2026-11-16 |
| $e_z$, $e_{v_z}$ | erreur verticale d'estimation (position, vitesse) à la porte | 2026-11-16 |
| $h_{\min}$ | hauteur vraie minimale pendant le freinage | 2026-11-16 |
| $b_c$, $\hat b_c$ | biais de carte vrai (3 composantes, repère du site ; `BMAP` dans le code) et son estimée par l'EKF à 12 états (distinct de $b$ du cycle 1 : même objet, notation à unifier en $b_c$ dans le papier) | 2026-11-16 |
| $\sigma_{b_h}$, $\sigma_{b_z}$ | écarts-types estimés du biais de carte, horizontal et vertical | 2026-11-16 |
| $q_c$ | densité spectrale de la marche aléatoire du biais de carte (m²/s) | 2026-11-16 |
| $r_c$ | centre d'Encelade dans le repère du site (condition de périapse du ciblage) | 2026-11-17 |
| $\bar a_k$ | accélération de poussée maximale au nœud $k$, $T_{\max}e^{-\bar z_k}$ (remplace $\rho_k$ du lemme : collision avec $\rho$ du SCvx) | 2026-11-17 |
| $T_j$ | horizon restant $t_N - t_j$ dans le lemme (écrit $T$ dans `lemme_P25_v2.md` — **collision** avec la poussée $T$) | 2026-11-17 |
| $\gamma_T$ (redéfini) | $e^{2\chi_T}-1$, constante de Grönwall du lemme v2 | 2026-11-17 |
| $\omega_G$, $\chi_T$ | borne du gradient de gravité ($\omega_G^2 = 2GM/R^3 + 3n^2$) ; $\chi_T = \omega_G^2T_j^2 + 2nT_j$ | 2026-11-17 |
| $\delta x_j$ (proposé) | saut d'estimé à la replanification $j$ (écrit $\delta$ dans le lemme v2 — **collision** avec le déficit de poussée $\delta$ du 12) | 2026-11-17 |
| $D_k$, $\delta^{\text{eff}}$ | défaut de la référence au nœud $k$ (H2 violée) ; saut effectif $\delta + \sum_k\Phi(t_j,t_{k+1})D_k$ | 2026-11-17 |
| $m_j(\delta)$, $g_j(\delta)$ | certificat exact de faisabilité (programme convexe) ; borne fermée correspondante | 2026-11-17 |
| $\tilde w_v$ | demi-largeur effective de la boîte en vitesse | 2026-11-17 |
| $\Phi_j$, $L_j$, $\xi$, $\alpha_i$, $\tilde y_i$, $K_i$, $S_i$, $\Sigma_j$ | locaux au lemme v2 (STM et opérateur de correction réduits, état et accélérations réduits, innovations EKF, gains, covariances d'innovation, covariance du saut) ; $S_i$ distinct de $S_x$ | 2026-11-17 |
| $\mathcal E_j$, $\mathcal C_j$ | sous-problème $\mathcal P_j$ du code résolu avec $\nu \equiv 0$ (indicateur de faisabilité) ; certificat de faisabilité | 2026-11-17 |
| $\tau_k$ | $t_N - t_{k+1}$, temps restant après l'intervalle $k$ (Prop. 6 ; **collision** avec les $\tau$ des journaux des 11–14) | 2026-11-17 |
| $\lambda$ (aimmap, proposé) | poids du biais estimé dans le point visé $\hat r + \lambda\hat b_c = 0$ — **collision** avec $\lambda$ du virtual control : à renommer $\lambda_b$ | 2026-11-17 |
| $d$ | marge d'arrêt vertical du filet, $v_z^2/(2(a_{\max}-g))$ | 2026-11-17 |
| $F_g(\tau)$ | sensibilité corrigée de la gravité pour le poids de $\nu$ : $w_g((S_{x,v}/S_{x,r})\sinh(\omega_G\tau)/\omega_G+\cosh(\omega_G\tau))$ | 2026-11-17 |
| $c$, $\lambda_k$ | facteur de sécurité et poids de $\nu$ par intervalle, $\lambda_k=\lambda\max(1,c\,w_g(\tau_kS_{x,v}/S_{x,r}+1))$ (`nuc`) — **collision** : $c$ désigne aussi la vitesse d'éjection chez Mahajan & Condon | 2026-11-17 |
| $\eta$ | demande de poussée de la loi de Klumpp en fraction de $(1-\beta)T_{\max}$ ; seuil d'allumage $\eta \ge 0{,}88$ (distinct de $\bar\eta$ du 12) | 2026-11-18 |
| $\eta_{\text{sat}}$, $\eta_f$, $\theta_f$ | seuil de saturation de la manette (code : `p63thr` = 0,78), fraction de poussée cible au terminus, inclinaison de la poussée cible | 2026-11-18 |
| $n_{\text{eff}}$ | T/W effectif $(1-\beta)T_{\max}/(mg)$ (≈ 1,43–1,53) | 2026-11-18 |
| $t_{\text{rec}}$ | avance de la reprise de la manette sur la porte | 2026-11-18 |
| $J_{\text{cvx}}(t_f;\beta)$, $J^\star_{\text{cvx}}(\beta)$, $J_K$ | ergols convexes minimaux pour une arrivée à $t_f$, leur minimum sur $t_f$, ergols de la loi de Klumpp — **collision** avec $J$ (impulsion, 12 nov.) : à renommer $m_{\text{p}}$ dans le papier | 2026-11-18 |
| $\delta t_{\text{ign}}$ | décalage d'allumage le long de l'arc balistique (`s` dans les scripts) | 2026-11-18 |
| $d$ | écart apparié d'ergols K − A — **collision** avec la marge d'arrêt $d$ du 17 : local au journal du 18 | 2026-11-18 |
| $\mathcal K$ | ensemble des états d'allumage d'où le freinage convexe à $t_f$ libre reste faisable (ergols ≤ budget) | 2026-11-18 |
| $\chi$ | fraction de poussée minimale $T_{\min}/T_{\max}$ (code `tmin`) — **collision** possible avec $\chi_T$ du lemme (17 nov.) | 2026-11-18 |
| $\underline a_k$ | borne basse d'accélération de poussée au nœud $k$ | 2026-11-18 |
| $\varsigma_k$ | écart de relaxation $(\sigma_k - \lVert u_k\rVert)/(T_{\max}e^{-z_k})$ (code `relax_gap`, écrit $\epsilon_k$ par l'Ingénieur) | 2026-11-18 |
| $y_k$, $\pi_k$ | multiplicateur de la contrainte de dynamique $k$ ; primer discret normalisé (> 1 pleine poussée, < 1 borne basse) | 2026-11-18 |
| $\dot m_{\max}$, $M_0^\star(t_f)$, $t_f^{\rm deg}$ | débit à pleine poussée ; ergols optimaux à $T_{\min}$ = 0 ; premier horizon où le sous-problème dégénère | 2026-11-18 |
| $\rho_1$, $\rho_2$ | bornes de poussée d'Açıkmeşe & Ploen, en citation seulement — **collision** avec $\rho$ du SCvx et $\rho_E$ | 2026-11-18 |
| $\delta_T$ | déficit relatif de poussée non modélisé (option `dthr`), même objet que $\delta$ du 12 nov. ; distinct du saut $\delta x_j$ de P25 | 2026-11-19 |
| $\hat\delta$ | estimé du déficit de poussée par l'accéléromètre | 2026-11-19 |
| $\delta_{\max}$ (19 nov.) | déficit tolérable sans compensation, $(\beta_\ell-\bar\beta_\ell)/(1-\bar\beta_\ell)$ ($\ell$ : dernier nœud non saturé, $\bar\beta_\ell$ : moyenne pondérée par $\bar a$) — **collision** avec $\delta_{\max}(\tau)$ du 12 nov. | 2026-11-19 |
| $b_a$, $\eta_a$ | biais fixe et facteur d'échelle de l'altimètre (vrais, non modélisés par l'EKF) | 2026-11-19 |
| $\mathcal K_G$ | ensemble des allumages faisables avec la porte haute de Klumpp dans la référence convexe | 2026-11-19 |
| $\bar s$ | majorant local du bord de $\mathcal K_G$ par certificat de Phase I | 2026-11-19 |
| $m_{\text{term}}$ | ergols de la phase terminale sous la porte (4,34 kg au nominal) | 2026-11-19 |
| $\delta_R(t)$, $\varepsilon_{\text{sat}}$ | marge de manette et probabilité de saturation de Ridderhof (leurs $\delta$ et $\beta$), en citation seulement | 2026-11-19 |
| A′, A″ | configurations avec $\hat\delta$ : borne $(1-\beta_j)(1-\hat\delta)T_{\max}$ ; borne $\min(1-\beta_j, 1-\hat\delta)T_{\max}$, avec commande compensée $u/(1-\hat\delta)$ | 2026-11-19 |
| $e_u$ | biais vrai d'accéléromètre le long de la poussée réelle, en µg (option `eu_ug`) | 2026-11-20 |
| $s_b$ | écart-type a priori du biais d'accéléromètre dans l'EKF (et du biais vrai tiré par graine) ; 3e-4 m/s² ≈ 31 µg par défaut (option `sbf_ug` pour le filtre seul) | 2026-11-20 |
| $e_\parallel$, $\hat e_\parallel$ | composante du biais d'accéléromètre le long de la poussée, son estimé par l'EKF | 2026-11-20 |
| $c'$, $c''$ | autorité planifiée sous A′ et A″ (proposition M) — **collision** avec $c$ (contrainte de chance, 14 nov. ; facteur de sécurité, 17 nov.) : locaux | 2026-11-20 |
| $\mu_T$, $\eta_c$ | marge relative de durée de vol ; sensibilité de la durée minimale à l'autorité (écrit $\eta$ par le Théoricien — **collision** avec $\eta$ de Klumpp, renommé) | 2026-11-20 |
| $T^\star(c)$ | durée de vol minimale à autorité $c$ — **collision** avec la poussée $T$ : local au journal du 20 | 2026-11-20 |
| `dmf`, `dtab`, `dumpcert`, `hsub=2`, `gbt`, `dhs`, `dhat=4` | débit ∝ poussée réelle ; $\delta$ par graine lu dans un CSV ; export des données du certificat ; plancher aux sous-nœuds même sous la surface ; seuil du repli (b) ; seuil de saut de $\hat\delta$ qui déclenche le SCvx ; C2 | 2026-11-20 |
| $\sigma_b^{\text{post}}$, $\sigma_\parallel$, $k$ | écart-type a posteriori du biais dans l'EKF ; sa composante le long de la poussée ; multiplicateur de la borne de consistance (lemme 0′ v2) — **collision** de $k$ avec le facteur de marée et la pente du blow-down | 2026-11-20 |
| (H8), (H9), (H10) | hypothèses du lemme 0′ v2 : prior couvrant le biais ; transitoire $e_\parallel\tau\lesssim w_v$ ; biais représentable dans le modèle d'état | 2026-11-20 |
| $\tau$ (20 nov.) | constante de temps d'apprentissage du biais par l'EKF (≈ 280 s, supposé) — **collision** avec les autres $\tau$ : local | 2026-11-20 |
| $R_B$, $\hat b_T$ | repère de la poussée commandée (option `bframe`) ; biais estimé exprimé dans ce repère | 2026-11-20 |
| $\theta(t)$, $b_a^\perp$, $\pi_{\text{rep}}$ | rotation de l'axe de poussée depuis le nœud 8 ; part du biais vrai non représentable par l'EKF ; projection du biais vrai sur le modèle — **collision** de $\theta$ avec l'angle de la note et $\theta_t$ : local | 2026-11-20 |
| NEES6 | test de cohérence sur position-vitesse seulement (le NEES9 du code est faux sous $e_u$) | 2026-11-20 |
| $\beta_{\text{eff}}$, $\tilde r_j$ | réserve effective $\max(\beta_j,\hat\delta_j)$ ; libération effective certifiée par P25 | 2026-11-19 |
| $\hat\delta_0$, $\hat\delta^{\text{pl}}_j$, $\Delta\hat\delta_j$, $\delta_{\text{prior}}$ | initialisation de l'estimé ; valeur gelée dans le plan $j$ ; saut de l'estimé entre deux plans ; borne a priori (proposition C) | 2026-11-19 |
| $\sigma_\varepsilon$, $e_u$, $g_k$ | écart-type de $\delta-\hat\delta$ ; biais d'accéléromètre résiduel projeté sur la poussée ; gain du filtre de $\hat\delta$ | 2026-11-19 |
| `dhat=3`, `dhf=rls`, `gb`, `hsub` | options de code : A″ ; filtre de $\hat\delta$ aux moindres carrés récursifs ; repli (b) conditionné ; plancher d'altitude en sous-nœuds | 2026-11-19 |
| $w_k$ | poids du filtre RLS, $(\lVert u_k\rVert/u_{\max})^2$ | 2026-11-19 |
| C1, C2 | proposition C : réallocation de $\beta^\star$ à budget accru ; réserve « actionneur » $\delta_{\text{prior}}$ ajoutée à la réserve de navigation | 2026-11-19 |
| $k_f$, $\underline p_{90}$ | nombre d'échecs du critère principal ; borne CP unilatérale à 90 % (amendement v2c) | 2026-11-21 |
| $b_s$, $b_v$, $b_{v,\parallel}$ | biais d'accéléromètre fixe dans le site ; fixe dans le repère de la poussée ; sa composante axiale (lemme 0″) | 2026-11-21 |
| $R_B(t)$, $\varepsilon_a(t)$ | rotation de la poussée ; erreur d'accélération totale vue par la navigation, $b_s+R_Bb_v$ | 2026-11-21 |
| $s_{az}$ | facteur d'échelle de l'accéléromètre sur l'axe de poussée (colinéaire à $\delta$ dans le canal poussée) | 2026-11-21 |
| $\sigma_{\hat\delta}(j)$ | incertitude de $\hat\delta$ au nœud $j$, $\approx\sigma(b_\parallel)/\lVert u\rVert$ (option `ksig`) | 2026-11-21 |
| $U_j$, $\sigma_{\delta,0}$, $N_r$ | borne supérieure de confiance courante de $\delta$ (A‴) ; prior moteur sur $\delta$ ; nombre de replanifications (k de Bonferroni) — $\varepsilon$ ici est le risque de A‴, distinct de $\varepsilon$ de la note | 2026-11-21 |
| $s_r(k)$ | réserve laissée au nœud $k$ par le plan de recouvrement déclenché au nœud $j_r$ (condition (C) de `nurel`) | 2026-11-21 |
| `nurel` | libère la réserve $\beta_j$ pour la replanification en cours si $\nu>$ seuil | 2026-11-21 |
| `bframe=2`, `bframe=4`, `sbv_ug`, `qbv`, `diag`, `ksig` | filtres à 6 et 4 états de biais ; prior et marche aléatoire de $b_v$ ; instrumentation ; réserve sur $\hat\delta$ | 2026-11-21 |
| $f_j(k)$, $f^{\text{A″}}_j$ | fraction de $T_{\max}$ autorisée au nœud $k$ par le plan $j$ ; borne A″ $\min(1-\beta_j,1-\hat\delta_j)$ | 2026-11-22 |
| $\mathcal R$, $j^+$, $W_r$, $\Delta t_r$ | nœuds de replanification, replanification suivante, fenêtre $[j_r,j_r^+)$ de `nurel` local, intervalle entre replanifications (180 s) | 2026-11-22 |
| $\bar\nu$ | seuil de `nurel` ($10^{-3}$) | 2026-11-22 |
| $k_\varepsilon$ | quantile de la borne produit d'A‴ (remplace $k$, collision avec le facteur de marée) | 2026-11-22 |
| $\tilde\beta_j$, $w_s$, (Hδ⁺) | réserve rendue par la règle de retour de NG ; poids de la pénalité de NS ; hypothèse de la prop. N | 2026-11-22 |
| NG, NL, NS | `nurel` global (code actuel), local, local doux | 2026-11-22 |
| $h_{\text{TRN}}$, $\sigma_{\text{TRN}}(h)$ | altitude de début de TRN (`htrn`) ; bruit de TRN $\max(20\text{ m},0{,}005\,h)$ | 2026-11-22 |
| $L$ | latence de calcul d'une replanification | 2026-11-22 |
| (Hλ′), $\Xi_j$, $y_j^\star$ | hypothèse de pénalité exacte révisée ; domaine borné où elle porte ; multiplicateur optimal du sous-problème sans $\nu$ (distinct de l'innovation $\tilde y_i$) | 2026-11-22 |
| BP | variante « borne produit » (ancien « A‴ » de `LEMME_A3P.md` ; A‴ désigne désormais A″ + `nurel`) | 2026-11-22 |
| $k_f$, $\underline p_{90}$ | nombre d'échecs ; borne de Clopper-Pearson unilatérale à 90 % (déjà dans le journal du 21) | 2026-11-22 |
| $a_{zc}$ | plafond de la décélération verticale nette du filet (0,04 m/s², `mc_final_vert2.py` l. 223) | 2026-11-23 |
| $a_{\text{net}}$ | décélération verticale disponible dans le filet, $\min(a_{zc},T_{\max}/m-g)$ | 2026-11-23 |
| $v_{\text{td}}$, $v^\star(h)$ | vitesse verticale de contact admissible (1,5 m/s) ; vitesse verticale maximale rattrapable par le filet depuis $h$ | 2026-11-23 |
| $v_{dz}(h)$, $k_v$ | consigne de descente et gain de vitesse du filet (0,3 s⁻¹) | 2026-11-23 |
| $a_{\text{req}}$, `fbv`, `fbvk`, `fbv0`, `fbvh` | décélération requise pour s'arrêter avant $h_s$ ; filet « arrêt vertical d'abord » (plafond $\max(a_{zc},k\,a_{\text{req}})$) et ses paramètres ($k$ = 1,5, $v_0$ = 1 m/s, $h_s$ = 20 m) | 2026-11-23 |
| $\beta_{\text{nav}}$, $\beta_\delta$ | parts de la réserve pour une erreur d'altitude ($\propto1/N_0$) et pour un déficit de poussée ($=\delta$) | 2026-11-23 |
| `tmax`, `tb`, `tlead` | options du patch T/W : poussée max (N), durée de freinage $t_b$, avance d'allumage $t_{\text{lead}}$ (s) | 2026-11-23 |
| $a_p$, $h_{38}$, $v_{38}$, $h_g$ | décélération nette planifiée sur l'arc final ; altitude et vitesse verticale au nœud 38 ; altitude de la porte (50 m) | 2026-11-23 |
| $w$, $h_{\text{fb}}$, $k_{\text{fb}}$, $v_{\text{fb}}$ | vitesse de descente $-v_z$ ; altitude visée par `fbv` (20 m, option `fbvh`), facteur (1,5, `fbvk`), vitesse visée (1 m/s, `fbv0`) — remplacent $h_s$, $k$, $v_0$ de la ligne `fbv` ci-dessus | 2026-11-23 |
| $a_{\text{phys}}$, $\bar a$ | décélération verticale nette physiquement disponible ($T_{\max}/m-g$) ; décélération nette maximale d'une loi | 2026-11-23 |
| $h_s$ (cycle 3) | altitude d'arrêt complet à plafond fixe, $h_0-w_0^2/(2a_{\text{net}})$ — **collision** avec $h_s$ = 20 m : à noter $h_{\text{stop}}$ dans le papier | 2026-11-23 |
| $a_h$, $k_{\text{pos}}$, $\hat r_h$, $h_{\text{hov}}$, $e_{v_z}$, $\delta^+$ | autorité horizontale restante $\sqrt{u_{\max}^2-(g+a)^2}$ ; gain de reciblage du filet (0,01 s⁻¹) ; distance estimée au site ; altitude du stationnaire ; erreur d'estime de $v_z$ ; $\max(\delta,0)$ | 2026-11-23 |
| H3, $b$, $c$ | hypothèse du pilote du filet ; paires discordantes « `fbv` seul » et « A″ seul » (McNemar) | 2026-11-23 |
| $f_j$ | fraction de $T_{\max}$ utilisée par le plan de la replanification $j$ : $\min(1-\beta_j,1-\hat\delta_j)$ sous A″ (§6, papier v0.4) | 2026-11-24 |
| $\eta_j$ | marge d'accélération de poussée gagnée par la replanification $j$ sur sa référence (Prop. 1) — **collision** avec $\bar\eta$ (fraction moyenne de poussée, 12 nov.) ; le papier n'utilise que $\eta_j$ | 2026-11-24 |
| $\varphi$, $\varphi_r$ | fraction de l'autorité utilisée par la référence sur les nœuds restants (hypothèse (H3) généralisée) ; après libération | 2026-11-24 |
| $j'$, $j^+$ | replanification précédente, suivante | 2026-11-24 |
| $w_{\text{td}}$ | vitesse de descente au contact ($w=-v_z$) dans la borne d'arrêt $w_{\text{td}}^2=w_0^2-2a\,h_0$ | 2026-11-24 |
| $\bar\nu$ | seuil de libération sur le virtual control ($10^{-3}$) ; zone muette $10^{-6}\le\lVert\nu\rVert_\infty\le\bar\nu$ | 2026-11-24 |
