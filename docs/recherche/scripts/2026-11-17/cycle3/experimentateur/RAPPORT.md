# Expérimentateur — cycle 3 (nuit du 17 nov. 2026), rapport de 05:43 (Paris)

Dossier : `/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle3/experimentateur/`

## (1) Résumé en 5 lignes
1. (c) **terminé** : la configuration finale sans forçage passe 60/60 au critère principal sur les graines 440–499. Le cumul confirmatoire L2 (190–419 + 440–499) fait **290/290**, soit une fiabilité ≥ 99,21 % à 90 %, avec 0 crash.
2. (c) Coût apparié du filet fb38=5 forcé : **+3,27 kg** en moyenne (IC 90 % [+2,81 ; +3,73], médiane +2,48, 60/60 paires positives, Wilcoxon p = 1,6e-11). Hors forçage, le filet ne s'est jamais déclenché (0/60, et 0/290 en cumul).
3. (b) **partiel** à 05:40 (150/230 tirages) : 150/150 au critère principal, 0 crash, **ν36 > 1e-3 sur 0/150** (prévision ≤ 2/230 ; référence 10/230), aucun E_36 infaisable, h_min min 33,5 m, ergols identiques à FINAL_L2 (+0,02 kg en médiane, p = 0,82).
4. (a) loi P63 : READY_P63 était absent à 05:40, donc rien n'a été lancé (amendement A3).
5. Le flux (b) continue sur 2 cœurs : fin prévue vers 05:55. Les stats finales s'obtiennent avec `python stats3.py b v4/V4_L2.jsonl`.

