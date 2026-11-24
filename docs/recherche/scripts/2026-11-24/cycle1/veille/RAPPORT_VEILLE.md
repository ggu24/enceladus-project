# Veille ciblée, 24 nov. 2026, cycle 1 (résumé du rapport de l'agent, mis au propre par la session)

Les PDF et les textes extraits sont restés dans le scratchpad de la nuit : rien n'est recopié ici (règle du repo). Résumés dans nos mots, citations < 15 mots.

## Lus en entier (pdftotext)

### iskender2026asr — O. B. Iskender, « Horizon-Dependent Tube MPC for Spacecraft Rendezvous on Elliptical Orbits with Conditional Robust Constraint Satisfaction », Advances in Space Research (accepté), arXiv:2608.08921

- Problème : MPC (Model Predictive Control) à tube pour un rendez-vous sur orbite elliptique (Yamanaka–Ankersen), avec incertitude masse/poussée multiplicative et couloir de sécurité ; motivation : retour d'échantillons martiens.
- Méthode : l'incertitude de poussée est repliée en perturbation additive par pas, $\bar w_j=\bar w+\delta_{m,\max}\lvert B_{k+j}\rvert u_{\max}$ (éq. 12) ; borne de commande nominale resserrée $u_{\min}+\lvert K\rvert\bar e_j\le v_j\le u_{\max}-\lvert K\rvert\bar e_j$ (éq. 17e) ; ensemble terminal ellipsoïdal pour la faisabilité récursive (Th. 2, éq. 21), **non utilisé** dans les MC (Remarque 7) ; repli LQR saturé sur infaisabilité (§3.6).
- Chiffres : 300 essais appariés ; « safe » 95 % au palier ±5 % (MPC nominal 0 %) ; 3 % au palier ±10 % ; OSQP 29,3 ms en moyenne, 548,8 ms au pire (Table 6, §4.6).
- Ce qui bloque (§6.5, §7) : gain $K$ fixe, conservatisme jusqu'à 2,45×, passage multiplicatif → additif calé sur $u_{\max}$, identification en ligne de la perturbation laissée en travail futur.
- Incohérences internes relevées : $\lambda^\star$ = 0,016 (Rem. 8) contre 0,94 (§6.5) ; Table 9 au palier léger défavorable au schéma proposé.
- **Pour nous** : antériorité **partielle** de « réserve de commande dimensionnée par l'incertitude de poussée » (fixe, pire cas, rendez-vous) et du repli sur infaisabilité ; **aucune** pour $\hat\delta$ estimé en ligne, la borne $\min(1-\beta_j,1-\hat\delta)T_{\max}$ et la libération sur virtual control. À citer au §6.6 (Théoricien, Reviewer). Pertinence Encelade 2/5. Catégorie `04 Incertitude - robuste, covariance, chance constraints`.

### winkler2026dog — K. L. Winkler, A. V. Rao, « Computational Method for Desensitized Optimal Guidance Using Direct Collocation », arXiv:2604.23028v2 (parties à IEEE CDC 2024 et AAS/AIAA SFM 2025)

- Guidage à horizon décroissant qui re-résout un problème désensibilisé (pénalité des sensibilités, éq. 19–22 ; remise à zéro de la sensibilité, éq. 29, 32), collocation LGR (GPOPS-II, IPOPT).
- MC rentrée (1000 essais, 1 % sur $H$ et $C_{D0}$) : $\sigma_{\theta_f}$ 0,403° → 0,069° ; CPU par mise à jour 0,62 → 1,80 s ; taux de convergence des mises à jour 100 % (Tables 1, 4, 5 ; éq. 40).
- Problème RLV sans contrainte (§5.2–5.3) : rien sur la faisabilité.
- **Pour nous** : aucune antériorité ; alternative à citer face à l'estimation RLS (désensibiliser plutôt qu'estimer). Idée : rapporter un taux de convergence SCvx par nœud. Pertinence 2/5. Catégorie 04.

### basar2025mssotalg — S. Z. Basar, S. Ghosh, « Robust Fuel-Optimal Landing Guidance for Hazardous Terrain using Multiple Sliding Surfaces », Advances in Space Research (accepté), arXiv:2403.12584v2

- Loi ZEM/ZEV (Zero-Effort Miss / Velocity) à surfaces glissantes multiples et barrières de terrain, Mars ; poussée perturbée de ±5 % ; 300 MC sans taux de succès (moyennes, écarts-types, Tables 2–3).
- Prop. 1 suppose une poussée « suffisamment grande » ; T/W ≈ 4,4 contre 1,47 pour notre lander.
- **Pour nous** : aucune antériorité ; contre-exemple (robustesse triviale à fort T/W). Pertinence 1/5. Catégorie 04.

## Lu en complément (non compté)

- Chadalavada, Green, Williams, Dutta, « Onboard Autonomous Trajectory Planning for Mars Power Descent », présentation AIAA SciTech 2025, NTRS 20240016209 : MC à bord sur 360 trajectoires candidates, notation par temps à poussée maximale et taux de saturation (diapositives 8, 15, 24). Catégorie `07 GNC systeme - hardware, autonomie, missions`.
- **acikmese2007tb** : NASA Tech Brief NPO-42754 (NTRS 20090041645), lu en entier au tour de critique : même algorithme que l'ACC 2006 (feedforward nominal en ligne avec relaxation de l'état initial + feedback hors ligne dimensionné par les bornes d'incertitude, re-solvabilité) ; il prévoit des mises à jour du modèle en ligne. Conséquence : notre contribution 3 ne vaut que comme combinaison (estimé par accéléromètre → borne $\min$ → libération sur virtual control dans une chaîne SCvx d'atterrissage).

## Inaccessibles (retentés cette nuit)

- Açıkmeşe, Carson, Bayard, IJRNC 21(5):563–590, 2011, doi:10.1002/rnc.1613 : Wiley, 403 du proxy (02:16).
- Carson 2008, thèse Caltech, doi:10.7907/S0VN-VE35 : 403 du proxy (02:16).
- Carson, Açıkmeşe, Murray, MacMartin, Automatica 49(5), 2013, doi:10.1016/j.automatica.2013.02.025 : notice Caltech sans fichier.
- Açıkmeşe & Carson, « A Nonlinear Model Predictive Control Algorithm with Proven Robustness and Resolvability », ACC 2006 (Minneapolis) : pas de version ouverte légale (NTRS sans PDF, dépôts JPL en 403) ; la référence « Carson 2006 AIAA GNC » de nos fichiers est peut-être une confusion avec ce papier.

## Recherches faites

API arXiv (≈ 20 requêtes : recursive feasibility landing, powered descent robust thrust, thrust margin, thrust loss, constraint tightening, Europa/Enceladus lander…), filtrées contre 530 identifiants déjà vus ; API NTRS ; WebSearch. Aucun papier 2024–2026 de faisabilité récursive par réserve/libération de poussée en atterrissage hors registre ; aucun MC d'atterrissage avec taux de succès sous dispersion de poussée trouvé (« nous n'avons pas trouvé », pas « il n'existe pas »).
