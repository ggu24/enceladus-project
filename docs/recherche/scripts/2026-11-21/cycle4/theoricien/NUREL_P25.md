# Le lemme P25 avec `nurel`, et la comparaison avec A‴ (Théoricien, cycle 4 du 21 nov.)

Sources :
- le patch `scripts/2026-11-21/cycle3/ingenieur/nurel.diff` (lu) ;
- les résultats `prepilote/PP_N.jsonl`, `P3_N.jsonl` et `ingenieur/NUREL.jsonl`, lus pour les champs `nurel.rel`, `hmin_nodes_m` et `fb38` ;
- `bstar.json`, qui donne $\beta^\star$ = 3,0 % aux nœuds 0–24, puis 2,31 / 1,60 / 0,81 / 0 % aux nœuds 28 / 32 / 36 / 38.

Aucun tirage.

## 1. Ce que devient P25 sous `nurel`

**Rappel de P25.** Chaque plan $j$ applique une borne scalaire $a_j=\min(1-\beta_j,1-\hat\delta)$ sur toute sa queue. Le saut d'estimé $\delta x_j$ est absorbable si le certificat $m_j$ est vérifié avec la marge libérée $\mu_j=(\beta_{j-4}-\beta_j)\bar a$. Comme $\beta^\star$ est constant jusqu'au nœud 24, on a $\mu_j=0$ pour $j\le24$ : P25 ne certifie rien avant le nœud 28.

**Ce que fait `nurel`.** Au nœud $j_r$, si $\nu>10^{-3}$, le plan est recalculé avec la borne $1-\hat\delta$. La réserve est mise à zéro pour ce plan seulement : au plan suivant, la borne $1-\beta_j$ revient.

Nouveau symbole : $s_r(k)=1-\lVert u_k^{(r)}\rVert/T_{\max}$, la réserve que le plan de déclenchement laisse réellement au nœud $k$.

**Condition (C).** La faisabilité au sens de P25 est préservée pour toute replanification $j>j_r$ si et seulement si le plan de déclenchement laisse, sur sa queue, au moins la réserve que les plans suivants réimposent, plus ce que demande le saut :
$$s_r(k)\ \ge\ \beta_j-\hat\delta_j^{+}\ +\ g_j(\delta x_j)\qquad \forall\,k\ge j>j_r .$$
- $g_j$ est la borne fermée de P25 (notations du 17 nov.).
- Autrement dit : la réserve libérée ne doit servir que **transitoirement**, sur les nœuds avant la replanification suivante.
- Si (C) est violée, la queue de l'ancien plan est infaisable sous la borne restaurée. `nurel` se redéclenche alors, et à partir de ce nœud on est dans A″ avec $\beta\equiv0$ : $\mu_j=0$, et le certificat ne certifie plus rien.

**Pire cas.**
- Le déclenchement arrive avant la TRN ($j_r\in\{12,16,20,24\}$, $\beta$ = 3 %), et le plan sature sur sa queue ($s_r\approx0$).
- Au nœud 28, la borne restaurée retire 2,31 % d'autorité à un plan qui n'en a plus, au moment même où arrive le saut de la TRN.
- Ordre de grandeur du jouet du cycle 2 : correction de vitesse de 0,4 à 1,4 m/s, et ≈ 1 km de position, ce qui majore la réalité.
- La seule défense restante est un second déclenchement, c'est-à-dire la marge naturelle de la trajectoire.
- La signature de ce cas est un second déclenchement tardif. Il est observé : déclenchements aux nœuds [12, 36] dans 2 tirages, l'un dans PP_N, l'autre dans NUREL.

**Données** [VÉRIFIÉ : champs `nurel.rel`, `hmin_nodes_m`]

| Série | Tirages déclenchés | Nœuds de déclenchement | Redéclenchement |
|---|---|---|---|
| PP_N (graines neuves) | 18/40 | 1er déclenchement aux nœuds 12–24 dans 15 cas sur 18, aux nœuds 4, 28 et 36 une fois chacun | 3/18 : [12, 36], [16, 20], [12, 16] |
| NUREL et P3_N (graines vues) | 16/17 | 12–24 (6 cas sur 6 pour P3_N) | 7/16, dont 3 avec 3 déclenchements |

Effet sur $h_{\min}$ (mêmes champs) :

