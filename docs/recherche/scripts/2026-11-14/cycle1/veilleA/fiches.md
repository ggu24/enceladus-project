# Veille A, cycle 1 (14 nov. 2026) : fiches des papiers et test RF

PDF : veilleA/pdf_<id>/p.pdf ; texte : veilleA/txt_<id>.txt (layout) et c_<id>.txt (compact).
Script : veilleA/scripts/veilleA_obs.py (dérivé de docs/recherche/scripts/2026-11-13/cycle5/terrain/rf_cov.py) ; sortie : veilleA/scripts/veilleA_obs_out.txt.

## wolf2026ssat : Wolf, McMahon, Jones, arXiv:2609.19012 (cs.RO, 18 juil. 2026)
- Problème : planifier en poussée faible la trajectoire d'un observateur pour maximiser l'information mutuelle de la poursuite satellite-à-satellite (SSAT) en CR3BP Terre–Lune.
- Méthode : coût $(1-\alpha_h)\int\|u\|+\frac{\alpha_h}{\lambda_h}W$ (éq. 17), $W$ = information mutuelle gaussienne à l'ordre 1 ou 2 (éq. 25c, 35–36) ; SCvx avec linéarisation au 1er ordre de l'information (§IV.C), nœuds par Sundman (§IV.D). Observateur passif pendant l'arc d'observation (éq. 16).
- Chiffres : DRO, arc d'observation ~8–25 j, $\sigma_r$ observateur 10 km, cible 100 km (Tab. 2) ; « près d'un ordre de grandeur » de gain sur les erreurs CRLB (Fig. 9, §V) ; 8 s par sous-problème, ≤ 40 itérations, ~6 min (§V).
- Résultat qualitatif : observateur bien connu → se rapprocher (diversité géométrique) ; mal connu → s'éloigner (diversité dynamique) (§III.A, §III.D, Fig. 5, Fig. 10). L'ordre 1 se trompe quand l'incertitude est grande en optique (Fig. 5).
- Ce qui bloque (auteurs) : erreurs d'exécution des manœuvres négligées (§I.B) ; pas d'éclairage, d'occultations ni d'éphémérides complètes ; planification conjointe manœuvre + calendrier de mesures laissée ouverte (§VI) ; boucle ouverte, pas de politique robuste (§VI) ; $\alpha_h=1$ fait broutter la poussée (§V.1).
- Pertinence Encelade : 4/5 (mécanisme et outil SCvx proches ; régime d'échelle de temps différent).

## baweja2026obs : C. Baweja (Ashforde OÜ), arXiv:2610.23871 (eess.SP, 18 sept. 2026)
- Problème : remplacer le DOP par le Gramien d'observabilité pour la navigation inter-satellites en CR3BP.
- Chiffres : CR3BP plan, 4 DRO, distance seule : rang instantané 2/4, plein rang à 2,09 h d'arc (grille 0,26 h) ; $\kappa$ de 1,2e11 (3 h) à 1,4e5 (48 h) ; distance + vitesse radiale avec 3 références → rang 4 instantané (§4). Problème conjoint station + satellites + horloges : défaut de rang 1 sans VLBI, sur 20 tirages, jusqu'à 4 satellites ; gain médian 83 (0,9–2395) (§5).
- Ce qui bloque (auteurs, section Limites) : plan, circulaire, mesures sans bruit, références à état connu, une seule constellation, pas de balayage de phase ni de géométrie.
- Qualité : auteur seul, références dupliquées et DOI « à confirmer » → résultat utile mais à prendre avec prudence.
- Pertinence Encelade : 3/5.

## qi2026csof : Qi & Oguri (Purdue), arXiv:2603.29753v2 (math.OC, 4 sept. 2026)
- Problème : covariance steering à retour de sortie quand l'erreur d'estimation n'est pas orthogonale à l'estimée (filtre sous-pondéré, filtre initialisé de façon conservatrice, analyse le long d'une trajectoire figée).
- Méthode : état augmenté $(x,\hat x)$ (Lemme 1, éq. 16), relaxation SDP (Lemme 3), contrainte de rang rétablissant l'exactitude (Cor. 3.1), IRM + lagrangien augmenté (Alg. 1, Th. 1 : optimum local).
- Chiffres : double intégrateur, N = 20 ; MC à 10 000 tirages cohérents (Fig. 2–3) ; 21–41 itérations, < 1–2 min (§IV) ; avec la non-orthogonalité, le pic du gain de retour se décale vers le milieu de l'horizon (Fig. 4).
- Hypothèse clé : estimateur ET $H_k$ fixés avant la commande (Hyp. 2) → l'information ne dépend PAS de la trajectoire. Séparation conservée.
- Ce qui bloque (auteurs) : les preuves de relaxation exacte ne s'étendent pas (Remarque 2) ; la contrainte de rang rend le problème non convexe (§V).
- Pertinence Encelade : 3/5 (pour un CS-OF honnête sur notre chaîne MC, cas 3 = « filtre le long d'une trajectoire figée »).

## clees2026iampc : Clees, Phillips, Petersen (UF, AFRL), arXiv:2608.07765v2 (eess.SY, 11 août 2026)
- Problème : MPC d'inspection qui pénalise la covariance du filtre de Kalman sur des points de la cible, avec un bruit de mesure qui dépend de la distance, $V=(\zeta\|r\|^2+\varepsilon)I$ (éq. 14).
- Méthode : MPC non linéaire (fmincon SQP), covariance de Kalman en contrainte d'égalité (éq. 29), borne terminale sur la trace (éq. 30), dynamique HCW, N = 8.
- Chiffres : l'agent va à la limite $r_{min}$ = 50 m puis la suit (Fig. 3) ; poussée saturée à 1 N pendant ~480 s (Fig. 4) ; infaisable au-delà de ~4 km au départ (Fig. 10). AUCUNE comparaison chiffrée avec une référence « guider puis estimer ».
- Ce qui bloque (auteurs) : modèle isotrope, pas de champ de vue ni d'occultation, stabilité non prouvée (Conclusions).
- Pertinence Encelade : 2/5.

## Test RF (script veilleA_obs.py, NRHO L2, ENCORE, lander largué à l'apoapse, DOI 4,15 m/s, t_c = 5,73 h)
Voir veilleA_obs_out.txt. Hypothèses [SUPPOSÉ] : une mesure toutes les 60 s, distance 10 m, vitesse radiale 1 cm/s, aucun bruit de processus, CRLB linéarisée ; orbiteur sur la même NRHO décalé de tau.
