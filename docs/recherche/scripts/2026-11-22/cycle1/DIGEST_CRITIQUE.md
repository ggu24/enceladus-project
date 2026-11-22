# Critique croisée, cycle 1 (22 nov.) — affirmations clés des 5 rapports

Livrables lisibles dans `/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle1/<rôle>/`. **Toujours interdit : ouvrir `run_v3/CONF3_*`, `progress.txt`, logs ; lancer une simulation.**

## Reviewer (`reviewer/`)
- R-a. Les 4 rejeux de `chk/` identiques feuille à feuille (cmp_rejeu.py) ; E1 levé, E2 acceptable.
- R-b. Pré-enregistrement conforme ; 11 écarts (AUDIT_PREREG_v3.md), dont R1 libellés hérités « A''/A » dans stats_conf3/chk_conf3 (risque d'inverser H2′), R2 aucun script n'applique H_stop (parade recalc_v3_rev.py), R3 stats_conf3 écrit « n incomplet » au lieu de la règle CP, R4 doublons (premier vs dernier), R6 selftest de chk_conf3 cassé.
- R-c. Gabarit GABARIT_RESULTATS_v3.md haché 02:28:31.
- R-d. H2′ : p < 0,05 exige ≥ 5 paires « A‴ seul » si 0 « A″ seul » → P(H2′) ≈ 0,5–0,6.
- R-e. Cycle 2 : `htrn=5` exploratoire (3800–3829), temps de calcul instrumenté (3900–3929, 1 cœur), **retirer le mini-pilote P3** (le bloc P3 du v3 en tient lieu).

## Théoricien (`theoricien/`)
- T-a. P25_SECTION_v1.md : section papier, notations unifiées, phrases ⟨CONF⟩ à deux formes.
- T-b. `nurel` local (NL, libérer β sur [j_r, j_r⁺)) rend (C) vraie sous (H1)–(H5) + (Hδ⁺) (prop. N). Jouet 1-D près de la limite d'autorité : NL 16/18, NS 17/18, NG (= nurel actuel) 9/18, A″ 2/18 ; (C) violée 17/18 sous NG, 0 sous NL. Patch `nurl_local.diff` compile, non exécuté.
- T-c. Q95 : σ(δ̂) au nœud 16 ≈ 0,26 % (TRN 30 km) contre 0,41 % (TRN 5 km), jouet ; lemme 0″ à corriger (valeurs 0,37/0,26/0,13 % aux nœuds 12/16/24). Mini-pilote htrn=5 pas nécessaire si la portée est écrite ; si TRN ≈ 5 km, réallouer β* d'abord.
- T-d. Conservatisme d'A‴ = borne de l'union (k_ε = 2,58), pas le convexe.

## Ingénieur (`ingenieur/`)
- I-a. fig_conf3.py prêt, testé sur pilote réétiqueté.
- I-b. Temps de calcul (552 tirages existants) : t_replan médiane 0,28 s, max 0,95 s (Python+CVXPY+CLARABEL, Xeon 2,1 GHz, 2 cœurs chargés) ; 1 sous-problème/replan en médiane, 7 au 95e c., 15 max ; 86 % du temps = canonicalisation CVXPY (banc synthétique) ; projection vol (facteur 25–100 SUPPOSÉ, RAD750/GR740) solveur seul 0,4–23 s < 90–180 s entre replans ; **aucune latence de calcul modélisée**.
- I-c. Cycle 2 prêt : `run_c2.sh a` (P3, graines 2900–2929) et `b` (htrn=5, 2930–2959), 30 paires A3/A″ chacun, ≈ 17–20 min.

## Expérimentateur (`experimentateur/`)
- E-a. 14 chiffres clés recalculés depuis les jsonl : tous conformes sauf **A″ sur graines neuves du pilote nurel = 98/100, pas 97/100** ; « ergols inchangés » sous nurel seulement hors filets (toutes paires −1,06 kg, artefact du relevé au filet) ; seuil sans remède ≈ 0,55–0,7 %.
- E-b. **T/W = 1,47 à la gravité d'Encelade** (500 N, 3000 kg, g = 0,1135) ; 500 N n'est pas « haut » : plus bas que les landers publiés (1,8–3,3 ; Orbilander 2,6). (Le « ≈ 1475 » de la consigne du coordinateur était une erreur ×1000.)
- E-c. Balayage T/W proposé (400/500/750/1000 N), ≈ 3 h ; version minimale 400 et 1000 N, δ = 2 %, A″, ≈ 15 min ; question de protocole : refaire β*, filet et porte par T/W ou les geler.
- E-d. PLAN_FIGURES.md : 8 figures, 3 prêtes, 2 refaisables sans simulation, 2 à créer.

## Veille (`veille/`)
- V-a. 3 papiers lus en entier (WebFetch) : li2025throttle (MDPI Aerospace 12(3):166, replanification SCvx d'un lanceur sous panne de régulation **connue**), zaragoza2025dhmpc (MDPI Aerospace 12(2):111, MPC à horizon décroissant, infaisabilité non traitée §4.2.1), lishkova2024 (CDC 2024, MERL TR2024-174, faisabilité de divert sous incertitude de navigation seule, dynamique renvoyée au futur §VII).
- V-b. Aucun papier récent sur l'estimation conjointe biais d'accéléromètre + poussée.
- V-c. Proposition de phrase : « replanification sous panne connue (Soldati, Kuran, Li 2025) contre déficit non modélisé estimé en ligne (nous) ».
