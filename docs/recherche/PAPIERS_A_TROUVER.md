# Papiers à trouver

Papiers dont la session de nuit avait besoin mais qu'elle n'a pas pu lire en entier : paywall, page bloquée, PDF introuvable. Elle a d'abord cherché une version ouverte (arXiv, HAL, NTRS, page de l'auteur).

## Pour Aug : comment me les donner

1. Dépose le PDF dans `docs/recherche/papiers/` sur la branche `claude/recherche-quotidienne`, en le nommant avec la clé de la ligne (ex. `szmuk2020.pdf`). Le repo est privé, et Claude n'y ajoute jamais de PDF lui-même.
2. Ou colle dans la colonne « Accès » un lien lisible sans connexion.

La nuit suivante lit d'abord ces papiers, met à jour les conclusions qui en dépendaient, puis déplace la ligne dans « Récupérés ».

## À trouver

| Clé | Référence complète (auteurs, titre, revue, année) | DOI ou lien tenté | Pourquoi on en a besoin | Ce qui a bloqué | Demandé le | Accès |
|---|---|---|---|---|---|---|
| mhi2019slim | MHI, IAC-19-C4.3.10 (x50169), propulseur 500 N de SLIM | https://iafastro.directory/iac/paper/id/50169/ | Seul moteur trouvé de notre classe de poussée : modulation par impulsions, impulsion minimale (Q1) | Texte réservé par l'IAF | 2026-11-11 | |
| iac25_98173 | IAC-25 paper 98173, « Enceladus Exploration with Orbiter and Lander: Phase 0 Mission and Spacecraft Design and Challenges » | dl.iafastro.directory | Chiffres du lander L4 (masse, propulsion ; Q14) | Inaccessible | 2026-11-11 | |
| chan2022 | Chan, thèse de doctorat, Universität Bremen 2022 (« defect hull », zones d'atterrissage atteignables, information tangente par les duales) | doi:10.26092/elib/1922 ; media.suub.uni-bremen.de (handle elib/6360) | Menace la plus directe sur le calcul de l'ensemble absorbable (P1′) | PDF ouvert a priori, mais WebFetch bloqué faute de permission à temps | 2026-11-11 | |
| eren2015 | Eren, Dueri, Açıkmeşe, « Constrained reachability and controllability sets for planetary precision landing via convex optimization », JGCD 38(11), 2015 | doi:10.2514/1.G000882 | Ancêtre convexe du calcul d'ensembles commandables (P1′) | AIAA payant, pas de version ouverte trouvée | 2026-11-11 | |
| mcelrath2022 | McElrath, Kennedy, Vaquero, « Final Approach Navigation to Europa: Setting Up for a Successful Landing », JPL 2022 | https://ntrs.nasa.gov/citations/20230005648 | Précision de livraison à l'allumage pour une lune glacée (Q8) | NTRS : notice sans PDF | 2026-11-11 | |
| hernandez2021 | Hernandez & Patel, « Nonlinear Navigation Analysis for a Europa Lander Mission Concept », 2021 | https://ntrs.nasa.gov/citations/20230005622 | MC non linéaires des manœuvres d'approche : antériorité possible pour P1(c) | NTRS : notice sans PDF | 2026-11-11 | |
| bayon2025 | Bayon et al., IAC-25 paper 97395 (lander ESA L4 largué depuis la NRHO) | doi:10.52202/083076-0059 | Scénario de descente L4, masse du lander (Q14) | Abstract seulement | 2026-11-11 | |
| bland2018 | Bland et al., réseau de contrôle Cassini d'Encelade, Earth Space Sci. 5(10):604–621, 2018 | doi:10.1029/2018EA000399 | Précision de la carte d'amers = plancher de l'OD à bord (Q8) | AGU ouvert a priori, mais doi.org bloqué par le proxy | 2026-11-11 | |
| ridderhof2018 | J. Ridderhof, P. Tsiotras, covariance steering pour la descente propulsée martienne (« Minimum-Fuel Powered Descent in the Presence of Random Disturbances »), AIAA SciTech 2018 [année et identité des deux références à vérifier] | doi:10.2514/6.2018-0611 ; https://dcsl.gatech.edu/research/powered-descent-guidance/PDG.pdf (403) | Antériorité directe « CS + descente propulsée » pour P1′ | AIAA payant, pas de version ouverte trouvée | 2026-11-11 | |
| calkins2023 | Calkins, thèse UIUC 2023 (LinCov + algorithme génétique pour un atterrissage lunaire) | https://www.ideals.illinois.edu/items/127648 | Concurrent possible de P1′ | ideals.illinois.edu : refus du proxy | 2026-11-11 | |
| tomita2026 | K. Tomita, P. Elango, A. P. Vinod, S. Di Cairano, A. Weiss, « Powered Descent Decision Making: A Reachability-Steering Approach », AIAA SciTech 2026 (MERL TR2026-014) | doi:10.2514/6.2026-0328 ; https://www.merl.com/publications/docs/TR2026-014.pdf | Risque principal de nouveauté pour P1 (cible = ensemble de faisabilité du freinage) ; a déclassé P8 sur abstract seulement | merl.com : 403 du proxy ; AIAA payant | 2026-11-11 | |
| martinelli2026 | A. Martinelli, C. Buonagura, C. Giordano, F. Topputo, corrections en boucle fermée sous OD (transformation unscented), JGCD 2026 | doi:10.2514/1.G009049 ; postprint re.public.polimi.it | Précédent direct de P1 (corrections statistiques en n-corps) | postprint polimi : 403 du proxy ; AIAA payant | 2026-11-11 | |
| chen2023taes | Chen et al., IEEE TAES 59(5), 2023 (guidage convexe sur processeur durci, ~0,6 s, cité par arXiv:2608.10395) | doi:10.1109/TAES.2023.3271961 | Seul chiffre de temps de calcul sur processeur durci (P3) | IEEE payant (accès ISAE le matin) | 2026-11-11 | |
| johnson2024europa | Johnson et al., « Progress on Development of an Intelligent Landing System for Europa and Other Planetary Bodies », Georgia Tech | https://seal.ae.gatech.edu/sites/default/files/2024-10/Johnson_Progress-on-Development-of-an-Intelligent-Landing-System-for-Europa-and-Other-Planetary-Bodies.pdf | Seul papier trouvé sur l'atterrissage autonome sur une lune glacée | seal.ae.gatech.edu : 403 du proxy | 2026-11-11 | |
| riegelsberger2026ssea | F. Riegelsberger, O. Elsherbiny, C. Manfletti, « ENCORE: Mission Concept for Large-Scale Enceladus Exploration », 5th SSEA, TUM, avr. 2026 | doi:10.14459/2026md1857625 ; https://mediatum.ub.tum.de/node?id=1857625 ; **PDF direct (à ouvrir dans un navigateur)** : https://mediatum.ub.tum.de/doc/1857625/wguy882ijcq8iwie55x1zaamo.1857625.pdf | Source probable de $m_0$, $T_{\max}$, Isp et des tampons (274 kg) ; consigne « vérifier $T_{\max}$ » et QUESTIONS Q3 | mediaTUM : page anti-robot « Access Denied » ; DOI non autorisé ; retenté le 11 nov. (403) | 2026-11-10 | |
| riegelsberger2026iacC4 | F. Riegelsberger, O. Elsherbiny et al., « ENCORE: Water Electrolysis Propulsion System Concept for a Self-Sustaining Enceladus Explorer Mission », IAC-26,C4,9,4, 2026 | https://iafastro.directory/iac/browse/IAC-26/C4/9/ | Poussée, Isp chimique, O/F, capacité des tampons, rallumage / modulation (QUESTIONS Q1, Q3) | Page de session non accessible, pas de PDF ; retenté le 11 nov. (erreur à l'ouverture, id 110592) ; utile aussi pour le RCS | 2026-11-10 | |
| riegelsberger2026iacA3 | F. Riegelsberger, O. Elsherbiny, « ENCORE: Concept for a Self-Sustaining Enceladus Mission », IAC-26,A3,5,7, 2026 | https://iafastro.directory/iac/paper/id/110485/summary/ | Architecture de mission : étage de descente séparé ou non, tampons pleins en orbite ? ; cycle 4 : aucune source publique pour 3 t / 500 N / 370 s / 274 kg (seulement `simulation/descent.py:31-35`) | Page sans abstract ni lien PDF | 2026-11-10 | |
| boone2026 | Boone, Sánchez & Lizy-Destrez, catalogue d'orbites scientifiques pour un orbiteur d'Encelade, Advances in Space Research 2026 | https://pagespro.isae-supaero.fr/stephanie-lizy-destrez/flux-publications-open-science-isae-supaero.html | Table 1 (constantes) et indications éventuelles sur l'accès à la surface ; le repo s'appuie déjà dessus (Table 5) | Non ouvert cette nuit faute de temps ; version ouverte possible sur la page de S. Lizy-Destrez | 2026-11-10 | |

## Récupérés

| Clé | Référence | Lu le | Ce qui a changé après lecture |
|---|---|---|---|
| mao2016 | Mao, Szmuk, Açıkmeşe, IEEE CDC 2016, arXiv:1608.05133 (version ouverte relue avec succès par la nuit, pas de PDF fourni) | 2026-11-11 | Lemme 3 : $\rho\to1$ suppose une erreur de modèle en $o(\Delta)$ ; notre SCvx avait une erreur en $O(\Delta)$ (bug corrigé, journal 2026-11-11) ; aucune borne d'itérations |
