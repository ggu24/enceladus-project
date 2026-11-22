# Chiffres clés du papier IAC 2027 et du bilan du 26 nov.

*Expérimentateur, nuit du 22 nov. 2026, cycle 1. Brouillon pour `BILAN.md`, hors dépôt.*

Sigles : MC (Monte Carlo), CP (borne de Clopper-Pearson unilatérale à 90 %, notée $\underline p_{90}$), IC (intervalle de confiance), L2 (NRHO L2, Near-Rectilinear Halo Orbit), P3 (halo de période 3 autour de L1), EKF (filtre de Kalman étendu), IMU (centrale inertielle), TRN (navigation relative au terrain), T/W (rapport poussée/poids).

**Script de recalcul** : `recalc_chiffres.py` (ce dossier). Sa sortie complète est dans `recalc_sortie.txt`. Il ne lit que des jsonl commités sous `docs/recherche/scripts/`. Les critères sont ceux de `scripts/2026-11-21/confirmatoire/stats_conf.py` (repris de `chk_c3.py`) :
- contact = posé, $|v_z|\le 1{,}5$ m/s, $v_h\le 0{,}5$ m/s et ergols $\le 274$ kg ;
- critère principal = contact, $h_{\min}$ (`hmin_cont_m`) $> 10$ m et moins de 100 m du site de la carte ;
- site vrai = contact, $r_h$ vrai $< 100$ m et $h_{\min} > 10$ m ;
- filet = `fb38` non vide.

Les IC sur les ergols sont des IC de Student bilatéraux à 90 % sur les différences appariées.

Étiquettes des lignes :
- **[RECALCULÉ]** : recalculé par `recalc_chiffres.py`, section § indiquée ;
- **[REPRIS]** : chiffre lu dans le fichier cité, pas recalculé ;
- **[INTROUVABLE]** : aucun jsonl source trouvé.

## 1. Table

