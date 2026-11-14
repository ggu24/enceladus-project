# Veille A, cycle 3 : fiche frey2024asrti
Frey, Nurkanović, Diehl, « Advanced-Step Real-Time Iterations with Four Levels – New Error Bounds and Fast Implementation in acados », arXiv:2403.07101v2 (4 juil. 2024, format IEEE CDC/ECC). PDF : https://arxiv.org/pdf/2403.07101 (lu en entier : p1/p.pdf, c1.txt).
Catégorie : `06 MPC et guidage embarque`.

- Th. 6, éq. 12 : l'erreur de la RTI après un saut de paramètre (ici l'état estimé) est bornée par $(\kappa\sigma+\frac{\omega\sigma^2}{2}\|x_{k+1}-x_{lin}\|)\|x_{k+1}-x_{lin}\|$. Elle reste bornée seulement si le saut vérifie $\|x_{k+1}-x_k\|<r_x$ (d'après le Cor. 3.6 de Tran-Dinh 2012).
- L'AS-RTI réduit l'écart $\|x_{k+1}-x_{lin}\|$ en résolvant d'abord un problème avancé, à l'état prédit.
- Le problème avancé est résolu par des itérations multi-niveaux A à D. Leurs bornes sont données par les éq. 13–14, la Prop. 7 et la Prop. 8.
- Chiffres (§V, Fig. 1) : pendule inversé sur chariot, N = 20, 20 scénarios ; l'AS-RTI-A coûte environ 20 % de calcul en plus par pas.
- Ce que le papier ne contient pas : aucune trust region, aucun estimateur, aucune règle liée à l'innovation, aucune application spatiale.
