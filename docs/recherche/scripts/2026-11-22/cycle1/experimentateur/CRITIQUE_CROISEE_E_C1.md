# Critique croisée du cycle 1, par l'Expérimentateur (22 nov., 02:45)

Je n'ai rien ouvert dans `run_v3/` et je n'ai lancé aucune simulation. Le seul calcul est une lecture des jsonl du 21. Chaque ligne donne : verdict, utilité (de 1 à 5), objection principale.

| Id | Verdict | Util. | Objection principale |
|---|---|---|---|
| R-a | plausible (non refait) | 4 | — |
| R-b | plausible | 5 | R1 (libellés hérités) est le seul écart qui peut inverser une conclusion. À corriger avant 05:00, sur le script seul |
| R-c | plausible | 3 | — |
| R-d | **vérifié** | 4 | McNemar exact unilatéral : 5 contre 0 donne p = 0,031 et 4 contre 0 donne 0,0625, donc il faut bien ≥ 5 paires discordantes. P ≈ 0,5–0,6 est une estimation |
| R-e | plausible | 4 | Tout calcul du cycle 2 lancé avant la fin du v3 (≈ 05:00) prend des cœurs au confirmatoire, qui en utilise déjà 2 : risque sur $H_{\text{stop}}$ |
| T-a | non vérifié | 4 | — |
| T-b | **plausible pour la prop. N, jouet non représentatif** | 3 | Voir (b) |
| T-c | plausible (jouet) | 3 | C'est un σ de jouet. Le $\hat\delta$ observé au nœud 16 a une dispersion d'erreur plus large (voir (b)) |
| T-d | plausible | 3 | — |
| I-a | plausible | 4 | — |
| I-b | **chiffres vérifiés, lecture à corriger** | 4 | Voir (a) |
| I-c | plausible | 3 | Même objection que R-e (cœurs) |
| E-a à E-d | (moi) | — | — |
| V-a | plausible, (c) | 4 | Voir (c) |
| V-b | plausible (preuve d'absence faible) | 3 | — |
| V-c | plausible | 4 | La phrase est bonne. Ajouter « et non diagnostiqué » |

## (a) I-b, temps de calcul

J'ai recalculé sur 649 tirages du 21 : `CONF_L2`, `CONF_A`, `CONF_P3`, `PP_N`, `PP_0`, `PIL_N`, `PIL_0`, `P3_N` et `NUREL`. `t_replan_med_s` donne médiane **0,283 s**, 95e centile 0,636 s, max **0,953 s**. C'est conforme à l'Ingénieur, qui en a 552. Mais :

- `t_replan_med_s` est la **médiane par tirage**. Le « max 0,95 s » est donc le maximum des médianes, pas la pire replanification. Le code n'enregistre aucun temps individuel, et `trace[]` ne contient que `k`.
- Le pire cas réel se borne par $k_{\max}$ × (temps par sous-problème). Avec 15 × environ 0,26–0,5 s, on obtient **≈ 4–8 s** en temps mural.
- La résolution SCvx à l'allumage (`it0`, jusqu'à 12 itérations) et les itérations du garde-fou ne sont pas chronométrées.
- **Il faut écrire dans le papier** « médiane 0,28 s, pire cas non mesuré (borne ≈ 4–8 s) », puis instrumenter le maximum (R-e, graines 3900–3929). [VÉRIFIÉ : lecture des jsonl et de `mc_final_vert2.py` l. 506]

## (b) T-b, régime du jouet

Le jouet `nurel_jouet.py` l. 5 et 28 suppose $\hat\delta = \delta - E_0$ jusqu'au nœud 20, puis exact, avec δ = 2 %, depuis $h_0$ ≈ 2300 m. Voici les erreurs $\hat\delta_j-\delta$ que j'ai mesurées sur les **23 filets** du confirmatoire (L2 + P3, champ `dh_plan`) :

