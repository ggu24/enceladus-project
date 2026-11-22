# Critique croisée du cycle 1 (Théoricien, 22 nov., 02:35)

Je n'ai rien ouvert dans `run_v3` et je n'ai lancé aucune simulation : seulement de l'arithmétique (sortie reproduite en bas de page).

## Verdicts par affirmation

| Id | Verdict | Utilité | Objection principale |
|---|---|---|---|
| R-a | plausible (non relu) | 4 | Les feuilles sont identiques, mais on ne sait pas sur quels champs `cmp_rejeu.py` les compare. |
| R-b | plausible ; R1 grave | 5 | R1 (libellés A″/A hérités) peut inverser H2′. Il faut le corriger avant l'ouverture, pas après. |
| R-c | plausible | 4 | — |
| R-d | **vérifié** : McNemar exact unilatéral, 5/0 donne p = 0,031 et 4/0 donne p = 0,0625 | 4 | P(H2′) ≈ 0,5–0,6 est une estimation, pas un calcul. |
| R-e | plausible, d'accord | 4 | Le bras `htrn=5` garde $\beta^\star$ inchangé : à déclarer comme test de stress, pas comme configuration. |
| I-a | plausible | 3 | — |
| I-b | plausible ; « aucune latence modélisée » **vérifié** (`TEMPS_CALCUL.txt` l. 72) | 5 | Le facteur 25–100 de projection vers le vol est [SUPPOSÉ]. Voir (a). |
| I-c | plausible | 3 | Le bras b réutilise $\beta^\star$ de la configuration C (même remarque que R-e). |
| E-a | **vérifié** : journal du 21, PP-0 39/40 et bras 0 59/60, donc 98/100 | 5 | J'avais recopié 97/100 dans `P25_SECTION_v1.md` : **corrigé**. |
| E-b | **vérifié** : 500 / (3000 × 0,1135) = 1,469 | 5 | Voir (b). |
| E-c | plausible | 4 | Il faut refaire $\beta^\star$ et la porte par T/W, sinon 400 N teste une configuration incohérente (voir (b)). |
| E-d | plausible | 3 | — |
| V-a | plausible (fiches lues, papiers non relus) | 4 | lishkova2024 est le plus proche de P25 (voir (c)). |
| V-b | plausible | 3 | Une absence de résultat n'est pas une preuve d'absence (queen2015mmskf existe, mais pas pour la descente). |
| V-c | d'accord | 4 | Ajouter Lishkova (incertitude de navigation seule). |

## (a) Latence de calcul et P25

- **Pourquoi la latence compte.** P25 suppose que le plan $j$ s'applique dès $t_j$ depuis $\hat x_j$. Avec une latence $L$, pendant $[t_j, t_j+L]$ le véhicule exécute l'ancien plan, et le nouveau plan n'agit que sur l'horizon $T_j-L$.
- **Ce que devient le certificat.** Avec compensation, c'est-à-dire en planifiant depuis l'état prédit à $t_j+L$ sous l'ancien plan, ce qui est la pratique standard, le saut ne change presque pas. C'est l'horizon qui raccourcit : la correction minimale $g_j$ croît comme $(T_j/(T_j-L))^2$ pour la position et comme $T_j/(T_j-L)$ pour la vitesse.
- **Ordres de grandeur** (sortie ci-dessous) :

  | Latence $L$ | Nœud 28 | Nœud 36 | Nœud 38 |
  |---|---|---|---|
  | 23 s (pire projection vol) | ×1,09 | ×1,31 | ×1,8 |
  | 45 s (un nœud) | ×1,19 | ×1,78 | ×4,0 en position (horizon divisé par 2) |

- **Conclusion.** La latence ne menace pas le lemme : il se réécrit avec $T_j-L$, en deux lignes. Elle menace la **couverture** des nœuds 36–38, déjà à 72,7 % à $\delta$ = 2 %, si $L$ dépasse ≈ 10–20 s. Sans compensation, l'état du départ est faux de $\approx v\,L$, ce qui est rédhibitoire à 45 s.
- **Pour le papier.** Écrire « instantaneous replanning assumed; latency compensation and $T_j-L$ in the certificate left for flight implementation ». Le temps mesuré au sol (≤ 0,95 s, I-b) rend cette hypothèse défendable.

