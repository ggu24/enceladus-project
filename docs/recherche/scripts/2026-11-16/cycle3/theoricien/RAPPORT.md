# Cycle 3 (16 nov.), Théoricien : nominal P3 corrigé, V1+β* sur P3, mécanisme de la graine 109

**(1) Résumé.**
- Le nominal P3 du cycle 2 venait d'un Newton (`seq.target`) qui **n'a pas convergé** : 59 itérations (le maximum), périapse manqué de 1,64 km, $T$ décalé de 4 583 s. Ce n'est donc pas « une autre racine ». L'homotopie de `o9.py` redonne **6,417 m/s et 217,292 kg**, exactement la ligne du 13 nov.
- V1+β* sur P3, graines 40–79 ($n$ = 40) : 37/40 au critère (vrai) et 40/40 dans le repère carte ; $h_{\min}$ ≥ 19,4 m ; ergols max 230,8 kg, soit une **marge de 43,2 kg** (contre 8,9 kg au cycle 2) ; CP90 sur $P(h_{\min}<10)$ ≤ 0,072.
- En apparié avec V1 : $\nu_{36}>10^{-3}$ passe de **9 à 2** (7 discordants contre 0, p = 0,016) pour +1,31 kg [IC 95 % : +0,86 ; +1,75].
- Les 3 échecs (graines 42, 57, 62 ; `rh` vrai entre 107 et 141 m) viennent du biais de carte horizontal ($|b_h|$ de 83 à 132 m). Le guidage pose bien sur le site de la carte (`rh` carte entre 6 et 24 m).
- Graine 109 : la perte d'altitude vient d'une **erreur d'estimation de la vitesse verticale** (+0,15 à +0,21 m/s), créée quand le filtre passe du TRN biaisé à l'altimètre. Ce n'est pas une question de réserve de poussée. La borne 1-D ne la prédit pas : β* tient 2 fois la réserve que la borne exige, et le $h_{\min}$ reste à 5,9 m.

