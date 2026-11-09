# Questions ouvertes

Questions à trancher avec Aug. Chaque nuit ajoute les siennes, avec l'avis de Claude et ses sources ; une question tranchée passe en bas avec la décision et la date.

## Ouvertes

### Q1. Borne basse de poussée : $T_{\min} = 150$ N ou $0$ ?
- `simulation/descent.py:38` fixe $T_{\min} = 150$ N (30 % de $T_{\max}$), marqué comme hypothèse ; Tomohiro propose $[0, T_{\max}]$ pour l'instant (réunion du 9 nov.).
- À noter : avec $T_{\min} = 0$, la borne basse non convexe (la couronne) disparaît. La variable d'écart $\sigma$ relâche toujours l'égalité $\lVert u\rVert = \sigma$ qui pilote le débit de masse (Açıkmeşe & Ploen 2007), donc le LCvx garde un rôle, mais son argument principal devient trivial. À vérifier par le théoricien, et à discuter : ce que ça change pour l'intérêt du LCvx dans le papier.

### Q2. Collisions de notation dans la note marée
- $r_1$, $r_2$ désignent à la fois les distances CR3BP à Saturne et à Encelade (`docs/maree-saturne-modele-dynamique.md:30`) et les composantes de la position dans le repère du site (même fichier, ligne 42).
- $k$ désigne le coefficient de marée (ligne 33) et l'indice de pas dans `autonomy/steps.py`.
- Proposition à valider : renommer avant d'écrire le papier.

## Tranchées
