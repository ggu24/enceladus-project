# BILAN.md — blocs du Reviewer (26 nov. 2026, cycle 1)

Blocs prêts à coller dans `docs/recherche/BILAN.md`. Plan suivi : `scripts/2026-11-22/cycle2/reviewer/PLAN_BILAN_26.md` (sections 1, 5, 6, 7, 9) et `scripts/2026-11-24/cycle1/reviewer/PLAN_BILAN26.md` (solide / fragile, méthode, décisions).

Sigles : MC (Monte Carlo), CP (borne de Clopper–Pearson unilatérale à 90 %), EKF (filtre de Kalman étendu), SCvx (Successive Convexification), TRN (Terrain-Relative Navigation), IMU (centrale inertielle), T/W (rapport poussée/poids à la gravité d'Encelade), NRHO (Near-Rectilinear Halo Orbit), IAC (International Astronautical Congress), JGCD (Journal of Guidance, Control, and Dynamics), IAF (International Astronautical Federation).

Chaînes : A (configuration du 17–18 nov.), A″ (A + estimée de déficit $\hat\delta$ dans la borne $\min(1-\beta_j,1-\hat\delta)T_{\max}$ et dans la commande), A‴ (A″ + `nurel` : la réserve $\beta_j$ d'une replanification est libérée quand $\nu>10^{-3}$). Les noms de campagnes C0–C3 suivent `journal/2026-11-24.md`.

Étiquettes : [PUBLIABLE] (pré-enregistré ou descriptif, recalculé depuis les jsonl, portée écrite) ; [À CONSOLIDER] (mesuré, mais post hoc, petit n, graines vues, ou théorie non relue) ; [EXPLORATOIRE] (indicatif). **Rien de ce qui repose sur un abstract seul n'est [PUBLIABLE].**

---

## 1. En une page

**Problème traité.** `CONSIGNES.md` n'a jamais reçu de « problème choisi » ; depuis le 17 nov., les nuits travaillent sur le **n° 1 de `DECISION.md`, pris par défaut** : un papier d'application. Il porte sur une chaîne de guidage convexe séquentiel (SCvx, 3-DoF, repère du site) qui mène un lander représentatif d'ENCORE (3 t, 500 N, Isp 370 s, T/W 1,47) des orbites halo/NRHO de Boone et al. au sol du pôle Sud d'Encelade. La vérité est le CR3BP Saturne–Encelade. Un EKF à 12 états est dans la boucle et les MC sont pré-enregistrés. Une sous-section théorique (P25) traite la réserve de poussée et le déficit de poussée estimé en ligne.

**Les trois résultats principaux.**

1. **La chaîne pose, avec une fiabilité démontrée au site cartographié.** Le dernier confirmatoire pré-enregistré (C2, chaîne A‴, biais d'IMU de 100 µg fixe dans le repère de navigation, déficit de poussée stratifié sur $[-2,+2]$ %) donne **L2 390/390 (CP 99,41 %)** et **P3 230/230 (CP 99,00 %)**. Ce critère compte un atterrissage à moins de 100 m du site **tel que la carte le place**. **Au site vrai, la meilleure borne est 93,1 % (370/390)**, et les manques sont associés à l'erreur de biais de carte. [PUBLIABLE sous portée : 3-DoF, IMU de type plateforme stabilisée, masse connue, sol lisse, TRN dès 30 km, latence non simulée] — `journal/2026-11-22.md` l. 12, 266 ; `journal/2026-11-24.md` l. 40–58.
2. **Un déficit de poussée de moins de 1 % consomme silencieusement la réserve, et le compenser se mesure.** Sans compensation, le seuil à 50 % d'échec se situe vers 0,55–0,7 % de déficit. Avec l'estimée $\hat\delta$ (chaîne A″), les échecs passent de 32 à 3 sur 100 paires (C1, $p=1{,}5\cdot10^{-8}$), mais le confirmatoire de fiabilité de A″ s'arrête pour futilité (99/102, CP 93,6 %), et cette campagne négative est rapportée en entier. La règle `nurel` (A‴) fait ensuite passer les échecs de 7 à 0 sur 200 paires ($p$ = 0,0078), sans coût mesurable en ergols. [PUBLIABLE pour H2 et H2′ ; le seuil est À CONSOLIDER : deux points sur des graines différentes] — journaux du 19, 21 et 22.
3. **Le maillon faible n'est plus le convexe mais le filet écrit à la main en dessous.** Le filet du nœud 38 n'utilise qu'environ 60 % de l'autorité verticale. Le filet corrigé `fbv` rattrape 25/25 filets contre 13/25 (C3, $p=2{,}4\cdot10^{-4}$), mais il est testé sur A″ seulement, avec des paramètres choisis sur des graines vues. [À CONSOLIDER] — `journal/2026-11-23.md` l. 10, 15, 229.

**Les trois questions ouvertes les plus importantes.**

1. **La nouveauté.** La règle « libérer la réserve » et le lemme P25 sont-ils déjà dans Açıkmeşe, Carson & Bayard 2011 (IJRNC) ou dans la thèse de Carson 2008 ? Ni l'un ni l'autre n'a été lu (403 à chaque essai). Tant qu'ils ne sont pas lus, aucune revendication de nouveauté sur P25 n'est défendable. (Q72)
2. **La portée IMU.** Avec un biais strapdown qui suit l'axe de poussée (le cas réaliste d'un lander moderne), on obtient 4/20 en exploratoire à 300 µg. Le 99 % ne vaut que pour une IMU de type plateforme stabilisée. Il faut savoir quelle IMU et quel moteur ENCORE emporterait (Q90, Q92).
3. **Le critère et le véhicule.** Quel critère le papier met-il en avant : site cartographié (99 %) ou site vrai (≈ 93 %) (Q103, décision d'Aug) ? Et quel lander : le 3 t propulsé jusqu'au sol, sans source publique, ou le lander L4 d'environ 800 kg en chute libre finale (Q109) ?

---

## 5. Ce qui a été faux

Il y a deux sources : les prévisions écrites (souvent hachées) avant les tirages, et les chiffres ou affirmations corrigés après coup. Le tableau est trié par gravité pour le papier. « J » renvoie au journal du jour.

### 5.1 Chiffres et affirmations corrigés

| # | Ce qui était écrit | Ce qui est vrai | Trouvé par / où | Gravité pour le papier |
|---|---|---|---|---|
| 1 | C0 « pré-enregistré » au même standard que C1–C3 (papier v0.3 §7.1) | Plan jamais haché, code haché à 02:56 après le 1er tirage (02:26), graines 440–499 déjà tirées en filet forcé. 350/350 reste exact, mais C0 est « planifié, non haché » | Reviewer, J24 l. 11, 60–66 ; `STATUT_PREREG_C0.md` | **haute** : affirmation fausse dans notre propre texte |
| 2 | « 99 % de fiabilité » sans préciser le site | 99 % au site **cartographié** ; au site vrai, 93,1 % au mieux | J24 l. 40–58 (Q103) | **haute** : risque de survente dans l'abstract |
| 3 | « Le convexe consomme 23,6 kg de moins que Klumpp » (abstract v2.0) | À armes égales, K − convexe = 21,8 kg, **entièrement dû au calage** de la loi de Klumpp ; la « forme de loi » n'est pas mesurable | J19 l. 14 ; papier v0.4 §8.2 | haute : retiré de l'abstract v2.2, à garder retiré |
| 4 | « 98/100 » (14 nov., erreur de navigation prescrite) | Avec un vrai EKF : 100 % seulement avec de bons capteurs (5 s, altimètre dès l'allumage), 50–79 % sinon | J15 l. 8, 150 | moyenne (historique, pas dans le papier) |
| 5 | « Relaxation exacte sur les commandes exécutées » (18 nov.) | Fausse en général : 2 plans sur 660 auraient été exécutés inexacts, dont un à $T_{\min}=0$ ; le garde-fou les rattrape | J19 l. 12 | moyenne : d'où le garde-fou du §3.4 |
| 6 | Seuil de déficit sans remède « 0,82 % », puis « 0,6–0,75 % » (ROADMAP l. 60) | ≈ 0,55–0,7 % (recalculé depuis les jsonl, deux points sur des graines différentes) | J19 l. 267 ; J22 l. 89 | moyenne : **ROADMAP l. 60 porte encore 0,6–0,75 %** |
| 7 | A″ sur les graines neuves de `nurel` : 97/100 | 98/100 (39/40 + 59/60) | Erratum J22 l. 90 | faible : conclusion inchangée |
| 8 | Risque « réserve consommée avant la TRN » (lemme 0″, chiffres « before TRN ») | Notre configuration a `htrn=30` (TRN dès le nœud 4) : le scénario n'existe pas dans la configuration testée et les chiffres du lemme 0″ reposent sur une TRN plus tardive | Expérimentateur, J21 l. 283 ; Q95 | moyenne : portée « TRN dès 30 km » à écrire partout |
| 9 | Titre de la figure F3 (`fig_confirmatoire.py`) | Figé à 350 tirages, 190–419 : faux | J22 l. 92 | faible, mais visible |
| 10 | Ergols « toutes paires » des filets | Artefact : relevés au déclenchement du filet (R11) | J22 l. 49 | faible |
| 11 | « 8–9 m/s à la porte » | Champs des filets calculés au nœud 38 : ce n'était pas un raté de porte mesuré | J21 l. 137 | faible |
| 12 | Nominal L2 215,37 kg, puis 217,3 kg | 216,8 kg (216,774) ; 217,3 kg venait d'une grille du 11 nov. avec un autre code | J17 l. 54 ; J24 l. 13 | faible |
| 13 | Nominal P3 du 16 « autre branche de désorbitation » (28,7 m/s) | Newton arrêté sans alerte, périapse manqué de 1,6 km ; corrigé par homotopie (6,417 m/s) | J16 l. 22, 197 | moyenne : contrôle de convergence à garder |
| 14 | « La poussée vraie n'est jamais au-dessus de $T_{\max}$ » | Dépasse de ≤ 0,08 % sur 13–15 nœuds (bruit de $\hat\delta$) | J20 l. 74 | faible |
| 15 | NEES9 médian 240–270 | Défaut de comptabilité ; NEES6 = 32 (E3), 8,8 (E4) | J20 l. 89 | faible |
| 16 | « 86 % du temps en canonicalisation » ; « latences ≤ 0,95 s » | Banc synthétique sans discrétisation : CLARABEL ≈ 4 %, discrétisation 68 % ; 0,95 s était un maximum de médianes, le pire appel vaut 11,9 s | J22 l. 167, 238 | moyenne : §9 « Computation » |
| 17 | Forme « boîte » du lemme de faisabilité (15 nov., cycle 2) | Retrancher $w_v$ était faux ; forme corrigée, 0 faux positif sur 819 | J15 l. 24, 288 | faible (historique) |
| 18 | Reviewer, 19 nov. : « `azc` ne cause pas l'échec » | Vrai à 1,3 km du site, faux dans le régime de Q99 (30–200 m) | J23 l. 50 | faible |
| 19 | Loi de repli P66 pré-enregistrée (16 nov.) | 5 contacts durs sur 5 déclenchements | J16 l. 26 | moyenne : origine du filet actuel |
| 20 | T/W « haut » (10 nov.) | **Bas** : 1,47 contre 1,8 pour l'Apollo LM | J10 l. 116 | faible |

### 5.2 Prévisions manquées (écrites avant les tirages)

| Campagne | Prévision | Observé | Source |
|---|---|---|---|
| Déficit sans remède (19 nov.) | 28–30/30 à 0,8 % (coordinateur, Expérimentateur, Reviewer) | 9/30 ; seul le Théoricien (borne $\delta_{\max}\approx0{,}6$ %) avait raison | J19 l. 74 |
| Coût de $\chi$ = 0,6 (19 nov.) | +0,3 à +1,5 kg (Ingénieur, extrapolé du nominal) | +4,0 kg [3,2 ; 4,7] | J19 l. 90 |
| A″ sous biais d'IMU (20 nov.) | ≈ 29/30 à 100 µg, 22/30 à 300 µg (Théoricien, haché) | 19/30 et 0/30 (lemme 0 lu comme une garantie de sûreté) | J20 l. 105 |
| C1 (21 nov.) | P(≤ 1 échec en L2) ≈ 0,6 ; mode de panne « $h_{\min}$ < 10 m » (Reviewer) | Futilité (3 échecs sur 100), mode faux ; « A ≈ 35 échecs » juste (32) | J21 l. 167 |
| Vérifications F4, T-k, N_H (21 nov.) | 0–1 ; ≥ 6/9 (Théoricien) ; 3–7 | 2/5 ; 0/5 ; 2/10 | J21 l. 217–221 |
| C2 (22 nov.) | P(H1) ≈ 0,5, P(H1′) ≈ 0,35 (Reviewer) | Les deux acceptées : **sous-confiant** | J22 l. 221 |
| `htrn=5` (22 nov.) | Reviewer : filets A″ 6–14 ; Expérimentateur : A‴ 53/60 | 17 ; 59/60 | J22 l. 232 |
| C2, co-critère (c) pré-enregistré | Filets ≤ 2 % dans toutes les strates | P3-D 3/86 = 3,5 % : **non tenu** (sans effet sur les décisions, à déclarer) | J23 l. 13, 87 |
| T/W 1000 N (23 nov.) | Ergols 175–205 kg | Gain de 3 kg seulement (arc balistique 16–31) | J23 l. 69 |
| `fbv` sensibilité (23 nov.) | 25/25 aussi à $k_{\rm fb}$ = 1 (Expérimentateur) | Non : la marge $k_{\rm fb}>1$ compte | J23 l. 255 |

Bilan des prévisions sur C2 et C3, où elles étaient hachées : sur C3, Reviewer 9/9, Expérimentateur 8/11, Théoricien 9/13 selon son propre décompte (J23 l. 203). L'erreur systématique est une **sous-estimation des effets non linéaires** (déficit, biais, $T_{\min}$) quand on extrapole depuis le nominal ou depuis un lemme.

### 5.3 Leçons de méthode

1. **Hacher le plan ET le code avant le premier tirage**, puis le vérifier. Faute de l'avoir fait, C0 a perdu son statut (n° 1). Depuis C1, cela a marché : plan, code, table de graines et gabarit des résultats hachés, avec rejeux d'identité.
2. **Recalculer chaque chiffre depuis les jsonl avec un script unique.** Les erreurs n° 6, 7, 10, 11 et 12 sont toutes des chiffres [REPRIS] non relus. Il en reste 32 dans la v0.3 (manque n° 25).
3. **Toujours rapporter les deux critères** (cartographié et site vrai). L'écart de 99 % à 93 % n'a été vu que le 23–24.
4. **Un lemme n'est pas une prévision de taux de succès.** Les prévisions fausses du 19 et du 20 viennent de lemmes exacts lus comme des garanties.
5. **Ne pas extrapoler un coût depuis le nominal** (χ = 0,6, T/W 1000 N) : les dispersions se corrigent par des arcs que le nominal n'emprunte pas.
6. **Vérifier où une grandeur est relevée** (nœud 38, déclenchement du filet) avant de l'interpréter (n° 10, 11, 15), et ne pas mesurer sur un banc synthétique (n° 16).
7. **Contrôler la convergence des nominaux** (n° 13 : Newton arrêté sans alerte).
8. **Ce qui a marché** : les campagnes négatives rapportées en entier (C1), la règle de futilité, le recalcul indépendant par un second rôle, et les errata dans le journal plutôt qu'une réécriture silencieuse.

---

## 3bis. Ce qui est solide / ce qui est fragile

| Énoncé | Étiquette | Pourquoi | Journal |
|---|---|---|---|
| C2 A‴ : L2 390/390 (CP 99,41 %), P3 230/230 (99,00 %), au critère pré-enregistré (site cartographié) | [PUBLIABLE] | Plan, code et graines hachés ; trois analyses concordantes ; recalcul indépendant [VÉRIFIÉ : `scipy.stats.beta.ppf(0.10,k,n-k+1)`, recalculé ce cycle] | [22](journal/2026-11-22.md), [24](journal/2026-11-24.md) |
| Site vrai : 370/390 (CP 93,13 %), P3 218/230 (92,37 %) ; manques associés à l'erreur de biais de carte | [PUBLIABLE] comme co-critère rapporté | Tableau Q103 recalculé, recompté par l'Ingénieur ; « associé à », pas « dû à » | [24](journal/2026-11-24.md) |
| C2 H2′ : A‴ contre A″, 7 contre 0 ($p$ = 0,0078), +0,02 kg [−0,01 ; +0,06] | [PUBLIABLE] | McNemar exact pré-enregistré ($2^{-7}$ [VÉRIFIÉ]) | [22](journal/2026-11-22.md) |
| C2 co-critère (c) non tenu en P3-D (3/86) | [PUBLIABLE] (à déclarer) | Pré-enregistré, issue négative | [23](journal/2026-11-23.md) |
| C1 : futilité de A″ (99/102, CP 93,6 %) ; H2 : 32 → 3 sur 100 paires ($p=1{,}5\cdot10^{-8}$) | [PUBLIABLE] | Confirmatoire haché ; campagne négative rapportée | [21](journal/2026-11-21.md) |
| C0 configuration A : L2 350/350, P3 230/230, poussée nominale | [PUBLIABLE] avec « planifié, non haché » | Chiffres exacts ; standard de pré-enregistrement inférieur | [17](journal/2026-11-17.md), [18](journal/2026-11-18.md), [24](journal/2026-11-24.md) |
| Klumpp apparié : 60/60 contre 60/60, +23,6 kg [22,8 ; 24,4] | [PUBLIABLE] comme mesure de la loi mise en œuvre | **À ne pas lire comme un avantage de forme de loi** : 21,8 kg viennent du calage | [18](journal/2026-11-18.md), [19](journal/2026-11-19.md) |
| Mécanisme « un déficit < 1 % consomme la réserve » ; Prop. 1 (algèbre) | [PUBLIABLE] (mécanisme) ; seuil 0,55–0,7 % [À CONSOLIDER] | Algèbre vérifiée deux fois ; seuil tiré de deux points | [19](journal/2026-11-19.md), [24](journal/2026-11-24.md) |
| P25 (condition (C)), §6 dans son ensemble | [À CONSOLIDER] | Preuve du lemme v2 non relue ligne à ligne ; (C) vérifiée post hoc | [21](journal/2026-11-21.md), [24](journal/2026-11-24.md) |
| Lemme 0′ (le prior de l'EKF doit couvrir le biais) | [À CONSOLIDER] | 10/10 exploratoire avec un prior cohérent | [20](journal/2026-11-20.md) |
| Pilote `fbv` (H3 : 25/25 contre 13/25) | [À CONSOLIDER] (Reviewer de cette nuit, plus sévère que le [PUBLIABLE] du 23) | Pré-enregistré, mais paramètres choisis sur des graines vues, A″ seulement, 500 N ; ne touche pas les chiffres d'A‴ | [23](journal/2026-11-23.md) |
| Lemme du filet, condition (S), Prop. 3 | [À CONSOLIDER] | Jouet 1-D, état parfait ; 42/43 filets classés post hoc | [23](journal/2026-11-23.md) |
| Nominaux T/W (1000 N faisable, 400 N infaisable à 1800 s) | [PUBLIABLE] descriptif ; MC à réglage gelé [À CONSOLIDER] | « Le réglage ne se transporte pas » | [23](journal/2026-11-23.md) |
| Biais strapdown 300 µg : 4/20 (contre 18/20 dans le repère du site) | [EXPLORATOIRE] | 20 tirages ; c'est la limite principale | [20](journal/2026-11-20.md) |
| `htrn=5` : A‴ 59/60, A″ 54/60 | [EXPLORATOIRE] | 60 paires, zone grise de la règle de lecture | [22](journal/2026-11-22.md) |
| Temps de calcul : pire appel 11,9 s, médiane 0,37 s, solveur ≈ 4 % | [EXPLORATOIRE] | Python, un cœur, latence non simulée | [22](journal/2026-11-22.md) |
| $T_{\min}$ : χ = 0,6 → +4,0 kg, 30/30 | [À CONSOLIDER] | 30 paires ; moteur d'ENCORE inconnu | [19](journal/2026-11-19.md) |
| Q104 `wvp` : 1 graine sur 12 | [EXPLORATOIRE] | Graines vues ; documenté, non adopté | [24](journal/2026-11-24.md) |
| **Nouveauté de `nurel` / P25 face à Açıkmeşe 2011 et Carson 2008** | [EXPLORATOIRE] | **Abstracts seulement** : ne peut pas être [PUBLIABLE] ; seules les différences avec Ménou (WebFetch) et Blackmore (Tech Brief) sont établies | [22](journal/2026-11-22.md), [24](journal/2026-11-24.md) |
| Paramètres du lander (3 t, 500 N, 370 s, 274 kg) | fragile, hors étiquette | Aucune source publique ; tension avec L4 ≈ 800 kg [SUPPOSÉ : Q21, source Terrain] | [11](journal/2026-11-11.md), Q109 |

---

## 4. Ébauche d'abstract IAC 2027 (v2.3)

Base : abstract v2.2 du papier v0.4 (`scripts/2026-11-24/cycle1/reviewer/PAPIER_IAC_v0_4.md` l. 27–41, 285 mots), plus récent que `ABSTRACT_IAC_v2_0.md`. Changements :
- (a) la phrase « within 100 m of the mapped site » et le chiffre au site vrai (93,1 %) sont ajoutés ;
- (b) la portée 3-DoF, masse connue, sol lisse est ajoutée ;
- (c) le seuil 0,55–0,7 % est qualifié d'« exploratory » ;
- (d) la phrase Ménou / Blackmore est raccourcie ;
- (e) aucune phrase Klumpp n'est ajoutée (n° 3 du §5.1).

Mots interdits absents : first, guarantee, proves, certif.

**Sequential convex guidance from libration-point orbits to Enceladus' south pole, with navigation in the loop and thrust-deficit compensation**

We present an orbit-to-ground guidance chain for a representative 3-t, 500-N lander (thrust-to-weight ratio 1.47) descending from the Boone libration-point orbits of the Saturn–Enceladus restricted three-body problem to the south polar terrain. Successive convexification re-solves the braking problem with a 12-state extended Kalman filter in the loop, including map-bias states and terrain-relative navigation from 30 km. The study is three-degree-of-freedom, with known mass and smooth terrain.

Each replan withholds a thrust reserve, as in released and stochastic throttle margins (Leung and Kolmanovsky; Ridderhof and Tsiotras). In exploratory runs, braking tolerated only 0.55–0.7 % of unmodelled thrust deficit, which silently consumes this reserve. An accelerometer-based thrust-efficiency estimate (cf. Green and Lindberg) enters the authority bound and the commanded thrust. This chain stopped for futility in a pre-registered campaign (99/102 runs; one-sided 90 % Clopper–Pearson lower bound 93.6 %). After post-hoc replays, we added one rule: when the convex subproblem needs virtual control, the reserve of that replan is released. Unlike fallbacks that move the target (Blackmore et al.) or renegotiate mission parameters (Ménou et al.), the terminal set is unchanged. Recursive feasibility is not established; the effect is measured.

In a second pre-registered campaign, with a 100 µg accelerometer bias fixed in the navigation frame, as on a stabilised platform, and a thrust deficit stratified over [−2, +2] %, 390/390 NRHO-L2 runs landed within 100 m of the mapped site (lower bound 99.41 %, meeting the 99 % target), as did 230/230 halo runs (99.00 %). Relative to the true site, which also requires estimating the map bias, the bound is 93.1 % (370/390). Against the earlier chain on 200 paired seeds, failures fell from 7 to 0 (exact McNemar p = 0.0078) at no measurable propellant cost. A strapdown bias following the thrust axis is not covered.

*(297 mots hors titre [VÉRIFIÉ : `wc -w` sur `abstract_v2_3.txt`] ; 0 occurrence de first/guarantee/proves/certif [VÉRIFIÉ : grep -c]. Limite IAF : 400 mots, sans tableaux ni figures [VÉRIFIÉ : CFP IAC 2025, WebFetch].)*

**Date limite.** L'IAC 2027 (78e congrès) se tiendra à **Poznań (Pologne) du 27 septembre au 1er octobre 2027** [VÉRIFIÉ : iafastro.org/events/iac/, WebFetch du 26 nov. 2026]. Le call for papers de l'IAC 2027 n'est pas publié à ce jour, et aucune date limite n'a été trouvée [VÉRIFIÉ : WebSearch, aucune page IAF « IAC 2027 call » trouvée]. Par analogie, la date limite était le **28 février 2025** pour l'IAC 2025 [VÉRIFIÉ : CFP_IAC_2025.pdf] et le **28 février 2026** pour l'IAC 2026 [VÉRIFIÉ : page IAF IAC 2026, tableau brouillé, lecture la plus probable]. La sélection se fait aux Spring Meetings de mars. **Date limite probable : fin février 2027** [SUPPOSÉ], soumission sur iafastro.directory, 400 mots, sans tableaux ni figures. Session visée : à choisir dans le CFP (C1 Astrodynamics, guidage, ou A3 Space Exploration) [SUPPOSÉ : catégories non vérifiées pour 2027].

---

## 6. Manques pour le papier

Source : `MANQUES_ENVOI_v1_8.md` (et les rangs de v1.7 restés tels quels). Papier v0.4 : 16 176 mots [VÉRIFIÉ : `wc -w`] ; le §2 est partiel et le §5 vide hors critère.

**Bloquants**
- Rang 2 : nouveauté face à Açıkmeşe, Carson & Bayard 2011 et à Carson 2008, non lus (403). La limite est déclarée au §10. À lire avant toute version JGCD, et de préférence avant l'abstract IAC (Aug, accès bibliothèque ISAE).
- Rang 3 : lander sans source publique (3 t, 500 N, 370 s). « Representative » est écrit ; la poussée réelle d'ENCORE est toujours attendue (Tomohiro).
- Rang 14 : critère du papier (Q103, décision d'Aug). **Proposition** : décider sur le critère cartographié, comme pré-enregistré, et écrire le site vrai dans l'abstract (fait en v2.3).
- **Nouveau (Reviewer, ce cycle)** : longueur. Le papier fait 16 176 mots, quand un papier IAC compte en pratique ≈ 6 000–8 000 mots [SUPPOSÉ : pas de limite IAF vérifiée]. Il faut couper : §9 en annexe (rang 22), §8.6 réduit, Appendix A retirée.

**Importants**
- Rang 5 : §2 partiel (orbites de Boone, ΔV, F1) et §5 vide (seuil, ablation, justification de ±2 %).
- Rang 20 : corriger §7.1, §7.2 et la note du tableau §7.5 (statut de C0). Le texte est prêt (`STATUT_PREREG_C0.md`).
- Rang 21 / Q109 : une phrase au §2 sur le lander L4.
- Rang 22 : rétrograder Lemma 1 et Prop. 3 en remarques d'annexe (≈ 1,5 page).
- Rang 23 : ablation « réserve constante plus grande sans `nurel` » sous déficit. Faire un exploratoire de 60 graines, ou écrire « not tested ».
- Rang 25 : 32 chiffres [REPRIS] non relus. Lancer un script unique de recalcul depuis les jsonl.
- Rang 12 : 15 références sur 34 à vérifier (DOI et pages).
- Rang 15 / Q104 : `wcmd` sous saturation, à documenter (fait).
- Rang 7 : §6 (P25 sous `nurel`) non relu ligne à ligne.
- Rang 8 : figures F2 [À CONSOLIDER] et F3 (titre faux).
- **Nouveau** : ROADMAP l. 60 porte encore « 0,6–0,75 % ».

**Cosmétiques et mineurs**
- Rang 16 : nominal 216,8 kg, à harmoniser partout.
- Rang 17 : condition (S), 24/25 ou 25/25.
- Rang 18 : phrase de portée redondante.
- Rang 19 : note sous le tableau §7.5.
- Rang 24 : $\delta$ dépendant de la manette et transitoires non testés.
- Rang 26 : Kulkarni IPPW 2018, à remplacer ou retirer.

---

## 7. Questions pour Aug et pour Tomohiro / TUM (triées par impact sur le papier)

| Rang | Q | Question | Pour | Pourquoi c'est là |
|---|---|---|---|---|
| 1 | Q72 | Peux-tu obtenir Açıkmeşe, Carson & Bayard 2011 (IJRNC) et la thèse de Carson 2008 ? Couvrent-ils la règle `nurel` ou P25 ? | Aug (bibliothèque) | Bloquant pour toute revendication de nouveauté |
| 2 | Q103 | Critère du papier : site cartographié (99 %) ou site vrai (93 %) ? | Aug | Bloquant ; change la phrase-titre de l'abstract |
| 3 | Q109 (+ Q21) | Un seul lander (3 t, propulsé jusqu'au sol) ou aussi L4 (~800 kg, chute libre finale) ? Quels paramètres publics d'ENCORE ? | Tomohiro / TUM | Bloquant si non déclaré ; tout le réglage dépend de T/W |
| 4 | Q90 | Quelle IMU pour ENCORE : plateforme ou strapdown ? Classe de biais ? | Tomohiro / TUM | Définit la portée du 99 % ; le cas strapdown donne 4/20 |
| 5 | Q92 (+ Q71) | Moteur à manette, à poussée fixe ou pulsé ? Dispersion de poussée attendue ? | Tomohiro / TUM | Justifie les ±2 % et le modèle de déficit constant |
| 6 | Q95 | Altitude réaliste de début de TRN (30 km ou ≈ 5 km) ? | Tomohiro / TUM | Portée ; `htrn=5` est seulement exploratoire (59/60) |
| 7 | Q94 | Pour l'IAC, `nurel` comme règle empirique, et A‴ « δ dans l'EKF » pour JGCD : d'accord ? | Aug + Tomohiro | Structure du papier ; a déjà été appliqué de fait |
| 8 | Q70 + Q76 | Poussée minimale et rallumage d'ENCORE ($T_{\min}/T_{\max}$) ? | Tomohiro / TUM | Coût : +4,0 kg à χ = 0,6 ; au-delà de χ ≈ 0,62, plus de descente à vitesse constante |

---

## 9. Suite proposée

**IAC 2027 (abstract vers fin février 2027 [SUPPOSÉ], congrès du 27 sept. au 1er oct. 2027 à Poznań).**
1. Décembre : Aug tranche Q103 et Q109. Il faut obtenir Açıkmeşe 2011 et Carson 2008, puis réécrire le §6.6 (positionnement) après lecture.
2. Décembre–janvier : passer en v0.5. Un script unique recalcule tous les chiffres depuis les jsonl (rang 25). Le §2 et le §5 sont écrits, le §9 est réduit en annexe, le papier est ramené vers ≈ 8 000 mots, et F3 est corrigée.
3. Janvier : un exploratoire déclaré « réserve constante sans `nurel` » (rang 23), ≤ 60 graines.
4. Février : figer l'abstract v2.3 (ou la v2.4 après Q103) avec Tomohiro et Stéphanie, puis le soumettre.
5. Mars–septembre (si accepté) : un confirmatoire **strapdown** pré-enregistré, avec un filtre à biais lié au véhicule (`bframe`), s'il tient en pilote. Sinon, la limite reste écrite telle quelle.

**JGCD (après l'IAC).**
1. Estimation conjointe de δ et du biais dans l'EKF (A‴ « théorique », prior moteur, Q91), et filtre à 6 états de biais.
2. Biais strapdown 3 axes comme cas nominal et non plus comme limite.
3. Faisabilité récursive sous `nurel` (Prop. N, `nurel` local qui rend (C) vraie par construction).
4. Filet intégré au convexe (ou `fbv` confirmé sur A‴), relief et détection de dangers, 6-DoF (szmuk2018).
5. Latence simulée avec un solveur compilé ; étude T/W avec un profil de réserve réalloué par moteur.
6. Condition préalable : Açıkmeşe 2011 et Carson 2008 lus en entier.
