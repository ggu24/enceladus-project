# Critique croisée du cycle 2 (Reviewer, 22 nov. 2026, 03:31–03:40 Paris)

Faite à l'aveugle : aucun fichier de `run_v3/` lu, aucune simulation lancée.

## Verdicts

| Livrable | Verdict | Utilité (1–5) | Objection principale |
|---|---|---|---|
| `theoricien/P25_SECTION_v2.md` | plausible ; renvois au gabarit **vérifiés** (l. 148, 149, R.5 l. 89–98) | 4 | La l. 109 dit que la borne du saut est « mesurée (72,7–97,5 %) » : c'est surtout la preuve qu'elle **n'est pas** tenue dans 2,5–27 % des sauts. Il faut aussi dire que cette couverture est marginale, pas conditionnelle au déclenchement de `nurel`. La prop. N est « démontrée » sous (Hλ), mais (Hλ) n'est vérifiée sur aucun plan. |
| `theoricien/FILET_LATERAL.md` | plausible (jouet) ; développement $c\bar a-\sqrt{c^2\bar a^2-a_h^2}\approx a_h^2/(2c\bar a)$ juste | 3 | Le $v_z$ = −5 m/s et la porte sont [SUPPOSÉ], et les 6 m/s latéraux ne sont pas revérifiés. Le mot « consistent » est le bon : à garder tel quel. |
| `theoricien/PORTEE_HYPOTHESES.md` | plausible | 4 | **Point 5 faux** : « latences mesurées ≤ 0,95 s » est le maximum des médianes par tirage, pas le pire appel. Le pire appel n'est pas mesuré et peut atteindre ≈ 4 s [SUPPOSÉ] ; c'est précisément ce que mesure `instr/`. Point 8 ($J_2$) : vérifier que la dynamique ne le contient pas déjà avant de l'écrire. Point 15 : la pénalité est bien en $\ell_1$ dans le replanificateur, `lam * cp.sum(cp.abs(nu))` (`mc_term_TR.py` l. 130, `lam=1e3` l. 89) [VÉRIFIÉ : lecture]. |
| `veille/NOUVEAUTE_v4.md` | plausible ; K&M 2000 lu | 5 | (a) « Reliability rests on the exact-penalty condition » promet trop : $\rho>\lVert\lambda^\star\rVert_D$ n'est vérifié sur aucun de nos plans, et le théorème est établi pour un QP, appliqué ici à un SOCP [SUPPOSÉ]. Proposition : « which is exact only if the penalty weight exceeds the dual norm of the multipliers [K&M 2000]; we check this a posteriori on recorded plans ». (b) « Fixed robust control partitions [Carson 2008; Açıkmeşe 2011] » attribue une idée à deux textes **non lus**, Carson n'étant pas compté comme lu. Les garder sous [SUPPOSÉ], ou ne citer qu'après lecture (Q72 reste bloquant). (c) Son point 3, « pénalité du replanificateur non localisée », est résolu par la ligne ci-dessus. |
| `ingenieur/h5/` | **prêt**, sous deux conditions | 5 | Voir (3). |
| `ingenieur/instr/` | **prêt**, avec un ajout recommandé | 4 | Voir (3). |
| `experimentateur/PREVISIONS_H5.md` | prévision recevable (hachée avant le run) | 4 | Voir (4). |

## (3) Table du mini-pilote et état des scripts

**La bonne table est `h5/DELTAS_h5.csv`.**
- `SeedSequence(20261127)` ; 60 lignes, graines 2930–2989 ; sha `ffd382b0…`, identique à `SHA_H5.txt`.
- Je l'ai régénérée avec `gen_table_h5.py` : identique octet par octet (`cmp`).
- La fonction `strat` est identique à celle de `gen_table_v2.py`.
- Strates : D 23, N 14 ; δ ∈ [−1,975 ; +1,998] % [VÉRIFIÉ : script].

**Erratum de ma prévision.** `PREVISIONS_HTRN5.md` cite `DELTAS_c2.csv` par erreur. C'est la table du cycle 1 : graines 2900–2959, P3 et L2H5 mêlés. Le fichier haché n'est pas modifié. Mes prévisions ne dépendent pas de la table, et la table qui fait foi est `DELTAS_h5.csv`.

**`run_h5.sh` : prêt** à lancer vers 05:15 [VÉRIFIÉ : lecture].
- Ce qu'il fait : dossier neuf, copie du code du pilote, `sha256sum -c`, contrôle que la table se régénère à l'identique, contrôle « +5 lignes » par bloc, blocs de 5 graines A‴ puis A″ (l'appariement tient même en cas d'arrêt), deux processus de 30 graines chacun.
- Condition 1 : ne le lancer qu'**après** la fin du v3. Il copie les nominaux depuis `run_v3/`, ce qui est permis : ce sont des fichiers de code, pas des résultats.
- Condition 2 : hacher **`ana_h5.py`** (`9f9e6f7e…`) avant le premier tirage. Il est absent de `SHA_H5.txt`.

**`run_instr.sh` : prêt.**
- Étape 0 : rejeu d'identité de la graine 1129 (A″, options v2b) avec `tinstr=0` puis `tinstr=1`, comparé à `chk/CHK_L2_1129.jsonl`, dont j'ai vérifié au cycle 1 qu'il est égal à `CONF_L2`.
- `ids=` existe dans le code d'origine (l. 536).
- La taille du problème est mesurée hors chronométrage.
- **Ajout recommandé** : un second rejeu d'identité **sur un chemin `nurel`**, par exemple la graine 2800 avec `nurel=1e-3` et `tinstr=1`, comparée à `PIL_N.jsonl` (≈ 15 s). Le patch touche la boucle de replanification, celle que `nurel` ré-itère, et l'étape 0 ne la couvre pas.
- À lancer sur un cœur seulement **après** la fin des deux processus h5.

## (4) Écart entre les prévisions h5 (les deux sont hachées ; aucune ne bouge)

| Grandeur | Expérimentateur | Reviewer |
|---|---|---|
| A‴ réussis | **53/60** [42 ; 60] ; P(≥ 59) = 0,25 | **58–60/60** ; P(≥ 59) ≈ 0,6 |
| Filets d'A‴ | 6 [1 ; 18] | 0–3 |
| Filets d'A″ | 14 [6 ; 28] | 6–14 |
| `nurel` déclenché | 36 [22 ; 52] | 22–35 |
| $h_{\min}$ minimal d'A‴ | 14 m [0 ; 24] | 12–25 m |

**Le désaccord est réel.**
- L'Expérimentateur s'appuie sur le saut TRN au nœud 25, juste avant la libération de β\* au nœud 28, et sur le 10/20 du 15 nov.
- Je m'appuie sur le pilote à 60/60 et sur le facteur 1,7 de σ(δ̂).

Sa valeur centrale (53) tombe dans mon cas « restriction de la portée » (≤ 57/60). Le mini-pilote départage donc les deux prévisions et la portée du papier. À noter au journal : qui avait raison sera compté au bilan du 26.
