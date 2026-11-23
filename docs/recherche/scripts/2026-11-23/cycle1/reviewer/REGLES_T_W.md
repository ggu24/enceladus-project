# Règles d'écriture des résultats T/W et Q99 (Reviewer, 23 nov. 2026, cycle 1, écrit avant les résultats)

Sigles : T/W (rapport poussée/poids), CP (Clopper–Pearson), MC (Monte Carlo), IAC (International Astronautical Congress), JGCD (Journal of Guidance, Control, and Dynamics).

Statut : **exploratoire** (Q96, `QUESTIONS.md` l. 520–524 ; Q99, l. 540–546). Rien de ce cycle n'est un test pré-enregistré. Cette note est hachée avant que je lise un seul résultat T/W ou filet (heure du hash dans `SHA_REGLES_T_W.txt`).

## 1. Ce qui peut entrer dans le papier, et où

| Résultat | Section | Formulation autorisée | Interdit |
|---|---|---|---|
| Nominal 400 N (T/W 1,17), déterministe | §9 Limites (ou §8.6) | « At 400 N (T/W 1.17), the nominal braking used X kg (budget 274 kg) » ; si > 274 kg ou infaisable : « the chain as tuned does not close at T/W 1.17 » | « the chain requires T/W ≥ 1.47 » (un seul point ne donne pas de seuil) |
| Nominal 1000 N (T/W 2,94), déterministe | §8.6 | ergols et durée du nominal, comparés à 500 N | — |
| MC de stress A‴ à 1000 N, β\* gelé, 20 graines | §8.6, tableau des exploratoires | « exploratory, 1000 N, reserve profile frozen at its 500 N allocation: k/20 » + borne CP à 90 % entre parenthèses | toute phrase « 99 % », « robust to T/W », « holds for T/W up to 2.9 » ; pas d'entrée dans l'abstract sauf en portée |
| Q99 (filet instrumenté sur rejeux) | §8.4 ou §9, une phrase au plus | « On replays, the safety-net thrust profile shows … (post hoc, seeds already seen) » | toute phrase causale (« fails because ») tant qu'aucun échantillon neuf ne la teste |

La portée R.7 (`cycle3/reviewer/RESULTATS_v3.md` l. 100) dit « thrust-to-weight ratio … were not varied ». Après ce cycle, elle devient au mieux : « T/W was varied only in exploratory runs (nominal at 400 N and 1000 N; 20 stress runs at 1000 N with the 500 N reserve profile) ». **Le résultat confirmatoire reste à T/W 1,47 et seulement là.**

## 2. Ce qu'on ne peut pas conclure avec 20 graines

Bornes CP unilatérales à 90 % pour n = 20 [VÉRIFIÉ : `scipy.stats.beta.ppf`, calcul de ce cycle] :

| Succès | 20/20 | 19/20 | 18/20 | 17/20 | 16/20 |
|---|---|---|---|---|---|
| Borne basse | 89,1 % | 81,9 % | 75,5 % | 69,6 % | 63,9 % |

- **20/20 ne montre pas 99 %** : il faut ≥ 230 succès sans échec pour une borne à 99 % ($0{,}99^{230}\approx0{,}1$). 20/20 est compatible avec un taux d'échec allant jusqu'à 10,9 %.
- **Comparaison à 500 N** : la seule comparaison permise est appariée (mêmes graines, mêmes δ). Avec 20 paires, le McNemar exact unilatéral exige au moins 5 paires discordantes dans le même sens et 0 en sens inverse ($0{,}5^5=0{,}031$) ; 4 contre 0 donne $p=0{,}0625$. Les graines 4000–4019 n'ont pas de bras à 500 N : **aucune comparaison 1000 N contre 500 N n'est possible sur ces graines** sans un bras A‴ à 500 N sur les mêmes graines. À défaut, on écrit seulement k/20 et sa borne.
- **Pas de seuil de T/W** : deux points (400, 1000 N) autour du point confirmatoire (500 N) ne permettent pas d'écrire un T/W minimal ou maximal.
- **β\* gelé** : à 1000 N, la réserve est surdimensionnée (marge relative plus grande). Un succès dit « la chaîne non retunée ne se casse pas », pas « la chaîne est bonne à 1000 N ». Un échec peut venir du gel (porte, filet, β\* calés à 500 N) et ne doit pas être attribué à T/W sans rejeu.
- **Métriques secondaires** (filet, $h_{\min}$, ergols) : descriptives ; pas de p-valeur.

## 3. Règles de lecture fixées avant résultat (MC de stress à 1000 N)

- **Cas « pas de signal »** : ≥ 19/20, aucun crash, ≤ 1 filet, $h_{\min}$ > 10 m partout. Écrire k/20 (borne) en §8.6 ; R.7 inchangée sauf la phrase « varied only in exploratory runs ».
- **Cas « signal »** : ≤ 17/20, ou ≥ 1 crash, ou ≥ 3 filets. Écrire dans §9 : « at 1000 N with the frozen 500 N tuning, k/20 runs succeeded; the tuning does not transfer ». Q96 rouverte pour JGCD (réallocation de β\*).
- **Zone grise** : 18/20, ou 19–20/20 avec 2 filets. Écrire k/20 sans interprétation.
- **Échecs non tirés au sort** : toute graine rejouée ou exclue est déclarée ; si le run est interrompu, n = nombre de tirages contigus terminés.

## 4. Conditions de validité à vérifier dans le rapport de l'Ingénieur

1. Rejeu d'identité à 500 N avec le code patché (`tmax=`) : graine 1129 identique à `REF_CHK_L2_1129.jsonl`, hors `cpu` et `t_replan_*` (étape 0 en cours : `scratchpad/cycle1/ingenieur/tw_rejeu/progress.txt`, « R0 debut 02:17:44 »).
2. `mc_term_TR.py` a un sha (`f5c46c99…`, `tw_rejeu/SHA_avant.txt` l. 6) différent du code figé du v3 (`a3841b39…`, `confirmatoire/AMENDEMENT_v3_LANCEMENT.md` l. 10) : c'est le patch ; son diff doit être déposé.
3. **Table des δ** : `DELTAS_v2.csv` ne couvre que les graines 1100–1729 [VÉRIFIÉ : `cut` sur `tw_rejeu/DELTAS_v2.csv`]. Pour 4000–4019, il faut une table neuve (générateur et graine `SeedSequence` déclarés, sha avant tirage), sinon les δ ne sont pas définis ou sont tirés hors table.
4. Graines 4000–4019 absentes de tout jsonl du dépôt (balayage comme au v3, `AMENDEMENT_v3_LANCEMENT.md` l. 8).
5. Nominal 1000 N et 400 N recalculés par homotopie et hachés avant le MC.

## 5. Q99 (filet instrumenté)

- Rejeux = graines vues : tout est post hoc. Le résultat peut **affiner** l'hypothèse (« la loi du filet n'utilise pas toute l'autorité verticale ») mais pas la confirmer.
- Phrase maximale dans le papier : « Instrumented replays suggest … ; this was not tested on fresh seeds. »
- Un filet « arrêt vertical d'abord » serait une nouvelle chaîne : pré-enregistrement séparé, après le bilan du 26 (Q99, `QUESTIONS.md` l. 544).
- Les 3 filets d'A‴ en P3 ($\hat\delta$ surestimé) relèvent d'un autre mécanisme (`journal/2026-11-22.md` l. 244) : ne pas les mêler aux filets d'A″ dans une même statistique.
