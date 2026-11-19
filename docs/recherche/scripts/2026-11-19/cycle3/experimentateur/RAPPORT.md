# Rapport Expérimentateur — cycle 3, nuit du 19 nov. 2026 (angle b : enveloppe bilatérale de δ, puis rejeu Q73)

Dossier : /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/experimentateur/

## (1) Résumé
- Plan et prévisions hachés avant le premier tirage (PLAN.txt, SHA_PLAN.txt). Deux amendements datés : A1, une erreur de chemin de sortie, sans aucun résultat écrit ; A2, l'arrêt dur supprimé pour le rejeu seulement, décidé avant toute lecture. Les 3 × 30 tirages (2060–2089) sont complets à 05:05.
- Configuration A sans remède. Référence δ = 0 : **30/30**. **Sur-poussée de 1 % (δ = −0,01) : 30/30**, 0 filet, ν_max médian 6e-10, −1,34 kg [−1,45 ; −1,23], h_min +6,2 m. **Déficit de 0,8 % : 9/30**, filet 30/30, 19 crashs.
- L'enveloppe est donc très **asymétrique**. Une sur-poussée de 1 % (signe Apollo 14) est bénigne et même légèrement favorable. Un déficit du même ordre (0,8 %) suffit à faire échouer 70 % des tirages : le remède n'est obligatoire que côté déficit.
- Rejeu sans garde-fou des graines confirmatoires (Q73). Défaut contrôlé : graine 730 identique au JSONL d'origine (40/40 champs hors temps). Résultat sur **n = 47 (730–776), toujours en cours** : critère identique 47/47, aucun champ d'origine différent. **2 plans exécutés sur 517 ont max ς > 1e-4** (graines 752 et 764, toujours au nœud j = 4, en RTI). Ergols brûlés sans poussée : 1,94 kg et 0,85 kg, médiane 0,0006 kg.
- Le 1er itéré du SCvx initial (j = 0) a ς > 1e-4 dans 47/47 graines (0,48–0,86), mais il n'est jamais exécuté. Les deux cas exécutés sont tous deux au 2e sous-problème RTI du nœud 4, avec ν ≈ 1e-11 : même motif que la graine 1072 de l'Ingénieur (cycle 1).

