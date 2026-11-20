# CRITIQUE croisée — Ingénieur, cycle 1, 20 nov. 2026 (03:30 Paris)

Source : `cycle1/RAPPORTS_SYNTHESE.md` et les fichiers des agents. Notation : V = vérifié (avec la preuve), P = plausible (non vérifié), F = faux. Utilité de 1 à 5.
Chemins : `I/` = `/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle1/ingenieur/`.

## 0. Livrables demandés (faits)
- **Patch `dtab`** (δ par graine lu dans un CSV `graine,delta` ; THF modifié EN PLACE et `DTHR` global avant chaque tirage ; `VERT` copié par tirage) : `I/patch_dtab_dumpcert.diff` (relatif à `I/work3/`) et `I/patch_20nov_c1_complet.diff` (relatif à cycle3/ingenieur/work/ du 19 nov.). Le code est dans `I/work4/`.
  - Défaut identique : graine 2000, dthr=0, comparée à A2P_P4 → 53 champs et 516 feuilles, 0 différence. [V : `I/tests/test_dtab_sortie.txt`, `I/tests/test_dumpcert_sortie.txt`]
  - Test : un seul processus `dtab=tests/dtab_test.csv ids=2000,2001` (δ = 2 % puis 0), A″.
    - Graine 2000 : identique à A2P_P1 du 19 nov. (611 feuilles).
    - Graine 2001 (2e tirage du même processus, δ = 0) : identique à A2P_P3. Seul ajout, le champ `vert` (il porte désormais le δ du tirage ; c'est voulu).
    - Sans le patch, la 2e graine aurait été tirée à δ fixé à l'import. A2P_P1 et A2P_P3 diffèrent sur la graine 2001 (gate_err, fuel_brk, nees…), donc le test échoue bien avant le patch. [V : `I/tests/test_dtab_sortie.txt`]
  - Limites :
    - la colonne `z_eu` du CSV du Reviewer est **ignorée** (mon code n'a pas l'option `eu_ug` de l'Expérimentateur ; le patch `eu_tov.diff` devra être fusionné) ;
    - une graine absente du CSV lève KeyError (voulu) ;
    - `dmf` reste global.
- **`dumpcert=1`** (THEORIE_C1.md (b)), fait en moins de 10 min. Au 1er appel RTI de chaque replanification, on enregistre `t[j:]`, `xhj`, `Xs`, `W`, `Dj`, `TF[0]`, `DHP[0]`, ainsi que `M.DHF[0]`, `DH[0]` et `mode` (ajouts) dans `cert_<out>_<graine>.npz`, soit 37 ko par graine et 10 nœuds de replanification.
  - Le jsonl est identique à A2P_P1 (611 feuilles) avec `dumpcert=1`. Le défaut est identique. [V : `I/tests/test_dumpcert_sortie.txt`]
  - Attention : en mode `scvx` (saut de δ̂), KM = 0 et il n'y a pas d'appel RTI. L'entrée enregistrée est alors celle d'avant le SCvx (`mode_j = 'scvx'` le signale).

## 1. Expérimentateur
| Affirmation | Verdict | Utilité | Objection principale |
|---|---|---|---|
| dmf existait ; défaut identique (611 feuilles) | P (mon code a bien `DMF`, l. 41 de `I/work3/mc_final_vert2.py` : V) | 3 | — |
| E1/E2 (sur-poussée −2 / −1 %, dmf=1) 30/30, −0,42 kg | P (le Reviewer l'a recalculé) | 4 | Comparé à A à δ = 0 : cela confond remède, δ et dmf (point du Reviewer, que je partage). Le témoin propre est A″ à δ = 0 sur 2060–2089. |
| « Poussée vraie > T_max sur 13–15 nœuds, ≤ +0,08 % » | P | 3 | Bien : le défaut « sur-poussée non plafonnée » est sans conséquence chiffrée. |
| E3 300 µg : 0/30, 30 crashs ; E4 100 µg : 19/30 | P (chiffres de `STATS_E.txt` relus : V) | 5 | Voir ci-dessous : test honnête du **matériel**, pas de **A″** ; il manque un témoin A sous e_u. |
| Seuil < 100 µg | P | 4 | Non résolu : aucun point entre 0 et 100 µg. |

**e_u : est-ce un test honnête de A″ ?** Pas tel quel.
1. Le prior du filtre vaut $s_b = 3\cdot10^{-4}$ m/s² ≈ 30,6 µg [V : `SB` l. 31 de `eu_tov.diff` ; 3e-4/9,80665e-6]. Le biais vrai e_u vaut donc 3,3 fois $s_b$ à 100 µg et 9,8 fois à 300 µg. Le filtre est mal spécifié, avec un NEES9 médian de 240–270 contre ≈ 9 attendus. Ce qu'on mesure est donc d'abord **l'échec de l'EKF hors de son prior**, et cet échec frappe aussi A, qui n'a pas de δ̂.
   - E3 : l'erreur de vitesse au nœud 8 atteint 0,9–1,2 m/s, avant que la borne de A″ n'agisse (nœuds 32–38). Cela désigne la navigation et non la borne.
   - h_min E3 − P1 = **+242 m** et ergols −10 kg : le véhicule arrive haut et lent au filet. Ce n'est pas le scénario de plongée par déficit de poussée.
2. En ordre de grandeur, 300 µg correspond à 2,94e-3 m/s², soit **1,6–1,8 % de l'accélération de poussée** (500 N / 2730–3000 kg) [V : calcul]. Un biais le long de la poussée est indiscernable de δ pour l'estimateur de δ̂ ; c'est l'angle mort connu de Green & Lindberg 2018.
   - Pourtant δ̂ final vaut 1,75 % pour δ = 2 % : l'erreur sur δ̂ n'est que de 0,25 %. Le biais est donc absorbé en partie par b̂ de l'EKF (l'observation de δ̂ utilise $a_{mes}-\hat b$, l. 75).
   - L'échec ne vient donc **pas** d'abord de δ̂ [P : inférence sur les chiffres de `STATS_E.txt`, non instrumentée].
3. Pour un test honnête de A″, il faut ajouter (a) un témoin A (dhat=0) à e_u = 100 µg et δ = 0, et (b) A″ avec un prior cohérent (`sb` ≈ e_u attendu, par ex. sb=1e-3). Sans (a), on ne peut pas imputer les 11 échecs de E4 à A″. Le chiffre de 100 µg est par ailleurs réaliste pour une centrale tactique [SUPPOSÉ : ordre de grandeur courant, non sourcé ici]. Le Reviewer juge e_u « cohérent avec s_b » : je ne suis pas d'accord, c'est précisément l'incohérence qui est testée.

## 2. Théoricien
| Affirmation | Verdict | Utilité | Objection |
|---|---|---|---|
| m_j sous A″ indépendant de δ à 1e-4 près ; 140 replanifications | P | 5 | 15 tirages sur 5 graines seulement. Le critère (d) de l'angle demandait ≥ 100 replanifications : c'est tenu (140), mais seulement 60 aux nœuds 28–38. `dumpcert=1` (livré) permet d'en faire 300 et plus sans hook. |
| Couverture 100 / 95 / 70 % aux nœuds 28–38 | P | 5 | À 2 %, la perte aux nœuds 36 et 38 concorde avec mon ablation : la borne min n'agit qu'aux nœuds 32–38 (β_j < δ̂) [V : `I/STATS_Q2.txt`, `I/MECANISME.txt`]. Cohérent. |
| Graine 2003 : ρ_36 < 0, proposer de geler δ̂ dès le nœud 32 | P | 3 | Le gel ne règle pas la cause (la référence viole la nouvelle borne). Le SCvx de replanification sur saut de δ̂ (dhs) le ferait mieux. Or Q2 montre qu'il ne coûte que −0,46 kg et ne change pas h_min. |
| Proposition M : « A′ AJOUTE δ à la réserve, A″ l'y inclut » | V (lecture de `plan_bound`, l. 52–60 de `I/work3/mc_final_vert2.py` : dhat=2 donne `tf*(1-d)`, dhat=3 donne `min(tf, 1-d)`) | 4 | — |
| Tailles du confirmatoire 230 / 388 / 531 ; puissance 0,58 / 0,82 | **V** : CP 90 % unilatéral inférieur 0,99004 / 0,99001 / 0,99001 ; $0{,}998^{270}=0{,}582$ ; P(≤ 1 \| 388) = 0,817 (scipy) | 5 | 0 échec sur 230 donne une puissance de 0,63 si le vrai taux est 99,8 %. Le choix de 390 et ≤ 1 échec est le bon. |
| Prévision E3 ≈ 29/30 | F (0/30) | — | Déclaré par lui. |
| dmf=2 (pire cas ergols) | P | 4 | dmf=2 n'existe pas dans MON code (`I/work4/`) : c'est à fusionner. Avec `dtab`, `dmf` reste global ; il faut un mode « signe de δ » par graine. |

## 3. Reviewer
| Affirmation | Verdict | Utilité | Objection |
|---|---|---|---|
| Piège THF/VERT figés à l'import (l. 41, 85) | **V** (l. 41 et 89 de `I/work3/mc_final_vert2.py`, au niveau module) | 5 | Patch `dtab` livré et testé (§0). |
| Plan v0 : strates par parité, blocs, ~16 s par tirage | P (le temps concorde avec mes mesures : 13–17 s par tirage sur 2 cœurs chargés, `I/progress.txt`) | 5 | Le CSV porte `z_eu`, que mon `dtab` ignore. À trancher : un e_u par graine sera-t-il au confirmatoire ? Si oui, le témoin A sous e_u (§1) devient obligatoire. |
| Recalcul indépendant de l'ablation, de E1–E4 et de gbt | P | 4 | — |
| Audit : timbres horaires de mes plans faux, CP bilatérale dans PLAN_Q1 | V | 3 | Je l'ai déclaré dans mon rapport. La bilatérale est un choix pré-écrit, sans incidence sur la conclusion (aucune discordance). |
| « Garder dhat=3 avec SCvx » | P, en accord | 4 | Q2 : le SCvx économise 0,46 kg [−0,77 ; −0,14] sans effet sur h_min. On le garde pour les ergols, pas pour la sûreté. |
| « Ne pas adopter C2 » | En accord, avec une nuance | 4 | C2 coûte +2,55 kg à 0,8 % ; sa règle a deux défauts (verrou, δ_pl < 0). Si on le garde comme option, il faut d'abord max(·, 0) et pas de mise à jour avant mesure. |
| Tech Brief NPO-42754 : re-résolvabilité déterministe pour toute incertitude bornée | P | 5 | C'est l'antériorité la plus forte contre P25 : P25 doit se présenter comme MESURÉE sous un δ estimé, et non garantie. |

## 4. Veille
| Papier | Verdict | Utilité | Objection |
|---|---|---|---|
| shen2026pfrep, biais 3σ 2,1 % | P (non relu) | 3 | Leur 2,1 % donne l'échelle de δ du confirmatoire ([−2 ; 2] %) : utile pour justifier les strates. |
| nakka2026csmpc, couverture marginale | P | 4 | Notre « couverture » est aussi marginale sur le prior de δ : il faut l'écrire. |
| arenasuribe2026pose | P | 5 | La formulation de nouveauté proposée (estimé multiplicatif dans la borne d'autorité) est précise et cohérente avec mon ablation : c'est la BORNE qui porte l'effet. |
| echigo2024dare → Carson & Açıkmeşe 2006 | P | 4 | Nouvelle antériorité inaccessible : priorité de lecture pour Aug, avec la thèse de Carson 2008. |
| « Arxiv 2610.xxxx / 2611.xxxx » | P | — | Je n'ai pas vérifié les identifiants (pas de réseau dans ce créneau). |

## 5. Synthèse pour Aug
1. Avant le confirmatoire, il faut deux bras de contrôle : un témoin A sous e_u, et un A″ avec un prior s_b cohérent. Sans eux, l'échec à e_u ≥ 100 µg n'est pas imputable à A″.
2. Il faut fusionner trois branches : `dtab` (Ingénieur), `eu_ug`/`tov` (Expérimentateur) et `dmf=2` (Théoricien/Expérimentateur). Un défaut identique sera à revérifier après la fusion.
3. `dumpcert=1` est disponible : le Théoricien peut calculer m_j sur tout bloc MC sans hook.
