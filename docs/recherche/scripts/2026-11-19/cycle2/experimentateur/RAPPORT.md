# Rapport Expérimentateur — cycle 2, nuit du 19 nov. 2026 (angle b : seuil de déficit de poussée sans remède)

Dossier : /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/experimentateur/

## (1) Résumé
- Plan haché à 03:39 (sha256 18f05f36…fb04b) AVANT le premier tirage ; 4 cas × 30 graines (1030–1059) **tous complets** (03:39:34 → 04:12:20), n effectif = 30 partout, aucun écart au plan.
- Réussite (critère principal) de la configuration A sans remède : δ = 0 : **30/30** ; 0,5 % : **26/30** ; 1,0 % : **9/30** ; 1,5 % : **0/30** (cycle 1, autres graines : 2 % 0/30, 3 % 0/25).
- Le seuil à 50 % de réussite est entre 0,5 et 1 % (≈ 0,8 % par interpolation linéaire) : **localisé à 0,5 % près** (critère de l'angle atteint), cohérent avec $\delta_{\max}\approx$ 0,6 % du Théoricien.
- MAIS le déficit coûte déjà sous 0,6 % : à δ = 0,5 %, filet fb38 déclenché 10/30 (7 sauvés), 3 crashs, ν > 1e-4 dès le nœud médian j = 24 ; la borne 0,6 % n'est donc pas un seuil « gratuit ». À 1 %, filet 30/30 et les 9 réussites sont toutes des sauvetages par le filet (+30,8 kg, jusqu'à 264,6 kg sur 274).
- Diagnostic graine 1002 : le +40 m horizontal (rh carte 58 → 100 m) vient **entièrement du facteur d'échelle** (asc = 0,01) ; le biais fixe (abias = 5 m) déplace e_z de +5 m sans effet horizontal ; les deux gonflent le NEES, de façon non additive.

