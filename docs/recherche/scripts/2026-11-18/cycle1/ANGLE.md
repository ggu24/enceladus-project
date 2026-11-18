# Nuit du 18 nov. 2026, cycle 1 — angle et critère (écrits avant les agents)

Phase : EXÉCUTION (2e run ; « Problème choisi » toujours vide dans CONSIGNES.md → n° 1 de DECISION.md, pris par défaut le 17).

Angle : « une loi classique fidèle à Klumpp, comparée de façon loyale » (ligne 18 de la roadmap, point 1 des manques du papier) :
(a) loi de type Apollo P63 fidèle à Klumpp 1971 : poussée saturée à (1-β)Tmax tant que la commande dépasse un seuil (~75–80 %), puis manette modulée ; t_go par le jerk ; ciblage à 2 paramètres (allumage + jerk ou hauteur cible) pour reprendre la manette 60–120 s avant la porte ; cibles exprimées dans un repère qui tourne avec le site ;
(b) une seule référence d'optimum : convexe à t_f libre (balayage de t_f) vs nominal à t_f imposé ;
(c) test einfo=2 sur la graine 190 à poids de ν uniforme (Q56 : la pondération crée-t-elle les infaisabilités aux nœuds 16–24 ?) ;
(d) MC apparié pré-enregistré Klumpp vs configuration finale, mêmes graines neuves (730–789), mêmes EKF et tirages, si (a) pose le nominal ;
(e) Veille ciblée : 3 papiers lus en entier sur la comparaison lois classiques / convexe en descente propulsée.

Critère de réussite : (a) la loi pose le nominal L2 sans bruit (contact doux, h_min > 10 m, < 100 m du site carte) avec ergols ≤ 274 kg, réglée sur des graines d'exploration (900–929) seulement ; (d) ≥ 30 paires sur graines neuves avec pré-enregistrement horodaté avant le 1er tirage ; différence d'ergols appariée avec IC 90 % et taux de succès des deux lois ; (b) écart nominal/optimum chiffré ; (c) verdict sur Q56.
