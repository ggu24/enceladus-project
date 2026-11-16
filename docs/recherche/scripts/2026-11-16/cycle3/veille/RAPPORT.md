# Veille ciblée, cycle 3 (P25) : 2 papiers, aucun lu en entier (accès bloqués)

## 1. leung2023tdo : non lu, contenu reconstruit de façon indirecte
- **Réf.** : J. Leung, I. V. Kolmanovsky, « Time-distributed optimization for shrinking horizon MPC », IFAC-PapersOnLine 56(2):9429–9435, 2023 (22e IFAC World Congress) [VÉRIFIÉ : biblio [2] de vanleeuwen2025shmpc]. Éditeur Elsevier/IFAC, en accès ouvert. PII S2405896323005876. DOI 10.1016/j.ifacol.2023.… [SUPPOSÉ : préfixe seul, Crossref bloqué].
- **Tentatives d'accès** :
  - sciencedirect.com/science/article/pii/S2405896323005876 (WebFetch : client_error ; curl /pdf : 403 du proxy) ;
  - api.crossref.org (403 du proxy, autorisation non accordée à temps) ;
  - arXiv (rien sous ce titre ni dans les résultats Kolmanovsky + shrinking horizon) ;
  - ResearchGate (client_error) ;
  - thèse de J. Leung, « Supervisory, Time-distributed, and Optimization-based Strategies for MPC », U. Michigan 2024, deepblue 2027.42/194555, doi:10.7302/23903 : la page ne liste aucun fichier et le lien DOI a été bloqué faute d'autorisation. Le résumé de la thèse confirme un chapitre sur le MPC à horizon décroissant (iterations bound, terminal set) [VÉRIFIÉ : résumé Deep Blue].
- **Ce qu'on en sait par van Leeuwen (arXiv:2512.03410), qui reprend ses hypothèses et preuves** :
  - modèle linéaire $x_{k+1}=Ax_k+Bu_k+d_k$, $U$ convexe fermé, **contraintes d'entrée seules**, pas de contrainte terminale dure (pénalité $\omega\|x\|_P^2$) ;
  - ensemble terminal ellipsoïdal invariant (Hyp. 7 de [2]), perturbation non mesurée bornée par $\|d\|\le\bar d$ (Hyp. 18 de [2]) ;
  - état mesuré, solveur PGM arrêté tôt [VÉRIFIÉ : vanleeuwen §2, Hyp. 4 et 6, §4.1].
  - Le Th. 15 de [2] est l'énoncé dont la preuve est reprise au Th. 2. Il dit : pour toute suite $\beta_i$ avec $\bar V_i=(N-i)\gamma+\omega\alpha-\beta_i$, si $\|w_i\|\le\bar w_i=\pi_i^{-1}\big(\bar V_{i+1}^{1/2}-[\bar V_{i+1}-(\beta_i-\beta_{i+1})]^{1/2}\big)$, alors $V_{N-i}(x_i)\le\bar V_i$ et $F(x_N)\le\alpha$ [VÉRIFIÉ : vanleeuwen §4.1 Th. 2] [SUPPOSÉ : forme identique dans [2], avec $\omega$ fixe].
  - $w_i$ regroupe la perturbation et l'erreur du solveur ($\bar e_i=(\bar w_i-\bar d)/\|B\|$, Cor. 1), et les $\beta_i$ sont fixés hors ligne [VÉRIFIÉ : vanleeuwen §4.1 et « offline implementation in [2] », §5].
- **Menace pour le lemme P25 : partielle.** Le mécanisme existe déjà : une marge libérée entre deux pas, $\beta_i-\beta_{i+1}$, absorbe une perturbation par pas. Il faut citer [2] comme origine.
  - Leur marge est une marge de **coût** (sous-niveau de la fonction valeur). La nôtre est une marge de **poussée**, $\mu_j=(\beta_{j'}-\beta_j)\rho$.
  - Leur « faisabilité » veut dire atteindre $\Omega$. Le PCO reste toujours faisable, puisque seules les entrées sont contraintes.
- **Ce qui reste à nous** [SUPPOSÉ tant que [2] n'est pas lu] :
  1. contraintes dures, terminales et d'état (cône de descente), avec une poussée saturée **par optimalité** (bang-bang de LCvx), alors que [2] a un $U$ fixe sans saturation structurelle ;
  2. un saut **d'estimé** (innovation EKF : gaussien, non borné, corrélé à la covariance) au lieu d'une perturbation de dynamique bornée et d'un état mesuré ;
  3. la version probabiliste : $P(\text{infaisabilité})\le$ queue de $\|K\nu\|$ ;
  4. l'allocation en ligne de $\beta$ selon le calendrier des corrections de navigation (dans [2], $\beta$ est fixé hors ligne) ;
  5. la dynamique non linéaire (gravité, masse variable) dans la boucle RTI.
- **Fiche** : pertinence 5/5 ; catégorie `06 MPC et guidage embarque` ; à relire en priorité dès qu'Aug peut ouvrir ScienceDirect (Th. 15, Hyp. 7 et 18, Prop. 14, §6).

## 2. lu2024rethinking : abstract seulement [SUPPOSÉ : abstract seulement]
- **Réf.** : P. Lu, C. Davami, « Rethinking Propellant-Optimal Powered Descent Guidance », JGCD 47(10):2016–2028, 2024, AIAA, doi:10.2514/1.G008343 [VÉRIFIÉ : notice bib-bvb/Crossref].
- **Version ouverte** : aucune trouvée (arXiv, eScholarship UCSD/SDSU, NTRS ; la thèse Sandoval 2023 ne la contient pas).
- **Contenu (abstract)** : la poussée suit une fonction continue du temps choisie (constante ou linéaire). La méthode indirecte optimise la direction, le temps de vol et les paramètres de la fonction. La consommation reste très proche du bang-bang. Formule : « excellent propellant performance does not appear to be predicated on » un bang-bang.
- **Menace : non.** Il ne contient aucune garantie de faisabilité sous saut d'estimé. Il est en revanche **très utile pour P25** : un profil sous la saturation garde une réserve $\rho$ presque gratuite en ergols, ce qui justifie de fixer $\beta<1$ délibérément.
- **Fiche** : pertinence 4/5 ; catégorie `01 LCvx - atterrissage propulse` ; à lire en entier si un accès AIAA est possible.
