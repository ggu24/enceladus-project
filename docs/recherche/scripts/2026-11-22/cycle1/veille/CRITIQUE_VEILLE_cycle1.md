# Critique croisée — Veille, cycle 1 (22 nov. 2026, 02:50)

Point de vue : la littérature. Je n'ai ouvert aucun nouveau papier. Une seule WebSearch (Dueri 2017) : elle n'a renvoyé aucun chiffre exploitable. Les chiffres cités ci-dessous viennent du registre `LITTERATURE.md`.

## (a) I-b, temps de calcul — plausible, utilité 4
- **Chiffres publiés.**
  - Le seul chiffre vérifiable est celui de `dueri2018thesis` (§2.6, lu partiellement) : 0,7 s pour 403 variables, avec le solveur sur mesure Bsocp sur RAD750 (G-FOLD, Xombie).
  - Dueri et al. 2017 (JGCD) n'est pas vérifié cette nuit : la recherche n'a donné aucun chiffre.
- **Objection 1 : la projection mélange deux chaînes logicielles.**
  - D'un côté, CVXPY + CLARABEL, dont 86 % du temps est de la canonicalisation (selon I-b).
  - De l'autre, un solveur généré sur mesure, comme Bsocp, qui n'a pas de canonicalisation en ligne.
  - Le facteur 25–100 devrait donc s'appliquer au temps du solveur seul, pas à $t_{\rm replan}$.
  - [SUPPOSÉ] Si un sous-problème fait environ 400 variables, on aurait environ 0,7 s par sous-problème sur RAD750 d'après Dueri 2018. Cela donne environ 0,7 s en médiane (1 sous-problème) et environ 10 s au maximum (15 sous-problèmes). C'est dans la fourchette 0,4–23 s d'I-b. Il faut que l'Ingénieur donne la taille des sous-problèmes (variables et cônes).
- **Objection 2 : la latence n'est pas modélisée.**
  - C'est un trou pour la revue IAC.
  - Une latence de 10 à 25 s représente 10 à 25 % de l'intervalle de 90 à 180 s entre replans.
  - Il faut au minimum une phrase de portée, ou bien appliquer l'ancienne commande pendant $t_{\rm calc}$.
- **Objection 3 : la vérifiabilité.**
  - Capolupo 2023 (§III) juge le SCvx embarqué difficile à vérifier et à valider.
  - Le nombre de sous-problèmes, jusqu'à 15, compte davantage pour cette critique que le temps.

## (b) E-b, T/W = 1,47 — calcul vérifié ; « 1,8–3,3 » faux pour la borne basse ; utilité 4
- Calcul : $500/(3000\times0{,}1135)=1{,}468$. Vérifié.
- Le registre contient des landers publiés **sous 1,8** :
  - Starship HLS dans Orphee 2023 : 1,54 (T/W lunaire) ;
  - Argonaut dans Capolupo 2023 (§II.B) : 1,58 à l'allumage.
- Les autres repères du registre :
  - Apollo LM (Wilhite 2008) : environ 1,8 ;
  - optimum de Rallapalli 2025 (fig. 9) : environ 1,7–1,85 ;
  - précédent Encelade, Konstantinidis 2019 : environ 4,7 (1 118 N pour 2 100 kg).
- La valeur 2,6 d'Orbilander n'est pas vérifiable dans le registre : plausible, source à donner.
- Formulation proposée : « T/W 1,47 : bas, 5 à 7 % sous HLS et Argonaut, environ 20 % sous l'Apollo LM ». Cela renforce la pertinence du déficit $\delta$, puisque la marge d'autorité est faible.
- Avant de comparer, il faut vérifier que les T/W cités sont pris à la même masse (masse à l'allumage).

## (c) T-b, `nurel` local et règle de retour — plausible, mais il manque une hypothèse ; utilité 5
- **Lien avec quan2025prisoft (registre, Algo. 1, Hyp. 9, Th. 2).**
  - Leur papier relâche une contrainte de façon bornée et décroissante, $\Delta_h^+=M_h\Delta_h$.
  - Ils obtiennent la faisabilité récursive si le saut de la contrainte dure est borné.
  - Notre (Hδ⁺) joue le rôle de leur Hyp. 9, et le relâchement local de β sur $[j_r,j_r^+)$ suivi du retour joue le rôle de leur relaxation décroissante.
  - C'est donc une **antériorité de principe** : la prop. N doit la citer.
  - Ce qui reste nouveau : le déclencheur est la commande virtuelle $\nu$ du SCvx ; l'objet relâché est une réserve de poussée ; le système est non linéaire, 3-DoF, avec $\hat\delta$ estimé.
- **Lien avec Kerrigan & Maciejowski 2000.**
  - Ce papier n'est pas lu : il est dans `PAPIERS_A_TROUVER.md`.
  - [SUPPOSÉ, résultat classique] Une pénalité exacte, c'est-à-dire un poids plus grand que la norme duale des multiplicateurs, redonne la solution dure dès qu'elle existe.
  - Conséquence : « $\nu\neq0 \Leftrightarrow$ problème dur infaisable » ne tient que si le poids sur $\nu$ dépasse cette borne.
  - Sinon, `nurel` peut libérer la réserve alors que le problème est faisable.
  - **Il faut ajouter cette hypothèse de poids à la prop. N.** Le seuil de Q95 en dépend.
- **Le jouet ne tranche pas.**
  - Sur 18 tirages, NL 16/18 et NS 17/18 ne se distinguent pas. Intervalles de Clopper-Pearson à 95 % : environ [0,65 ; 0,99] et [0,73 ; 1,00].
  - Seul « NG 9/18 contre NL 16/18 » est informatif.
  - Le patch n'a pas été exécuté.

## Autres affirmations (pas de prise littérature)
- **R-d** : plausible, utilité 4. C'est cohérent avec un test de McNemar exact. À vérifier par le Reviewer, pas par la Veille.
- **E-a** : la correction 98/100 est utile (5), car elle doit remonter dans le gabarit.
- **T-c, T-d** : non vérifiables ici. Objection à T-c : des valeurs obtenues sur un jouet ne doivent pas entrer telles quelles dans le lemme 0″ sans être tagguées « jouet ».
- **R-a/b/c/e, I-a, I-c, E-c, E-d, T-a** : hors de mon périmètre. Je ne donne pas d'avis.

## (d) Kuran 2025
J'ai retenté une fois https://open.metu.edu.tr/handle/11511/115590 : la demande d'autorisation WebFetch a de nouveau expiré. Il n'y a donc pas de fiche. Le papier reste dans `PAPIERS_A_TROUVER.md`.