**(2) Affirmations.**
- A1. `seq.target` n'a pas convergé pour P3 : `dvn` = 28,699 m/s, `err_m` = 1641, `it` = 59, $T$ = 26 987 s ; l'homotopie donne 6,417 m/s, `err_m` = 4,5e-6, $T$ = 22 404,5 s [VÉRIFIÉ : `diag_target.txt`]. Le freinage SCvx a absorbé l'écart de 1,6 km (`feas` = True, 214,1 kg).
- A2. Nouveau nominal : désorbitation 5,301 kg + freinage 211,991 kg = 217,292 kg, `feas`, $\nu$ = 2,2e-11 [VÉRIFIÉ : `mk_nom.txt`, identique à `2026-11-13/cycle4/theoricien/scan_P3.jsonl` l. 2]. Gain de 20,4 kg sur le nominal du cycle 2 (237,7 kg).
- A3. β* s'applique tel quel à P3 : même grille (Nb = 40, replanifications 4…36 et 38) et même profil de poussée saturé sur les nœuds 9–39 que L2. Les nœuds 2 et 8 diffèrent (0,70/0,48 contre 0,95/0,13) [VÉRIFIÉ : `mk_nom.txt`]. Il n'est pas ré-optimisé pour P3 [SUPPOSÉ : quasi optimal].
- A4. Graine 109 : entre les nœuds 32 et 36, l'estimée verticale remonte de 42,1 m en 180 s, soit +0,234 m/s. Le filtre l'interprète comme une vitesse : $e_{v_z}$ = +0,206 m/s au nœud 36, +0,168 au 38, +0,149 à la porte (vrai qui descend plus vite que l'estimée). Le même accord se retrouve à chaque intervalle : +0,203 contre +0,260 entre 4 et 8, +0,139 contre +0,108 entre 28 et 32 [VÉRIFIÉ : `t2.txt`, traces `cycle1/reviewer/Z_map.jsonl` et `cycle2/reviewer/BS_L2.jsonl`].
  - Cause : le biais TRN vertical (−95,8 m) domine tant que $\sigma_{\text{alt}} = 1+0{,}01h$ dépasse $\sigma_{\text{TRN}} = \max(20, 0{,}005h)$, c'est-à-dire au-dessus de ≈ 1,9 km. Sous ce seuil, l'altimètre l'emporte.
  - Le filtre est incohérent, car le biais de carte n'est pas modélisé : $e_z/\sigma_z$ = −5,2 au nœud 32, NEES6 entre 135 et 194 sur les nœuds 28–39 (6 attendu).
  - Dérive non vue entre le nœud 38 et la porte : 0,168 × 90 s ≈ 15 m, cohérent avec $e_z$ = +6,9 m à la porte (vrai sous l'estimée).
- A5. La borne 1-D $\beta(h)=(1-1/N_0)\Delta h/h$ (nouveaux symboles : aucun) demande 0,71 % ($N_0$ = 1,47) ou 0,81 % ($N_0$ = 1,57) au nœud 32, et 0,14–0,16 % au nœud 36. β* tient 1,60 % et 0,81 %, V1 0,60 % et 0,30 %. Elle prédit donc que β* suffit, ce qui est réfuté : 5,3 → 5,9 m [VÉRIFIÉ : `t2.txt`]. Le signe est d'ailleurs inverse : l'estimée monte, le véhicule est plus haut qu'il ne le croit, et cela demande *moins* de poussée. Le $h_{\min}$ bas vient de $e_{v_z}$ [SUPPOSÉ : l'altitude planifiée à la porte n'est pas tracée].

**(3) Résultats** (`st_P3.txt`, graines 40–79, `orb="Halo P3 L1"`, porte molle br = 30 m, bv = 0,5 m/s, wg = 0,1, kp = 0, E_orb, biais de carte 40/60 m)

| | V1+β* | V1 |
|---|---|---|
| succès vrai + $h_{\min}$>10 m (Wilson 95 %) | 37/40 [0,801 ; 0,974] | 37/40 [0,801 ; 0,974] |
| succès carte + $h_{\min}$>10 m | 40/40 [0,912 ; 1] | 40/40 [0,912 ; 1] |
| ergols méd/p95/max (kg) ; marge à 274 kg | 222,29/226,09/230,83 ; 43,17 | 221,21/224,13/229,64 ; 44,36 |
| $h_{\min}$ min/méd (m) | 19,44/47,52 | 10,60/42,91 |
| $P(h_{\min}<10)$ : Wilson 95 % ; CP90 | 0/40 : [0 ; 0,088] ; [0 ; 0,072] | 0/40 : idem |
| $\nu_{36}>10^{-3}$ | 2/40 (41, 60) | 9/40 |
| `rh` vrai méd/max ; carte méd/max (m) | 54,2/140,7 ; 19,7/35,9 | 53,9/138,0 ; 20,0/41,5 |

Pour comparaison, l'ancien nominal (cycle 2, V1, graines 40–59) donnait 244,1 kg de médiane et 265,1 kg de max.

**(4) Échecs / limites.** Aucun échec RTI (Real-Time Iteration). Les 3 échecs sur `rh` vrai sont identiques entre V1 et β* et dus à la carte, pas au guidage. Avec 0/40, la borne CP90 reste à 0,072 ($1-0{,}05^{1/n}$). Il faut $n \ge 59$ tirages sans échec pour descendre sous 5 %, et $n \ge 299$ pour 1 %. La graine 109 n'a pas été rejouée (tâche sans MC), donc l'altitude planifiée à la porte reste inconnue.

**(5) Livrables** (ce dossier) : `mc_term_TR.py` (`nominal()` par homotopie, `homot=1`), `mc_ekf.py`, `bstar.json`, `run.sh`, `diag_target.py/.txt`, `mk_nom.py/.txt`, `nominal_Halo_P3_L1.pkl`, `BS_P3.jsonl`, `V1_P3.jsonl`, `st.py`, `st_P3.txt`, `t2.py/.txt`.

**(6) Questions pour Aug.**
- Q1. Le critère de précision doit-il se juger au site vrai (le biais de carte de 40 m par axe fait échouer 3 graines sur 40 sur le seul `rh`) ou dans le repère carte ?
- Q2. Pour la graine 109, faut-il modéliser le biais de carte dans l'EKF (états de biais TRN), ou ajouter une marge $k\sigma_{v_z}\,t_{\text{restant}}$ au plancher ?
- Q3. Faut-il corriger `seq.target` dans le package (homotopie ou test de convergence) ? Il échoue sans le signaler.
