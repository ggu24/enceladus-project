# Expérimentateur — cycle 1, nuit du 19 nov. 2026 — voie verticale (Q68)

## (1) Résumé (5 lignes)
- Configuration finale A, NRHO L2, graines exploratoires 1000–1029, MC appariés à la référence (iv) : plan haché à 02:21:21 avant tout tirage ; avec les options à leur valeur par défaut, le script modifié donne la même sortie que l'original, champ par champ (39 champs, aucun différent).
- **Le déficit de poussée non modélisé de $\delta$ = 2 % fait échouer tous les tirages : 30/30 crashs (0/30 au critère principal et 0/30 au site vrai, contre 30/30 et 28/30 en (iv)).** Avec $\delta$ = 3 %, n = 25 (cas tronqué) : 25/25 crashs. Je prévoyais 28–30/30 : **la prévision est réfutée.**
- Mécanisme : la commande virtuelle $\nu$ apparaît dès les nœuds 12–16. Le filet fb38 se déclenche 30/30 fois au nœud 38, avec une médiane de 300 m de hauteur, $v_z$ = −6,4 m/s, $v_h$ = 9,8 m/s et 1,25 km du site. Le contact se fait à −4,4 m/s (médiane). La navigation n'est pas en cause : $e_z$ et le NEES restent normaux.
- Biais d'altimètre ($h_{mes}$ = 1,01 h + 5 m) : $e_z$ à la porte +4,26 m [4,17 ; 4,34], $h_{\min}$ −3,36 m [−3,96 ; −2,75]. Le NEES12 à la porte vaut 53 au lieu de 12. Critère principal 29/30, site vrai 25/30 ; effet horizontal inattendu (+20,5 m sur le site vrai).
- Perte de l'altimètre sous 2 km : 30/30 au critère principal et 28/30 au site vrai, 0 crash. En revanche $\sigma_z$ à la porte passe de 2,75 à 15,8 m, $e_z$ va de −40 à +36 m et $h_{\min}$ descend à 15,7 m au minimum. Le filtre reste cohérent (NEES12 = 12,1).

## (2) Affirmations
1. Avec ses valeurs par défaut, mc_final_vert.py reproduit mc_final.py sur la graine 1000 : 39 champs comparés (hors cpu et t_replan_med_s), aucun différent. [VÉRIFIÉ : stats_vert.py chk(), 1re ligne de STATS_VERT.txt]
2. (iv) Référence : critère principal 30/30 (borne inférieure Clopper-Pearson 90 % : 0,926), site vrai 28/30 (0,832), 0 crash. $h_{\min}$ médiane 47,9 m, minimum 31,0 m. $v_z$ au contact −0,99 m/s (médiane). $e_z$ à la porte : médiane −0,01 m, de −4,8 à +4,7 m. NEES12 à la porte : moyenne 12,2 ; filet jamais déclenché ; ergols 221,4 kg (médiane). [VÉRIFIÉ : STATS_VERT.txt]
3. (vii) $\delta$ = 0,02 : 0/30 au critère principal, 0/30 au site vrai, 30/30 crashs (causes `vz`, `vh` et `rh`). McNemar exact sur le critère principal : p = 1,9e-9. Le filet se déclenche 30/30 fois. $\nu_{\max}$ médian 0,40 (4,9e-9 en (iv)). Le contact se fait à 1,63 km du site de la carte (médiane) et à $v_z$ = −4,41 m/s (médiane). Les ergols tombent à 214,0 kg en médiane, parce que le freinage est écourté par le filet. $e_z$ à la porte (médiane −1,0 m) et NEES12 (13,0) restent normaux. [VÉRIFIÉ : STATS_VERT.txt ; traces $\nu$ par nœud lues dans VERT_vii.jsonl : 1er nœud avec $\nu > 10^{-4}$ = 12 ou 16]
4. (vii') $\delta$ = 0,03, n effectif = 25 (graines 1000–1024, cas tronqué par l'arrêt à 03:10) : 25/25 crashs, $\nu_{\max}$ médian 0,73, contact à 2,9 km (médiane) et $v_z$ = −6,0 m/s (médiane). [VÉRIFIÉ : STATS_VERT.txt]
5. Mécanisme du point 3 :
   - Le plan nominal de freinage est à poussée maximale sur presque toute sa durée : $T/T_{\max}$ ≈ 0,998–1,000 sur les nœuds 0–2 et 9–39. [VÉRIFIÉ : calcul sur nominal_NRHO_L2.pkl, rapport $|u|/(T_{\max}/m)$ par nœud]
   - La borne du sous-problème est un seul scalaire TF = $1-\beta_j$, valable pour tout l'horizon : 3 % jusqu'au nœud 24, puis 2,3 / 1,6 / 0,8 / 0 % aux nœuds 28, 32, 36 et 38. [VÉRIFIÉ : bstar.json ; mc_final.py l. 185-186]
   - Un déficit persistant de 2 % s'accumule donc d'environ 4–5 m/s dès les nœuds 0–27, et la marge $\beta^*$ n'est rendue au planificateur qu'en fin de vol. À durée de freinage fixe ($t_b$ = 1800 s), le plan devient infaisable dès le nœud 12–16. [SUPPOSÉ : l'ordre de grandeur 0,02 × 265 m/s ≈ 5,3 m/s est calculé ; l'enchaînement causal est déduit, pas isolé par une expérience]
