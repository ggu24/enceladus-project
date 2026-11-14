# Grille DECISION v4 — trois candidats vraiment distincts (Reviewer, cycle 1, nuit du 14 nov. 2026)

*Avis du Reviewer (avocat du diable), à valider par Aug et Tomohiro. Remplace la grille du brouillon `scripts/2026-11-13/cycle4/reviewer/DECISION_brouillon.md` §1, dont le défaut majeur était que les candidats 1 et 2 sont le même papier. Les chiffres « MC » viennent de la partie A de ce rapport (`mc_sep.py`, `compare.py`, fichiers `R*.jsonl` de ce dossier).*

**Sigles** : MC (Monte Carlo), RF (radiofréquence : distance/vitesse radiale vers l'orbiteur), TRN (Terrain-Relative Navigation), DOI (désorbitation), TCM (Trajectory Correction Maneuver), CS (covariance steering), CC (contrainte de chance), LinCov (analyse de covariance linéaire), RTI (Real-Time Iteration), LCvx/SCvx (convexification sans perte / successive), MPC (Model Predictive Control), RL (Reinforcement Learning), IAC (International Astronautical Congress), JGCD (Journal of Guidance, Control, and Dynamics), L-CSS (IEEE Control Systems Letters).

---

## 0. Ce que change la partie A (MC de ce cycle) pour la décision

**Question** : les 43 % de succès en scénario B (13 nov., cycle 5) viennent-ils de la connaissance d'état **à l'allumage** (ce qui ouvrirait un guidage « conscient de la navigation » en amont, P23) ou de la connaissance **en fin de descente** (TRN/altimètre : capteurs) ?

**Réponse : de la fin de descente, pas de l'allumage.** Mesures appariées (mêmes graines que `mcB_beta3.jsonl` ; dispersion B 1,5 km / 1,5 m/s par axe partout ; NRHO L2, ENCORE, $t_b$ = 1800 s, $\beta$ = 3 % décroissante) [VÉRIFIÉ : `mc_sep.py`, `mc_sep6.py`, `paired.py`, `compare.py`, fichiers `R*.jsonl` de ce dossier ; ~10–25 s CPU par tirage] :

| Variante (connaissance 1σ par axe : allumage → dernier nœud) | Succès | Même graines, réf. B du 13 | Mêmes graines, connaissance A du 13 |
|---|---|---|---|
| Réf. B du 13 : 300 m, 0,3 m/s → 20 m, 0,1 m/s (linéaire en nœud) | 43/100 = 43 % [34–53] | — | — |
| Réf. « dispersion B, connaissance A » du 13 : 50 m, 0,05 → 5 m, 0,02 | 36/42 = 86 % [72–93] | — | — |
| **R3** : allumage **A** (50 m, 0,05 m/s), fin **B** (20 m, 0,1 m/s), linéaire | 14/40 = 35 % [22–50] | 15/40 | 34/40 |
| **R2** : allumage **B**, fin **A** (5 m, 0,02 m/s), linéaire | 22/40 = 55 % [40–69] | 15/40 | 34/40 |
| **R6** : allumage **B**, convergence exponentielle vers la fin A en 4 nœuds (~3 min ; TRN dès l'allumage) | 14/16 = 88 % [64–97] | 3/16 | 13/16 |
| R1 : réf. B avec trust region de la RTI $\Delta$ = 5 (au lieu de 0,5) | 3/14 | 3/14 | 11/14 |
| R4 : réf. B + porte terminale : cône d'approche 30° sur les 3 derniers nœuds (SOC) | 9/26 = 35 % | 9/26 | 22/26 |
| R5 : réf. B avec réserve de poussée **constante** 5 % | 2/25 = 8 % | 8/25 | 21/25 |
| R7 : réf. B avec $t_b$ = 2100 s au lieu de 1800 s (+300 s de marge ; nominal 232,99 kg) | 6/20 = 30 % | 4/20 | 16/20 |
| R8 : réf. B avec erreur d'estimation lisse ($\rho$ = 0,995 au lieu de 0,9) | 8/20 = 40 % | 4/20 | 16/20 |

Lecture :
1. **Améliorer la connaissance à l'allumage seule ne change rien** (R3 : 14/40 contre 15/40). **La dégrader seule ne coûte rien si la navigation converge vite après l'allumage** (R6 : 14/16, contre 13/16 avec la connaissance A partout). L'allumage a lieu à 38,7 km d'altitude [VÉRIFIÉ : sortie `nominal` de `mc_sep.py`], et la TRN d'Orbilander fonctionne dès ~30 km (< 25 m à 5 km, App. C.2.1, Terrain cycle 5 `nav_scenarios.md`) : la connaissance à l'allumage n'est pas le goulot.
2. Le goulot est **la connaissance pendant la seconde moitié du freinage et la fin** (R2 vs R6 : même allumage, même fin, seule la vitesse de convergence change : 55 % contre 88 %), **combinée à une fin de freinage sans marge d'autorité** : le freinage à $t_b$ = 1800 s consomme 211,3 kg sur 248 kg possibles (85 % de poussée moyenne ; [VÉRIFIÉ : 216,774 − 5,44 kg de désorbitation, borne $T_{\max} t_b/(g_0 I_{sp})$ de P1′]) et arrive **tangent** : au nœud 39 (45 s avant le contact), $h$ = 31 m, 109 m horizontaux, 5,0 m/s (pente ≈ 16°) ; au nœud 38, 120 m, 439 m, 10,2 m/s [VÉRIFIÉ : `probe.py`]. Les erreurs d'estimation des dernières replanifications exigent une autorité qui n'existe plus ; la commande virtuelle $\nu$ paie (médiane 7,8·10⁻³ en B contre 5,5·10⁻⁴ en connaissance A ; corrélation de $\log\nu_{\max}$ avec le raté en vitesse : 0,40 sur les 100 tirages B [VÉRIFIÉ : calcul sur `mcB_beta3.jsonl`]).
3. **Ce n'est ni la trust region** (R1 : identique), **ni l'absence de cône** (R4 : identique ; le cône porte sur l'état *estimé* et augmente $\nu$), **ni le manque de temps** (R7 : +300 s de freinage, 6/20 contre 4/20), et **une réserve constante aggrave** (R5 : 2/25 contre 8/25 ; retirer 5 % de poussée au planificateur à $t_b$ fixé rend les sous-problèmes de fin infaisables, $\nu$ médian 2,8·10⁻²). **Lisser l'erreur d'estimation aide en partie** (R8 : 8/20 contre 4/20) : une part des échecs vient de la RTI qui poursuit les sauts d'un estimé Gauss–Markov. **Le seul levier qui ramène au niveau A est la connaissance tardive elle-même** (R6). Le mécanisme exact qui transforme 20 m / 0,1 m/s de connaissance tardive en ~0,5–0,8 m/s de raté médian n'est **pas diagnostiqué** (sous-problèmes RTI infaisables, $\nu > 0$, sur un horizon de 2 intervalles à 6 contraintes terminales : hypothèse [SUPPOSÉ]).
4. **Le critère de succès gonfle les échecs** : en A (vision), **11 échecs sur 11** sont des « passages sous la surface » seuls (raté < 100 m et < 1 m/s) ; en B, 21 sur 57. Le test $h_{\min} > -10$ m n'est évalué qu'aux 41 nœuds (45 s d'écart), compte un raté vertical de 10 m comme un crash alors qu'un raté horizontal de 99 m passe, et vient d'une arrivée tangente sans phase terminale. Sans ce critère : A ≈ 100 %, R6 100 %, B 64 %.

**Critique du modèle de navigation du 13 (Gauss–Markov ad hoc)** : (a) l'erreur est **prescrite**, pas filtrée : position et vitesse indépendantes par axe, aucune dépendance à la trajectoire, $\sigma$ linéaire en indice de nœud — donc « connaissance à l'allumage » fixait aussi la connaissance pendant les 3/4 du freinage : le MC du 13 **ne pouvait pas** séparer allumage et fin de descente (d'où R2/R3/R6) ; (b) $\rho$ = 0,9 entre replanifications espacées de 3 min : l'estimé **saute** de $\sqrt{1-\rho^2}\approx$ 0,44 $\sigma$ à chaque replanification, et la RTI poursuit ce bruit ; un vrai filtre donne une erreur lisse et cohérente avec la dynamique (sauts plus petits) : B est **pessimiste** sur ce point ; (c) $\sigma_v$ = 0,1 m/s par axe à 20 m de connaissance de position est incohérent avec une TRN à ~1 Hz (qui donne des cm/s) ; (d) dispersion posée à l'allumage (désorbitation et vol balistique non dispersés) : sans effet sur la question posée.

**Conséquence** : P23 (« guidage conscient de la navigation en amont ») n'est **pas** soutenu par la cause des échecs. Le problème mesuré est d'abord un problème de **capteurs** (que la connaissance converge à ~5 m / 2 cm/s dans les premières minutes du freinage : TRN dès 30–40 km, vélocimètre), ensuite un **artefact de modèle et de critère** (estimé à sauts, test de surface à −10 m aux nœuds, arrivée tangente sans phase terminale), et en dernier lieu un défaut de **logique de fin** de la RTI (replanifier à 2 intervalles du sol avec 6 contraintes terminales).


---

## 1. Tableau final (3 candidats distincts)

| | **Candidat 1** — Papier d'application : chaîne convexe séquentielle vérifiable NRHO/halo → pôle Sud, deux landers, MC honnête, carte de trivialité (P18 en remarque citée) | **Candidat 2** — « P24 » : fin de freinage sous connaissance imparfaite à T/W faible — exigence de convergence de la navigation (TRN/vélocimètre) et logique terminale garanties en probabilité (CS à retour de sortie sur les ~5 dernières minutes) | **Candidat 3** — P18 en temps discret (LCvx, borne de poussée dépendant de l'état) |
|---|---|---|---|
| **Question** | Une chaîne convexe vérifiable suffit-elle, depuis les 4 orbites de Boone, pour deux landers, et avec quel taux de succès sous navigation réaliste ? | Quelle connaissance tardive $\sigma(t)$ (et à quel instant) et quelle logique de fin (gel des replanifications, descente verticale, porte) donnent $P(\text{succès}) \ge 1-\varepsilon$ à T/W 1,47 ? Spécification capteurs ↔ guidage | La borne de $n_x-1$ nœuds lâches (Luo, Spada, Açıkmeşe) survit-elle à $\rho(z)$ ? Contre-exemple pour $\rho'<0$ ? |
| **Réel ?** | Oui (tout tourne ; MC du 13 et de ce cycle) | Oui : **c'est le mode d'échec mesuré** (§0 : R2 55 % contre R6 88 %, même allumage et même fin) | Oui mathématiquement ; non pour Encelade (4 nœuds lâches, $10^{-7}$ kg) |
| **Ouvert ?** | Comme étude : oui (aucune chaîne convexe orbite CR3BP → sol trouvée) ; comme méthode : non | Peu : CS à retour de sortie avec CC publiée (Ridderhof, Okamoto & Tsiotras 2020, arXiv:2001.04544 [SUPPOSÉ : abstract seulement]) ; CS de descente propulsée (ridderhof2018, à trouver) ; ouvert seulement : spécification capteurs dérivée du guidage à T/W ≈ 1,5 | Oui (mais P18 continu = corollaire du Cor. 2 de Blackmore 2012 par changement de temps, cycle 5 du 13) |
| **Pertinence Encelade (1–5)** | 5 | 4 | 1–2 |
| **10 nuits** | Oui (≈ 6 nuits d'indispensables) | Oui comme section (2–3 nuits : vrai filtre, phase terminale, balayage de l'instant de convergence) ; papier seul : non | Non planifiable (preuve) ; un contre-exemple = 1–2 nuits si il existe |
| **IAC 2027** | Fort | Fort **comme section du candidat 1** ; faible seul | Faible (L-CSS/ACC) |
| **Goûts d'Aug** | Optimisation fort ; théorie faible ; incertitude moyen | Incertitude/CC **fort** ; théorie faible à moyen ; MPC moyen (logique de replanification) ; RL nul | Théorie fort ; incertitude nul |
| **Objection qui tue** | « Étude d'ingénierie sans méthode nouvelle ; Orbilander a l'architecture » | « Vos échecs sont un artefact : estimé Gauss–Markov prescrit, test de surface à −10 m, arrivée tangente. Mettez un filtre et une descente verticale finale comme tous les landers ; il reste un seul scalaire : l'instant où la TRN converge » | « Un corollaire de Blackmore 2012 en continu, rien d'observable en discret sur votre problème » |
| **Verdict** | [PISTE SÉRIEUSE] (recommandé) | [À CREUSER] → probablement **section** du n°1 | [À CREUSER], risque élevé |

**Écarté comme candidat distinct : P23 « descente consciente de la navigation / CS à information imparfaite depuis la NRHO »** — voir §3. Il garde une place : un paragraphe « conception des opérations de navigation » dans le candidat 1.

---

## 2. Candidat 1 — papier d'application (gardé)

- **Énoncé** : celui du brouillon §2–3, fusionnés (il n'y a qu'un papier) : chaîne séquentielle vérifiable (ciblage Newton du périapse → vol balistique → freinage SCvx/LCvx + RTI → terminal), 4 orbites de Boone, L4 et ENCORE, enveloppes ($t_f$, falaise d'arrivée, terminal), carte de trivialité, P18 en **remarque citée** (corollaire du Cor. 2 de Blackmore et al. 2012, cycle 5 du 13 : `scripts/2026-11-13/cycle5/fiche_P18_blackmore2012.md`).
- **Preuves** : brouillon §2.2 ; MC du 13 (85 % / 43 %) et de ce cycle (§0).
- **Nouveau, ce cycle** : le papier **doit** contenir une phase terminale qui ne soit pas « arrivée tangente au sol » (nœud 39 : 31 m de haut, 109 m horizontaux, 5 m/s) et un modèle de navigation filtré. Sans eux, le MC (taux de succès) est le premier chiffre qu'un relecteur regardera, et il est mauvais pour des raisons de modèle et de critère autant que de physique (§0).
- **Objection qui tue** : « travail d'ingénierie, pas de contribution méthodologique » (O5). Réponse possible seulement à l'IAC (où c'est acceptable), pas en JGCD.
- **Risque principal** : un MC à 43–85 % publié tel quel. **Parade** : vrai filtre + connaissance tardive sourcée (TRN dès ~30 km, Orbilander C.2.1 : < 25 m à 5 km) + phase verticale finale et critère de succès défendable (candidat 2 comme section). Attention : un cône d'approche seul (R4) et une réserve de poussée constante (R5) **ne suffisent pas ou aggravent** (§0).

## 3. P23 « descente consciente de la navigation depuis la NRHO » — jugé et écarté comme candidat distinct

- **Réel ? Oui, au sens du critère (1) du cycle** : la connaissance à l'allumage varie de ×7,6 avec la durée du vol balistique (1273 → 168 m sans mesure, $\Delta t$ = 6 → 0,6 h), et de ×2,1 (RF continu, 149–317 m) à ×6,3 (RF coupé 1 h avant, 181–1147 m) avec le déphasage de l'orbiteur [VÉRIFIÉ : logs du Terrain `cycle1/terrain/nav_traj_L2.log`, `nav_phase_los_L2.log`, et `NOTES_terrain.md`]. L'information **dépend** donc de la trajectoire.
- **Mais elle en dépend par 2–3 scalaires** (durée du balistique $\Delta t$ ⇔ $\Delta v$ de DOI ; déphasage orbiteur $\tau$ ; instant de perte du lien), et de façon monotone en $\Delta t$ (payée en $\Delta v$ : ×3,5, 4,15 → 14,65 m/s). Une grille 2-D de ~50 points donne l'optimum ; un CS à information imparfaite n'a **rien à optimiser de plus** — même structure que P19 et P1′ (« la décision est scalaire »).
- **Et surtout, elle ne décide pas du succès** : avec le RF continu, toutes les valeurs restent sous le niveau A (300 m), où le MC sature (Terrain, `NOTES_terrain.md` (ii)) ; et la partie A montre que **la connaissance à l'allumage n'est pas la cause dominante des échecs B** (§0). Le levier est la connaissance terminale (TRN/altimètre) et la conception de la phase terminale : des problèmes de capteurs et de porte terminale, pas de CS sur l'arc balistique.
- **Ouvert ?** Concurrence directe : LinCov + optimisation du calendrier (Woffinden & Barton, AAS 23-364, registre `woffindenbarton2023`) ; LinCov + algorithme génétique pour un atterrissage lunaire (Calkins, thèse UIUC 2023, `PAPIERS_A_TROUVER.md` : inaccessible, refus du proxy) ; CS avec OD en boucle fermée (Oguri & Lantoine 2026, lu en entier, registre `oguri2026`).
- **Objection qui tue** : « Votre décision de navigation est un balayage 2-D d'opérations (quand désorbiter, où mettre l'orbiteur), pas un problème de guidage ; et elle ne change pas votre taux de succès. »
- **Ce qui le rouvrirait** (à dire à Aug) : (i) un lien RF perdu avant la dernière heure **et** une phase terminale sans TRN (Encelade la nuit polaire ? site non cartographié ?) ; (ii) une contrainte qui rende l'information **continue** en la commande (ex. TCM à bord dont l'instant et la direction changent la géométrie de mesure). Aucun des deux n'est sourcé.
- **Verdict** : [ÉCARTÉ] comme candidat ; **paragraphe** « opérations de navigation » dans le candidat 1 (tableau $\Delta t$, $\tau$ → $\sigma$ à l'allumage → taux de succès).

## 4. Candidat 2 — porte terminale à contrainte de chance sous connaissance dépendant de l'altitude

- **Énoncé** : sur les ~5–10 dernières minutes du freinage (dynamique quasi linéaire près du site : la RTI y vaut un pas de Newton, P21), avec un modèle de mesure **dépendant de l'altitude** (TRN, altimètre, vélocimètre ; $\sigma(h)$ sourcé), concevoir ensemble (i) l'exigence de connaissance (quelle précision, atteinte à quelle altitude) et (ii) la logique de fin (dernière replanification, phase verticale à vitesse constante, porte), pour que $P(\lvert r_f\rvert<r_{\max},\ \lvert v_f\rvert<v_{\max},\ h>0) \ge 1-\varepsilon$ à T/W 1,47. Forme convexe naturelle : CS à retour de sortie (filtre de Kalman) avec CC, à la Ridderhof–Okamoto–Tsiotras.
- **Preuves (ce cycle)** : §0. Le taux de succès passe de 55 % (R2) à 88 % (R6) **avec la même connaissance à l'allumage et en fin**, selon la seule vitesse de convergence ; aucun levier de guidage testé (trust region, cône, réserve, +300 s) ne remplace la connaissance tardive. C'est la **seule** dépendance non triviale trouvée cette nuit, et elle porte sur le **calendrier d'information**, pas sur la trajectoire.
- **Ce qui est déjà fait** : CS à retour de sortie avec CC d'état (arXiv:2001.04544, abstract) ; CS de descente propulsée (ridderhof2018, `PAPIERS_A_TROUVER.md`) ; analyses LinCov de descente lunaire (woffinden2022, lu en entier : réinitialisations de navigation et replanification) ; phase terminale verticale = pratique de vol (P19, Terrain : stationnaire à ~100 m chez Chang'e/Zhurong/Chandrayaan-3).
- **Ce qui serait nouveau** : une **spécification capteurs dérivée du guidage** pour Encelade (« la TRN doit converger à X m avant Y km, sinon le succès tombe à Z % ») sur la chaîne réelle, à T/W ≈ 1,5. Utile à l'ESA (L4) et à Tomohiro ; mince comme méthode.
- **Objection qui tue** : ci-dessus (artefact + un scalaire). **Elle est en partie vraie** : en A, 11 échecs sur 11 sont des passages sous la surface seuls ; sans critère de surface, R6 = 100 %. Il faut d'abord refaire le MC avec un vrai filtre et une phase terminale avant d'annoncer quoi que ce soit.
- **Première expérience (1 nuit)** : remplacer le Gauss–Markov par un filtre de Kalman étendu linéarisé sur le nominal (altimètre + TRN à partir de $h_{\text{TRN}}$), ajouter une phase verticale finale (porte à 50 m au-dessus du site, 1 m/s), balayer $h_{\text{TRN}} \in \{40, 20, 10, 5\}$ km : si le succès est une fonction en marche d'escalier de $h_{\text{TRN}}$ → section du candidat 1 ; si la logique de fin interagit avec $h_{\text{TRN}}$ (optimum non séparable) → candidat à part.
- **Risque principal** : se réduire à un scalaire ($h_{\text{TRN}}$), comme P19/P1′/P11.
- **Verdict** : [À CREUSER], **très probablement section** du candidat 1 (la section « incertitude » qui lui manque, appuyée sur le mode d'échec mesuré).

## 5. Candidat 3 — P18 discret (inchangé, rétrogradé en pertinence)

- **Énoncé** : brouillon §4.2 (Q-a, Q-b).
- **Fait nouveau (13 nov., cycle 5)** : avec $t_f$ libre, P18 continu est un corollaire **direct** du Cor. 2 de Blackmore et al. 2012 par le changement de temps $d\tau = \rho(m)\,dt$ (`scripts/2026-11-13/cycle5/fiche_P18_blackmore2012.md`, journal du 13, l. 16). En temps discret, ce changement de temps rend les pas **non uniformes et dépendants de l'état** : c'est justement là que Luo et al. ne s'appliquent plus — la question discrète reste donc ouverte, mais elle est plus étroite qu'annoncée.
- **Objection qui tue** : « sur votre problème, la relaxation est sans perte à $10^{-5}$ près sur les nœuds qui poussent ; l'écart est sur 4 nœuds de coast à ~1 N, gaspillage $10^{-7}$ kg » (brouillon §4.3, encadré). Aucun enjeu pour Encelade ; un essai de contre-exemple a déjà échoué.
- **Risque principal** : rien de prouvable en 10 nuits ; pas de papier IAC seul.
- **Verdict** : [À CREUSER], risque élevé ; le garder comme « sujet de théorie pour l'été », pas comme candidat IAC.

## 6. Alternatives dans les goûts d'Aug, jugées et écartées

| Alternative | Objection qui tue | Verdict |
|---|---|---|
| MPC réglé par RL / BO (P16) | Tous les réglages sont scalaires monotones ou unimodaux (carte de trivialité) ; le RL n'aurait rien à apprendre que la bissection ne trouve | [ÉCARTÉ] ; la carte **explique pourquoi** (argument pour Tomohiro) |
| CS des TCM vers l'ensemble absorbable (P1′) | Fermé au cycle 4 du 12 : surcoût ≤ 6,3 kg à 3σ pessimiste avec $t_f$ libre ; budget jamais actif | [ÉCARTÉ] |
| Relevé–engagement HDA (P19) | $\Phi_{\text{cov}} \le 1$ : relevé au nadir suffit ; AS-DDTO publié | section du n°1 |
| Dual control / observabilité terminale (P5) | Information en $1/h^2$ qui s'accumule jusqu'au sol : le pointage s'efface ; capteurs pas toujours liés au corps | [ÉCARTÉ] |

## 7. Recommandation

**Un seul papier IAC 2027** (candidat 1), dans lequel le candidat 2 devient la section « incertitude » qui manquait (exigence de convergence de la navigation et logique de fin, garanties en probabilité et validées par MC non linéaire avec un vrai filtre) ; P23 devient un paragraphe d'opérations ; P18 discret reste hors du papier. C'est la seule combinaison qui donne à Aug du contenu « contrôle sous incertitude » **appuyé sur le mode d'échec mesuré** plutôt que sur un problème construit. Le candidat 3 est l'unique vraie alternative de fond ; il n'est pas recommandé pour l'IAC.
