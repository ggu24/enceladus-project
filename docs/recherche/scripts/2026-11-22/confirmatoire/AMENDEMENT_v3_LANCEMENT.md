# Amendement de lancement du confirmatoire v3 (A3 = A‴ = A″ + `nurel=1e-3`), 22 nov. 2026

Écrit par le coordinateur de la nuit du 22 **avant le premier tirage** du confirmatoire. Plan suivi : `scripts/2026-11-21/cycle4/reviewer/PLAN_CONFIRMATOIRE_A3P_v3.md` (sha `b6c4f31b…`), sans changement d'hypothèse, de critère, de seuil ni de graines.

## Check-list du plan (§7)

1. **Pilote** : PASSE (`cycle4/reviewer/VERDICT_PILOTE.md`, recalculé par `chk_pil.py` et `ana_pil.py` le 21). Recontrôle indirect : `stats_conf3.py` appliqué au pilote réétiqueté retrouve 20 graines avec `nurel` déclenché, 22 libérations, ergols +0,03 kg (`$SCRATCH/fake3`, non conservé).
2. **Balayage** : aucune ligne d'aucun jsonl du dépôt n'a de graine dans 3100–3729 [VÉRIFIÉ : script de balayage, 0 occurrence].
3. **Table** : `gen_table_v3.py` = `gen_table_v2.py` avec `SeedSequence(20261124)`, graines 3100+k et 3500+k, fichier `DELTAS_v3.csv` (diff de 4 lignes). Comptes : L2 390 (D 146, B 244, N 98), P3 230 (D 86, B 144, N 57) ; δ dans [−1,99 ; +2,00] %.
4. **Code** : copie de `cycle4/pilote/code/` dans un dossier neuf ; `sha256sum -c` OK sur les 4 fichiers (`9c33d166…`, `a3841b39…`, `e3928d65…`, `2aaabc61…`).
5. **Rejeu du défaut** (`run_chk_v3.sh`, sorties dans `chk/`) : graine 2000 A à δ = 0 identique à `A2P_P4` (516 feuilles sur 516) ; graine 2000 A″ à δ = 2 % identique à `A2P_P1` (611/611) ; graine 1129 (options v2b) identique à `CONF_L2` du 21 (622/622) ; graine 1500 P3 identique à `CONF_P3` du 21 (626/626) ; hors `cpu` et `t_replan_med_s` [VÉRIFIÉ : `chk_fields.py` du 20].
6. **Script** : `run_confirmatoire_v3.sh` dérivé de `run_confirmatoire_v2b.sh` ; seuls changent la table, les graines, `nurel=1e-3` sur A3 (L2 et P3), le bras apparié (A″, 200 graines 3100–3299, au lieu de A) et les noms `CONF3_*`. Ajout : un fichier `STOP_L2` arrête le processus 1 entre deux blocs (mise en œuvre de la règle de futilité, utilisé seulement si elle se déclenche).
7. **Nominaux** : recalculés par homotopie au rejeu (déterministes), puis figés pour le run.
8. Ce fichier.

## Écarts déclarés

- **E1 (rejeu)** : le plan demande un rejeu par un agent qui n'est ni l'Ingénieur ni le coordinateur. Le rejeu a été **lancé par le coordinateur** (comme le 21) ; la comparaison sera **refaite par le Reviewer** du cycle 1, sur les jsonl de `chk/`, pendant le run. Le coordinateur n'est pas l'auteur du patch `nurel`.
- **E2 (nominaux)** : `nominal_NRHO_L2.pkl` et `nominal_Halo_P3_L1.pkl` du 21 ont disparu avec le scratchpad. Recalculés, ils ont des sha différents (`4d68dee5…`, `2bcd41e2…` au lieu de `29e25737…`, `11dcaaa3…`), probablement par la sérialisation (pickle) ; leur effet est vérifié équivalent : les 4 rejeux (L2 et P3) reproduisent les tirages du 19 et du 21 feuille par feuille.
- **E3 (scripts d'analyse)** : `stats_conf3.py` et `chk_conf3.py` sont des diffs minimaux des scripts du 21 (plages, noms, libellés) ; `stats_conf3.py` ajoute le co-critère (j) et l'IC de Newcombe apparié de H2′. Les deux ont été testés sur le pilote réétiqueté avant le premier tirage. Le recalcul indépendant du Reviewer reste à faire à la fin.

## Horaires

- Lancement : voir la ligne `CMD` de `progress.txt` (≈ 02:20 Paris).
- **Rapport à 07:00 ; $H_{\text{stop}}$ = 06:35.** Fenêtre ≈ 4 h 15 ≥ 3,5 h (règle du plan §4). Le n analysé est le nombre de tirages contigus à $H_{\text{stop}}$.
- Futilité : comptage unique (`futilite3.py`) à la ligne « L2 3190 fin ». Si $k_f\ge3$ sur 3100–3199 : `touch STOP_L2`, rien ne tourne à la place.
- Pendant le run, le coordinateur ne lit que `progress.txt`.

## Prévisions

Celles du plan §6 (Reviewer, 21 nov., avant le pilote) font foi : P(H1) ≈ 0,5 ; P(H1′) ≈ 0,35 ; A″ 3–10 échecs sur 200 ; P(H2′ : p < 0,05) ≈ 0,75 ; filet A3 0–2 % ; $h_{\min}$ minimal d'A3 15–22 m.
Prévision du coordinateur (22 nov., avant le premier tirage) : P(H1) ≈ 0,55 (le pilote et le pré-pilote donnent 100/100 sans filet) ; P(H1′) ≈ 0,4 ; A″ 4–8 échecs sur 200.
