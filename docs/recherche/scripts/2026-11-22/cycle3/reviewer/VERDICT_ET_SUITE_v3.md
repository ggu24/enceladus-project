# Verdict indépendant du confirmatoire v3 et conséquences (Reviewer, 22 nov. 2026, cycle 3, 05:14–05:30 Paris)

Sigles : CP (Clopper–Pearson), IC (intervalle de confiance), TRN (navigation relative au terrain), IMU (centrale inertielle).

## 1. Verdict

Les chiffres sont vérifiés par recalcul :
- `recalc_v3_rev.py`, haché avant le run, relancé par moi : `recalc_moi.txt` ;
- `chk_conf3.py`, relancé par moi : sortie identique à `res/CHK_conf3.txt`.

Le texte complet est dans `RESULTATS_v3.md`.

| Point | Seuil du plan v3 | Observé | Verdict |
|---|---|---|---|
| H1 (L2) | borne CP 90 % ≥ 99,0 % sur 390 tirages | 0 échec sur 390, borne 99,41 % | **ACCEPTÉE** |
| H1′ (P3) | 0 échec sur 230 | 0 échec sur 230, borne 99,004 % | **ACCEPTÉE** |
| H2′ | McNemar exact unilatéral < 0,05 | 7 contre 0, p = 0,0078 ; différence +0,035, IC 90 % de Newcombe [+0,014 ; +0,063] | **SOUTENUE** |
| Futilité | $k_f \ge 3$ sur 3100–3199 | $k_f$ = 0 | pas d'arrêt |
| (a) site vrai | aucun | 94,9 % (L2), 94,8 % (P3), 92,0 % (A″) | — |
| (b) $h_{\min} \ge 20$ m | ≥ 99 % | 99,7 % en L2 (min 16,0 m, graine 3368), 100 % en P3 | **tenu** |
| (c) filet | ≤ 2 % sur A‴ | 0,5 % (L2), 1,3 % (P3) ; P3 strate D : 3/86 = 3,5 % | **tenu au global**. Lu strate par strate, P3-D dépasse : à déclarer |
| (d) crash | 0 | 0 (L2), 0 (P3) | **tenu** |
| (e) `n_exe_gap`, replis | comptés | `n_exe_gap` : 0 ; repli (a) : 16 (L2) et 8 (P3) | — |
| (f), (g) | descriptifs | $\lvert\hat\delta_{\text{final}}-\delta\rvert$ médiane 0,03 % ; pente des ergols ≈ 0 | — |
| (h) `tov.nb` > 0 | listés | listés dans `res/CHK_conf3.txt` | — |
| (i) strates | descriptif | aucun échec d'A‴ dans aucune strate | — |
| (j) `nurel` | coût de la réserve | déclenché sur 148/390 graines (L2) et 72/230 (P3) ; $h_{\min}$ apparié : min −4,48 m, 1er centile −3,61 m ; ergols +0,02 kg [−0,01 ; +0,06] | coût négligeable |
| E4 | — | trois processus sur deux cœurs pendant ≈ 3 min ; aucune décision ne dépend du temps (lecture de tous les `time.time()`, solveur sans limite de temps) | **faible** ; temps de ces blocs exclus |

**Le résultat face aux prévisions.**
- Hypothèses : P(H1) ≈ 0,5 et P(H1′) ≈ 0,35 ; les deux sont acceptées. Les prévisions étaient prudentes, et non fausses.
- Bras A″ : 7 échecs, dans la fourchette prévue (3–10).
- $h_{\min}$ minimal : 16,0 m, dans la fourchette prévue (15–22 m).
- Filets d'A‴ : 0,5 %, dans la fourchette prévue (0–2 %).

**Réserves d'interprétation, à écrire dans le papier.**
1. Une borne de 99,41 % ne dit rien au-delà de la portée déclarée (R.7) : biais d'IMU fixe dans le repère de navigation, TRN dès 30 km, β\* gelé, 3-DoF, terrain sphérique.
2. `nurel` a été conçu sur les échecs de la campagne 1. La campagne 2 est indépendante par ses graines, mais le mécanisme a été choisi après coup. C'est permis et déclaré.
3. Le mini-pilote `htrn=5`, en cours, peut restreindre la portée : cas 1 de `PREVISIONS_HTRN5.md`. L'Expérimentateur prévoit 53/60, c'est-à-dire ce cas de restriction.
4. Sur les 5 filets d'A‴, le filet a « sauvé » le tirage. Le critère principal compte le filet comme un succès, ce qui est déclaré dans le plan.

## 2. Ce que le résultat change aux manques du papier (`MANQUES_PAPIER_v1_5.md`)

- **Rang 1 (résultat rédigé) : fait.** `RESULTATS_v3.md` et l'abstract v2.0 sont écrits. Reste l'amendement de clôture du v3, avec E4 et la lecture de (c) par strate.
- **Rang 2 (nouveauté) : toujours bloquant, et plus important qu'avant.**
  - Avec un résultat positif, l'abstract affirme « 99 % sous portée ». Un relecteur demandera aussitôt en quoi `nurel` diffère de leung2023tdo et de quan2025prisoft.
  - Açıkmeşe et al. 2011 doit être lu avant l'envoi.
- **Rang 4 (P25 sous `nurel`) : devient la sous-section clé.**
  - La règle globale testée ici n'assure pas (C). Le résultat est empirique.
  - La prop. N (variante NL) devient une perspective, pas le résultat.
  - (C) doit être mesurée sur ces 390 tirages : les redéclenchements sont dans le champ `nurel.rel`, analysable sans simulation.
- **Rang 5 (`htrn=5`) : devient décisif pour la portée.** Le pilote est en cours.
- **Rang 6 (temps de calcul) :** il faut le run `instr`, sur un cœur au repos.
  - 194 libérations sur 390 tirages ajoutent des ré-itérations à mesurer.
  - Les blocs touchés par E4 sont exclus.
- **Nouveau, important : vérifier (Hλ) a posteriori.** Il s'agit du poids de pénalité face aux multiplicateurs, sur des plans enregistrés (Veille, `NOUVEAUTE_v4`). Sans simulation : ½ cycle.
- **Nouveau, cosmétique : figure F7**, avec un panneau A‴ (ν par nœud, avec et sans `nurel`, sur les 7 graines discordantes).
- **Inchangés :** T/W (le 23), relief, butterfly.

## 3. Ce que le résultat change au `BILAN.md` du 26 (`PLAN_BILAN_26.md`)

- **§1 « En une page ».** Le résultat principal devient « 390/390 et 230/230 sous portée IMU, avec H2 (21 nov.) et H2′ (22 nov.) ». La campagne 1, rejetée, est citée au même niveau, sans cumul.
- **§2 (tableau confirmatoire).** Ajouter la ligne v3, avec les sha des jsonl (`54faab3f…`, `ffc49260…`, `71e552dd…`) et du gabarit (`aeaca87b…`).
- **§2 (prévisions).** Score des prévisions du Reviewer, de l'Expérimentateur et du coordinateur sur v3 et h5. Les prévisions P(H1) ≈ 0,5 et P(H1′) ≈ 0,35 étaient sous-confiantes.
- **§5 (« Ce qui a été faux »).** Ajouter :
  - l'erratum `DELTAS_c2` ;
  - le « ≤ 0,95 s » qui était un maximum de médianes ;
  - E4 ;
  - la divergence de définition du 1er centile.
- **§6–7.**
  - Le blocage principal pour l'IAC devient la nouveauté (Q72).
  - Pour JGCD, il devient le biais strapdown (Q90) et la TRN tardive (Q95).
