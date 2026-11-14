# Critique croisée, Veille B (14 nov. 2026, 03:10 heure de Paris)

Sources : P1 = Newman et al., AAS 24-355 (veilleB/p1/x.txt) ; P3 = Leonard et al., SciTech 2022 (veilleB/p3/x.txt) ; NS = docs/recherche/scripts/2026-11-13/cycle5/terrain/nav_scenarios.md (Orbilander, NTRS 20205008712).

## Q1. Le biais de distance et le bruit de processus peuvent-ils renverser le ×6–7 ?
1. Le biais n'y suffit pas [ordre de grandeur, SUPPOSÉ]. Le biais DSN est de 7,5 m par passage et le bruit de 1 m (P1, Tableau 2, l.181-195). Un biais de ~10 m, même non estimé, reste petit devant les 150–1150 m des jouets. Les jouets prennent en plus 1 cm/s de bruit Doppler, soit 50 fois le 0,2 mm/s du DSN (P1, l.191) : de ce côté, ils sont conservateurs. Le biais domine au périlune pour Gateway parce que son erreur est de l'ordre du km avec du suivi sol. Notre lien est inter-engins et l'erreur est de l'ordre de la centaine de mètres.
2. Le bruit de processus comprime le rapport mais ne l'inverse pas tant que le lien RF reste actif jusqu'à environ 1 h avant $t_c$. Ordres de grandeur pour le niveau d'Orbilander « conservateur », $a = 10^{-8}$ km/s² (NS l.8 ; c'est lui qui fait passer l'erreur de ×2–3 en position et ×4 en vitesse) :
   - sur 1 h sans mesure : $\tfrac12 a t^2 \approx 65$ m et $a t \approx 3,6$ cm/s ;
   - sur 6 h sans mesure : 2,3 km et 0,22 m/s.

   Conséquence : les bons déphasages τ, avec RF continu (~150 m), remontent à un plancher d'environ 150–250 m, et le rapport passerait de ×6–7 à environ ×3–5 [SUPPOSÉ]. Dans le cas « RF coupé 6 h avant », ce bruit domine et efface l'effet du déphasage. Un ΔV impulsionnel non modélisé (désaturation : 3,33 mm/s pour Gateway, P1 Tableau 1 ; 0,045 mm/s pour OSIRIS-REx, P3 l.197) donne environ 12 m s'il a lieu 1 h avant : négligeable.
3. Objection plus forte que le biais : la non-linéarité au périapse. Pour Gateway, c'est précisément près du périlune que l'estimation est la pire (P1, Fig. 8-9, l.366-372). Une matrice de Fisher linéarisée près de $t_c$ est donc probablement optimiste en valeur absolue. Le rapport des déphasages τ, lui, peut tenir. Test à faire : rejouer `nav_phase_los.py` avec $Q$ = (1e-9, 1e-8 km/s²)² et un biais de 10 m estimé. Le résultat est robuste si le rapport reste ≥ 2.

## Q2. Les missions confirment-elles que la navigation terminale relative au terrain est le vrai levier ?
4. Oui en partie, et c'est exactement le seuil du §0bis du Reviewer. OSIRIS-REx a livré au filtre NFT un état à moins de 5 m (P3, Tableau 6, l.576-582), et le NFT était robuste aux erreurs des phases orbitales (P3, l.554-556). La navigation terminale est donc le levier, à condition que l'état initial soit dans son bassin d'acquisition.
5. Limite de l'analogie : à Bennu, l'état livré était déjà de quelques mètres, grâce aux amers SPC et à une prédiction de 30 h très bien modélisée. Notre scénario B (300–1150 m) est hors de ce régime. OSIRIS-REx ne dit rien sur ce qui se passe à 1 km d'erreur. Pour cela, c'est le MC R12 du Reviewer (15 %) qui fait foi, pas la mission.
6. Comment la mission a réglé la connaissance livrée : par les opérations (passage de 24 h à 30 h de prédiction, mise à jour tardive, manœuvres de phasage ; P3, l.345-356 et l.525-532), pas par la trajectoire. C'est un argument pour la nouveauté de P23′, mais le résultat pourrait rester une simple règle d'opérations.