## (b) T/W = 1,47 ; et à 400 N (T/W = 1,17) ?

- **Accélération maximale.** $\bar a_k = T_{\max}/m$ : 0,167 m/s² à 500 N, 0,133 m/s² à 400 N.
- **Décélération nette disponible**, $(1-\beta-\delta)\bar a - g$, à $m_0$ :

  | Poussée | $\beta$ = 3 %, $\delta$ = 0 | $\beta$ = 3 %, $\delta$ = 2 % | Au pôle (J2 + marée), $\delta$ = 2 % |
  |---|---|---|---|
  | 500 N | 0,048 m/s² | 0,045 m/s² | — |
  | 400 N | 0,016 m/s² | 0,013 m/s² | 0,012 m/s² |

  À 400 N, la décélération nette est donc **divisée par environ 3,4**.
- **Seuil de déficit.** Un déficit de 1 % retire 3,5 % de la marge nette à 500 N, mais 8,4–10 % à 400 N. Le seuil sans remède (≈ 0,55–0,7 %, E-a) devrait baisser d'un facteur 2 à 3 [SUPPOSÉ : proportionnalité à la marge nette].
- **Réserve et P25.**
  - $\mu_j = (\beta_{j'}-\beta_j)\min\bar a$ baisse de 20 %, alors que les sauts de navigation ne changent pas : la couverture baisse.
  - Le budget $B_0$ de $\beta^\star$ est lui-même borné par la faisabilité du nominal à $(1-\beta)$.
- **400 N est-il faisable avec $\beta^\star$ ?**
  - Physiquement oui : $n_{\text{eff}}$ = 1,14 > 1, et 1,12 à $\delta$ = 2 %.
  - Mais le freinage dure environ 3 fois plus longtemps, avec des pertes par gravité bien plus fortes. Avec la même porte et le même allumage, la faisabilité du plan initial et le budget de 274 kg sont **non vérifiés**.
  - De plus, $mg/T_{\max}$ = 0,85 : il resserre la limite $\chi < mg/T_{\max}$, qui est sans problème avec $T_{\min}$ = 150 N ($\chi$ = 0,375).
- **Avis.** Refaire allumage, porte et $\beta^\star$ par T/W. Geler ces réglages n'aurait de sens que comme test de stress déclaré.

## (c) lishkova2024 et li2025throttle

- Ni l'un ni l'autre ne change les énoncés de P25. Chacun vaut une phrase de positionnement.
- **lishkova2024.** Ensembles commandables stochastiques internes pour un divert faisable sous incertitude de **l'état initial seulement** : tube $\chi^2_6$, $\alpha$ = 0,7, aucune incertitude de dynamique (§VII). C'est l'analogue statique de la prop. 4 de P25. P25 traite en plus la re-résolution après des sauts d'estimé, la réserve décroissante et le déficit $\delta$.
- **li2025throttle.** Replanification sous une panne de régulation **connue**, avec une probabilité de faisabilité par ensemble commandable. C'est l'opposé de notre $\delta$, non modélisé et estimé en ligne (phrase V-c).
- **À ajouter à la section** : « Divert feasibility under navigation uncertainty has been certified with stochastic controllable sets [lishkova2024], without thrust uncertainty; replanning under a diagnosed throttling fault [li2025throttle] assumes the fault known. » Je l'insérerai dans la v2 de la section.

## Sortie de calcul (python, 02:35)

```
400 N : abar 0.1333 ; net (b=3%,d=0) 0.0158 ; (d=2%) 0.0132, pole 0.0117 ; n_eff 1.14 / 1.116 ; 1% deficit / marge 0.084 / 0.101
500 N : abar 0.1667 ; net 0.0482 / 0.0448 ; n_eff 1.424 / 1.395 ; 1% deficit / marge 0.035 / 0.037
L=23 s : facteurs position j28 1.09, j36 1.31, j38 1.8 ; L=45 s : 1.19, 1.78, 4.0
McNemar 5/0 p=0.03125 ; 4/0 p=0.0625
```