## (2) Affirmations
1. [VÉRIFIÉ : sha256sum, SHA_PLAN.txt] vert/mc_final_vert.py est identique octet pour octet au script du cycle 1 (70064c81…a965a2), et bstar.json aussi (2aaabc61…). Le contrôle de défaut du cycle 1 reste valable.
2. [VÉRIFIÉ : lecture de mc_final_vert.py, l. 37–40, 131, 157, 248, 257] δ négatif est bien géré : THF = (1−δ) = 1,01 multiplie l'accélération de poussée réelle dans les quatre intégrations (vol convexe, sous-pas EKF, phase terminale, filet). Le test `if … or DTHR` est vrai pour −0,01. **Il n'y a AUCUN plafonnement à T_max** : la poussée réelle atteint 1,01 T_max quand la commande est saturée. Le débit massique suit la commande (THF[3] = 1), donc l'Isp effectif vaut ×1,01. L'accéléromètre voit la poussée réelle (dimu = 1). Conséquence : le cas −1 % est optimiste sur un point, puisqu'un moteur réel plafonné à T_max ne donnerait pas ce surplus aux nœuds saturés [SUPPOSÉ : effet probablement faible, la commande planifiée est bornée à (1−β_j)T_max < T_max hors filet].
3. [VÉRIFIÉ : STATS_C3.txt] R0 (δ = 0, 2060–2089) : 30/30 (borne inf. CP 90 % 0,926), site vrai 28/30 (2061 rh = 123,9 m, 2072 rh = 110,4 m : biais horizontal de carte, comme les jours précédents), 0 crash, 0 filet, ν_max médian 3,9e-9 (max 1,0e-7), aucun nœud avec ν > 1e-4, h_min médian 49,9 m (min 34,6), ergols médian 221,3 kg.
4. [VÉRIFIÉ : STATS_C3.txt] M10 (δ = −0,01) : 30/30 (borne inf. 0,926), site vrai 26/30 (2061, 2066, 2072, 2075, dont deux à 100,4 et 101,6 m), 0 crash, 0 filet, ν_max médian 6,3e-10 (max 1,2e-7), aucun nœud avec ν > 1e-4. Écarts appariés (M10 − R0, m = 30, IC t 90 %) : ergols −1,34 kg [−1,45 ; −1,23] ; h_min +6,2 m [5,4 ; 7,0] ; t_term +6,2 s [5,4 ; 7,0] ; e_z porte −0,02 m (n.s.) ; rh vrai −0,6 m [−2,7 ; 1,5]. McNemar sur le site vrai : 2 paires discordantes, p = 0,5.
5. [SUPPOSÉ : non vérifié nœud par nœud] Mécanisme de M10 : la sur-poussée freine un peu trop, le véhicule arrive à la porte terminale plus haut ou plus lent, d'où une phase terminale plus longue (+6 s) et un h_min plus grand. Le gain d'ergols (−1,34 kg) est plus petit que le gain d'Isp brut (−1 % × 221 ≈ −2,2 kg) parce que la phase terminale est allongée.
6. [VÉRIFIÉ : STATS_C3.txt] P08 (δ = +0,008) : 9/30 (borne inf. 0,190), site vrai 8/30, 19 crashs (v_z jusqu'à −4,61 m/s, v_h jusqu'à 2,27 m/s), filet 30/30 (tous au nœud 38). Les 9 réussites sont toutes des sauvetages par le filet (h_min médian 353 m = altitude de déclenchement). Premier nœud avec ν > 1e-4 : 30/30 tirages, j médian 20 (16–36). ν_max médian 4,2e-2. McNemar contre R0 : 21 paires discordantes, p = 9,5e-7.
7. [VÉRIFIÉ : STATS_C3.txt] Ergols appariés P08 − R0 sur les 11 paires où le contact est atteint : +18,0 kg [11,7 ; 24,3], médiane +21,4, max +34,6 kg (graine 2081 : 258,9 kg sur 274). Les crashs consomment moins (médiane 221 kg) parce qu'ils touchent le sol avant la fin de la descente.
8. [VÉRIFIÉ : comparaison avec cycle2/experimentateur/STATS_SEUIL.txt] 0,8 % sur 2060–2089 donne 9/30, le même score que 1,0 % sur 1030–1059. L'interpolation du cycle 2 (50 % à ≈ 0,82 %) est donc optimiste, et le seuil à 50 % se situe plutôt vers 0,6–0,75 % [SUPPOSÉ : graines différentes, n = 30, IC larges].
9. [VÉRIFIÉ : CHK730_cmp.txt, cmp730.py] Contrôle de défaut du rejeu : le code mesuré (cycle1/ingenieur/work/mc_final.py) avec guard=0 et mon patch, qui ne fait qu'ajouter des champs (rejeu_exe.diff : exe, m_end_kg), redonne pour la graine 730 les 40 champs d'origine non temporels de FINAL_L2_730_789.jsonl sans aucune différence. Seul t_replan_med_s (temps de calcul) diffère. 16 champs sont ajoutés.
10. [VÉRIFIÉ : STATS_REJEU.txt, n = 47, graines 730–776] Rejeu : critère principal identique 47/47, succès 47/47. Aucun champ d'origine non temporel ne diffère sur aucune des 47 graines, et l'écart d'ergols vaut 0 kg exactement : c'est bien un rejeu.
11. [VÉRIFIÉ : STATS_REJEU.txt] ς > 1e-4 sur 51 sous-problèmes résolus sur 1015. Dans 47/47 graines, il s'agit du 1er itéré du SCvx initial (nœud 0, itéré 0 ; ς max 0,48–0,86), qui n'est jamais exécuté. Les 4 autres cas se situent au nœud 4, en RTI.
12. [VÉRIFIÉ : STATS_REJEU.txt + inspection de gplan/gtr/exe] Plans exécutés avec max ς > 1e-4 sur la fenêtre exécutée : **2/517** (0,39 %), dans 2/47 graines.
    - Graine 752 : j = 4, ς = 0,313 au 2e sous-problème RTI (le 1er était à 0,091), ν = 1,2e-11, poussée commandée 0,352 T_max contre σ = 0,665 T_max.
    - Graine 764 : j = 4, ς = 0,137 (1er sous-problème 0,034), ν = 1,1e-11, poussée 0,656 contre σ = 0,793.
    - Dans les deux cas, une seule commande exécutée (nœud 4) est inexacte. Le garde-fou ne l'aurait pas laissée passer : le seuil est 1e-4 et le repli (a) avait suffi pour 1072 au cycle 1.