6. Avec fb38 = 5, le filet ne sait pas rattraper ces conditions à 300 m : le contact se fait entre −2,1 et −5,6 m/s. Une cause possible est le plafond d'accélération verticale azc = 0,04 m/s² de terminal_pv. [VÉRIFIÉ pour les vitesses : STATS_VERT.txt ; SUPPOSÉ pour la cause azc : mc_final.py l. 100, 119, non isolée]
7. (v) Biais d'altimètre ($h_{mes}$ = 1,01 h + 5 m), valeurs appariées (cas − iv) sur 30 paires, avec IC t 90 % :
   - $e_z$ à la porte +4,26 m [4,17 ; 4,34] ;
   - $h_{\min}$ −3,36 m [−3,96 ; −2,75] ;
   - $e_{v_z}$ −0,043 m/s [−0,046 ; −0,041], et $v_z$ au contact +0,043 m/s (contact plus doux) ;
   - ergols −0,084 kg [−0,135 ; −0,032] ;
   - site vrai +20,5 m [13,0 ; 28,1].
   NEES12 à la porte : 53,2 (attendu 12), NEES6 : 41,2. Critère principal 29/30 : la graine 1002 échoue sur la carte, à rh_map = 100,4 m (avec $h_{\min}$ 27,0 m). Site vrai 25/30. 0 crash. [VÉRIFIÉ : STATS_VERT.txt]
8. Le $e_{v_z}$ du point 7 s'explique par le facteur d'échelle : 1 % de la vitesse de descente du freinage final, quelques m/s, donne bien environ 0,04 m/s. Je n'ai pas d'explication vérifiée pour la dérive horizontale de +20 m. Hypothèse : couplage par les corrélations de P entre biais vertical de carte, biais accéléromètre et états horizontaux. [SUPPOSÉ]
9. (vi) Altimètre perdu sous 2 km (n = 30) : critère principal 30/30, site vrai 28/30, 0 crash, filet jamais déclenché.
   - $\sigma_z$ au dernier nœud replanifié : 15,8 m en médiane (2,75 m en (iv)) ;
   - $e_z$ à la porte : de −39,7 à +35,7 m (médiane 0,3) ;
   - NEES12 12,1 et NEES6 6,4 : le filtre reste cohérent ;
   - $h_{\min}$ : médiane 43,3 m, minimum 15,67 m (graine 1002 ; 31,0 m en (iv)) ;
   - écart apparié $h_{\min}$ −4,5 m [−9,5 ; +0,5], de −38 à +35 m, corrélation −0,80 avec l'écart de $e_z$ ;
   - ergols −0,35 kg [−0,82 ; +0,12].
   [VÉRIFIÉ : STATS_VERT.txt + calcul de corrélation sur VERT_vi.jsonl]
