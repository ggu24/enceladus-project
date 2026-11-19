# Notes de lecture — Veille ciblée, cycle 2 (19 nov. 2026, 03:40–04:30)

Angle du cycle : rendre la réserve $\beta^\star$ utile contre un déficit de poussée $\delta$ (poussée réelle $=(1-\delta)\times$ commandée). Deux papiers neufs, lus en entier (absents de `LITTERATURE.md`, `A_TELECHARGER.md` et `PAPIERS_A_TROUVER.md` : grep négatif sur « Green », « Lindberg », « control allocation », « Avvenire », « LM-8 », « descent propulsion system »).

Symboles nouveaux, locaux à ces notes : $\theta_i$ (efficacité estimée du moteur $i$ chez Green, rapport poussée réelle / poussée commandée, donc $\theta=1-\delta$ pour un moteur unique) ; FTP = Fixed Throttle Position (position de manette fixe, ≈ 92,5 % de la poussée nominale pour le DPS) ; DPS = Descent Propulsion System (moteur de descente du LM).

---

## 1. green2018acp — Green & Lindberg, « Adaptive Control Allocation for Powered Descent Vehicles », AIAA SciTech 2018 (GNC Conference), Kissimmee, 8–12 janv. 2018

- PDF ouvert : https://ntrs.nasa.gov/api/citations/20190000440/downloads/20190000440.pdf (NTRS 20190000440, rapport NF1676L-27417). 14 p. Lu en entier (pdftotext, `dl_acp/acp.txt`, 633 lignes).
- Éditeur : AIAA. DOI : non trouvé ce soir [SUPPOSÉ : de la forme 10.2514/6.2018-xxxx, non vérifié].

**Problème.** Un véhicule de descente propulsée (PDV) doit encaisser en vol une panne ou une dégradation de moteur, sans redondance matérielle (§I). Le MSL n'était pas conçu pour survivre à une panne moteur (§I, réf. 2).

**Mission / modèle.** Atterrisseur humain martien (Evolvable Mars Campaign) : 46,4 t dont 9,5 t d'ergols, 8 moteurs fixes de 100 kN, guidage en virage gravitationnel puis descente verticale ; POST2 6-DoF ; départ à 3 559 m, 471 m/s (§II, Fig. 2–3). La commande de guidage reste entre 20 et 80 % de la poussée max pour laisser de la marge au contrôle (§II) — **une réserve de manette fixée à la main, comme everett2020throttle**.

