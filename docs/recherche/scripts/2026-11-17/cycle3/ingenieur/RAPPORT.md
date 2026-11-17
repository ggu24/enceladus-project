# Rapport Ingénieur — nuit du 17 nov. 2026, cycle 3 (exécution)

Dossier : `$SCRATCH/cycle3/ingenieur/` ($SCRATCH = /tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad).
Sigles : MC (Monte-Carlo), SCvx (programmation convexe séquentielle), RTI (une itération convexe par replanification), EKF (filtre de Kalman étendu).

## (1) Résumé en 5 lignes
1. `mc_final_v4.py` livré à 04:58 (READY_V4) : poids de $\nu$ par intervalle selon la Prop. 6 (`nuwk=1`, `nuc=1.5`), dans le sous-problème ET dans le mérite Jnl du SCvx initial ; `einfo=1` (E36, E38) et `einfo=2` (E_j à toutes les replanifications).
2. Défaut identique à FINAL_L2 sur la graine 190 (0 champ différent). Sur 216 et 238, `nuwk=1` fait passer $\nu_{36}$ de 1,6e-3 à 3,4e-11 et de 1,4e-3 à 3,3e-10, avec E36 = faisable. Ergols +0,02 / −0,07 kg.
3. Témoin 190 : $\nu$ plus grand aux nœuds 16–24 avec `nuwk=1` (7,2e-3 contre 1,5e-3). E16, E20 et E24 sont **infaisables** : ce sont de vraies infaisabilités du $\mathcal P_j$ linéarisé, pas l'artefact de la Prop. 6. Critère carte inchangé.
4. Loi P63 (`mc_p63.py`) : la loi est codée, et elle est vérifiée égale à l'Eq. 7 de Klumpp. **Elle ne pose pas le nominal** (voir le statut final en §3.2). **READY_P63 non écrit.** Avec la règle de t_go imposée (module demandé = disponible) et une poussée fixe (T/W ≈ 1,5), la loi arrive trop vite sur la cible (25 à 55 m/s), faute de marge de module.
5. Avec la cubique en jerk de Klumpp (Eq. 12) et un tir 1-D sur l'allumage, la fenêtre se resserre à 235–250 s. À 235 s, la loi arrive au-dessus du site à 428 m et 1,5 m/s, puis épuise ses ergols en vol stationnaire. À 238 s, elle arrive à 7 m/s (211,6 kg). Pas encore de pose. 236 et 237 s tournent en arrière-plan.