| # | Brique | Chiffre | Source (jsonl) | Statut | Accord avec les journaux |
|---|---|---|---|---|---|
| 1 | Confirmatoire de la configuration A, L2 (cumul 190–419, 440–499, 730–789) | **350/350**, $\underline p_{90}$ = **99,34 %** ; site vrai 329/350 ; ergols : médiane 221,6 kg, max 230,6 kg ; $h_{\min}$ : min 23,8 m, médiane 49,1 m ; 0 filet | `2026-11-17/cycle1/experimentateur/FINAL_L2.jsonl` + `2026-11-17/cycle3/experimentateur/C_L2.jsonl` + `2026-11-18/cycle1/experimentateur/final/FINAL_L2_730_789.jsonl` | [RECALCULÉ : §1] | oui (journal du 18, l. 75) |
| 1a | dont 190–419 seul | 230/230, $\underline p_{90}$ = 99,00 % ; site vrai 215/230 ; $h_{\min}$ min 23,8 m | `FINAL_L2.jsonl` | [RECALCULÉ : §1] | oui (journal du 17, l. 67–70) |
| 2 | Confirmatoire de la configuration A, P3 (190–419) | **230/230**, $\underline p_{90}$ = **99,00 %** ; site vrai 217/230 ; ergols : médiane 222,2 kg, max 234,8 kg ; $h_{\min}$ min 20,8 m | `2026-11-17/cycle1/experimentateur/FINAL_P3.jsonl` | [RECALCULÉ : §1] | oui |
| 3 | Klumpp contre convexe (60 paires appariées, 730–789) | 60/60 contre 60/60 ; Klumpp − convexe = **+23,63 kg [+22,83 ; +24,44]**, médiane +23,92 kg ; Klumpp : $h_{\min}$ min 42,3 m, site vrai 57/60 ; convexe : 32,2 m, site vrai 55/60 | `2026-11-18/cycle1/experimentateur/K/K_L2_730_789.jsonl`, `.../final/FINAL_L2_730_789.jsonl` | [RECALCULÉ : §2] | oui (+23,6 [22,8 ; 24,4]) |
| 3a | Klumpp à la porte : K − convexe = 21,8 kg au nominal ; marge d'allumage $\ge$ 54 s | — | `journal/2026-11-18.md`, ROADMAP | [REPRIS] | — |
| 4 | Déficit sans remède, seuil (configuration A, 1030–1059) | δ = 0 / 0,5 / 1 / 1,5 % : **30/30, 26/30, 9/30, 0/30** ; filets 0 / 10 / 30 / 30 ; crashs 0 / 3 / 21 / 29 ; $h_{\min}$ min à 0,5 % : 9,9 m | `2026-11-19/cycle2/experimentateur/final/SEUIL_S{0,05,10,15}.jsonl` | [RECALCULÉ : §3] | oui (journal du 19, l. 17) |
| 4a | Enveloppe sans remède (2060–2089) | δ = 0 : 30/30 ; +0,8 % : **9/30** (30 filets) ; −1 % (sur-poussée) : **30/30**, ergols médiane 219,9 kg contre 221,3 kg | `2026-11-19/cycle3/experimentateur/vert/ENV_{R0,P08,M10}.jsonl` | [RECALCULÉ : §3] | oui |
| 4b | Seuil à 50 % (interpolation linéaire 0,5 → 0,8 %, graines différentes) | **0,69 %** (critère principal) ; **0,56 %** (sans compter les sauvetages par le filet) | lignes 4 et 4a | [RECALCULÉ : §7] | presque : les journaux disent « ≈ 0,6–0,75 % » et « ≈ 0,6 % sans sauvetage » ; 0,56 % est un peu sous la borne basse |
| 4c | Écarts réels : Apollo 14 +0,8 % (vol), SLIM 1σ ≈ 1,67 % | — | `journal/2026-11-19.md` | [REPRIS] | — |
| 5 | Confirmatoire de A″, L2 (1100–1201) | **99/102**, $\underline p_{90}$ = **93,57 %** ; échecs 1129, 1169, 1173, tous par le filet ; 9 filets sur 102 ; site vrai 93/102 ; $h_{\min}$ min 23,3 m ; ergols max 266,4 kg | `2026-11-21/confirmatoire/res_L2A/CONF_L2.jsonl` | [RECALCULÉ : §4] | oui (`RESULTATS_L2A.md` l. 6–7) |
| 6 | H2, A″ contre A (100 paires, 1100–1199) | A″ seul **30**, A seul **1**, McNemar exact unilatéral **p = 1,49e-8** ; A : 68/100, 40 filets ; strate δ ≥ 0,5 % : A″ **37/39**, A **7/39** | `CONF_L2.jsonl`, `CONF_A.jsonl`, `DELTAS_v2.csv` | [RECALCULÉ : §4] | oui |
| 6a | Ergols A″ − A (67 paires avec contact des deux) | −1,93 kg [−3,52 ; −0,33] ; strate $|\delta|\le 0{,}5$ % : −0,41 kg [−1,95 ; +1,12] (n = 29) | idem | [RECALCULÉ : §4] | pas de chiffre correspondant dans les journaux |
| 7 | Confirmatoire de A″, P3 (1500–1729) | **224/230**, $\underline p_{90}$ = **95,47 %** ; 6 échecs (1509, 1513, 1534, 1592, 1643, 1701), tous par le filet ; 14 filets ; site vrai 212/230 ; $h_{\min}$ min 20,0 m | `2026-11-21/confirmatoire/res_all/CONF_P3.jsonl` | [RECALCULÉ : §4] | oui |
| 8 | `nurel`, graines neuves (pré-pilote 2860–2899 + pilote 2800–2859) | **100/100**, 0 filet, $\underline p_{90}$ = 97,72 % ; $h_{\min}$ min 24,2 m ; déclenché sur 38/100 tirages | `2026-11-21/cycle3/prepilote/PP_N.jsonl`, `2026-11-21/cycle4/pilote/PIL_N.jsonl` | [RECALCULÉ : §5] | oui |
| 8a | **A″ sur les mêmes graines** | **98/100** (pré-pilote 39/40 + pilote 59/60), 8 filets, $h_{\min}$ min 16,4 m | `PP_0.jsonl`, `PIL_0.jsonl` | [RECALCULÉ : §5] | **NON** : journal du 21 (l. 276) et ROADMAP disent « 97/100 ». Or `ANA_PP.txt` donne 39/40 et le journal 59/60 pour le pilote, d'où **98/100** |
| 8b | Ergols `nurel` − A″ (98 paires) | **−1,06 kg [−1,81 ; −0,32]** sur toutes les paires ; −0,06 kg sur les 39 paires sans filet en A″ (`ANA_PP.txt`) | idem | [RECALCULÉ : §5] | à préciser : « ergols inchangés » n'est vrai que hors filets. Les filets d'A″ coûtent jusqu'à 246,9 kg, que `nurel` évite |
| 9 | `nurel`, graines vues | **15/15** (L2 : 9/9 échecs ou filets ; P3 : 6/6 échecs), sans filet | `2026-11-21/cycle3/ingenieur/NUREL.jsonl`, `2026-11-21/cycle3/prepilote/P3_N.jsonl` | [RECALCULÉ : §6] | oui |
| 10 | Remède A″ exploratoire (2000–2029) : 30/30 à 2 % ($h_{\min}\ge$ 24 m, +3,8 kg), 30/30 à 0,8 % (+1,1 kg), −0,01 kg sans déficit | — | `scripts/2026-11-19/cycle3/ingenieur/work/` (non relu) | [REPRIS : ROADMAP] | non vérifié faute de temps |
| 11 | Ablation de A″ : +9,6 m [+7,4 ; +11,7] de $h_{\min}$ | — | `scripts/2026-11-20/cycle1/` | [REPRIS : ROADMAP] | non vérifié |
| 12 | Précurseur hors échantillon sur P3 : 12/27 contre 2/203, p = 4e-11 | — | `journal/2026-11-21.md` cycle 3 | [REPRIS] | non vérifié |
| 13 | Confirmatoire v3 (A‴) | — | en cours, dossier non ouvert (consigne) | [INTROUVABLE, volontairement] | — |

