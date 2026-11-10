# Littérature

Le registre de tous les papiers trouvés par les nuits, une ligne par papier. Il sert à ne jamais reprendre un papier déjà vu. Une ligne n'est ajoutée que si le papier a réellement été ouvert, jamais cité de mémoire, et le résumé est écrit avec nos propres mots.

## Catégories (dossiers PDF dans `~/Documents/claude_papers/` sur le Mac d'Aug)

| Dossier | Contenu |
|---|---|
| `01 LCvx - atterrissage propulse` | Lossless Convexification, powered descent guidance |
| `02 SCvx, PTR - convexification sequentielle` | Successive Convexification, Penalized Trust Region, GuSTO, temps final libre, 6-DoF |
| `03 Convexe + learning` | warm start appris, réseaux qui approchent l'optimiseur, RL (Reinforcement Learning) pour régler un MPC |
| `04 Incertitude - robuste, covariance, chance constraints` | covariance steering, contraintes en probabilité, tube MPC, guidage robuste |
| `05 Petits corps et lunes - dynamique, 3 corps, NRHO` | astéroïdes, lunes glacées, CR3BP, NRHO (Near-Rectilinear Halo Orbit), atterrissage sur petits corps |
| `06 MPC et guidage embarque` | temps réel, solveurs embarqués, calcul de vol, implémentation |
| `07 GNC systeme - hardware, autonomie, missions` | processeurs de vol, architecture d'autonomie, retours de missions, feuilles de route |
| `08 Revues et bases` | surveys, tutoriels, papiers fondateurs |

Un papier va dans un seul dossier, celui de sa catégorie principale. Une nouvelle catégorie n'est créée que si au moins 3 papiers ne rentrent nulle part. Nom de fichier : `AAAA_Auteur_titre-court.pdf`.

## Registre

| Clé | Papier (auteurs, titre, venue) | Année | Lien ou DOI | Catégorie | Problème attaqué | Ce qui bloque encore | Accès | PDF sur le Mac | Ajouté le |
|---|---|---|---|---|---|---|---|---|---|

La colonne Accès vaut `intégral` ou `abstract seulement`.

## Nuit du 10 nov. 2026 (ancien format)

Ces papiers ont été lus avant la mise en place des catégories. La prochaine nuit leur attribue une catégorie quand elle télécharge leurs PDF.

