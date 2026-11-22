# Audit du pré-enregistrement du confirmatoire v3 (A‴) — Reviewer, 22 nov. 2026, cycle 1 (02:21–02:30 Paris)

Fait pendant le run (lancé à 02:18:53), **sans ouvrir** `CONF3_*.jsonl`, `progress.txt` ni les logs de `run_v3/` (seuls des `sha256sum` sur des fichiers de code et de table nommés un par un y ont été faits). Aucune simulation lancée. Sigles : CP (Clopper–Pearson), IC (intervalle de confiance).

## 1. Rejeu du défaut (écart E1 de l'amendement) : refait, IDENTIQUE

Script propre `cmp_rejeu.py` (aplatit récursivement chaque enregistrement, égalité exacte de chaque feuille, exclut `cpu` et `t_replan_med_s` à tout niveau). Sortie : `cmp_rejeu_out.txt`.

| Rejeu (`chk/`) | Référence | Feuilles comparées | Différences | Issue de la graine |
|---|---|---|---|---|
| `CHK_P4_2000` (A, δ = 0) | `2026-11-19/cycle3/ingenieur/work/A2P_P4.jsonl` | 517 | 0 | succès |
| `CHK_P1_2000` (A″, δ = 2 %) | `…/A2P_P1.jsonl` | 612 | 0 | succès |
| `CHK_L2_1129` (A″, options v2b) | `2026-11-21/confirmatoire/res_L2A/CONF_L2.jsonl` | 622 | 0 | échec (vz, vh, rh) reproduit |
| `CHK_P3_1500` (A″, P3) | `2026-11-21/confirmatoire/res_all/CONF_P3.jsonl` | 626 | 0 | échec (rh) reproduit |

Mes comptes dépassent ceux de l'amendement d'une feuille pour la graine 2000 (517 contre 516 ; 612 contre 611) : je compte `why: []` (liste vide) comme une feuille, `chk_fields.py` non ; 1129 et 1500 ont un `why` non vide et les comptes coïncident (622, 626). **E1 levé** [VÉRIFIÉ : `cmp_rejeu.py`]. **E2 (nominaux re-sérialisés) acceptable** : les rejeux L2 et P3 reproduisent feuille à feuille des tirages faits avec les anciens nominaux [VÉRIFIÉ : même sortie].

## 2. Hachages, graines, options

- Les 12 sha de `SHA_v3.txt` sont exacts pour les fichiers du dépôt (table, 4 scripts, amendement, plan `b6c4f31b…`) et pour les copies de `run_v3/` (code ×4, `bstar.json`, table, nominaux ×2, scripts ×4) [VÉRIFIÉ : `sha256sum`]. Les 4 fichiers de code = `SHA_PILOTE.txt` du pilote [VÉRIFIÉ].
- `gen_table_v3.py` relancé dans mon dossier : `DELTAS_v3.csv` **identique octet par octet** (`cmp`), sha `2bc3c7b5…` ; diff contre `gen_table_v2.py` = graine `SeedSequence(20261124)`, nom de fichier, débuts 3100/3500 (4 lignes) ; comptes L2 390 (D 146, B 244, N 98), P3 230 (D 86, B 144, N 57), δ ∈ [−1,990 ; +1,998] % [VÉRIFIÉ : script].
- Balayage : 467 jsonl du dépôt, aucune graine 3100–3729 [VÉRIFIÉ : script].
- `run_confirmatoire_v3.sh` contre `run_confirmatoire_v2b.sh` (diff) : C inchangé (`htrn=30` compris) ; F inchangé sauf la table ; A2 = `dhat=3 dhf=rls gb=1 hsub=1` ; `nurel=1e-3` sur L2 et P3 seulement, pas sur le bras A″ ; boucles `seq 3100 10 3480` (390), `seq 3100 10 3290` (200), `seq 3500 10 3720` (230) ; arrêt sur ERREUR et contrôle « +10 lignes » conservés ; ajout `STOP_L2` sur le seul processus 1 ; ni `bframe`, ni `eu_ug`, ni `diag` [VÉRIFIÉ : diff, grep]. Le code lit `nurel` avec défaut 0 (`mc_final_vert2.py` l. 407) et n'écrit le champ `nurel` que s'il est > 0 (l. 498) [VÉRIFIÉ : lecture]. **Conforme au plan v3 §1–2.**
- `futilite3.py` = `futilite.py` du 21 avec plages et nom (diff de 4 lignes) ; seuil $k_f\ge3$ sur 3100–3199 [VÉRIFIÉ : diff].

## 3. Tests sur données factices (pilote réétiqueté, dans `fake1/` et `fake2/`)

`mkfake.py` : `PIL_N` → `CONF3_L2` (3100–3159) et `CONF3_P3` (3500–3559), `PIL_0` → `CONF3_A2` (3100–3159), table factice avec les δ du pilote. `fake2` ajoute : un échec ($h_{\min}$ = 5 m, 3105), une exception (3110), un filet (3120), un doublon (3101), une ligne illisible, un trou P3 (3530).

