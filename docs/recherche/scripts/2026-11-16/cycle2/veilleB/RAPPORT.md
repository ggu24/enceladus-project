# Veille B, cycle 2 (rapport écrit vers 04:20, heure de Paris, à 2 min de la limite)

## (1) Résumé
1. **everett2020throttle** (NASA MSFC M20-7880, NTRS 20230009339, 11 p.) : la « réserve libérée » n'est **pas dimensionnée**.
   - La plage de manette est fixée à « 20 % min, 80 % max » (tableau du cas d'étude, l. 252-259).
   - Les auteurs disent seulement qu'on peut optimiser avec une borne haute abaissée, puis laisser le véhicule aller à pleine poussée. Ils ne chiffrent rien et jugent la question « hors du champ » de l'article (l. 364-369).
   - La navigation est parfaite (l. 266).
   - La saturation haute s'allonge avec la durée de croisière (Fig. 3).
2. **crain2026im** (AAS 26-173) : curl est bloqué (code 000). Je n'ai qu'un résumé obtenu par WebFetch, donc **pas de lecture en entier**.
   - Le papier ne donne aucune vitesse au contact, aucun plancher d'altitude et aucun plancher pour IM-3.
   - IM-2 a basculé avec environ 400 m d'erreur d'altitude. Sa phase « Horizontal Glide » s'est faite à **10-20 m du sol**, et un pied a heurté un rebord de cratère avant le passage en descente verticale.
   - Correctifs pour IM-3 : télémètres laser (LRF) redondants et dissemblables, navigation optique renforcée, 12 révolutions de LDO (orbite basse de descente) au lieu de 3.
3. **Pour le critère h_min > 10 m** : IM-2 est une preuve de terrain qu'une erreur d'altitude d'environ 400 m non corrigée amène un vol horizontal à 10-20 m du sol, puis l'impact. Un seuil de 10 m est donc du même ordre que la marge réellement perdue en vol. [SUPPOSÉ : résumé WebFetch]
4. **Pour P25** : Everett confirme que la réserve est une pratique (un plafond de 80 %, soit 20 % de réserve, avec navigation parfaite), sans dimensionnement. L'apport de β(t) dimensionné par contrainte de chance reste donc neuf.
5. Pas de papier de remplacement : je n'ai pas eu le temps.

## (2) Affirmations
1. Plage de manette 20-80 % pour les deux étages, sur un cas de 8 000 kg d'ergols et 2 000 kg de masse inerte par étage, orbite initiale 100 × 15 km, cible à 200 m d'altitude. [VÉRIFIÉ : Everett, tableau des paramètres, l. 245-260 du texte extrait]
2. La phrase « generate optimized trajectories with a lower throttle limit on the vehicle, and then allow the simulated vehicle to advance to its full throttle » est donnée comme remède au bang-bang, et non dimensionnée. [VÉRIFIÉ : Everett, fin de la section précédant la Fig. 3]
3. « The simulation testbed assumes perfect navigation and perfect controllability ». [VÉRIFIÉ : Everett, l. 266]
4. Plus la croisière entre les étages est longue, plus l'écart de masse à l'optimum est grand, et plus la saturation haute dure. [VÉRIFIÉ : Everett, Fig. 3 et texte associé]
5. IM-1 : les deux LRF étaient hors service (faisceau de câbles), et les mesures du NDL étaient invalides à cause d'une erreur d'ordre des octets. Odysseus s'est posé à moins de 2,5 km du site, sans passage en descente verticale, avec trop de vitesse latérale. [SUPPOSÉ : résumé WebFetch de Crain et al.]
6. IM-2 : environ 400 m d'erreur d'altitude au basculement, glide à 10-20 m du sol, LRF bruités, choc d'un pied sur un rebord de cratère. [SUPPOSÉ : résumé WebFetch]
7. IM-3 : LRF redondants et dissemblables, base de données de terrain de secours, 12 révolutions de LDO avec essais des LRF au périlune. [SUPPOSÉ : résumé WebFetch]

## (3) Fiches
- **everett2020throttle**
  - Référence : J. M. Everett, A. R. Iyer (NASA MSFC EV42), « Path-Adaptive Guidance Algorithm Trades for a Two-Stage Lunar Descent Vehicle », M20-7880, février 2020 (NTRS 20230009339).
  - Problème : adapter des lois de guidage héritées à un atterrisseur lunaire à deux étages.
  - Méthode : trajectoires de contrôle minimal, déclencheurs de masse et de temps restant, balayage de la durée de croisière.
  - Ce qui bloque : navigation parfaite ; réserve non dimensionnée.
  - Pertinence : 3/5.
  - Pour P25 : c'est l'antériorité pratique (plafond de 80 %, soit 20 % de réserve, choisi sans analyse). Elle ne fournit aucun chiffre utilisable pour β.
  - Pour h_min : rien.
  - Catégorie : 07. Éditeur : NASA (NTRS). DOI : aucun.
  - PDF : https://ntrs.nasa.gov/api/citations/20230009339/downloads/M20-7880_Paper.pdf
  - Lu en entier ? Texte lu en entier (contexte, lois linéaire, Apollo et à gain réglable $k_r$, temps restant par quartique, performances, conclusion) ; figures non examinées en détail. Dans cette version, le travail ne contient ni MC ni erreurs de navigation.
- **crain2026im**
  - Référence : Crain, Fischer, Martin, Atwell, « Getting Back Up: Flight Experiences of IM-1 and IM-2… Improvements for IM-3 », AAS 26-173, AAS GN&C 2026.
  - Pertinence : 4/5.
  - Pour h_min > 10 m : le glide d'IM-2 à 10-20 m du sol est l'ordre de grandeur réel d'une marge perdue.
  - Pour P25 : les corrections d'altitude tardives ont été absentes (IM-1) ou bruitées (IM-2). Le remède retenu porte sur le matériel et la redondance, pas sur le guidage.
  - Catégorie : 07. Éditeur : AAS.
  - PDF : URL s3 du brief, refusée par curl. **Non lu en entier** (résumé WebFetch seulement).

## (4) Échecs
- curl vers s3.amazonaws.com : code 000.
- Plus de temps pour un papier de remplacement sur les marges d'altitude.

## (6) Inaccessibles
- crain2026im en texte intégral, depuis l'URL s3 ci-dessus.

## (7) Questions pour Aug
1. Peux-tu télécharger le PDF de Crain et al. (AAS 26-173) sur le Mac ? Il faut une lecture réelle avant de le citer.
2. Une relecture complète d'Everett au cycle suivant vaut-elle le coût ? Son apport tient en une phrase.
