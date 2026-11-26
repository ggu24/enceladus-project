## Reproductibilité

*État vérifié le 26 nov. 2026 vers 02:20 (Paris), sur le commit `c017698` de la branche `claude/recherche-quotidienne`, sans modifier le repo. Scripts, sorties et tableau complet : `scratchpad/cycle1/ingenieur/` du 26 (fichiers `verif_sha.py`, `raffine_sha.py`, `TABLE_SHA.md`, `rejoue_C2.sh`, `rejoue_C3.sh`, `code_papier/`).*

### 1. Empreintes SHA-256 des plans, gabarits, tables de graines et codes

Nous avons vérifié les 123 fichiers d'empreintes (`SHA*`, `*.sha256`) de `docs/recherche/scripts/2026-11-1*/` et `2026-11-2*/`, soit 659 lignes de hachage. Chaque chemin est résolu dans cet ordre : relatif au fichier SHA, relatif à la racine du repo, puis par nom de fichier ailleurs dans `scripts/` avec le même hachage. Ce dernier cas concerne surtout les chemins absolus `/tmp/...` des sessions d'origine. Une non-concordance est ensuite reclassée de deux façons. Si une autre ligne du même fichier SHA pour le même nom concorde, c'est une version antérieure. Si un préfixe du fichier, coupé en fin de ligne, a le hachage attendu, c'est un amendement daté ajouté en bas du fichier.

| statut | lignes | sens |
|---|---|---|
| OK | 470 | concorde au chemin déclaré |
| OK_RELOC | 91 | chemin déclaré absent (souvent `/tmp/...`), même fichier ailleurs dans `scripts/` |
| OK_PREFIXE | 11 | le début du fichier est l'original haché ; des amendements datés suivent (PREREG du 17–18, PLAN_PREPILOTE, jsonl encore en cours d'écriture au hachage) |
| VERSION_ANTERIEURE | 24 | le fichier SHA garde l'historique des versions ; la dernière concorde |
| ABSENT | 57 | 31 nominaux `.pkl` (jamais versionnés), 10 figures `.png`, 4 fichiers `/tmp` perdus, 12 variantes de code instrumentées non commitées |
| **ÉCHEC** | **6** | aucun sur le chemin confirmatoire (voir ci-dessous) |

**Campagnes confirmatoires.** Aucun ÉCHEC dans les fichiers SHA de C0–C3. Les seuls ABSENT sont les nominaux `.pkl`.

| campagne | fichiers SHA (sous `scripts/`) | résultat |
|---|---|---|
| C0 (A, 17–18 nov.) | `2026-11-17/cycle1/experimentateur/SHA256_0300.txt` ; `2026-11-17/cycle3/{experimentateur,ingenieur}/…SHA_V4.txt` ; `2026-11-17/cycle3/experimentateur/SHA_PREREG3.txt` ; `2026-11-18/cycle1/experimentateur/{SHA_PREREG,SHA_PREREG_A2,SHA_0303,K/SHA_K}.txt` | code OK ; PREREG3 OK_PREFIXE (5 735/8 669 o) ; PREREG du 18 OK_PREFIXE (4 020 et 7 787/8 155 o) ; `.pkl` ABSENT. Le plan principal 190–419 n'a pas de SHA (cf. `STATUT_PREREG_C0.md`). |
| C1 (A″, 21 nov.) | `2026-11-20/cycle1/reviewer/SHA_PLAN_v0.txt` ; `2026-11-20/cycle2/reviewer/SHA_PLAN_v2.txt` ; `2026-11-21/confirmatoire/{SHA_PLAN_v2,SHA_v2b,SHA_v2c,SHA_chk_conf}.txt`, `res_L2A/SHA_L2A.txt`, `res_all/SHA_ALL.txt` | tout OK / OK_RELOC (5 VERSION_ANTERIEURE du plan v0) ; `.pkl` ABSENT |
| C2 (A‴, 22 nov.) | `2026-11-21/cycle4/{pilote/SHA_PILOTE,reviewer/SHA_REVIEWER_C4}.txt` ; `2026-11-22/cycle1/reviewer/SHA_GABARIT_v3.txt` ; `2026-11-22/confirmatoire/{SHA_v3,SHA_GABARIT_v3,res/SHA_RES}.txt` | tout OK / OK_RELOC ; `.pkl` ABSENT |
| C3 (pilote fbv, 23 nov.) | `2026-11-23/cycle1/reviewer/SHA_PLAN_FILET_24.txt` ; `2026-11-23/cycle2/reviewer/{SHA_GABARIT_FBV,SHA_AMENDEMENT_FBV_v1,SHA_REVIEWER_C2}.txt` ; `2026-11-23/cycle2/ingenieur/{SHA_CODE,SHA_PREALABLES,SHA_LIVRABLES_t0}.txt` ; `2026-11-23/cycle2/{experimentateur,theoricien}/PREVISIONS_PILOTE_FBV.sha256`, `experimentateur/SHA_EXPE_C2.txt` ; `2026-11-23/cycle3/SHA_RESULTATS_PILOTE.txt` | tout OK / OK_RELOC ; `.pkl` ABSENT. `SHA_RESULTATS_PILOTE.txt` pointe vers `ingenieur/code/` alors que les jsonl sont dans `../cycle2/ingenieur/code/`. |