**Méthode.**
- Modèle d'allocation $F_c=TQ+B$ (éq. 10) : $Q$ contient $T_{\max}$, les efficacités $\theta_i$ par moteur et les bras de levier ; $B$ est un biais force/moments (éq. 10e).
- Force et moments « mesurés » reconstruits depuis l'IMU : $F_x=m(a_{\text{sensed},x}+\dots)$ (éq. 15–17). **C'est exactement l'estimation de poussée par l'accéléromètre** de notre `dhat.diff`, multipliée par la masse.
- Moindres carrés séquentiels dans le domaine fréquentiel (SLSFD, éq. 3–9, d'après Klein & Morelli), bande < 12 Hz ; le biais est estimé à part par moindres carrés temporels, car la transformée de Fourier l'élimine (§IV.B).
- **Point clé (§IV.C)** : sans excitation, les 8 commandes de manette sont trop corrélées pour que les $\theta_i$ soient identifiables. Les auteurs injectent une manœuvre de multisinus orthogonaux (éq. 22, SIDPAC). La plus petite manœuvre suffisante : 1,5 s, amplitude 5 % de manette (§V.A, Fig. 4–5, Conclusion).
- La manœuvre démarre au moment de la panne (détection supposée instantanée, §V.A).

**Résultats.**
- Perte totale du moteur 4 : avec mise à jour du modèle, contact à 0,1 m/s, 3° et 2° des cibles (§V.A, Fig. 5a).
- MC de 2 000 tirages sur les seules erreurs d'IMU (LN-200, MIMU, HG9900) : erreur d'ajustement 0,08–0,17 avec la manœuvre minimale, 0,02–0,03 avec la manœuvre de 4 s à 30 % (Tab. 3, 5). Le bruit d'accéléromètre domine (corrélation 0,959, Tab. 2) ; avec la grande manœuvre, biais et facteur d'échelle de l'accéléromètre prennent le dessus (Tab. 4).
- Sans adaptation : perte totale → impact à 15,5 m/s ; moteur bloqué plein gaz → culbute, ≈ 25 m/s ; **perte de 50 % d'un moteur → vitesse respectée mais pente −79,1° au lieu de −90°** ; avec adaptation, les trois cas atteignent la cible (§VI, Fig. 6).

**Ce qui bloque encore (d'après les auteurs, §VII, dernier paragraphe).** (i) Remplacer le lissage par un vrai filtre de navigation ; (ii) une logique de détection pour déclencher la manœuvre ; (iii) l'effet de la dynamique moteur sur l'estimation ; (iv) les interactions panache / écoulement.

**Chiffres de dispersion de poussée.** Aucun chiffre réaliste : uniquement des pannes (0 %, 50 %, 100 % de perte, plein gaz). [VÉRIFIÉ : lecture complète ; aucune dispersion de régime établi ou transitoire]

**Pertinence pour notre $\delta$ (0/30 à 2 %) : 4/5.**
- Antériorité pratique de l'estimation de l'efficacité moteur par l'IMU, réinjectée dans le modèle du guidage et du contrôle (éq. 10–17). À citer pour $\hat\delta$ : notre remède n'est pas nouveau en soi ; sa nouveauté possible est l'injection dans la **borne** du sous-problème convexe, $(1-\beta_j)(1-\hat\delta)T_{\max}$, avec un certificat P25.
- **Observabilité, à transposer** [SUPPOSÉ : raisonnement, non testé]. Chez nous, le moteur est unique et la poussée est **saturée au max sur les nœuds 9–39**. La manette est donc constante sur l'arc où $\delta$ compte. L'accéléromètre voit $(1-\delta)T_{\max}/m$ : $\hat\delta$ reste identifiable si $m$ est connue, mais il se confond avec (a) l'erreur de masse, (b) le facteur d'échelle et le biais de l'accéléromètre le long de l'axe de poussée, comme le terme $\theta_b$ de Green (éq. 12). Ordre de grandeur : un facteur d'échelle de quelques centaines de ppm vaut quelques $10^{-2}$ % ; c'est négligeable devant $\delta_{\max}\approx0{,}6$ %, mais un biais d'accéléromètre $b$ se traduit en $\Delta\hat\delta\approx b\,m/T_{\max}$, soit ≈ 0,6 % pour $b=10^{-3}$ m/s² à 3 t et 500 N. À vérifier dans `dhat.diff` : quel biais d'accéléromètre le simulateur tire-t-il ?
- Pas besoin de manœuvre d'excitation pour un moteur unique (le problème de corrélation de §IV.C vient des 8 moteurs). [SUPPOSÉ]

---

## 2. avvenire1972a14dps — Avvenire & Wood (TRW pour NASA MSC), « Apollo 14 Mission Report, Supplement 5: Descent Propulsion System Final Flight Evaluation », MSC-04112 Suppl. 5 / NASA-TM-X-69491, sept. 1972

- PDF ouvert : https://ntrs.nasa.gov/api/citations/19730021081/downloads/19730021081.pdf (NTRS 19730021081). 73 p. scannées (OCR). Texte §1–§10 lu en entier (`dl_a14/a14c.txt`) ; tableaux 3 et 4 lus sur l'image (pdftoppm, pages PDF 30–31). **Les figures 11–27 (pages PDF 34–56) sont illisibles** à la résolution OCR (courbes sur papier millimétré, axes non lisibles) : je ne cite aucune valeur des figures.
- Pas de DOI (rapport technique NASA).
- Hors fenêtre 2022–2026, mais c'est un **retour de vol** demandé (Apollo LM descent engine) et le seul document ouvert lu qui donne une poussée mesurée en vol contre la prédiction.

**Problème / mission.** Reconstruction après vol des performances du DPS du LM-8 pendant la descente d'Apollo 14 (5 févr. 1971) (§1). Durée de la descente : ≈ 765 s (§3).

**Méthode.** Programme d'analyse propulsive Apollo (PAP), estimateur à variance minimale qui réconcilie l'accélération de poussée (données ΔV du LGC), les pressions d'interface et la jauge d'ergols (§4, Analysis Technique). La partie manette (throttled) n'est pas reconstruite par variance minimale : simulation pilotée par la tension de commande mesurée, avec paramètres ajustés à la main (§4, §5).

**Chiffres de dispersion de poussée (en % de la poussée prédite).**

| Phase | Prédit | Reconstruit | Écart | Source |
|---|---|---|---|---|
| FTP, FS-1 + 43 s | 9 792 lbf | 9 861 lbf | **+0,70 %** | Tab. 3 (image p. 23) |
| FTP, FS-1 + 373 s | 9 901 lbf | 9 990 lbf | **+0,90 %** | Tab. 3 |
| FTP, conditions d'entrée standard, contre l'essai de réception | 9 732 lbf | 9 802 lbf | **+0,8 %** (Isp −0,06 %, rapport de mélange +0,3 %) | §2, §4 « Engine Performance at Standard Inlet Conditions » |
| Manette ≈ 60 %, FS-1 + 396 s | 6 159 lbf | 6 003 lbf | **−2,5 %** | Tab. 4 (simulation, pas reconstruction) |
| Manette ≈ 37 %, FS-1 + 606 s | 3 726 lbf | 3 697 lbf | **−0,8 %** | Tab. 4 (idem) |

- En régime établi à FTP, les écarts restent dans 1 % des prédictions (§4, Analysis Results). Les auteurs les attribuent en partie à la pression régulée, réelle ≈ 1 psi sous la prédiction (§4). Ils les jugent dans la répétabilité moteur et dans la spécification (§4).
- Isp effectif moyen : +0,1 s au-dessus de la prédiction, dans l'incertitude 1σ (résumé NTRS, §2). Incertitude prédite 3σ sur l'Isp effectif : ±5,91 s (≈ ±2 % de 302 s) (§6).
- Les valeurs en manette sont **moins fiables** : simulation sans ajustement à variance minimale, poussée de commande en partie perdue (trou de télémesure de 530 à 580 s) et accélération simulée supérieure à la mesurée sur cette plage (§4, Critique). Le « prédit » du Tab. 4 est en outre une prédiction refaite après coup avec la poussée FTP élevée (§5). Je ne prendrais donc pas −2,5 % comme une mesure.
- **Conséquence en vol (§5)** : la remise des gaz (throttle recovery) a eu lieu **10 s plus tôt que prédit, à cause de la poussée élevée à FTP**. Autrement dit, le guidage P63, à durée libre, a absorbé +0,8 % de poussée en avançant la sortie de FTP. Notre chaîne, à $t_b$ fixe, n'a pas ce degré de liberté.
- **Transitoires (§9)** : démarrage à manette minimale, 2,14 s jusqu'à 90 % du régime (spécification 4,0 s) ; passage de 14 % à FTP en ≈ 1 s ; FTP → 59 % en ≈ 0,5 s ; en P66, ≈ 60 changements entre 28 et 33 % en 123 s, chacun en général < 0,30 s. Arrêt : 1,07 s jusqu'à 10 % (§9).
- Réserve à l'arrêt : 60 s de vol stationnaire jusqu'à épuisement du combustible d'après l'analyse, 77 s d'après la jauge (§7).

**Ce qui bloque encore (d'après les auteurs).** Mesures défaillantes : dérive du capteur de pression chambre, jusqu'à ≈ 5 psi, inutilisable ; biais des pressions d'interface (−0,9 et −2,1 psi) ; jauge d'ergols hors spécification (attendu d'après les essais WSTF) (§2, §4 Critique, §7). Le régime manette ne se reconstruit pas finement : la poussée varie trop vite (§4).

**Pertinence pour notre $\delta$ : 4/5.**
- Ordre de grandeur réaliste du **biais de régime établi** d'un moteur mûr, calibré sur banc : $|\delta|\lesssim1$ % (+0,7 à +0,9 % sur ce vol, et de signe **favorable**). Cohérent avec moore1967apollo (registre l. 105 : incertitude +1/−2 % à FTP) et avec kumar2025thrdyn (±2 N sur 800 N, soit 0,25 % établi ; ±20 N, soit 2,5 % en transitoire).
- Notre test à $\delta=2$ % correspond au **bord pessimiste** de la bande de conception Apollo (−2 %), pas à un écart typique observé. Le seuil $\delta_{\max}\approx0{,}6$ % du Théoricien est en revanche **sous** l'écart réellement observé sur Apollo 14 (0,8 % ; ici en excès, mais un écart de même taille en déficit est plausible). Ce point plaide pour que le remède $\hat\delta$ soit dans la configuration de référence, pas en option.
- Pour un petit moteur de 500 N (ENCORE), aucun chiffre ouvert lu : il faut extrapoler [SUPPOSÉ].

---

## 3. Açıkmeşe, Carson & Bayard 2011 (IJRNC 21(5):563–590, doi:10.1002/rnc.1613)

**Version ouverte légale : non trouvée.**
- NTRS : 0 résultat sur trois requêtes (« robust model predictive control incrementally conic », « Acikmese Carson Bayard robust MPC », « incrementally conic nonlinear systems ») [VÉRIFIÉ : API NTRS].
- arXiv : 0 résultat sur le titre « incrementally conic » [VÉRIFIÉ : API arXiv].
- Recherche web (JPL TRS, Caltech authors, page d'auteur) : uniquement des notices de catalogue (bib-bvb, UTB, bibbase, zendy) [VÉRIFIÉ : WebSearch ×3].
- Caltech (thesis.library.caltech.edu) est bloqué par le proxy en curl (403).
- Abstract, d'après la notice bib-bvb lue par WebFetch : le MPC est robustement stabilisant pour des termes incrémentalement coniques et des perturbations bornées. Sa commande a deux parts : une anticipation calculée en ligne sur le modèle nominal, et une rétroaction calculée hors ligne par des LMI, qui garde l'état dans des tubes invariants autour du nominal. Le domaine d'attraction est celui où le problème nominal est faisable. [SUPPOSÉ : abstract seulement]

**Papier apparenté consulté (pas la cible) : Carson, Açıkmeşe, Murray & MacMynowski, « A Robust MPC Algorithm with a Reactive Safety Mode », 17e IFAC World Congress, Séoul, 2008.** PDF des actes IFAC hébergé sur skoge.folk.ntnu.no, consulté **par WebFetch seulement** (résumé par le modèle de l'outil, **non lu en entier par moi**). [SUPPOSÉ : résumé WebFetch]
- Re-résolvabilité : Lemme 1 (§3.3), preuve renvoyée à Açıkmeşe & Carson 2006.
- Marge de commande : **partition fixe** $U_o+U_f\subseteq U$ (éq. 5). $U_o$ est la commande d'anticipation, $U_f$ celle de la rétroaction de tube. Exemple (§5) : $\lVert u_o\rVert\le1{,}2$ et $\lVert u_f\rVert\le0{,}2$ pour une limite de 1,4.

**Comparaison avec P25** (`docs/recherche/scripts/2026-11-17/cycle1/theoricien/lemme_P25_v2.md`, H3 l. 51, Lemme 1 l. 72–78, preuve §4.4 l. 186–187). [SUPPOSÉ : fondée sur l'abstract 2011 et un résumé 2008]
- **Point commun.** Une part de la borne de commande est réservée, et cette réserve garantit la re-résolvabilité. C'est la même famille que la marge $\beta_j$ : une **contrainte resserrée sur la commande**.
- **Différences.**
  1. Chez Açıkmeşe et al., la marge est **fixe**. Elle est consommée **en continu** par une rétroaction hors ligne. Dans P25, aucune rétroaction auxiliaire : la marge $\beta_{j'}-\beta_j$ est **libérée par paliers**, à chaque replanification, au profit du nouveau plan (H3, $\mu_j=(\beta_{j'}-\beta_j)\min_k\bar a_k$).
  2. Leur incertitude est un terme incrémentalement conique de la dynamique, ou une perturbation bornée. Celle de P25 est un **saut d'estimé** $\delta$ de l'EKF entre deux replanifications, traité par un certificat calculable $m_j(\delta)$ (SOCP).
  3. Leur tube est dimensionné par des LMI hors ligne. P25 alloue $\beta_j$ à budget fixe (programme log-concave).
- **Pour le déficit de poussée.** Un $\delta$ persistant non estimé est une **incertitude multiplicative sur la commande**, $u_{\text{réel}}=(1-\delta)u$. Dans un cadre de tube, on le couvrirait par une marge fixe $U_f$ consommée en permanence. Avec $\hat\delta$, on resserre plutôt la borne : $(1-\beta_j)(1-\hat\delta)T_{\max}$. Seul l'écart $\varepsilon=\delta-\hat\delta$ reste à couvrir, comme un saut. C'est l'angle (c) du Théoricien.
- Il faut lire le texte de 2011 pour confirmer que la marge y est bien fixe et non décroissante.
