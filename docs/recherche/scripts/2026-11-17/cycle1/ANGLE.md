Nuit du 17 nov. 2026, cycle 1. PHASE : EXECUTION (premier run d'execution).
"Probleme choisi" vide dans CONSIGNES.md au run du 17 -> la nuit prend le n°1 de DECISION.md (papier d'application :
chaine convexe sequentielle verifiable des orbites de Boone au pole Sud, MC avec filtre, sous-section P25).
Angle : "Le MC confirmatoire pre-enregistre de la configuration finale" = etapes (1)-(4) de ROADMAP.md :
 (1) homotopie par defaut + test de convergence qui leve une erreur dans le ciblage (Q51) ;
 (2) un script unique = V1 + beta* + EKF a biais de carte (ebias=1) + filet fb38=5, critere fige AVANT, 230 tirages sur graines neuves 190-419, NRHO L2 et Halo P3 ;
 (3) balayage de q_c (Q50) si le CPU le permet.
Critere de reussite : script unique reproduit les resultats du 16 (graines deja vues, a la decimale) ; PREREG ecrit et horodate avant le 1er tirage ;
>= 230 tirages L2 et >= 150 P3 termines avant 04:15 ; 0 echec au critere principal sur L2 -> fiabilite >= 99 % a 90 % de confiance (Clopper-Pearson unilaterale).
Contrainte : 2 CPU seulement -> 2 flux MC au plus (Experimentateur) ; le reste en nice 19, calculs courts.
