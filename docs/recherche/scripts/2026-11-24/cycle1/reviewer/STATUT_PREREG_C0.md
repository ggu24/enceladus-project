# Statut de pré-enregistrement de C0 (manque n° 6) — Reviewer, 24 nov. 2026, cycle 1

Chemins relatifs à `docs/recherche/`. Heures en CET (Paris) sauf « UTC » (git).

## Verdict

**C0 est pré-enregistré (plan écrit et horodaté avant le premier tirage pour ses trois segments), mais pas « au même standard » que C1–C3 : le plan du segment principal (190–419, 230 L2 + 230 P3) n'a jamais été haché, le code a été haché 30 min après le premier tirage, aucun gabarit de résultats n'existe, et le segment 440–499 réutilise des graines déjà tirées dans une autre campagne.** La phrase du §7.1 de la v0.3 (« All confirmatory campaigns … followed a written plan that was hashed (SHA-256) before the first run, and a results template … ») est **fausse pour C0** et doit être corrigée (texte proposé plus bas). Aucune preuve externe (git) n'établit l'antériorité d'aucun plan de C0 : les commits sont tous postérieurs au lancement.

## Segment par segment

| Segment de C0 | Plan écrit avant tirage ? | Plan haché ? | Code haché avant tirage ? | Graines neuves ? | Gabarit de résultats |
|---|---|---|---|---|---|
| 190–419, L2 et P3 (17 nov., cycle 1) | **oui (auto-horodaté)** : écrit 02:17:26, 1er tirage 02:26:14 | **non** (aucun fichier SHA du PREREG dans le dossier) | **non** : `SHA256_0300.txt` relevé à 02:56, après le 1er tirage ; `sha256sum -c` OK en fin de run | oui, après amendement 1 (190–219 vérifiées absentes des jsonl du 16) | non |
| 440–499, L2 (17 nov., cycle 3, bras (c)) | oui : PREREG3 « écrit 04:56:17 », lancement 04:56:17 (même seconde) | oui : `SHA_PREREG3.txt` (instant du hachage non prouvé) | oui (sha dans le PREREG3, l. 42–50) ; mais script = `mc_final_v2.py`, pas `mc_final.py` (équivalence par rejeu de 5 graines, 463 champs, le 18) | **non** : les mêmes graines 440–499 ont tourné au cycle 2 en filet forcé (`FB5F_L2.jsonl`, 60 lignes) ; le PREREG3 l'écrit lui-même (« APPARIEES à FB5F ») | non |
| 730–789, L2 (18 nov., cycle 1) | oui : écrit 02:20:59, lancement 02:21:04 | oui : `SHA_PREREG.txt` | oui (amendement A2, loi K figée avant le 1er tirage K) | oui | non |

## Preuves (fichier:ligne)

- `scripts/2026-11-17/cycle1/experimentateur/PREREG.txt` l. 1 (« ecrit le 2026-11-17 02:17:26 CET AVANT tout tirage »), l. 11–14 (graines 190..419, mêmes pour les deux orbites), l. 35–37 (amendement 1 : 190..419 entièrement neuves), l. 39–43 (amendement 2 : script `mc_final.py`, lancement 02:26:14).
- `scripts/2026-11-17/cycle1/experimentateur/progress.txt` l. 1–2 (« debut 190 02:26:14 »).
- `scripts/2026-11-17/cycle1/experimentateur/SHA256_0300.txt` l. 1–6 (hachages du code et des nominaux, aucun du PREREG).
- `journal/2026-11-17.md` l. 60 (« Hachages sha256 … relevés à 02:56 (`SHA256_0300.txt`), après le premier tirage ») ; l. 120 (critique du Reviewer « sha256 après le 1er tirage », retenue avec contrôle `sha256sum -c` en fin de run) ; l. 165 (cycle 2 : « sha256 relevés avant le premier tirage (leçon du cycle 1) », graines 440–499 en filet forcé).
- `scripts/2026-11-17/cycle3/experimentateur/PREREG3.txt` l. 1 (écrit 04:56:17), l. 17–18 ((c) graines 440..499 « APPARIEES a cycle2/experimentateur/FB5F_L2.jsonl »), l. 42–50 (sha du code) ; `SHA_PREREG3.txt` l. 1 ; `progress.txt` l. 1–2 (lancement 04:56:17).
- `scripts/2026-11-17/cycle2/experimentateur/FB5F_L2.jsonl` : 60 lignes, première graine 440 [VÉRIFIÉ : `grep -c` et `head` ce cycle].
- `journal/2026-11-18.md` l. 62 (PREREG 02:20:59, A2 avant 1er tirage K), l. 75 (« Réserve : les graines 440–499 ont tourné le 17 avec `mc_final_v2.py` »), l. 23 et l. 206 (Q64 levée : 5 graines, 0 champ différent sur 463).
- `scripts/2026-11-18/cycle1/experimentateur/SHA_PREREG.txt` l. 1 ; `progress.txt` l. 1 (lancement 02:21:04).
- Git (`git log --format='%h %ci'`) : PREREG/SHA du 17 cycle 1 commités 4932225 à 02:40 UTC (03:40 CET, après le run) ; `SHA_PREREG3.txt` 6b225f7 à 04:51 UTC (05:51 CET, après le lancement de 04:56) ; `SHA_PREREG.txt` du 18 e6920f6 à 02:22 UTC (03:22 CET, après le lancement de 02:21). [VÉRIFIÉ : sortie de commande ce cycle.] Les hachages actuels des PREREG diffèrent des SHA enregistrés parce que des amendements datés ont été ajoutés en bas, ce qui est prévu par les plans (non revérifié amendement par amendement).

## Conséquences pour le papier

1. **§7.1** — remplacer « All confirmatory campaigns … hashed before the first run, and a results template … » par :
   > The campaigns of chains A″ and A‴ (C1, C2) and the pilot C3 followed a written plan hashed (SHA-256) before the first run and a results template hashed before the end of the run. The earlier campaign of chain A (C0, three segments run on 17–18 November) followed written, time-stamped plans with fixed seeds, criterion and stopping rule, but without a results template; for its largest segment the code was hashed only after the first run and checked unchanged at the end, and one 60-seed segment reused seeds already drawn under a forced safety-net configuration.
2. **§7.2** (« seeds … that no earlier result file contains ») : ajouter « except for seeds 440–499 of C0 ».
3. **Tableau §7.5** : séparer C0 en trois lignes ou ajouter la note « C0: lower standard of pre-registration, see Section 7.1 » ; rappeler que L2 et P3 de C0 partagent les graines 190–419 (séries corrélées, non cumulables — PREREG.txt l. 12–13).
4. **Effet sur les chiffres** : aucun résultat ne change ; 350/350 reste exact. Le risque de biais est faible (aucun échec à cacher, aucune règle d'arrêt déclenchée, graines contiguës), mais un relecteur qui ouvre le dépôt trouverait la contradiction : c'est la correction qui compte, pas le chiffre.
