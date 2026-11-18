# Nuit du 18 nov. 2026, cycle 2 — angle et critère (écrits à 03:23, avant les agents)

Phase : EXÉCUTION (n° 1 pris par défaut). Cycle d'approfondissement du cycle 1 (journal docs/recherche/journal/2026-11-18.md, déjà poussé).

Angle : « séparer le calage de la forme de loi en boucle fermée, et tracer la falaise » (Q62, Q63, Q64) :
(a) contrôle « allumage oracle » (exploratoire, fuite volontaire et déclarée) : pour chaque tirage, la loi K figée avec l'allumage le plus tardif qui pose encore (balayage par pas de 1 s depuis l'allumage à bord, critère jugé sur la vérité), pour mesurer en boucle fermée ce que coûte la marge d'allumage ;
(b) K avec le profil β*(t) au lieu de β constant (asymétrie de réserve, effet attendu ≤ 2,3 kg) ;
(c) courbe « seuil d'allumage η → (taux de succès, ergols) » : 0,86, 0,87, 0,88, 0,89, 0,90 sur des graines d'exploration neuves ;
(d) Q64 : rejouer 5 graines de 440–499 avec mc_final.py et comparer champ par champ à C_L2 (mc_final_v2.py) ;
(e) Veille : 2 papiers lus en entier sur le choix de l'allumage (PDI) / de l'heure d'arrivée dans le guidage de descente propulsée, ou sur les falaises de faisabilité des lois explicites ;
(f) Théoricien : pourquoi le convexe n'a pas de falaise (ou en a-t-il une ?), à relier à la courbe ergols(t_f) et au certificat de faisabilité de P25.

Graines : exploration neuve 930–959 (aucune n'a servi) pour (a), (b), (c), branche A comprise pour l'appariement. Pas de nouvelle graine confirmatoire.
Critère de réussite : (a) ≥ 20 tirages avec allumage oracle, écart K-oracle − K apparié avec IC 90 % ; (b) ≥ 20 paires ; (c) au moins 3 seuils × 30 graines ; (d) verdict d'équivalence sur 5 graines ; (e) 2 papiers lus en entier ; (f) note avec une proposition démontrée ou réfutée.