## (2) Affirmations
1. [VÉRIFIÉ : `cmp_ident.py REF_190.jsonl ID_190.jsonl` → `ident.txt`] `mc_final_v4.py` (nuwk=0, sans einfo) reproduit FINAL_L2.jsonl graine 190 (cycle 1 de l'Expérimentateur) : 0 champ différent, trace identique (10 replanifications).
2. [VÉRIFIÉ : `NUWK_smoke.jsonl` vs `EINFO_base.jsonl`] nuwk=1 : $\nu_{36}$ 1,59e-3 → 3,4e-11 (216), 1,40e-3 → 3,3e-10 (238). E36 = E38 = faisable dans les deux configurations. Ergols 223,993 → 224,014 kg et 221,216 → 221,147 kg. h_min 58,71 → 58,84 m et 50,57 → 50,56 m. rh_map 20,1 et 26,2 m, inchangés.
3. [VÉRIFIÉ : `NUWK_E2_190.jsonl`] Graine 190 avec nuwk=1 : $\nu_{\max}$ = 7,2e-3 au nœud 20 (1,5e-3 sans nuwk). E4–E12 faisables, **E16, E20, E24 infaisables**, E28–E38 faisables. La trajectoire est identique avec einfo=2 et einfo=1 (ergols 221,144 kg dans les deux cas), donc l'indicateur ne modifie pas le calcul.
4. [SUPPOSÉ] Le déplacement de $\nu$ vers des intervalles plus tardifs (moins pondérés) explique la hausse de $\nu_{\max}$ à 190. Conséquence : avec nuwk=1, $\nu_{\max}$ global n'est plus un indicateur. Il faut lire `nu_j[36]` et `E36`.
5. [VÉRIFIÉ : `check_klumpp_eq7.txt`, écart 3e-15] Le $c_0$ de la quadratique `quad_coef` (accélération totale qui atteint $(r_T,v_T,a_T)$ en $\tau$) est égal à l'Eq. 7 de Klumpp avec $T=-\tau$ : $A_{CG}=12(R_{TG}-R_G)/T^2+6(V_{TG}+V_G)/T+A_{TG}$. La formule vient de NOTES_P63.md §2 (Veille : citation OCR et dérivation).
6. [VÉRIFIÉ : NOTES_P63.md §3] Chez Apollo, le t_go vient de la cubique en jerk (Eq. 12), et non de la règle « module demandé = disponible ». La règle de la tâche est donc un écart à Klumpp, et elle est implémentée comme telle (`p63tgo=mod`). `p63tgo=jerk` implémente l'Eq. 12.
7. [VÉRIFIÉ : `P63c_*`, `P63e_*`, `P63g_*`, `P63h_*`, `P63n_*`] Avec `p63tgo=mod`, aucune des configurations testées sur le nominal sans bruit ne pose. La meilleure (high gate 1000 m / 1000 m en amont / 5 et 10 m/s, allumage +250 s, bascule à 150 s) passe à 109 m de la porte à 54 m/s, puis s'écrase. Ergols 175 kg.
8. [VÉRIFIÉ : traces `P63g_H2200.jsonl`] Mécanisme de l'échec : en phase 1, le véhicule est presque arrêté à 8 km du site (9 m/s), puis il **accélère** vers la cible (jusqu'à 47 m/s). La racine « demandé = disponible » choisit un t_go court, et le profil quadratique demande ensuite plus que la poussée disponible au freinage final. Sans marge de module, le retard ne se rattrape pas.
9. [VÉRIFIÉ : `P63h_*`] Une marge $\kappa<1$, avec l'excès de module « gaspillé » en travers (signe alterné), est pire : brûlages plus courts, écart à la porte de 0,8 à 17 km.
10. [VÉRIFIÉ : `P63k_jz3e-5.jsonl`, `P63k_jz1e-4.jsonl`] Avec la cubique en jerk en phases 1 et 2 ($J_{TGZ}$ = 3e-5 ou 1e-4 m/s³, allumage +250 s), le véhicule passe à 188–197 m de la porte à 25–27 m/s. Contact à 19 m/s, **sans passage sous la surface pendant le freinage** (h_min 18 et 114 m). Ergols 185–187 kg.
11. [SUPPOSÉ] Les 185 kg de la loi à poussée fixe (contre 216,8 kg pour le convexe) ne contredisent pas l'optimalité. Le convexe a un horizon fixe (TB = 1800 s, `mc_term_TR.py`), la loi P63 non, et la loi ne freine pas jusqu'au bout (environ 25 m/s restants ≈ 19 kg). À ne pas citer avant une pose.
12. [SUPPOSÉ] Choix non sourcés : cibles de high gate, bascule de phase sur le t_go, `a_T` de la porte = 0, gel des coefficients sous 8 s, pas de guidage 2 s, direction amont = vitesse horizontale nominale à l'allumage, gravité du modèle gelée à l'état estimé (Coriolis compris).

## (3) Résultats (pertinence Encelade 1–5)
### 3.1 v4 / Prop. 6 (pertinence 5)
| graine | config | $\nu_{36}$ | E36 | E38 | ergols (kg) | h_min (m) | rh carte (m) |
|---|---|---|---|---|---|---|---|
| 216 | v3 (einfo) | 1,6e-3 | faisable | faisable | 223,993 | 58,71 | 20,08 |
| 216 | nuwk=1 | 3,4e-11 | faisable | faisable | 224,014 | 58,84 | 20,06 |
| 238 | v3 | 1,4e-3 | faisable | faisable | 221,216 | 50,57 | 26,29 |
| 238 | nuwk=1 | 3,3e-10 | faisable | faisable | 221,147 | 50,56 | 26,17 |
| 190 | v3 | 2,0e-10 | faisable | faisable | 221,054 | 42,51 | 24,69 |
| 190 | nuwk=1 | 2,0e-10 ($\nu_{20}$ = 7,2e-3, E16/20/24 infaisables) | faisable | faisable | 221,144 | 42,46 | 24,59 |