| Papier | Lien | Lu le | Ce qu'il apporte | Ce qu'on peut reprendre | Limites pour Encelade |
|---|---|---|---|---|---|
| Szmuk & Açıkmeşe 2018, SCvx 6-DoF à temps final libre (Mars) | https://arxiv.org/abs/1802.03827 | 2026-11-10 (texte intégral) | Dilatation du temps $\tau\in[0,1]$, trust region souple, virtual control, STM exacte | Dilatation, virtual control, trust region (absents du SCvx Ryugu) | Une seule dilatation, grille uniforme : inadapté à des heures de balistique + minutes de freinage |
| Kamath et al. 2022, SeCO multi-phase | https://arxiv.org/abs/2212.00375 | 2026-11-10 (texte intégral) | SCP multi-phase, une dilatation par phase, phase balistique à poussée nulle imposée, transitions déclenchées par l'état | Patron direct « balistique ($t_c$ libre) + freinage ($t_b$ libre) » | Près de la surface, gravité terrestre ; pas de CR3BP |
| Elango et al. 2024, CT-SCvx | https://arxiv.org/abs/2404.16826 | 2026-11-10 (texte intégral, partiel) | Dilatation continue, grille arbitraire, contraintes en temps continu par état auxiliaire | Altitude garantie entre les nœuds (Butterfly passe 0,6 m sous la sphère) | Borne de violation liée au plus petit pas |
| Malyuta et al. 2021, tutoriel « Convex optimization for trajectory generation » | https://arxiv.org/abs/2106.09125 | 2026-11-10 (texte intégral, partiel) | LCvx (théorème avec $\rho_{\min}>0$), section dorée sur $t_f$, SCvx/PTR/GuSTO | Section dorée sur $t_f$ pour un LCvx terminal | Rien sur $\rho_{\min}=0$ ni sur les phases balistiques |
| Malyuta, Yu, Elango, Açıkmeşe 2021, revue | https://arxiv.org/abs/2108.02335 | 2026-11-10 (texte intégral, partiel) | Revue LCvx/SCP, recherche linéaire sur $t_f$ | Vue d'ensemble | §3.3 petits corps non lue |
| Luo, Spada & Açıkmeşe, LCvx en temps discret | https://arxiv.org/abs/2501.06931 | 2026-11-10 (texte intégral) | En discret, la relaxation peut être violée sur au plus $n_x-1$ nœuds ; correction par projection | Vérifier le lossless nœud par nœud, surtout aux commutations | Autre classe de contraintes (pointage), $t_f$ fixé |
| Tafazzol & Taheri 2025, SCP à maillage adaptatif | https://arxiv.org/abs/2511.08837 | 2026-11-10 (texte intégral) | Dilatation par intervalle, $\tilde T = T s/m$, halo L2 → halo L2 en CR3BP avec 11 commutations obtenues sans les imposer | Variable $\tilde T$ qui garde le coût linéaire avec $s$ libre | Poussée faible, transfert orbital, pas d'atterrissage |
| Pilipovsky 2026, covariance steering à temps libre | https://arxiv.org/abs/2603.14868 | 2026-11-10 (texte intégral) | Dilatation par intervalle + SCvx* | Idée de grille physique adaptative | Bornes de dilatation étroites (0,4–1,6) : insuffisant pour heures/minutes |
| Wang 2026, SCP en ligne pour l'alunissage | https://arxiv.org/abs/2607.02750 | 2026-11-10 (texte intégral, partiel) | Lossless démontré pour $T_{\min}=0$ (thm 6.2), $t_f$ fixé, $g$ constant | Citer : le lossless à $T_{\min}=0$ n'est pas nouveau | Temps continu, LTI, pas de contraintes d'état |
| Aklan et al. 2026, descente lunaire intégrée | https://arxiv.org/abs/2604.23013 | 2026-11-10 (texte intégral) | LCvx + SCvx, $t_f$ libre, profils poussée–balistique–poussée | Comparaison de structure | $T_{\min}=800$ N, ne part pas d'une orbite |
| Mahajan & Condon, AAS 22-063, alunissage depuis NRHO | https://ntrs.nasa.gov/api/citations/20220001869/downloads/HLSIntPDA_Mahajan.pdf | 2026-11-10 (texte intégral) | NRHO → LLO → DOI → descente propulsée, tir multiple Copernicus/SNOPT ; l'optimisation de bout en bout gagne ~37 kg | Argument « bout en bout bat l'enchaînement » | Non convexe ; ordres de grandeur lunaires |
| Regantini et al., SCP convexe autour d'une NRHO | https://arxiv.org/abs/2505.07521 | 2026-11-10 (texte intégral) | SCP en CR3BP, flot polynomial précalculé (algèbre différentielle), temps libre | Flot précalculé pour le vol balistique de 6 h | Rendez-vous, pas d'atterrissage |
| Kumagai & Oguri 2025, covariance steering séquentiel en CR3BP | https://arxiv.org/abs/2502.01907 | 2026-11-10 (texte intégral) | SCvx* NRHO → halo, non-linéarité dominée par le survol proche | Analogue de notre passage au périapse | Poussée faible, pas d'atterrissage |
| Shimane, Elango, Weiss 2026, vol en formation sur NRHO | https://arxiv.org/abs/2603.09183 | 2026-11-10 (texte intégral, partiel) | SCP en éphémérides, contraintes en temps continu par slacks isopérimétriques | Contraintes d'altitude entre les nœuds | Pas d'atterrissage |
| Konstantinidis 2019, thèse UniBw (GNC d'atterrissage, Encelade) | https://athene-forschung.rz.unibw-muenchen.de/doc/128251/128251.pdf | 2026-11-10 (texte intégral, partiel) | Désorbitation vers un périapse à ~5 km au-dessus du pôle Sud, impulsion ~180 m/s, G-FOLD (LCvx, $t_f$ libre) sur 1–1,5 km, $g$ constant ; lander 2100 kg, 1118 N, Isp 220 s | Précédent Encelade à citer et à comparer | Pas de CR3BP, $g$ constant, T/W ≈ 5 |
| Wilhite et al., AIAA 2008-6939, Lunar Module Descent Mission Design | ssdl1.gatech.edu (PDF ouvert, lien relevé par la Veille) | 2026-11-10 (texte intégral) | T/W lunaire de l'Apollo LM ≈ 1,8 | Comparaison : le T/W 1,47 d'ENCORE est bas | — |
| Page projet ENCORE (O. Elsherbiny) | https://omarelsherbinyyy.github.io/enceladus.html | 2026-11-10 (page web) | Ergols H2/O2 par électrolyse, tampons, « tank capacity caps each burn », moteur fuel-rich | Lecture du budget 274 kg (QUESTIONS Q3) | Ni poussée, ni masse du lander, ni Isp chimique |
| Malyuta & Açıkmeşe 2019, LCvx à commandes semi-continues | https://arxiv.org/abs/1911.09013 | 2026-11-10 (abstract seulement) | $\lVert u\rVert = 0$ ou dans $[\rho_1,\rho_2]$ | Si on revient à $T_{\min}>0$ avec extinctions | [SUPPOSÉ : abstract seulement] |
| Elango, Vinod, Di Cairano, Weiss, AIAA SciTech 2025 (MERL TR2025-008) | https://merl.com/publications/TR2025-008 | 2026-11-10 (abstract seulement) | CT-SCvx 6-DoF à temps libre, exemple lunaire | — | [SUPPOSÉ : abstract seulement] |
| Zimmer (JPL), IAC-18,A7,2,4, Landing on Europa | https://iafastro.directory/iac/paper/id/46804/abstract-pdf/IAC-18,A7,2,4,x46804.brief.pdf | 2026-11-10 (abstract seulement) | Désorbitation propulsive, approche propulsée, descente verticale, sky crane | Architecture lune glacée | [SUPPOSÉ : abstract seulement] |
| Belloni & Lavagna, IAC-23,B4,8 (TASTE/Deimos) | https://iafastro.directory/iac/archive/browse/IAC-23/B4/8/80124/ | 2026-11-10 (abstract seulement) | MPC convexe linéarisé en repère tournant, gravité polyédrique | Piste MPC | [SUPPOSÉ : abstract seulement] |
