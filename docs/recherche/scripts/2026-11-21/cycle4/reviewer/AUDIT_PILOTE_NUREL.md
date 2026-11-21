# Audit du plan du pilote `nurel` (Reviewer, 21 nov. 2026, cycle 4, 04:55 Paris, avant FIN, résultats non lus)

Plan audité : `docs/recherche/scripts/2026-11-21/cycle4/pilote/PLAN_PILOTE_NUREL.md` (sha `b90808a0…`, commit 7289465).

**Sha** : `sha256sum -c SHA_PILOTE.txt` donne OK sur les 8 fichiers. Seule la ligne d'heure est mal formée [VÉRIFIÉ].
- `mc_term_TR.py` a pour sha `a3841b39…`, le même que le `b/` du patch `diag` du cycle 2.
- `seq.py` et `bstar.json` sont identiques au confirmatoire.

## Ce qui est conforme à mes règles (`REGLES_SUITE_ET_PREVISIONS.md` §2.4)

1. **Graines.** Les graines 2800–2859 sont neuves : 0 occurrence dans les jsonl au balayage de 03:18. Le pré-pilote a utilisé 2860–2899, qui ne se recoupent pas avec elles.
2. **Critère.** Il est repris tel quel : au moins 59/60 succès et au plus 1 filet en strate D.
3. **Options.** Ce sont celles du confirmatoire. Le bras N n'ajoute que `nurel=1e-3`, et le bras A″ est apparié sur les mêmes graines [VÉRIFIÉ : `run_pil.sh`].
4. **Défaut.** Le code est vérifié inchangé sans `nurel` sur les graines 1129 et 1105. L'option `diag=1` n'ajoute que des champs (rejeu D0 du cycle 2).
5. **Seuil de `nurel`.** Il a été fixé avant le pilote, d'après le diagnostic du cycle 2 (« ν > 1e-3 sépare »), et il n'a pas été retouché après le pré-pilote [VÉRIFIÉ : `PLAN_PREPILOTE.md` haché à 04:23:53, il porte déjà `nurel=1e-3`].

## Écarts et faiblesses (aucun n'invalide le pilote, tous sont à déclarer)

| # | Écart | Effet |
|---|---|---|
| P1 | **Le critère n'est pas calculé par `ana_pil.py`.** Ni « filet en strate D » ni « ≥ 59/60 » n'y figurent, pas plus que le site vrai ou le 1er centile de $h_{\min}$, que le plan annonce pourtant. | `chk_pil.py` (Reviewer) les calcule. Testé sur le pré-pilote, il redonne `ANA_PP.txt` : N 40/40, A″ 39/40, 1 filet (2890), ergols −0,062 kg. |
| P2 | **Le critère « ≤ 1 filet en D » est trop faible, et c'est ma faute.** Il a été écrit avant F5. Or F5 montre que la panne existe à δ = 0 : il faudrait compter les filets dans toutes les strates. | On ne change pas le critère, il est haché. On rapporte aussi le total des filets, et le plan v3 en tient compte. |
| P3 | **Pas de P3 sur graines neuves.** `nurel` n'est testé en halo que sur les 6 échecs déjà vus (pré-pilote). | Risque principal pour H1′ au confirmatoire. Voir le plan v3, check-list point 6. |
| P4 | **Puissance faible.** Pour un taux vrai de 99 %, P(≥ 59/60) = 0,88 ; pour 97 %, elle vaut 0,46. Le pilote filtre donc mal un taux de 97 %. | Il s'agit d'un critère de passage (go/no-go), pas d'une preuve. |
| P5 | **Erreurs non bloquantes.** Une ligne « ERREUR » ne fait pas arrêter le script (contrairement à v2a A2), et l'analyse porte sur 2 flux parallèles. | Il faut vérifier que les 60 graines sont présentes dans les deux bras, sans doublon. `chk_pil.py` liste les graines manquantes. |
| P6 | **Coût pour $h_{\min}$.** Dans le pré-pilote, $h_{\min}$ N − 0 descend jusqu'à −22,4 m sur une paire. Le minimum du bras N reste à 24,4 m. | À surveiller : `nurel` consomme la réserve des sauts de navigation, conformément au risque annoncé dans le plan du pré-pilote. |