Remarque : 216 et 238 sont exactement le cas visé par la Prop. 6 ($\nu_{36}$ élevé avec E36 faisable, donc un artefact). Le correctif le supprime.

### 3.2 P63 (pertinence 4 : référence classique demandée par le Reviewer)
Nominal sans bruit (p63nav=perfect, p63disp=0), graine 0. Optimum convexe : 216,8 kg.

| t_go | config | résultat | écart porte | ergols |
|---|---|---|---|---|
| mod, racine max | HG 500/0/5/0, allumage 0–600 s | crash ou ergols épuisés | 2,4–169 km | 69–274 kg |
| mod, racine min | allumage 0–300 s | crash à 37–58 km du site | — | 78–274 kg |
| mod, max/min | HE 1000/1000/5/10, bascule 150 s, allumage 250 s | crash | 109 m, 54 m/s | 175 kg |
| mod | H2 2000/4000/10/20, bascule 150 s, allumage 200 s | crash | 110 m, 50 m/s | 260 kg |
| jerk 3e-5 | HE, bascule 150 s, allumage 250 s | contact à 19 m/s | 188 m, 25 m/s | 187 kg |
| jerk 1e-4 | idem | contact à 19 m/s | 197 m, 27 m/s | 185 kg |
| jerk 3e-5, bascule 300 s | HE (`P63m_1`) | contact à 21 m/s | 213 m, 27 m/s | 188 kg |
| jerk 3e-5 | HG 1500/500/3/3, bascule 150 et 300 s (`P63m_2/3`) | contact à 31–32 m/s | 540–652 m, 33–34 m/s | 191 kg |
| jerk (ph. 1) + mod (ph. 2) | HE, HG 1500/500 (`P63n_1/2`) | crash | 152 m / 2,5 km | 181–205 kg |
| jerk + manette vers le bas en ph. 2 (variante non conforme, `p63thr2=1`, $\kappa$ = 0,8 et 0,6) | `P63t_1/2.jsonl` | crash | 113–170 m, 42–45 m/s | 172–179 kg |
| **tir 1-D sur l'allumage**, jerk 3e-5, HE, bascule 150 s | allumage 150 / 200 / 220 / **235** / 250 s (`P63u_*`, `P63k_jz3e-5`) | 150–220 : freinage excessif, reste haut, ergols épuisés ; **235 : au-dessus du site (rh carte 47 m) à 428 m, 1,5 m/s, puis ergols épuisés** (vol stationnaire à poussée fixe > poids) ; 250 : arrive à 25 m/s | 0,7–17 km / 188 m | 274 (épuisé) / 187 kg |

Tir 1-D affiné (`P63u_238/240/242/246.jsonl`) :

| allumage (s) | écart à la porte | ergols | issue |
|---|---|---|---|
| 238 | 150 m, 6,9 m/s | 211,6 kg | crash |
| 240 | 180 m, 11,3 m/s | 204,3 kg | crash |
| 242 | 171 m, 14,6 m/s | 199,5 kg | crash |
| 246 | 163 m, 20,1 m/s | 192,6 kg | crash |

La vitesse à la porte décroît de façon monotone quand l'allumage avance. Entre 235 s (stationnaire puis ergols épuisés) et 238 s (7 m/s), une pose est plausible. 236 et 237 s tournent en arrière-plan : `P63u_236.jsonl` et `P63u_237.jsonl`, à lire avec `python showp.py log_p63u_236.txt`. Les ergols d'une pose y seraient d'environ 212–230 kg, soit 216,8 kg +0 à +6 % [SUPPOSÉ : extrapolation]. Une sensibilité d'environ 15 s sur l'allumage pour passer de « stationnaire à 430 m » à « 25 m/s à la porte » laisse prévoir une loi très peu robuste aux dispersions du MC (1,5 km et 1,5 m/s à l'allumage, scénario B) [SUPPOSÉ : non testé sur graines].

Les graines d'exploration 900–909 n'ont **pas** été lancées, faute d'une loi qui pose le nominal. `P63_CONFIG.txt` n'est pas figé.