## 2. Désaccords et précisions à reporter

1. **A″ sur les graines neuves du pilote `nurel` : 98/100, pas 97/100.** Corriger `journal/2026-11-21.md` l. 276 et la ligne « Remède `nurel` » de la ROADMAP. Le nombre de filets (8) est juste. [VÉRIFIÉ : §5, et `ANA_PP.txt` l. 2 donne 39/40]
2. **« Ergols inchangés » pour `nurel`.** C'est vrai sur les paires sans filet (−0,06 kg). Sur les 98 paires, `nurel` économise 1,06 kg [0,32 ; 1,81], parce qu'il supprime des filets coûteux. Dans le papier, écrire « pas de surcoût ». [VÉRIFIÉ : §5]
3. **Seuil sans remède.** Le 9/30 apparaît deux fois, sur deux jeux de graines : à 1 % (1030–1059) et à 0,8 % (2060–2089). La ROADMAP ne cite que 0,8 %. L'interpolation donne 0,69 % au critère principal et 0,56 % sans sauvetage par le filet. Je propose « ≈ 0,55–0,7 % » plutôt que « ≈ 0,6–0,75 % ». Ce sont deux points sur des graines différentes : à présenter comme un ordre de grandeur. [VÉRIFIÉ : §3, §7]
4. **La figure `2026-11-17_confirmatoire.png` ne montre que 190–419** (docstring de `fig_confirmatoire.py`), alors que le papier cite 350/350 en L2. Il faut la refaire avec les trois jsonl de la ligne 1. [VÉRIFIÉ : lecture de `scripts/2026-11-17/fig_confirmatoire.py`]
5. Tous les autres chiffres de la colonne « Chiffre » concordent avec les journaux à l'arrondi près.