## Q3. Altitude de convergence de la TRN sourcée
7. Orbilander (C.2.1, Exhibit C-13, citée via NS l.10 et l.38) : TRN dès ~30 km d'altitude, erreur < 25 m (norme 3D) à 5 km. Ce sont des cartes lunaires de substitution simulées avec APLNav. Je n'ai pas relu la page moi-même.
8. Autres valeurs du registre LITTERATURE.md :
   - amzajerdian2026 (planches, NTRS 20260001799) : TRN lidar de 18 à 5 km, altimétrie 2 m dès 50 km ;
   - anzalone2022 : sans TRN, 1 à 10 km d'erreur latérale au contact.

   Je propose de borner P24 avec $h_{\text{TRN}}$ entre 5 et 30 km. Le Reviewer a déjà testé 5 km (R9, R11, R12) et 10 km (R10).

## Jugements (statut / utilité 1–5 / objection principale)
9. Reviewer, « le 43 % vient de la fin de freinage » (02:49) : faux en général, corrigé par le Reviewer lui-même au §0bis. Le seuil mesuré (90 / 75 / 15 % pour une TRN à 5 km) : plausible, 5/5. Objection : 20 tirages et une convergence de TRN idéalisée en 2 nœuds.
10. Terrain, durée de vol 6 → 0,6 h, ×7,6 : vérifié dans le jouet, 3/5. Objection : même mécanisme qu'OSIRIS-REx (temps de prédiction), mais les missions y répondent en mesurant tard, pas en raccourcissant le vol. Le gain coûte en plus environ 10 m/s de Δv.
11. Veille A et Terrain, déphasage τ ×6–7 : plausible, 4/5. Objection : voir Q1 ; attendre environ ×3–5 avec bruit de processus [SUPPOSÉ].
12. Théoricien, « limbe à 1 mrad → 170–190 m, le 43 % est un problème de capteur » : plausible, cohérent avec Orbilander A (100 m en 1σ, NS l.7), 4/5. Objection : éclairage et visibilité du limbe au pôle Sud non modélisés. C'est une contrainte tout ou rien (saison, phase), donc potentiellement pas scalaire.
13. Candidat P23 optique : vérifié scalaire dans le modèle, 2/5. Objection : seule l'existence d'une fenêtre d'éclairage pourrait lui redonner un intérêt, et ce n'est pas mesuré.
14. Candidat P23′ (RF, géométrie orbiteur) : plausible, 3/5. Objection : la réponse risque d'être une règle d'opérations (« garder la ligne de visée dans la dernière heure, choisir τ hors occultation »). En pratique, P1 et P3 règlent cela par le calendrier, sans co-optimisation. Il faut le chiffrer à Δv égal.
15. Candidat P24 (fin de freinage sous connaissance imparfaite, spécification capteurs) : plausible, 4/5. C'est le meilleur ancrage dans les missions (seuil de bassin TRN). Objection : antériorité LinCov dans les études HLS (anzalone2022 ; woffinden2022 : réinitialisations de navigation). La nouveauté doit venir des contraintes de chance et du couplage avec le guidage convexe, pas du budget seul.
16. Candidat P18 discret : hors de mon angle. Pour Encelade 1/5 (effet de l'ordre de $10^{-7}$ kg) ; pour la théorie, 3/5.
17. Fusion recommandée : faire de P23′ une section de P24, avec $\tau$, la coupure RF et $h_{\text{TRN}}$ comme entrées d'une contrainte de chance sur le succès. Ensemble, ils forment un seul papier cohérent avec ce que font les missions. Séparés, chacun est mince.