10. Les cas (vii') $\delta$ = 3 % (tronqué à n = 25) et (viii) aberrant à +10σ (jamais lancé) sont incomplets, comme le prévoyait l'arrêt dur du plan. [VÉRIFIÉ : progress.txt]

## (3) Résultats, prévisions et pertinence pour Encelade

| cas | n | principal | site vrai | crash | $h_{\min}$ min / médiane (m) | $e_z$ porte, médiane [min ; max] (m) | NEES12 porte | filet | ergols, médiane (kg) |
|---|---|---|---|---|---|---|---|---|---|
| (iv) référence | 30 | 30 | 28 | 0 | 31,0 / 47,9 | −0,01 [−4,8 ; 4,7] | 12,2 | 0 | 221,4 |
| (vii) $\delta$ = 2 % | 30 | 0 | 0 | 30 | 256 / 300 (filet) | −1,0 [−12,6 ; 9,0] | 13,0 | 30 | 214,0 |
| (v) 1,01 h + 5 m | 30 | 29 | 25 | 0 | 27,0 / 44,5 | +4,27 [−0,6 ; 8,9] | 53,2 | 0 | 221,4 |
| (vi) perte < 2 km | 30 | 30 | 28 | 0 | 15,7 / 43,3 | +0,3 [−39,7 ; 35,7] | 12,1 | 0 | 221,0 |
| (vii') $\delta$ = 3 % | 25 | 0 | 0 | 25 | 210 / 251 (filet) | −0,8 [−11,5 ; 8,2] | 13,5 | 25 | 211,8 |

Comparaison avec les prévisions écrites avant tirage :
- (iv) : conforme.
- (vii) : **réfutée.** J'avais prévu 28–30/30 en comptant sur « $\beta^*$ = 3 % > $\delta$ », ce qui est faux pour un déficit persistant.
- (v) : $e_z$ prévu de +6 à +8 m, mesuré +4,3 m ; $h_{\min}$ prévu −6 m, mesuré −3,4 m. Les signes sont bons mais l'effet est surestimé d'un facteur 1,5–2. L'effet horizontal n'était pas prévu.
- (vi) : $\sigma_z$ prévu de 5 à 10 m, mesuré 15,8 m (sous-estimé). Le critère principal (30/30) et le NEES (cohérent) sont conformes à la prévision.

Pertinence pour Encelade :
- (vii) : **5/5.** La sensibilité à un déficit de poussée de 2 % est un point bloquant pour le papier. Il faut l'énoncer, car $\beta^*$ est présenté comme une réserve de robustesse.
- (vi) : 4/5. Le panache et la glace peuvent aveugler un altimètre.
- (v) : 3/5.

Figure : fig_vert.png (49 Ko), produite par fig_vert.py. Elle montre les écarts appariés par graine (ergols, $h_{\min}$, $e_z$) pour les cas qui ont des contacts.

## (4) Ce qui n'a pas marché
- **Arrêt dur.** Le minuteur d'arrêt à 03:10 s'est tué lui-même : `pkill -f run_vert.sh` a correspondu à sa propre ligne de commande. J'ai arrêté le calcul à la main à 03:10:40, à environ 30 s du plan. Le cas (vii') s'arrête à n = 25 (une graine de plus que les 24 lues à 03:10:20) et (viii) n'a jamais démarré. Aucun cas n'a été relancé.
- **Ergols appariés en (vii) et (vii').** L'IC n'est pas calculable, faute de paires « posées » (contact réussi). Seules les médianes par cas sont données.
- **Cause des contacts durs du filet.** La cause (azc ou autre) n'est pas isolée.
- **Choix de modélisation à discuter.** Avec dimu = 1, l'accéléromètre mesure la poussée réelle : la navigation est saine et le déficit n'agit que sur le guidage. Avec dimu = 0, un filtre qui propagerait la poussée commandée, le cas est probablement pire ; il n'a pas été testé. Le débit massique est pris égal à la commande, donc un Isp effectif réduit de 2 %.
- **Horodatage du plan.** Le plan indique « vers 02:22 » ; le hachage a été fait à 02:21:21 et le premier tirage a commencé à 02:21:21, juste après.

## (5) Livrables (dossier /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/experimentateur/)
- PLAN.txt et SHA_PLAN.txt (sha256 du plan : 079964858c64…, avec run_vert.sh, mc_final_vert.py et vert.diff)
- run_vert.sh, vert.diff (format git diff), stats_vert.py, stats_k.py (copie du 17), STATS_VERT.txt
- fig_vert.py, fig_vert.png, progress.txt, log_vert.txt
- final/ : mc_final.py (a7ec109b, original), mc_final_vert.py, mc_term_TR.py, seq.py, bstar.json, nominal_NRHO_L2.pkl, CHK1000_orig.jsonl, VERT_iv.jsonl, VERT_vii.jsonl, VERT_v.jsonl, VERT_vi.jsonl, VERT_vii3.jsonl

## (6) Papiers inaccessibles
Aucun (pas de lecture de papiers dans ce rôle).

## (7) Questions pour Aug
1. Un déficit de 2 à 3 % est-il plausible pour le moteur d'ENCORE ? On pourrait estimer $\delta$ en vol avec l'accéléromètre, qui voit la poussée réelle, et diviser la commande par $(1-\hat\delta)$. Avec $\delta < \beta^*$, cela devrait restaurer la faisabilité [SUPPOSÉ, à tester].
2. Autre piste : passer d'un horizon $t_b$ fixe à un horizon libre ou glissant. Laquelle préfères-tu pour le papier ?
3. Faut-il ajouter au code un rejet des aberrants et un état de biais d'altimètre ? Le NEES de 53 en (v) montre que le filtre est incohérent face à un biais d'altimètre.
4. Le cas (viii), aberrant à +10σ, est à reprendre lors d'un prochain cycle.