| Nœud | Filets : médiane | Filets : étendue | Autres tirages : médiane |
|---|---|---|---|
| 12 | −0,81 % | [−1,46 ; −0,08] | — |
| 16 | **−0,67 %** | **[−1,11 ; −0,21]** | +0,05 % |
| 20 | −0,39 % | [−0,91 ; +0,04] | — |

- Aucun filet n'a une erreur ≤ −1,5 % au nœud 16 (**0/23**).
- Les δ des filets vont de **−1,62 à +1,92 %**, dont 6 négatifs. Ils ne sont pas fixés à 2 %.
- L'erreur décroît progressivement. Elle ne tombe pas d'un coup à 0 au nœud 20.
- **Conséquence** : le régime $E_0$ = 2 %, qui seul sépare A″, NG, NL et NS, est hors des cas observés.
- Dans le régime proche des données ($E_0$ = 1 %), le jouet donne **18/18 pour toutes les variantes, A″ compris**. Le jouet ne reproduit donc pas les filets réels, qui naissent d'un écart latéral ($v_h$ ≈ 6 m/s à environ 390 m) que le 1-D ne peut pas représenter.
- Le classement NL ≥ NS > NG n'est pas étayé pour notre cas. La prop. N reste une borne utile.

## (c) Comparabilité de lishkova2024 et li2025throttle

| | lishkova2024 | li2025throttle |
|---|---|---|
| Tirages | 100 | 1000 par cas |
| Réussite | 100 % | 100 / 97,7 / 67,3 % aux pannes de 65 / 75 / 85 % |
| CP90u | 97,72 %, identique à notre `nurel` 100/100 | 99,77 / 96,97 / 65,32 % |
| Ce qui est dispersé | Incertitude de navigation seule, sur la Lune | Panne **connue** |
| Moteur et poussée | 1657–4419 N pour 900 kg sec | Lanceur réutilisable, régime de poussée sans rapport |
| T/W | ≤ 3,0 environ à la gravité lunaire [SUPPOSÉ, sur la masse sèche] | — |

- lishkova2024 ne comporte ni écart de poussée ni filtre dans la boucle.
- Ce qu'on peut comparer : l'ordre de grandeur de n et la convention de borne. Les taux, eux, ne se comparent pas, car les dispersions, les T/W et les critères sont tous différents.
- **À citer comme** « mêmes tailles de MC, autres incertitudes ». Ne pas mettre ces taux dans un tableau côte à côte avec les nôtres.

## (d) Version minimale du balayage T/W pour le cycle 2

- **Obstacle** : `mc_final_vert2.py` n'a **aucune option $T_{\max}$**. `Lander()` est pris par défaut et le cache nominal est nommé d'après l'orbite seule (`mc_term_TR.py` l. 32). Il faut donc un patch de 2 lignes : `tmax=` passé à `Lander(T_max=...)` et un suffixe `_T%g` sur le cache nominal. Environ 15 min pour l'Ingénieur, avec un test de non-régression à 500 N sur la graine 2000.
- **Grille** : $T_{\max}$ ∈ {400, 1000} N (T/W 1,17 et 2,94), L2, A″, δ ∈ {0 ; 2 %} appariés, 15 graines neuves par cas (par exemple 3950–3964), soit 60 tirages.
- **Protocole** : β*, le filet du nœud 38 et la porte sont **gelés** à leurs valeurs de 500 N, déclaré exploratoire. Les nominaux sont refaits par homotopie au premier tirage.
- **Durée** : 60 tirages × environ 29 s par cœur (pilote du 21), répartis sur 2 cœurs, soit **≈ 15 min**, plus 2 nominaux (durée inconnue, [SUPPOSÉ] 5–10 min chacun). Total **≈ 30–40 min**, **uniquement après la fin du v3** (≈ 05:00).
- **Sorties** : ergols nominaux, réussite et $h_{\min}$ à δ = 2 %, filets. On attend un résultat qualitatif : est-ce que la fragilité au déficit disparaît à T/W ≈ 3 ? À 400 N, l'infaisabilité du nominal (plus de 274 kg) est elle-même un résultat.