## (2) Affirmations
1. PREREG3.txt a été écrit à 04:56:11, avant tout tirage. Le premier tirage de (c) a démarré à 04:56:17 et celui de (b) à 05:00:46, après l'amendement A1. [VÉRIFIÉ : en-tête de PREREG3.txt, progress.txt, SHA_PREREG3.txt]
2. Les fichiers exécutés pour (c) ont les mêmes sha256 qu'aux cycles 1 et 2 (mc_final_v2.py 86ecb676…). Les fichiers v4 correspondent au SHA_V4.txt de l'Ingénieur. [VÉRIFIÉ : sha256sum, sha256sum -c]
3. (c) 60/60, CP inf. 90 % 96,24 %, 0 crash, 0 exception. Site vrai 59/60. h_min min 33,74 m. [VÉRIFIÉ : stats_c_FINAL.txt]
4. Cumul 290/290, H&B ≥ 99,21 %, site vrai 274/290 (94,5 %). [VÉRIFIÉ : stats_c_FINAL.txt]
5. Coût apparié du filet forcé : +3,27 kg (FB5F − C), entre +0,77 et +10,39 kg. [VÉRIFIÉ : stats_c_FINAL.txt]
6. Le filet forcé dégrade aussi r_h carte (C − FB5F : moyenne −3,1 m, Wilcoxon p = 0,02). C'est un résultat descriptif, non pré-déclaré comme test. La comparaison de h_min n'a pas de sens (avec FB5F, h_min est mesuré jusqu'au nœud 38). [VÉRIFIÉ : stats_c_FINAL.txt ; restriction déclarée dans PREREG3]
7. Graine 442 : ν36 = 2,19e-3 sans forçage, et le filet ne se déclenche pas parce que ν38 = 2,1e-12. C'est le seul ν36 > 1e-3 de (c), et le même tirage avait aussi ν36 > 1e-3 dans FB5F. [VÉRIFIÉ : C_L2.jsonl, trace de la graine 442]
8. (b) partiel n = 150 (graines 500–648, contigu, aucun trou) : 150/150, CP inf. 98,48 %, ν36 > 1e-3 sur 0/150, E36 et E38 « faisable » sur 150/150. [VÉRIFIÉ : stats_partiel.txt de 05:39]
9. Dans (b), 5 tirages ont un ν_j > 1e-3 à un autre nœud (514, 521, 527, 573, 643). Cela correspond à ce que l'Ingénieur a signalé dans READY_V4 : avec nuwk=1, ν est déplacé vers les nœuds 16–24. Ce chiffre est descriptif et n'est pas un critère. [VÉRIFIÉ : stats_partiel.txt ; l'explication reste SUPPOSÉE (Ingénieur)]
10. Hausse de h_min en (b) par rapport à FINAL_L2 : min 33,5 contre 23,8 m, médiane 50,6 contre 48,9 m, Mann-Whitney p = 0,077 (non apparié). C'est cohérent avec les +1,8 m mesurés au cycle 2, mais ce n'est pas significatif. [VÉRIFIÉ : stats_partiel.txt]

## (3) Résultats (pertinence Encelade)
| | n | principal | crash | site vrai | h_min min | ergols méd. | ν36>1e-3 | note |
|---|---|---|---|---|---|---|---|---|
| (c) sans forçage 440–499 | 60 | 60/60 | 0 | 59/60 | 33,7 m | 221,4 kg | 1 | 5/5 : clôt le confirmatoire L2 à 290 |
| cumul L2 190–419 + 440–499 | 290 | 290/290 (≥ 99,21 %) | 0 | 94,5 % | 23,8 m | 221,7 kg | 11 | 5/5 |
| coût filet forcé (apparié) | 60 | — | — | — | — | +3,27 kg [2,81 ; 3,73] | — | 4/5 |
| (b) v4 nuwk=1, **partiel** | 150/230 | 150/150 (≥ 98,48 %) | 0 | 92,0 % | 33,5 m | 221,8 kg (=) | **0** | 5/5 : correctif Prop. 6 validé si le reste suit |
| (a) P63 | 0 | non lancé | | | | | | READY_P63 absent |

## (4) Ce qui n'a pas marché
- (a) n'a pas été fait parce que la loi P63 n'était pas prête à 05:40. L'Ingénieur était encore en réglage (fichiers P63u_*.jsonl).
- Contention CPU : entre 04:56 et environ 05:20, l'Ingénieur a fait tourner 3 processus nice 10 (charge 5 à 7 sur 2 cœurs). Mes tirages ont pris environ 30 s au lieu de 15 s. Les résultats n'en dépendent pas.
- Amendement A2 (ordonnancement seulement) : à la fin de (c), (b) est passé à une file partagée entre les 2 flux (runq.sh, réservation d'un bloc par mkdir), pour ne pas laisser un cœur inoccupé. Les graines, la commande et les critères n'ont pas changé.

## (5) Livrables
- `PREREG3.txt` et ses amendements A1 (fichiers v4, clé E36), A2 (file partagée) et A3 (P63 absent) ; `SHA_PREREG3.txt`.
- `stats3.py` (modes c, b, a), `run3.sh`, `runq.sh`, `pstats.sh`, puis `stats_partiel.txt` et `stats_c_FINAL.txt`.
- `C_L2.jsonl` (60 lignes, complet) et `v4/V4_L2.jsonl` (en cours). `progress.txt` et `log_{A,B}.txt` donnent le suivi.
- Pour les stats finales de (b) : `cd` dans le dossier puis `python stats3.py b v4/V4_L2.jsonl`. Fin prévue vers 05:55 (Paris), lisible dans progress.txt (« A FIN file » et « B FIN file »).

## (6) Papiers inaccessibles
Aucun (pas de lecture de papiers à ce poste).

## (7) Questions pour Aug
- Le confirmatoire L2 à 290/290 et le confirmatoire v4 (si 230/230) donnent deux configurations validées. Laquelle va dans le papier : la v4 (nuwk=1, ν36 éliminé) ou la configuration finale avec la Prop. 6 en remarque ?
- Faut-il garder le filet fb38=5 ? Il coûte 3,3 kg quand il est forcé et ne s'est jamais déclenché sur 290 tirages, alors que son seul cas cible (ν38 > 1e-3) n'est jamais apparu.
- La référence P63 est à refaire au cycle 4 (graines 190–229 appariées, PREREG3 §(a) déjà rédigé).
