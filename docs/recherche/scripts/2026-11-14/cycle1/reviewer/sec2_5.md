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