| Série | Tirages déclenchés : min / médiane | Tirages non déclenchés : min / médiane |
|---|---|---|
| PP_N | 24,4 / 45,5 m | 40,8 / 51,6 m |
| NUREL | 33,4 / 46,4 m | 51,7 m (un seul tirage) |
| P3_N | 21,1 / 46,3 m | — |

- Sur les graines neuves, (C) a tenu empiriquement après un seul déclenchement dans 15 cas sur 18 (pas de redéclenchement), contre 9 sur 16 seulement sur les graines vues.
- La marge consommée se lit dans $h_{\min}$ : environ −6 m en médiane et −16 m au minimum sur PP_N.

**Ordre de grandeur de ce que la libération transitoire permet.** Libérer $\beta$ = 3 % sur un seul intervalle de replanification (4 nœuds, 180 s) donne $0{,}03\times0{,}167\times180\approx$ 0,9 m/s de freinage supplémentaire. C'est l'ordre du freinage manquant dû à $\hat\delta$ sous-estimé (≈ 0,8 m/s, cycle 2).

**Variante proposée : `nurel` local** [SUPPOSÉ, non codée, non testée]. On libère $\beta$ seulement sur les nœuds $[j_r, j_r+4)$, et on impose $\lVert u_k\rVert\le(1-\beta_k)T_{\max}$ au-delà. La condition (C) est alors **vraie par construction**, et P25 reste intact pour les sauts de la TRN.

## 2. `nurel` contre A‴

| | `nurel` | A‴ (borne produit, $U_j$ en minimum courant, $\delta$ dans l'EKF) |
|---|---|---|
| Garantie | aucune après un déclenchement, sauf si (C) est vraie ; (C) peut se vérifier en ligne au moment du déclenchement | probabiliste, au moins $(1-\varepsilon)\times$ la couverture de P25, sous l'hypothèse d'un EKF cohérent |
| Ce qu'il traite | le symptôme ($\nu>0$) | la cause : l'erreur sur $\hat\delta$ n'entame plus $\beta$ |
| Coût | 0 kg mesuré ; $h_{\min}$ médian environ −6 m | 0,4–1,0 % d'autorité avant la TRN à $\delta$ = 0 et ≈ 5,4–6 % au total à $\delta$ = 2 % ; +0,5 à 8 kg [SUPPOSÉ] ; faisabilité du plan initial non vérifiée |
| État | codé ; 15 cas sur 15 rattrapés sur les graines vues ; 40/40 sur les graines neuves ($\underline p_{90}$ ≈ 94 %) | lemme écrit ; ni codé ni testé |

**Mon avis.**
- Pour l'IAC, `nurel` est publiable comme **règle de recouvrement empirique**, pas comme mécanisme garanti, s'il passe un confirmatoire pré-enregistré, avec :
  - la condition (C) énoncée ;
  - le taux de déclenchements multiples (en particulier tardifs) publié ;
  - $h_{\min}$ des tirages déclenchés publié.
- A‴ est publiable comme **lemme**, avec un pilote en perspective, ou dans la version journal.
- Les deux sont compatibles. A‴ réduit la fréquence des déclenchements. `nurel` local (§1) garde P25 intact et serait la version garantie de `nurel`.

## 3. Énoncé pour le papier (5 lignes)

« Sous une IMU tactique (100 µg), l'estimé d'efficacité moteur est contaminé par le biais d'accéléromètre avant que la TRN ne rende ce biais observable. Le déficit sous-estimé consomme alors la réserve de poussée que P25 garde pour les sauts de navigation, et le plan devient infaisable à l'approche de la porte. Libérer la réserve à la demande (`nurel`) rattrape tous les cas observés sans coût mesurable en ergols, mais la faisabilité des replanifications suivantes n'est préservée que si le plan de recouvrement laisse intacte la réserve des nœuds suivants : c'est la condition (C), vérifiable en ligne. Une borne qui sépare les deux réserves, $(1-\beta_k)(1-U_j)$ avec $\delta$ estimé conjointement au biais, rétablit une garantie probabiliste, au prix de 0,4 à 1 % d'autorité avant la TRN. Nous rapportons `nurel` comme une règle empirique validée par un MC pré-enregistré, et non comme une garantie. »
