# Nuit du 18 nov. 2026, cycle 3 — angle et critère (écrits à 04:37, avant les agents)

Phase : EXÉCUTION (n° 1 pris par défaut). Étape suivante de la roadmap (ligne « 19 ») : manques n° 3 et 6 du papier.

Angle : « la chaîne convexe tient-elle quand le filtre est faux, et avec une poussée minimale ? »
(a) sensibilité navigation (Expérimentateur) : configuration finale A, NRHO L2, graines 960–989 (30) par cas : (i) filtre optimiste : biais de carte vrai ×2 (smap=80 smapz=120) avec l'EKF réglé à 40/60 ; (ii) bruits de mesure TRN vrais ×2 avec l'EKF inchangé (si l'option existe ; sinon la créer dans une copie, défaut identique) ; (iii) filtre pessimiste : EKF réglé ×2 (ebs=80 ebsz=120) avec la vérité 40/60 ; (iv) référence nominale sur les mêmes graines. Métriques : critère principal, crash, h_min, erreur carte et site vrai, NEES, ergols, filet.
(b) poussée minimale (Ingénieur) : option T_min dans le sous-problème convexe (relaxation LCvx σ, borne basse $\rho_1 e^{-z}$ linéarisée en $z_0$), défaut identique ; nominal L2 à T_min/T_max = 0,2 et 0,4 (au moins) ; puis 30 graines 960–989 au meilleur cas ; vérifier que la relaxation reste exacte (‖T‖ = σ) le long des solutions.
(c) Théoricien : conditions de convexification sans perte avec T_min dans notre cadre (dynamique CR3BP linéarisée par morceaux, porte en boîte, réserve β) ; à quoi s'attendre ; vérifier l'exactitude de la relaxation sur les solutions de (b).
(d) Reviewer : relit le plan (PLAN.txt) avant les tirages, puis juge les résultats ; met à jour MANQUES et l'abstract.
(e) Veille : 2 papiers lus en entier sur la robustesse du guidage de descente au désaccord du filtre de navigation (TRN, biais de carte) ou sur la poussée minimale non nulle en LCvx / SCvx, récents d'abord.

Critère : (a) 3 cas × 30 tirages au moins, avec le nombre d'échecs et la cause de chacun ; (b) nominal posé avec T_min > 0 et relaxation exacte vérifiée, ≥ 20 tirages ; (c) note avec les hypothèses qui tiennent ou cassent ; (e) 2 papiers lus en entier.