## (2) Affirmations
1. [VÉRIFIÉ : sha256sum] Le script des tirages est la copie octet pour octet de cycle1/experimentateur/final/mc_final_vert.py (sha256 70064c81…a965a2), bstar.json identique (2aaabc61…) ; aucun contrôle de défaut supplémentaire nécessaire (celui du cycle 1, CHK1000_orig vs VERT_iv, reste valable).
2. [VÉRIFIÉ : PLAN.txt, SHA_PLAN.txt, progress.txt] Plan et prévisions hachés à 03:39:3x, premier tirage lancé à 03:39:34 ; ordre S0, S05, S10, S15 respecté ; arrêt dur programmé (04:26) non atteint ; rien relancé.
3. [VÉRIFIÉ : STATS_SEUIL.txt] δ = 0 : 30/30 principal (CP inf. 90 % 0,926), site vrai 28/30 (échecs 1043 rh = 162,6 m, 1051 rh = 109,9 m : biais horizontal de carte, comme au 18), 0 crash, 0 filet, ergols méd. 221,4 kg, ν_max méd. 3,2e-9.
4. [VÉRIFIÉ : STATS_SEUIL.txt] δ = 0,5 % : 26/30 (CP inf. 0,751), site vrai 24/30, 3 crashs (1035, 1052 : vz −2,15 et −1,76 m/s ; 1054 : vh 1,57 m/s, tous après filet), 1 échec marginal sans filet (1044 : h_min 9,94 m < 10 m) ; filet 10/30 dont 7 réussis ; McNemar vs δ = 0 : 4 discordantes, p = 0,125 (non significatif à n = 30).
5. [VÉRIFIÉ : STATS_SEUIL.txt] δ = 1 % : 9/30 (CP inf. 0,190), 21 crashs, filet 30/30 ; toutes les réussites passent par le filet (h_min = altitude du filet ≈ 300–400 m, t_term +406 s [372 ; 440]) ; McNemar p = 9,5e-7.
6. [VÉRIFIÉ : STATS_SEUIL.txt] δ = 1,5 % : 0/30, 29 crashs (+1 échec rh seul), filet 30/30, rh vrai méd. 1071 m.
7. [VÉRIFIÉ : stats_seuil.py, champ trace.nu] Premier nœud avec ν > 1e-4 : δ = 0 : 5/30 tirages (j méd. 36, min 24) ; 0,5 % : 24/30 (j méd. 24, 16–36) ; 1 % : 30/30 (j méd. 20, 12–24) ; 1,5 % : 30/30 (j méd. 16, 12–20). Le décrochage remonte dans le vol quand δ croît, et commence vers le nœud 24, là où β* quitte 3 % (CONTEXTE.md) [SUPPOSÉ pour le lien causal : pas de lecture nœud par nœud de β_j vs reste de réserve].
8. [VÉRIFIÉ : STATS_SEUIL.txt, paires posées] Ergols appariés (cas − δ0) : 0,5 % : +3,06 kg IC t 90 % [0,63 ; 5,49], médiane +0,17 kg (m = 27, tiré par les filets, max +22,3) ; 1 % : +30,8 kg [27,9 ; 33,7] (m = 9, sauvetages filet) ; 1,5 % : aucune paire posée.
9. [VÉRIFIÉ : STATS_SEUIL.txt] Navigation inchangée par δ (dimu = 1) : e_z porte méd. 0,2 / 0,0 / −0,1 / −0,2 m ; NEES12 porte moy. 11,4 / 11,5 / 11,1 / 11,1 (attendu 12) ; écart apparié e_z à 0,5 % : 0,01 m [−0,37 ; 0,39]. L'échec est de guidage (réserve de poussée), pas d'estimation.
10. [VÉRIFIÉ : interpolation linéaire des taux 26/30 et 9/30] δ à 50 % de réussite ≈ 0,82 % ; seuil de déclenchement du filet < 0,5 % (10/30 à 0,5 %, 0/30 à 0).
11. [VÉRIFIÉ : DIAG1002_*.jsonl vs cycle1 VERT_iv/VERT_v graine 1002] Réf : e_z −2,89 m, NEES12 11,9, rh_map 58,1 m, gate_err 53,9 m, bh_err 18,6 m. abias = 5 seul : e_z +2,17 (décalage +5,06 m ≈ b_a), NEES12 15,9, rh_map 57,6, bh_err 18,8 (horizontal inchangé). asc = 0,01 seul : e_z −3,84, NEES12 25,8, rh_map 100,7, gate_err 94,0, bh_err 68,9 (= tout le surcoût horizontal du cas (v) : 100,4 / 95,2 / 69,1). Combiné (v) : NEES12 44,0 (moy. 53,2 sur 30 graines) > 11,9 + 4,0 + 13,9 : interaction non additive. Une seule graine : diagnostic, pas statistique.
12. [SUPPOSÉ] Mécanisme de asc : erreur altimètre proportionnelle à h (≈ 200 m à 20 km), absorbée par le biais de carte $b_{c}$ et par la géométrie TRN à haute altitude, d'où un biais horizontal estimé faux (bh_err 69 m) ; à vérifier en traçant bh_hat vs h sur la graine 1002.

## (3) Résultats, preuves, pertinence

| δ | principal | site vrai | crash | filet | ν_max méd. (max) | 1er j ν>1e-4 (méd.) | ergols méd. | Δ ergols apparié (IC t 90 %) |
|---|---|---|---|---|---|---|---|---|
| 0 | 30/30 | 28/30 | 0 | 0 | 3,2e-9 (1,5e-3) | 5/30, j 36 | 221,4 | — |
| 0,5 % | 26/30 | 24/30 | 3 | 10 | 2,9e-3 (3,1e-2) | 24/30, j 24 | 221,6 | +3,06 [0,63 ; 5,49] |
| 1,0 % | 9/30 | 8/30 | 21 | 30 | 9,5e-2 (0,16) | 30/30, j 20 | 220,2 (max 264,6) | +30,8 [27,9 ; 33,7] (m = 9) |
| 1,5 % | 0/30 | 0/30 | 29 | 30 | 0,23 (0,30) | 30/30, j 16 | 216,2 | n/a |
| 2 % (cycle 1, 1000–1029) | 0/30 | | 30 | | | | | |
| 3 % (cycle 1, 1000–1024) | 0/25 | | | | | | | |