- `fake1` : les trois scripts (`stats_conf3.py`, `chk_conf3.py`, mon `recalc_v3_rev.py`) donnent A‴ 60/60, 0 filet ; A″ 59/60 (échec 3107, filet au nœud 38), 7 filets ; McNemar p = 0,5 ; `nurel` déclenché sur 20/60 graines, 22 libérations (identique à l'amendement) ; ergols A‴ − A″ = +0,03 kg sur les paires sans filet, −1,73 kg sur toutes les paires avec contact [VÉRIFIÉ : `fake1/out_stats.txt`, `out_chk.txt`, sortie de `recalc_v3_rev.py`].
- `fake2` : les trois scripts trouvent 2 échecs (3105, 3110), le doublon, la ligne illisible, P3 contigu n = 30 ; $k_f$ = 2 (pas d'arrêt) ; McNemar p = 0,875 ; Newcombe −0,017 [−0,081 ; +0,043] (stats et chk concordent) [VÉRIFIÉ : mêmes fichiers].
- `futilite3.py` : $k_f$ = 0 (fake1), 2 (fake2) [VÉRIFIÉ].

## 4. Écarts (gravité pour la lecture du résultat)

| # | Écart | Gravité | Effet / parade |
|---|---|---|---|
| R1 | **Libellés hérités** dans `stats_conf3.py` l. 84, 88, 90 (« échecs A'' / échecs A », « ergols A'' − A ») et `chk_conf3.py` l. 180–191 (« A'' seul / A seul ») : ils se lisent A‴ / A″ | **moyenne** (risque d'inverser H2′ en recopiant) | aucun calcul faux ; règle 3 du gabarit ; ne pas modifier les scripts hachés |
| R2 | **$H_{\text{stop}}$ non appliqué par les scripts** : `stats_conf3.py` et `chk_conf3.py` prennent tous les tirages contigus présents au moment de l'analyse ; le run ne s'arrête pas seul à 06:35 | moyenne si le run déborde, nulle sinon (fin prévue 04:30–05:15) | `recalc_v3_rev.py hstop=06:35:00 prog=progress.txt` coupe aux blocs finis à 06:35 ; ou copier les jsonl à 06:35 |
| R3 | `stats_conf3.py` l. 75–76 : si n < 390 (ou < 230), écrit « n incomplet » au lieu d'appliquer la règle CP sur n contigus (plan §3, règle v2c C1) ; `chk_conf3.py` l'applique | faible (seulement si troncature) | décider avec `chk_conf3.py` / `recalc_v3_rev.py` (seuils : $k_f$ = 0 et n ≥ 230, ou $k_f$ = 1 et n ≥ 388) |
| R4 | Doublons : `stats_conf3.py` l. 21 garde le **dernier**, `chk_conf3.py` l. 102 le **premier** (plan : aucun tirage refait ⇒ le premier) | faible (le contrôle « +10 lignes » rend un doublon improbable) | prendre `chk_conf3.py` |
| R5 | Co-critère (j) de `stats_conf3.py` restreint aux paires **sans filet** ; le plan ne le précise pas | faible, justifiée : sur une paire à filet, $h_{\min}$ ≈ 380 m (hauteur du filet), la différence vaut −350 m sur le pilote | déclaré dans le gabarit ; `recalc_v3_rev.py` imprime les deux |
| R6 | `chk_conf3.py --selftest` **cassé** (cherche `DELTAS_v3.csv` dans un dossier où il écrit `DELTAS_v2.csv`) et crée des dossiers `chkconf_*` **dans le dépôt** (l. 205, 227) | faible (hors run) | ne pas lancer `--selftest` dans le dépôt ; le dossier créé par mon essai a été supprimé (`git status` propre) |
| R7 | Futilité : au comptage « L2 3190 fin », le bloc 3200–3209 est déjà lancé ; `STOP_L2` n'agit qu'avant 3210 | faible | n = 110 rapporté, décision inchangée (borne 94,0 % à $k_f$ = 3) ; écrit dans le gabarit §1 |
| R8 | `chk_conf3.py` ne calcule pas (j) (`nurel`) : pas de second calcul indépendant de (j) | faible | `recalc_v3_rev.py` le fait |
| R9 | `chk_conf3.py` passe le bras apparié en `a2=True` (lignes (f), (g)) : un peu plus qu'un diff « plages/noms » | nulle (A″ a bien $\hat\delta$) | — |
| R10 | Le rejeu ne couvre que le défaut (sans `nurel`) ; le bras `nurel` n'est couvert que par l'identité de sha avec le code du pilote | faible | [SUPPOSÉ] suffisant : code identique octet par octet |
| R11 | Les lignes « ergols … (contact des deux) » des deux scripts incluent les paires à filet, dont ergols et $h_{\min}$ sont relevés au déclenchement du filet (journal du 21, l. 273) : artefact (pilote : −1,73 kg toutes paires contre +0,03 kg sans filet) | faible (lecture) | citer seulement les paires sans filet (`stats_conf3.py` (j), `recalc_v3_rev.py`) |

**Verdict** : pré-enregistrement **conforme** au plan v3 (graines, options, table, futilité, $H_{\text{stop}}$ déclaré) ; aucun écart ne change une décision si le run finit avant 06:35 et si la lecture suit R1. Les écarts R2–R4 ne mordent qu'en cas de troncature ou d'intervention manuelle.