Les 6 ÉCHEC, tous hors du chemin confirmatoire :
- `2026-11-21/cycle2/reviewer/SHA_AMENDEMENT_EXPLO.txt` : `run_verif.sh`, `ana_verif.py` (vérification exploratoire) ;
- `2026-11-21/cycle2/reviewer/SHA_REVIEWER_C2.txt` : `REGLES_SUITE_ET_PREVISIONS.md`, `RESULTATS_ABSTRACT_v1_8_REMPLI.md` ;
- `2026-11-23/cycle2/theoricien/LEMME_FILET.sha256` : `LEMME_FILET.md` (une v2 existe et concorde) ;
- `2026-11-24/cycle1/experimentateur/SHA256_experimentateur.txt` : `figs/fig_F2_chain.py`.

### 2. Code du papier et rejeu d'une graine

**Code du papier** = `scripts/2026-11-21/cycle4/pilote/code/` (`mc_final_vert2.py` 9c33d166…, `mc_term_TR.py` a3841b39…, `seq.py` e3928d65…, `bstar.json` 2aaabc61…) + `scripts/2026-11-23/cycle3/ingenieur/PATCH_code_papier_v4.diff` (`patch -p1`, s'applique sans décalage).

Hachages obtenus : `mc_final_vert2.py` 61d55f2b…, `mc_term_TR.py` ab0b9b19…. Ce sont ceux annoncés en tête du patch et ceux de `2026-11-23/cycle3/ingenieur/applytest/`. Le `mc_final_vert2.py` de C3 (`2026-11-23/cycle2/ingenieur/code/`) est déjà la version patchée. Son `mc_term_TR.py` ne l'est pas : la partie `mc_term_TR` du patch v4 est postérieure à C3.

**Commande unique : une graine L2 de C2 (A‴).** Depuis la racine du repo installé (`pip install -e .`), avec `W` = dossier du code du papier et `S=docs/recherche/scripts` :

```sh
nice -n 10 python $W/mc_final_vert2.py scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60 orb="NRHO L2" beta=0.02995 bprof=$W/bstar.json ebias=1 fb38=5 dmf=1 tov=1 dtab=$S/2026-11-22/confirmatoire/DELTAS_v3.csv sb=9.80665e-4 dhat=3 dhf=rls gb=1 hsub=1 nurel=1e-3 i0=3100 n=1 out=REJEU_C2_3100.jsonl
```

Les arguments sont ceux de la fonction `p1` de `2026-11-22/confirmatoire/run_confirmatoire_v3.sh`, avec `n=1`. La sortie est écrite dans `$W/` ; le nominal `nominal_NRHO_L2.pkl` est recalculé au premier appel s'il manque.

Pour C3 (bras A″ + filet fbv), on remplace `dtab=` par `$S/2026-11-23/cycle2/ingenieur/code/DELTAS_fbv.csv`, on retire `nurel=1e-3` et on ajoute `fbv=1 fbvk=1.5 fbv0=1.0 fbvh=20 ids=<graine>` (fonction `one` de `2026-11-23/cycle2/ingenieur/run_fbv_bras.sh`).

**Tolérance déclarée** (`2026-11-23/cycle2/ingenieur/cmp_id.py`) : égalité exacte de toutes les feuilles du JSON, sauf les champs de temps `cpu` et `t_replan_med_s`.

| graine (campagne) | fichier publié | feuilles comparées | différences | octets hors `cpu`/`t_replan_med_s` | temps CPU |
|---|---|---|---|---|---|
| 3100, L2 A‴ (C2) | `2026-11-22/confirmatoire/res/CONF3_L2.jsonl` | 651 | **0** | identiques (8 142 o) | 66 s, nominal compris |
| 5006, filet + fbv (C3) | `2026-11-23/cycle2/ingenieur/code/FBV_V_q1.jsonl` | 14 413 (dont `fbtrace`, 764 pas) | **0** | identiques (108 870 o) | 32 s |
| 1100, L2 A″ (C1) | `2026-11-21/confirmatoire/res_L2A/CONF_L2.jsonl` | 645 | **0** | — | ≈ 40 s |
| 3500, P3 A‴ (C2) | `2026-11-22/confirmatoire/res/CONF3_P3.jsonl` | 653 | **0** | — | ≈ 85 s, nominal P3 compris |

Le code du papier rejoue donc exactement, aux temps de calcul près, une graine de C1, de C2 (L2 et P3) et de C3, sans le noyau SPICE `de430.bsp` (absent ici). Il couvre ainsi les trois campagnes A″/A‴/fbv : le patch v4 ne change pas le comportement par défaut. Nous avons aussi relancé `stats_conf3.py` sur les jsonl publiés de C2 : la sortie est identique, octet pour octet, à `res/STATS_conf3.txt` (390/390, CP90 unilatérale 99,41 %).

Réserves :
- **Les nominaux régénérés n'ont pas le hachage enregistré.** Pour `nominal_NRHO_L2.pkl`, on obtient b934c6b7… contre 4d68dee5… dans `SHA_v3.txt`. Le pickle contient un champ de temps `r['cpu']` et, depuis le patch v4, un champ `r['feas']`. Les sorties de rejeu étant identiques, cet écart est sans effet. Les `.pkl` ne sont pas versionnés.
- **C0 n'a pas été rejoué.** Il utilise `mc_final.py` / `mc_final_v2.py` (17 nov.), pas le code du papier.

### 3. Ce qui n'est pas dans le paquet Python

- **Toute la chaîne des MC est hors paquet.** `mc_final_vert2.py` (filtre de Kalman étendu, ou EKF, carte, filet, fbv, nurel), `mc_term_TR.py` (replanificateur SCvx/RTI, sous-problème SOCP résolu par CLARABEL), `seq.py`, `bstar.json`, les tables de graines `DELTAS_v2/v3/fbv.csv` et leurs générateurs (`gen_table_v3.py`, `SeedSequence(20261124)`), les lanceurs `run_*.sh` et les statistiques (`stats_conf3.py`, `futilite3.py`, `chk_conf3.py`) ne sont que dans `docs/recherche/scripts/`.
- **Le paquet ne fournit que les briques importées.** Ce sont `autonomy.apoapsis_scvx` (modèle, `zoh_holdT`, `one_step_TG`, `start_state`) et `autonomy.targeting` (homotopie du périapse), plus `simulation/` et `sempy/` par dépendance.
- **45 patchs (`*.diff`) visent seulement ces scripts, aucun `autonomy/` ni `simulation/`.** Ce sont des jalons d'une copie de travail, pas des branches à fusionner.
- **Le paquet n'a pas bougé pendant les campagnes.** Depuis le 17 nov. (`08fb16f`, ciblage), `autonomy/` et `simulation/` n'ont changé qu'en commentaires ou documentation (`95084f8`, 19 nov. : une coquille dans `descent.py` ; `06cc117`, 22 nov. : `READ.md`).

Ce qu'il faut à un tiers pour rejouer le papier :
1. **Le repo au commit du papier** et `pip install -e .`. Le `pyproject.toml` ne fixe aucune version.
2. **Les versions utilisées ici** (rejeu exact constaté) : Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1, CVXPY 1.9.3, CLARABEL 0.11.1, numba 0.68.1, spiceypy 8.4.0. Un fichier `requirements-paper.txt` figé reste à écrire. La sensibilité à d'autres versions de CLARABEL ou CVXPY n'a pas été testée, et l'égalité bit à bit n'est pas garantie sur une autre machine ou une autre BLAS.
3. **Un dossier `paper/` (ou une archive Zenodo) à figer.** Il doit contenir le code du papier (pilote + v4, ou les 3 fichiers déjà patchés), `bstar.json`, les `DELTAS_*.csv`, les lanceurs `run_confirmatoire_v2b.sh`, `run_confirmatoire_v3.sh` et `run_fbv_bras.sh`, et les scripts de statistiques. Les lanceurs devront être réécrits avec des chemins relatifs : ils font aujourd'hui `cd /home/claude/enceladus-project` et prennent `W` dans `/tmp`. Il faut y joindre les jsonl publiés et un `SHA256SUMS` unique aux chemins relatifs, à la place des 123 fichiers aux chemins `/tmp/...`.
4. **Le noyau SPICE `de430.bsp` (114 Mo, non versionné, téléchargé par `setup.sh`)** n'est **pas** nécessaire au rejeu des MC. Les quatre graines ci-dessus ont été rejouées sans lui, avec seulement un avertissement de SEMpy.
5. **Le temps de calcul** : les 1 687 lignes publiées de C1 + C2 + C3 représentent 9,4 h CPU au total (somme des champs `cpu`), environ 5 h sur 2 cœurs.

### 4. Tests du paquet

`python -m pytest -q tests` : **35 passed, 1 warning** (noyau `de430.bsp` absent), 95 s, code retour 0.