Confrontation aux prévisions écrites (PLAN.txt) : justes sur la réussite (30 / 27 / 8 / 1 prévus contre 30 / 26 / 9 / 0), sur ν_max (ordres de grandeur) et le seuil 50 % (prévu ≈ 0,7 %, mesuré ≈ 0,8 %). Fausses sur : le filet (prévu 3 et 20, observé 10 et 30 : le filet se déclenche plus tôt que prévu), le nœud de décrochage (prévu j 30–36 à 0,5 %, observé j 24 : le décrochage commence à la fin du plateau β* = 3 %), le coût en ergols à 1 % (prévu +2,5 kg, observé +31 kg car les seules réussites sont des sauvetages), et l'ergol de référence (prévu 205 kg, observé 221 kg).

Lecture : la borne $\delta_{\max}\approx$ 0,6 % du Théoricien prédit bien où la réussite s'effondre, mais pas où commencent les dégâts : dès 0,5 % un tiers des vols finissent dans le filet. Pour le papier : sans remède, la configuration A ne tolère proprement qu'un déficit nettement inférieur à 0,5 % ; le remède δ̂ de l'Ingénieur est nécessaire même pour des déficits sub-pourcent. Pertinence Encelade : **5/5** (un écart de poussée de 0,5–1 % est dans la tolérance de recette d'un moteur [SUPPOSÉ : pas de fiche moteur ENCORE]). Diagnostic 1002 : 3/5 (oriente la modélisation de l'altimètre, n = 1).

Figure : fig_seuil.png (68 Ko), deux panneaux (réussite avec IC Clopper-Pearson bilatéral 90 % ; ν_max médiane et min–max, échelle log), points pleins = ce cycle, creux = cycle 1 (autres graines), trait pointillé = 0,6 %.

## (4) Ce qui n'a pas marché / limites
- Le point 2 % / 3 % de la courbe vient d'autres graines (1000–1029) : non apparié aux points de ce cycle.
- Les statistiques appariées de stats_vert.py affichent « iv » pour la référence : ici « iv » = S0 (δ = 0, graines 1030–1059) ; définitions inchangées.
- h_min et t_term appariés à 0,5 % et 1 % sont dominés par le filet (h_min = altitude d'arrêt du filet) : peu interprétables comme marge de sol.
- n = 30 : 26/30 vs 30/30 n'est pas significatif (McNemar p = 0,125) ; le seuil est localisé, pas mesuré finement (un point à 0,25 % et 0,75 % serait l'étape suivante).
- Le diagnostic 1002 tient sur une graine.

## (5) Livrables (chemins absolus)
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/experimentateur/PLAN.txt et /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/experimentateur/SHA_PLAN.txt (18f05f364984b61985635b13c975aab7418d3938a0d721e36373bf46105fb04b)
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/experimentateur/run_seuil.sh, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/experimentateur/progress.txt, /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/experimentateur/log_seuil.txt
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/experimentateur/final/SEUIL_S0.jsonl, SEUIL_S05.jsonl, SEUIL_S10.jsonl, SEUIL_S15.jsonl (même dossier final/)
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/experimentateur/stats_seuil.py et /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/experimentateur/STATS_SEUIL.txt
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/experimentateur/fig_seuil.py et /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/experimentateur/fig_seuil.png
- Diagnostic : /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/experimentateur/run_diag1002.sh, final/DIAG1002_abias.jsonl, final/DIAG1002_asc.jsonl
- Empreintes : /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/experimentateur/SHA_LIVRABLES.txt

## (6) Papiers inaccessibles
Aucun (pas de lecture bibliographique dans ce rôle).

## (7) Questions pour Aug
1. Quelle tolérance de poussée (recette moteur, vieillissement) retenir pour ENCORE ? Si elle dépasse ~0,3 %, le remède δ̂ doit faire partie de la configuration du papier, pas d'une option.
2. Le filet fb38 qui sauve 7/10 cas à 0,5 % mais coûte jusqu'à +22 kg (et 264,6/274 kg à 1 %) : le présente-t-on comme une marge de sécurité ou comme un échec du guidage nominal ?
3. Le facteur d'échelle d'altimètre (1 %) dégrade l'horizontal de ~40 m sur la graine 1002 : faut-il ajouter l'état asc à l'EKF (13e état) ou limiter l'usage de l'altimètre en haute altitude ?