## (4) Ce qui n'a pas marché et pourquoi
- La règle « t_go tel que module demandé = disponible » n'est pas viable avec une poussée strictement fixe et un T/W ≈ 1,5 (affirmations 7–9). Elle n'a aucune marge d'autorité. Apollo garde cette marge par le ciblage hors ligne : poussée ramenée à 57 % pendant les 2 dernières minutes (NOTES_P63 §4–5). C'est incompatible avec « seule la direction est commandée », sauf à gaspiller en travers, ce qui a échoué ici.
- La géométrie complique encore le problème. L'allumage nominal a lieu à environ 203 km en amont, soit environ 46° d'arc sur Encelade ($R$ ≈ 252 km), contre 16° chez Apollo. Le repère plan du site s'écarte beaucoup de la verticale locale, et la racine minimale plonge sous la surface à 40–60 km du site.
- Le temps CPU (nice 19 sous les 2 flux de l'Expérimentateur, environ 3 à 4 min par tirage nominal) a limité le réglage à environ 6 tours.
- Pistes, par ordre de priorité :
  1. Cubique en jerk de Klumpp + ciblage de $J_{TGZ}$ par l'Eq. 22.5 ($K_J F\dot m/m^2$).
  2. Autoriser la manette **vers le bas seulement** sous $(1-\beta)T_{\max}$ en phase 2 (proposition 7 bis de la Veille). C'est loyal vis-à-vis de la réserve, mais cela s'écarte de « module fixe ».
  3. Bascule de phase sur un critère d'état (distance au high gate) plutôt que sur le t_go.

## (5) Livrables (tous dans $SCRATCH/cycle3/ingenieur/)
- `mc_final_v4.py`, `mc_term_TR.py` (avec `nu_weights`, `sub(..., nonu=)`), `seq.py`, `bstar.json`, nominaux `.pkl` ; `SHA_V4.txt` ; **`READY_V4`** (commande de la configuration finale corrigée).
- Sorties : `ID_190.jsonl`, `REF_190.jsonl`, `ident.txt`, `EINFO_base.jsonl`, `NUWK_smoke.jsonl`, `NUWK_E2_190.jsonl`, `show.py`.
- `mc_p63.py` (guid=p63 ; options p63tgo=mod|jerk, p63tgo2, p63jz, p63root(2), p63kap, p63h/d/vz/vh/az/sw/frz/dt/ign, p63nav, p63disp) ; `check_klumpp_eq7.txt` ; sorties `P63*.jsonl`, `log_p63*.txt`, `showp.py`.
- `CMD_P63.txt` : commande de la meilleure piste P63. Deux tirs supplémentaires (allumage 242 et 246 s) tournent en arrière-plan : `P63u_242.jsonl` et `P63u_246.jsonl` (lire avec `python showp.py log_p63u_242.txt`).
- Patchs au format `git diff` vers `docs/recherche/scripts/2026-11-17/cycle3/ingenieur/` : `repo_patch/ajout_cycle3_ingenieur.diff` (nouveaux fichiers, `git apply --check` OK), `repo_patch/delta_v3_v4.diff` et `repo_patch/delta_mc_term_TR.diff` (écarts lisibles par rapport à `cycle2/ingenieur/nuw/`).

## (6) Papiers inaccessibles
- Aucun lu directement par moi. Klumpp 1971/1974 a été lu par la Veille (WebFetch, lecture partielle, OCR) : NOTES_P63.md. Le registre (`klumpp1971`, LITTERATURE.md l. 111) pointe vers le mauvais rapport NTRS (constat de la Veille).

## (7) Questions pour Aug
1. Pour la référence classique : la contrainte « module de poussée strictement fixe » est-elle obligatoire ? Apollo modulait la poussée dans sa phase finale (57 %). Autoriser une manette vers le bas sous $(1-\beta)T_{\max}$ rendrait la comparaison plus loyale envers la loi classique.
2. Le convexe a un horizon fixe de 1800 s. Une loi à poussée fixe pourrait consommer moins (affirmation 11, [SUPPOSÉ]). Faut-il comparer aussi au convexe à $t_f$ libre (ou balayé) ?
3. nuwk=1 doit-il entrer dans la configuration « papier » ? Il supprime l'artefact $\nu_{36}$ sans coût mesurable, mais il déplace $\nu$ vers les nœuds 16–24 quand $\mathcal P_j$ est vraiment infaisable (graine 190).
