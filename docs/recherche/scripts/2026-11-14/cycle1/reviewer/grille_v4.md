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

**Conséquence (à 02:49, corrigée au §0bis)** : avec une TRN précoce, P23 (« guidage conscient de la navigation en amont ») n'est **pas** soutenu par la cause des échecs. Le problème mesuré est d'abord un problème de **capteurs** (que la connaissance converge à ~5 m / 2 cm/s dans les premières minutes du freinage : TRN dès 30–40 km, vélocimètre), ensuite un **artefact de modèle et de critère** (estimé à sauts, test de surface à −10 m aux nœuds, arrivée tangente sans phase terminale), et en dernier lieu un défaut de **logique de fin** de la RTI (replanifier à 2 intervalles du sol avec 6 contraintes terminales).



### 0bis. Critique croisée (03:00) : TRN tardive et connaissance RF à l'allumage

R6 supposait une TRN qui converge en ~3 min **dès l'allumage à 38,7 km**. C'est optimiste : Orbilander donne une TRN dès ~30 km et < 25 m à 5 km (App. C.2.1, Exhibit C-13, via `cycle5/terrain/nav_scenarios.md`). Le cas défendable est une TRN qui n'atteint le niveau A qu'à 5 km. Je l'ai refait (`mc_sep9.py`, option `jon` : connaissance d'allumage gardée jusqu'au nœud `jon`, puis convergence exponentielle vers 5 m / 0,02 m/s par axe en ~2 nœuds ; nœud 22 = 4,9 km, nœud 14 = 10,3 km d'altitude nominale [VÉRIFIÉ : `probe2.py`] ; mêmes graines ; 20 tirages) :