13. [VÉRIFIÉ : stats_rejeu.py, formule au 1er ordre ; SUPPOSÉ pour la précision de l'estimateur] Ergols brûlés sans poussée correspondante, estimés par $\sum_j (m_j-m_{j+1})\,\varsigma_j/(\lVert T_j\rVert/T_{\max}+\varsigma_j)$ sur les commandes convexes exécutées (terminal et filet exclus) : 752 : 1,94 kg ; 764 : 0,85 kg. Toutes graines confondues : médiane 0,0006 kg, somme 2,82 kg sur 47 graines. Effet sur le critère : nul. Ces ergols sont inclus dans les ergols confirmatoires publiés, puisque le rejeu les reproduit à l'identique.
14. [VÉRIFIÉ : PLAN.txt vs résultats] Les prévisions étaient les suivantes.
    - R0 : juste.
    - M10 : juste pour 30/30, 0 filet, ν et ergols (−1,34 dans la fourchette −3 à −0,5, mais sous le point −2,0). Fausse pour « h_min inchangé » (+6,2 m).
    - P08 : 9/30, dans la fourchette 8–24 mais sous le point 15 ; filet 30/30 contre 25 prévus ; j médian 20 contre 22 ; ergols +18 kg contre +15.
    - Rejeu : juste pour le critère identique, ≥ 50 % de graines avec un sous-problème ς > 1e-4, 2 plans exécutés (le point prévu, fourchette 0–5), une médiane < 0,1 kg et un max ≈ 2 kg (prévu ~4).

## (3) Résultats et pertinence pour Encelade
| Cas (2060–2089) | Principal | Site vrai | Crash | Filet | ν_max méd. | 1er j ν > 1e-4 | Ergols appariés (IC t 90 %) |
|---|---|---|---|---|---|---|---|
| δ = 0 | 30/30 | 28/30 | 0 | 0 | 3,9e-9 | aucun | — |
| δ = −1 % (sur-poussée) | 30/30 | 26/30 | 0 | 0 | 6,3e-10 | aucun | −1,34 kg [−1,45 ; −1,23] (m = 30) |
| δ = +0,8 % | 9/30 | 8/30 | 19 | 30/30 | 4,2e-2 | 30/30, méd. 20 | +18,0 kg [11,7 ; 24,3] (m = 11) |

- Enveloppe bilatérale (pertinence 5) : l'erreur de poussée « de vol » n'est dangereuse que si elle est un **déficit**. Pour le papier, cela réduit l'exigence sur le remède (A″) à un remède unilatéral. Le filtre δ̂ doit pourtant rester correct pour δ < 0 : à vérifier qu'A″ ne dégrade pas M10, par exemple avec une commande compensée u/(1−δ̂) où δ̂ < 0 réduit la commande.
- Q73 (pertinence 4) : l'énoncé « relaxation exacte sur les commandes exécutées » du confirmatoire est faux sur 2 plans sur 517 (0,4 %) dans 2 graines sur 47 (4 %, IC CP bilatéral 90 % [0,8 % ; 12,8 %]). Le coût est faible, ≤ 1,9 kg, et l'effet sur le critère nul. Le cas est toujours le même : la 1re replanification RTI (j = 4), avec ν ≈ 0 (ce n'est pas « ν domine »). C'est ce qui justifie le garde-fou ; il faut l'écrire tel quel dans la section P25.
- Figure : fig_env.png (55 Ko), qui superpose les points de ce cycle et ceux des cycles 1–2, avec les IC CP 90 %.

## (4) Ce qui n'a pas marché
- Premier lancement (04:38) : `out=` en chemin absolu, alors que le script préfixe son propre dossier. Erreur systématique, aucune ligne écrite. Corrigé et amendé (A1), relancé à 04:39.
- Cadence initiale d'environ 30 s par tirage (machine chargée, charge 4 sur 2 cœurs). Par prudence, l'amendement A2 a supprimé l'arrêt dur de 05:28 pour le rejeu seul. Le rejeu tourne encore (PID de run_c3.sh, ~2 graines/min) et devrait atteindre 789 vers 05:40. Le jeu complet s'obtient avec `python -I stats_rejeu.py > STATS_REJEU.txt`.
- L'estimateur d'ergols brûlés sans poussée est au 1er ordre : il suppose un rapport ς/σ constant sur le nœud et exclut la dernière commande convexe.

## (5) Livrables (chemins absolus)
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/experimentateur/PLAN.txt, .../SHA_PLAN.txt (sha256 du plan initial 80f4c326…3d66, puis A1 et A2), .../run_c3.sh, .../progress.txt
- .../cycle3/experimentateur/vert/ENV_R0.jsonl, ENV_M10.jsonl, ENV_P08.jsonl ; .../stats_c3.py ; .../STATS_C3.txt
- .../cycle3/experimentateur/rejeu/REJEU_730_789.jsonl (en cours) ; .../rejeu/mc_final.py ; .../rejeu_exe.diff ; .../cmp730.py ; .../CHK730_cmp.txt ; .../stats_rejeu.py ; .../STATS_REJEU.txt (instantané n = 47)
- .../cycle3/experimentateur/fig_env.py, fig_env.png ; .../SHA_LIVRABLES.txt

## (6) Papiers inaccessibles
Aucun : aucun papier n'a été consulté pour ce rôle.

## (7) Questions pour Aug
1. Faut-il modéliser un plafond physique de poussée (T_réelle ≤ T_max) dans le cas de sur-poussée ? Aujourd'hui, la vérité peut atteindre 1,01 T_max.
2. Pour l'abstract, faut-il annoncer l'enveloppe comme « −1 % bénin, +0,8 % critique sans remède » ?
3. Q73 : faut-il rapporter les 2/517 plans inexacts du confirmatoire comme une note dans P25, ou rejouer tout le confirmatoire (350 + 230 graines) en mode mesure ?

## Addendum 05:31 — rejeu terminé (FIN 05:30:26), n = 60 (730–789)
[VÉRIFIÉ : STATS_REJEU.txt, stats_rejeu.py figé avant] Critère identique 60/60 ; aucun champ d'origine différent (hors cpu/temps) ; écart d'ergols 0 kg. ς > 1e-4 sur 64 sous-problèmes sur 1289 (dont 60 au 1er itéré du SCvx initial, jamais exécuté). **Plans exécutés avec max ς > 1e-4 : 2/660**, dans 2/60 graines (752, 764 ; IC CP bilatéral 90 % [0,6 % ; 10,3 %]). Ergols brûlés sans poussée : 1,94 et 0,85 kg ; médiane 0,0006 kg ; somme 2,82 kg sur 60 graines. Les chiffres « n = 47 » du corps du rapport sont remplacés par ceux-ci.
