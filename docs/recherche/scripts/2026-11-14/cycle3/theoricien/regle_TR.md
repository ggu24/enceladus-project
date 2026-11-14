# Règle de trust region de la RTI adaptée à l'innovation (Théoricien, cycle 3, 14 nov. 2026)

Implémentée dans `mc_term.py` (copie de `cycle2/reviewer/mc_term.py`), options `kappa=` et `Delta=` (valeur par défaut `kappa=0` : comportement du Reviewer inchangé).

## Règle
À la replanification au nœud $j$ :
- $\bar x_j$ est l'état de référence propagé par le plan courant au nœud $j$ (`X[0]` avant écrasement).
- $\hat x_j$ est l'estimé de navigation.
- L'innovation de replanification vaut $\delta_j=\lVert S_x^{-1}(\hat x_j-\bar x_j)\rVert_\infty$, avec $S_x$ = (1 km, 1 km, 1 km, 0,1 km/s ×3, 1).

La trust region est alors
$$\Delta_j=\max\big(\Delta_0,\ \kappa\,\delta_j\big),\qquad \Delta_0=0{,}5,\ \kappa=1{,}5,$$
avec au plus `kmax` = 3 résolutions si $\nu > 10^{-6}$ (inchangé).

## Pourquoi
1. **La TR fixe est infaisable sans $\nu$ dès que l'innovation la dépasse.** Le sous-problème impose $x_0=\hat x_j$ et la contrainte terminale fixe (porte). Le plan corrigé doit donc s'écarter de la référence d'environ $\Phi_k\,\delta$ aux premiers nœuds, puis revenir à 0 à la porte. Si $\lVert S_x^{-1}\Phi_k(\hat x_j-\bar x_j)\rVert_\infty>\Delta$, aucune correction admissible n'existe dans la TR : la commande virtuelle $\nu$ paie l'écart. C'est le mode d'échec mesuré (Reviewer, cycles 1 et 2 : $\nu>0$ à la fin, seuil à environ 1,27 km par axe avec $\Delta$ = 0,5 ; avec $\Delta$ = 5 : 9/10).
2. **Le facteur $\kappa$ couvre l'amplification de l'écart le long de l'horizon.** Sur l'horizon restant, de quelques minutes à 25 min, la transition d'état du freinage est proche de l'identité plus des termes en $t$ : gravité de 0,11 m/s², gradient de marée négligeable. Avec la contrainte terminale, la correction optimale est maximale aux premiers nœuds, d'ordre $\delta$, puis décroît. D'où $\kappa\approx 1$ à 1,5. Valeur retenue : 1,5 [SUPPOSÉ, non optimisé].
3. **Agrandir la TR ne casse pas la RTI.** Le freinage est quasi affine sur quelques km (P21) : le reste du second ordre de la linéarisation, $\tfrac12 L_H\lVert\delta X\rVert^2$, reste petit devant la tolérance sur $\nu$ pour $\lVert\delta X\rVert$ de quelques km et quelques m/s. La TR ne sert donc qu'à protéger la validité de la linéarisation. Elle n'a pas à être plus petite que l'innovation : un pas de Newton suffit si la TR ne bride pas. La limite haute reste celle de la validité affine, à mesurer ; ici au plus environ 2 sur 20 tirages en ont besoin. Le garde-fou `kmax` = 3 reste en place.
4. **Le coût de calcul est inchangé.** On fait une résolution convexe par replanification, de même taille. On mesure `t_replan_med_s` et `t_replan_max_s` par tirage.

## Résultats
Voir le rapport du Théoricien (`K_*.jsonl` dans ce dossier).
