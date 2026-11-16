# Veille A (suite), rapport 2 : 16 nov. 2026, 04:20–04:45 (Paris)

Sigles : MPC (commande prédictive), SHMPC (MPC à horizon décroissant), RPI (ensemble robustement positivement invariant), OCP (problème de commande optimale), BRSE (estimation de l'ensemble atteignable en arrière), PGM (méthode du gradient projeté), RTI (itération temps réel), EKF (filtre de Kalman étendu).

Les deux papiers ont été lus en entier à partir du texte extrait. Les pages 2 et 3 du PDF de 2512.03410 ont été relues en image pour vérifier le théorème 2 et l'algorithme du §4.2.

## 1. Résumé
- **schitz2024moveblock** : la faisabilité récursive du SHMPC robuste repose sur un argument de troncature et de tube (Prop. 2, Th. 1). Elle tient seulement si l'écart entre l'état réel et l'état nominal reste dans un ensemble RPI $Z$, sous une perturbation $w\in W$ bornée et un état mesuré. Le papier ne traite ni le saut d'estimation ni l'EKF. Le serrage constant $KZ$ de l'entrée joue le rôle d'une réserve fixe, mais il n'existe pas de $\beta(t)$ libérée en fin d'horizon.
- **vanleeuwen2025shmpc** : ce SHMPC n'a pas de contrainte terminale. Il emploie un poids terminal $\omega_k$ réglable, qui est abaissé en ligne pour améliorer le conditionnement de la hessienne. L'arrivée dans $\Omega$ est garantie si la perturbation (plus l'erreur du solveur) reste sous un budget par pas $\bar w_i$ calculé à partir d'une suite de marges $\beta_i$ (Th. 2).
- Ce budget est construit à partir de l'écart $\beta_i-\beta_{i+1}$, donc de la marge libérée d'un pas à l'autre. C'est la même forme que notre lemme de P25, mais exprimée dans l'espace de la fonction valeur et non dans celui de la poussée. Ce mécanisme vient de Leung et Kolmanovsky 2023 (référence [2] du papier, Th. 15), qui n'a pas été lu.
- Aucun des deux papiers ne prouve la faisabilité sous saut d'état, avec saturation de poussée, en non-linéaire ou sous EKF. La menace de nouveauté est nulle pour la porte et pour $\beta^\star$. Elle est **partielle** pour la forme du lemme de marge, à confirmer par la lecture de leung2023.
- Le coût terminal ajustable évite l'infaisabilité par construction : l'OCP n'a que des contraintes d'entrée et reste toujours faisable. En revanche, il perd la garantie d'arrivée au-delà de $\bar w_i$, comme notre porte molle.

## 2. Affirmations
1. Prop. 2 de Schitz et al. : la solution tronquée $(v_1^*,\dots)$ partant de $z_1^*(k)$ reste faisable en $k+1$ parce que $x_{k+1}\in z_1^*(k)\oplus Z$ (Prop. 1). [VÉRIFIÉ : §III-B, Prop. 1–2]
2. Leurs contraintes sont serrées une seule fois, de façon constante sur l'horizon : $\bar F=F\ominus(Z\times KZ)$. [VÉRIFIÉ : §II-a, éq. (5)]
3. L'invariance de la trajectoire nominale n'est pas requise, car l'horizon décroît (renvoi à Richards et How 2006). [VÉRIFIÉ : §III-A]
4. L'état $x_k$ est supposé mesuré : la contrainte initiale porte sur $x_k\in z_0\oplus Z$, sans estimateur. Le papier ne mentionne ni estimateur ni saut. [VÉRIFIÉ : éq. (6), (8) ; absence vérifiée sur tout le texte]
5. Le Th. 1 donne la faisabilité de $P(x_k,\Gamma(M_{k-1}))$ pour tout $k\in[1,N_0-1]$ et $x_{N_0}\in X_T$, sous réserve d'une faisabilité initiale. [VÉRIFIÉ : §III-C, Th. 1]
6. Coquille dans la preuve du Th. 1 : la dernière ligne écrit « $\in X_T$ » là où il faut « $\subseteq$ ». C'est sans conséquence. [VÉRIFIÉ : fin du §III-C]
7. La réduction des contraintes (approximation intérieure par LP via Farkas) rend le calcul environ 20× plus rapide en boucle fermée (0,102 s contre 0,005 s) pour un surcoût de +0,2 % sur le coût. [VÉRIFIÉ : §IV-B éq. (19)–(21), Tab. I]
8. Les limites annoncées par Schitz et al. sont seulement des essais matériels et l'extension au temps continu. [VÉRIFIÉ : §VI]
9. Van Leeuwen et Kolmanovsky n'imposent pas $\xi_{N|k}\in\Omega$ dans l'OCP. La propriété est obtenue « implicitement par construction ». [VÉRIFIÉ : §2, sous (2c)]
10. Pour tout $x$ dans l'ensemble atteignable en arrière de l'intérieur de $\Omega$, il existe un $\omega_k$ fini tel que $x\in\Upsilon_{N-k}(\omega_k)$. [VÉRIFIÉ : §3, Th. 1 (repris de Limon et al. 2006), éq. (7)]
11. Le Th. 2 donne $F(x_N)\le\alpha$ si $\|w_i\|\le\bar w_i$, avec $\bar w_i=\pi_i^{-1}(\bar V_{i+1}^{1/2}-[\bar V_{i+1}-(\beta_i-\beta_{i+1})]^{1/2})$. Le budget de perturbation est donc créé par la marge libérée entre deux pas. [VÉRIFIÉ : §4.1, Th. 2, éq. (12)–(13)]
12. La perturbation $w_k=d_k+B\Xi_k e_k$ regroupe la perturbation et l'erreur de calcul. Elle n'inclut pas d'erreur d'estimation. [VÉRIFIÉ : §4.1, sous (9)]
13. Le cadre de van Leeuwen et Kolmanovsky est linéaire. $\mathcal U$ est polyédrique, il n'y a **aucune contrainte d'état**, et $\Omega$ est un ellipsoïde de Riccati invariant. [VÉRIFIÉ : §2, Hyp. 1–4]
14. Abaisser $\omega_k$ à horizon fixe fait baisser $\kappa(H_k)$, sous l'Hyp. 7 (unicité des valeurs propres extrêmes, $R=\chi I$). [VÉRIFIÉ : §4.3, Th. 3]
15. Les limites annoncées sont les suivantes : l'effet conjoint d'un allongement de l'horizon et d'un $\omega$ plus bas est laissé en travail futur [§3] ; $\{\bar w_k\}$ n'est pas précalculable hors ligne [§4.2] ; les bornes d'itérations sont pires sur les 4 premiers pas, avec un démarrage à zéro [§5]. [VÉRIFIÉ]
16. Pour P25, notre lemme se reformulerait en tube à serrage variable dans le temps, $\bar F_k=F\ominus(Z_k\times KZ_k)$, dont la réserve $\beta(t)$ serait le complément. La couverture de 100 % du tube ne s'obtiendrait que si le saut de l'EKF est borné dans $Z_k$. [SUPPOSÉ]

## 3. Fiches
| clé | référence | catégorie | pertinence | menace |
|---|---|---|---|---|
| schitz2024moveblock | P. Schitz, J. C. Dauer, P. Mercorelli, « Robust Maneuver Planning With Scalable Prediction Horizons: A Move Blocking Approach », IEEE Control Systems Letters, 2024, doi:10.1109/LCSYS.2024.3414971, https://arxiv.org/pdf/2408.08020 | `06 MPC et guidage embarque` (le second choix serait 04, avec schitz2026shmpc) | 3 | non |
| vanleeuwen2025shmpc | S. van Leeuwen, I. Kolmanovsky (Univ. du Michigan ; JHU APL), « Suboptimal Shrinking Horizon MPC with a Lower Hessian Condition Number from Adjustable Terminal Cost », arXiv:2512.03410 [math.OC], 3 déc. 2025. Prépublication sans DOI ni revue indiquée. https://arxiv.org/pdf/2512.03410 | `06 MPC et guidage embarque` | 3 | partielle (forme du lemme, via leung2023) |

- **schitz2024moveblock**
  - Problème : un SHMPC robuste à horizon long (300 pas) sur un calculateur embarqué.
  - Méthode : tube RPI, *move blocking* variable dans le temps qui garde au plus $\bar N_{max}$ entrées par découpage des intervalles (éq. (11)–(13)), et approximation intérieure des contraintes.
  - Essai : un hélicoptère 2D qui se pose sur une pente de 25°.
  - Pour P25 : la faisabilité récursive à horizon décroissant est prouvée, mais seulement sous $w\in W$ borné et absorbé par un tube constant, avec un état mesuré, en linéaire et sans RTI. Rien sur la porte « atterrir où l'on est ».
- **vanleeuwen2025shmpc**
  - Problème : réduire le nombre d'itérations du PGM dans un SHMPC soumis à des perturbations.
  - Méthode : $\omega_k$ abaissé en ligne tant que la marge $\beta_k'>0$ (algorithme du §4.2).
  - Essai : amortissement de nutation d'un satellite à 2 états, $N=200$. Les flops tombent de $2{,}19\times10^7$ à $1{,}24\times10^7$.
  - Pour P25 : c'est l'analogue « coût terminal » de notre porte molle. Il évite l'infaisabilité mais ne règle ni la saturation (pas de contrainte d'état) ni le saut de navigation.

## 4. Ce qui n'a pas marché
Les équations du texte extrait étaient en partie déformées, notamment l'éq. (6) et le Th. 1 de Schitz. Leur sens a été reconstitué à partir du contexte, sans ouvrir le PDF de 2408.08020. Leung et Kolmanovsky 2023 (IFAC-PapersOnLine 56(2):9429), source du budget $\bar w_i$, n'a pas été lu. C'est la **prochaine lecture prioritaire** pour la menace sur le lemme.

## 5. Livrables
Ce fichier. Le repo n'a pas été modifié.