| Variante (connaissance à l'allumage par axe → niveau A à partir de) | Succès | Sans critère de surface | Réf. B, mêmes graines | Conn. A, mêmes graines |
|---|---|---|---|---|
| R10 : B (300 m, 0,3 m/s) → TRN à **10 km** | 18/20 = 90 % [70–97] | 20/20 | 4/20 | 16/20 |
| R9 : B (300 m, 0,3 m/s) → TRN à **5 km** | 15/20 = 75 % [53–89] | 18/20 | 4/20 | 16/20 |
| R11 : A (50 m, 0,05 m/s) → TRN à **5 km** | 18/20 = 90 % [70–97] | 20/20 | 4/20 | 16/20 |
| R12 : « RF coupé 1 h avant, orbiteur co-localisé » (1150 m, 0,4 m/s ; Terrain, pire $\tau$) → TRN à **5 km** | **3/20 = 15 %** [5–36] | 3/20 | 4/20 | 16/20 |
| R13 : R12 avec trust region $\Delta$ = 5 et jusqu'à 6 résolutions par replanification | 9/20 = 45 % [26–66] | 9/20 | 4/20 | 16/20 |

Lecture :
1. **Avec une TRN à 5 km, la connaissance à l'allumage compte, et par effet de seuil** : 90 % (50 m) → 75 % (300 m) → 15 % (1150 m par axe). Entre 300 m et 1150 m, la chaîne casse (raté médian 4,6 km, $\nu$ médian 2,5 : le plan construit sur l'estimé faux n'est plus rattrapable quand la TRN corrige à 5 km). Cela **corrige ma conclusion de 02:49**, qui ne valait que pour une TRN précoce.
2. Pour 50–300 m par axe à l'allumage et une TRN à ≥ 5 km, la chaîne tient (75–90 %) : la connaissance à l'allumage est un **seuil**, pas un continuum à optimiser.
3. Les niveaux RF du Terrain et de la Veille A vont de 150 à 1150 m selon le déphasage orbiteur–lander et la coupure du lien. Ils **traversent ce seuil**. Le déphasage $\tau$ peut donc faire passer le succès de ~15 % à ~75–90 % si la TRN est tardive. C'est la première dépendance « trajectoire → succès » mesurée de la nuit qui dépasse le bruit.
4. Mais c'est une dépendance par **un scalaire discret de conception de mission** ($\tau$, l'instant de DOI par rapport à la phase de l'orbiteur, ou le choix de l'orbite : Halo P3 551 m contre Butterfly 2,6 km en RF, Théoricien `synth.txt`), à fixer avant la descente. Ce n'est pas une variable de guidage en boucle fermée. Le Théoricien montre en plus que la seule variable de guidage continue ($t_{\text{lead}}$) agit de façon monotone : « allumer le plus tard possible avant la falaise ».
5. **Le seuil dépend en partie de la logique de replanification** : R13 (trust region large, jusqu'à 6 résolutions) fait passer R12 de 3/20 à 9/20, et le raté médian en position de 4,6 km à 10 m (14/20 sous 100 m). Il reste un raté en vitesse (médiane 1,19 m/s). Une partie du « seuil de navigation » est donc un défaut de la RTI face à un saut d'estimé de ~1 km à 5 km d'altitude (règle du journal du 13 : $\Delta \gtrsim \lVert\delta x_0/S_x\rVert_\infty$). Le reste, en vitesse, est réel à T/W 1,47 avec ~10 min de freinage restant.
6. Limites [SUPPOSÉ] : modèle Gauss–Markov prescrit (pas de filtre), convergence de la TRN idéalisée (2 nœuds), Fisher RF sans biais de distance ni bruit de processus (Terrain, Veille A), 20 tirages par variante.

---

## 1. Tableau final (3 candidats distincts)

| | **Candidat 1** — Papier d'application : chaîne convexe séquentielle vérifiable NRHO/halo → pôle Sud, deux landers, MC honnête, carte de trivialité (P18 en remarque citée) | **Candidat 2** — « P23′/P24 » : budget de navigation de bout en bout (géométrie orbiteur–lander, orbite, DOI, $h_{\text{TRN}}$ → σ à l'allumage → succès), sous contrainte de chance | **Candidat 3** — P18 en temps discret (LCvx, borne de poussée dépendant de l'état) |
|---|---|---|---|
| **Question** | Une chaîne convexe vérifiable suffit-elle, depuis les 4 orbites de Boone, pour deux landers, et avec quel taux de succès sous navigation réaliste ? | Quels choix de mission ($\tau$, orbite, coupure RF, $h_{\text{TRN}}$) garantissent $P(\text{succès}) \ge 1-\varepsilon$, et à quel $\Delta v$ ? | La borne de $n_x-1$ nœuds lâches survit-elle à $\rho(z)$ ? Contre-exemple pour $\rho'<0$ ? |
| **Réel ?** | Oui (tout tourne ; MC du 13 et de ce cycle) | Oui : **seuil mesuré** 90 / 75 / 15 % pour 50 / 300 / 1150 m à l'allumage avec TRN à 5 km (§0bis) ; σ RF ×6–7 selon $\tau$ | Oui mathématiquement ; non pour Encelade ($10^{-7}$ kg) |
| **Ouvert ?** | Comme étude : oui ; comme méthode : non | Comme lien chiffré pour Encelade : oui (aucun σ d'allumage publié pour une lune glacée, Veille B) ; comme méthode : non (LinCov, woffindenbarton2023, oguri2026, Qi 2026) | Oui mais étroit (continu = corollaire de Blackmore 2012) |
| **Pertinence Encelade (1–5)** | 5 | 4 | 1–2 |
| **10 nuits** | Oui (≈ 6 nuits d'indispensables) | Oui, 3–4 nuits (section ou papier court) | Non planifiable |
| **IAC 2027** | Fort | Moyen (section du n°1 ou papier court navigation/mission) | Faible (L-CSS/ACC) |
| **Goûts d'Aug** | Optimisation fort ; théorie faible ; incertitude moyen | Incertitude/CC moyen à fort ; théorie faible ; MPC + RL nul | Théorie fort ; incertitude nul |
| **Objection qui tue** | « Ingénierie sans méthode nouvelle ; Orbilander a l'architecture » | « Conception de mission par LinCov + balayage de 2 scalaires, pas du guidage ; erreur prescrite ; seuil dépendant de votre RTI » | « Corollaire de Blackmore 2012 ; rien d'observable en discret » |
| **Verdict** | [PISTE SÉRIEUSE] (recommandé) | [À CREUSER] (probablement une section du n°1) | [À CREUSER], risque élevé |

**P23 sous sa forme « guidage conscient de la navigation / CS à information imparfaite »** : [ÉCARTÉ]. Les variables qui comptent sont des choix de mission fixés avant la descente, et la seule variable de guidage continue ($t_{\text{lead}}$) est monotone. **Sa forme « mission » (P23′, géométrie RF) survit comme candidat 2**, fusionnée avec P24, grâce au seuil mesuré au §0bis.

---

## 2. Candidat 1 — papier d'application (recommandé)

- **Énoncé** : celui du brouillon (§2–3), en un seul papier. Chaîne séquentielle vérifiable : ciblage Newton du périapse → vol balistique de ~6 h → freinage SCvx/LCvx en RTI → phase terminale (verticale), depuis les 4 orbites de Boone, pour L4 (600–800 kg) et ENCORE (3 t, T/W 1,47), en CR3BP Saturne–Encelade. S'y ajoutent les enveloppes ($t_f$, falaise d'arrivée, enveloppe terminale), une carte de trivialité, et P18 en **remarque citée** (corollaire du Cor. 2 de Blackmore et al. 2012 : `scripts/2026-11-13/cycle5/fiche_P18_blackmore2012.md`).
- **Preuves** : brouillon §2.2 (SCvx convergé sur 4 orbites, reproduit ; RTI ≤ 0,01 kg ; coupure ; enveloppe terminale ; P20) ; O9 équitable (le joint ne gagne que 0,24–0,42 kg, P22) ; MC du 13 (85 % / 43 %) et de ce cycle (§0, §0bis).
- **Déjà fait** : briques standard (LCvx, SCvx, dilatation du temps, RTI) ; architecture directe halo → sol (Orbilander 2020) ; chaînes non convexes (Miceli et al. 2020, Mahajan & Condon 2022, Pontani & Caruso 2025). Aucune chaîne **convexe** orbite CR3BP → sol trouvée.
- **Nouveau** : étude de faisabilité propre à Encelade, convexe et vérifiable de bout en bout, sur deux classes de landers, avec un **MC non linéaire honnête** et ce qui casse le schéma lunaire. Pas une méthode nouvelle.
- **Première expérience** : MC avec phase verticale finale (porte à ~50 m au-dessus du site, 1 m/s) et critère de surface évalué sur toute la trajectoire, sur les connaissances R9/R11 (TRN à 5 km). But : ≥ 95 % sans critère artificiel.
- **Risque principal** : un MC à 43–85 % publié tel quel. Un cône seul (R4), une réserve constante (R5) ou +300 s (R7) ne suffisent pas (§0). Il faut un filtre, une phase terminale et une connaissance tardive sourcée.
- **Objection qui tue** : « ingénierie sans contribution méthodologique ; Orbilander a l'architecture » (O5). C'est acceptable à l'IAC, pas en JGCD.
- **10 nuits** : oui, juste. Calendrier du brouillon §2.7, avec la nuit 4 qui devient « phase terminale + filtre » et le MC des nuits 5–6 fait sur les connaissances sourcées.
- **Intérêt pour Aug** : optimisation fort ; théorie faible (carte de trivialité + remarque P18) ; incertitude moyen (MC, seuils) ; MPC + RL nul, mais la carte explique pourquoi. **IAC 2027** : fort (C1).
- **Verdict** : [PISTE SÉRIEUSE], recommandé.

## 3. Candidat 2 — « P23′/P24 » : budget de navigation de bout en bout, de la géométrie orbiteur–lander à la TRN (remplace P23 et l'ancien P24)

- **Énoncé** : pour une descente directe depuis la NRHO/halo, relier les choix de **conception de mission** (orbite de départ, déphasage $\tau$ orbiteur–lander, instant de DOI et durée du vol balistique, instant de perte du lien RF, altitude de convergence de la TRN $h_{\text{TRN}}$) à la **probabilité de succès** de la chaîne de guidage. Puis choisir ces paramètres sous une contrainte de chance $P(\text{succès}) \ge 1-\varepsilon$ et un budget de $\Delta v$. Sortie : une **spécification** (« si la TRN converge sous 5 km, il faut $\sigma_r \lesssim 300$ m par axe à l'allumage ; cela impose $\tau \in [\dots]$ ou un lien RF jusqu'à $t_c$ »).
- **Preuves** :
  - Seuil mesuré : 90 / 75 / 15 % pour 50 / 300 / 1150 m par axe à l'allumage avec une TRN à 5 km (§0bis). Aucun effet avec une TRN à ≥ 10 km (R10 : 90 %).
  - L'information à l'allumage varie de ×6–7 avec $\tau$, de façon non monotone à cause de l'occultation (Terrain `NOTES_terrain.md` (ii) ; Veille A `veilleA_obs_out.txt`, conjoint 180–1177 m).
  - Elle varie de ×5 avec l'orbite de départ en RF (Halo P3 551 m contre Butterfly 2,6 km à $t_{\text{lead}}$ = 990 s, Théoricien `synth.txt`), et de ×7,6 avec la durée du balistique (Terrain).
- **Déjà fait** :
  - LinCov et calendrier de mesures/TCM : woffindenbarton2023 ; Calkins 2023 (inaccessible) ; Woffinden 2022.
  - CS avec OD en boucle fermée : oguri2026 ; CS à retour de sortie : Qi 2026 (arXiv:2603.29753, Veille A, lu en entier : estimateur et $H_k$ fixés d'avance) et Ridderhof, Okamoto & Tsiotras 2020 (abstract).
  - Information mutuelle dans SCvx, en cislunaire : Wolf 2026 (arXiv:2609.19012, Veille A, lu en entier).
  - Pratique opérationnelle : la géométrie est réglée en opérations et personne ne co-optimise (Newman AAS 24-355, Veille B).
  - **Aucun σ à l'allumage publié pour une lune glacée** (Veille B).
- **Nouveau** : le lien quantitatif « géométrie orbiteur–lander → σ à l'allumage → succès du guidage », avec son **seuil** et l'interaction avec $h_{\text{TRN}}$. C'est la seule interaction non séparable trouvée cette nuit : l'effet de $\tau$ n'existe que si la TRN est tardive.
- **Première expérience (1 nuit)** : remplacer le Gauss–Markov par la covariance du filtre RF du Terrain/Théoricien (avec un biais de distance) propagée jusqu'à $t_c$, puis par une TRN filtrée à partir de $h_{\text{TRN}}$. Faire un MC de la chaîne sur une grille $\tau \times h_{\text{TRN}}$ (≈ 6 × 3 × 20 tirages, ≈ 1 h de calcul sur 2 cœurs). Critère d'arrêt : si le succès est séparable (marche d'escalier en $h_{\text{TRN}}$, indépendante de $\tau$ dès que $h_{\text{TRN}} \ge 10$ km), le candidat redevient un paragraphe du n°1.
- **Risque principal** : se réduire à **un balayage de 2 scalaires** ($\tau$, $h_{\text{TRN}}$) et à de l'analyse de mission. Modèles RF et TRN non sourcés (biais de distance non modélisé, bruit RF 10 m / 1 cm/s supposé).
- **Objection qui tue** : « C'est de la conception de mission et de navigation par LinCov + balayage, pas du guidage. Votre MC repose sur une erreur prescrite, et le seuil de 300 m dépend de votre logique de replanification (une RTI mieux réglée le déplace peut-être) » : R13 teste ce dernier point.
- **Guidage ou conception de mission ?** **Conception de mission / GNC système.** Les variables qui comptent ($\tau$, orbite, coupure du lien, $h_{\text{TRN}}$) sont fixées avant la descente. La seule variable de guidage continue ($t_{\text{lead}}$) est monotone (Théoricien). Un « covariance steering à information imparfaite » n'aurait qu'une décision scalaire à prendre.
- **10 nuits** : oui comme section ou comme papier court (3–4 nuits : filtre, grille, figures). Pas comme problème de recherche en guidage.
- **Intérêt pour Aug** : incertitude/CC moyen à fort (contrainte de chance sur le succès, LinCov) ; théorie faible ; MPC + RL nul. **IAC 2027** : moyen. Il pourrait faire un 2ᵉ papier de session navigation/mission, ou la section « navigation » du n°1. Utile à l'ESA (L4 : orbiteur relais en NRHO).
- **Verdict** : [À CREUSER], remonté de [ÉCARTÉ] grâce au seuil mesuré (§0bis). Probablement une **section du n°1**, peut-être un papier court distinct.

## 4. Candidat 3 — P18 en temps discret (alternative théorique)

- **Énoncé** : brouillon §4.2. (Q-a) La borne de $n_x-1$ nœuds lâches (Luo, Spada & Açıkmeşe, arXiv:2501.06931) survit-elle à une borne de poussée dépendant de l'état $\rho(z)$ ? (Q-b) Existe-t-il un contre-exemple discret pour $\rho'<0$ ?
- **Preuves** : 4 nœuds lâches sur 42, tous sur le coast à ~1 N, gaspillage ~$10^{-7}$ kg (brouillon §4.3) ; relaxation sans perte à $10^{-5}$ près sur les nœuds qui poussent.
- **Déjà fait** : borne constante en discret (Luo et al.) ; en continu avec $t_f$ libre, corollaire direct du Cor. 2 de Blackmore 2012 par $d\tau = \rho(m)\,dt$ (cycle 5 du 13). En discret, ce changement de temps rend les pas dépendants de l'état : la question reste ouverte mais étroite.
- **Nouveau** : une borne discrète ou un contre-exemple d'une page.
- **Première expérience** : recherche de contre-exemple sur double intégrateur 1-D à masse variable (10–60 nœuds), puis notre freinage avec blow-down $k$ = 0,2 / 0,4. Un premier essai a déjà échoué.
- **Risque principal** : rien de prouvable à la nuit, et aucun enjeu pour Encelade.
- **Objection qui tue** : « corollaire de Blackmore 2012 en continu, rien d'observable en discret sur votre problème ».
- **10 nuits** : non planifiable ; un contre-exemple prendrait 1–2 nuits s'il existe.
- **Intérêt pour Aug** : théorie fort, LCvx fort, incertitude nul. **IAC 2027** : faible (plutôt L-CSS / ACC).
- **Verdict** : [À CREUSER], risque élevé. À garder comme sujet de théorie pour l'été.

## 5. Alternatives dans les goûts d'Aug, jugées et écartées

| Alternative | Objection qui tue | Verdict |
|---|---|---|
| MPC réglé par RL / BO (P16) | Tous les réglages sont scalaires monotones ou unimodaux (carte de trivialité) ; le RL n'aurait rien à apprendre que la bissection ne trouve | [ÉCARTÉ] ; la carte **explique pourquoi** (argument pour Tomohiro) |
| CS des TCM vers l'ensemble absorbable (P1′) | Fermé au cycle 4 du 12 : surcoût ≤ 6,3 kg à 3σ pessimiste avec $t_f$ libre ; budget jamais actif | [ÉCARTÉ] |
| Relevé–engagement HDA (P19) | $\Phi_{\text{cov}} \le 1$ : relevé au nadir suffit ; AS-DDTO publié | section du n°1 |
| Dual control / observabilité terminale (P5) | Information en $1/h^2$ qui s'accumule jusqu'au sol : le pointage s'efface ; capteurs pas toujours liés au corps | [ÉCARTÉ] |

## 6. Recommandation

**Un seul papier IAC 2027 : le candidat 1.** Le candidat 2 en fournit la section « navigation et incertitude » : seuil de connaissance à l'allumage en fonction de $h_{\text{TRN}}$, choix de $\tau$ et de l'orbite de départ, contrainte de chance sur le succès. Cette section est appuyée sur le mode d'échec mesuré, pas sur un problème construit. Si la grille $\tau \times h_{\text{TRN}}$ (première expérience du n°2) montre une interaction non séparable robuste à un vrai filtre, le n°2 peut devenir un papier court distinct (session navigation). Le candidat 3 reste l'unique alternative de fond théorique ; il n'est pas recommandé pour l'IAC. **Aucun des trois n'est un problème ouvert de guidage au sens fort** : il faut le dire à Aug.
