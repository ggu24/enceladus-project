# Pourquoi A″ rate la porte sous une IMU à 100 µg (Théoricien, cycle 2 du 21 nov., analyse post hoc et exploratoire)

Données : `scripts/2026-11-21/confirmatoire/res_L2A/CONF_L2.jsonl` (102 tirages, dont 9 filets), comparé aux séries à $s_b$ par défaut (`SB = 3e-4` m/s² ≈ 31 µg) : `A2P_P1`, `A2P_P3` (19 nov.), `E1` (20 nov.), et aux séries à 100 µg `S2`, `S3`, `STRESS` (20 nov.). Le jouet est `saut_trn.py`. Aucun MC ; les calculs prennent moins de 5 s CPU.

## 1. L'hypothèse du coordinateur (des sauts de navigation plus grands que ce que couvre $\beta^\star$) n'explique qu'une partie

**Ce qui la soutient**

- Le champ `innov`, c'est-à-dire l'écart normalisé $\lvert\hat x_j - X_{\text{ref}}(t_j)\rvert/S_x$ (`mc_final_vert2.py` l. 359), est 1,4 à 1,8 fois plus grand à 100 µg qu'à 31 µg :

| Série | $s_b$ | `innov` médian au nœud 16 | au nœud 24 |
|---|---|---|---|
| P1, P3, E1 | 31 µg | 0,062–0,076 | 0,033–0,040 |
| S2, S3, CONF | 100 µg | 0,106–0,109 | 0,040–0,049 |

- Le virtual control (variable d'écart $\nu$ du sous-problème convexe, champ `nu`) dépasse 1e-3 entre les nœuds 16 et 24 dans 0/30 tirages de P1, P3 et E1, mais dans 11/30 (S2), 4/30 (S3) et 31/102 (CONF).
- Le jouet (navigation seule, modèle de l'EKF à 9 états) donne, à l'arrivée de la TRN (nœud 25), un saut horizontal de position de 656 m à 31 µg contre 1 032 m à 100 µg (×1,6). La correction de vitesse horizontale cumulée sur les nœuds 25–28 passe de ≈ 0,43 à ≈ 1,36 m/s (×3). [VÉRIFIÉ : `saut_trn_sortie.txt`]
  - Ces valeurs absolues sont des majorants : le jouet ignore l'information horizontale que donne l'altimètre quand la verticale locale est inclinée par rapport à l'axe z du site [SUPPOSÉ].

**Ce qui la contredit**

- $\nu$ devient non nul dès les nœuds 12–20 dans les 9 filets, donc **avant** la TRN ($h$ > 5 km).
- La navigation à la porte est bonne.
- Un saut de 1 m/s n'explique pas une erreur de 8 m/s à la porte.

## 2. Le mécanisme dominant : $\hat\delta$ sous-estimé avant la TRN (point 3 du lemme 0″)

**Ce que montrent les données** [VÉRIFIÉ : champ `dh_plan`, comparé au $\delta$ du tirage]

- $\lvert\hat\delta - \delta\rvert$ médian aux nœuds 12 / 16 / 20 :

| Série | Nœud 12 | Nœud 16 | Nœud 20 |
|---|---|---|---|
| Filets (CONF) | 0,74 % | 0,67 % | 0,45 % |
| Autres tirages du confirmatoire | 0,29 % | 0,18 % | 0,11 % |
| P1 (31 µg) | 0,08 % | 0,10 % | 0,08 % |

- **Dose-réponse** : on prend le maximum de $\lvert\hat\delta-\delta\rvert$ sur les nœuds 12–20.

| Maximum de l'erreur | Filets |
|---|---|
| < 0,3 % | 0/40 |
| 0,3–0,5 % | 2/30 |
| ≥ 0,5 % | 7/32 |

- **Signe** : dans les 9 filets, $\hat\delta - \delta$ est **négatif**, de −0,4 à −1,3 % aux nœuds 8–20, y compris pour 1173. Le déficit est donc sous-estimé : le guidage croit disposer de plus de poussée qu'il n'en a.

**Explication de 1173** ($\delta$ = −1,12 %, $\hat\delta$ = −1,86 % au nœud 12). La commande compensée vaut $u/(1-\hat\delta) = u/1{,}0186$ et la poussée réelle $1{,}0112$ fois la commande, soit $0{,}993\,u$ : le véhicule livre 0,7 % de moins que ce qui est planifié. La borne vaut $1-\beta_j$ (car $\hat\delta<0$). C'est le même mécanisme que pour les autres filets ; le signe de $\delta$ n'y joue aucun rôle.

**Ordre de grandeur** (lemme 0″). On a $\hat\delta - \delta \approx -b_\parallel/\lVert u\rVert$, avec $b_\parallel$ la projection axiale du biais résiduel. Une erreur de −0,7 % correspond à $b_\parallel \approx$ 0,007 × 0,165 m/s² ≈ 120 µg, soit environ 1,2σ d'un biais de 100 µg par axe. C'est une queue fréquente, cohérente avec 9 % de filets. Le jouet du cycle 1 donnait $\sigma_\delta$ = 0,5–0,85 % avant la TRN.

**Chaîne causale proposée** [PLAUSIBLE, non testée causalement]

1. La poussée livrée est sous-estimée d'environ 0,7 % pendant les nœuds 8–24, soit ≈ 0,8 m/s de vitesse non freinée.
2. Quand la TRN arrive, $\hat\delta$ remonte d'un cran (+0,4 à +1 % entre les nœuds 16 et 28), au moment même où $\beta^\star$ libère sa réserve (2,3 % → 0). C'est le scénario d'échec de A′ du 19 nov. : une marche de l'estimé quand la trajectoire n'a plus de jeu.
3. Les sauts de navigation, ×1,5 à 3 (section 1), aggravent l'effet.
4. Le plan devient infaisable. $\nu$ croît jusqu'à 0,02–0,19 au nœud 38, le plan « triche » par le virtual control, et la porte est manquée de 8–9 m/s.

Le certificat P25 ($m_j$ indépendant de $\delta$) couvre les sauts d'estimé $\delta x_j$, mais **pas une marche de $\hat\delta$**, qui change la borne elle-même.

## 3. Conséquences

- **Réallouer $\beta^\star$ pour 100 µg seulement ne suffit pas.** Il faut aussi couvrir l'incertitude de $\hat\delta$ :
  - borne $\min(1-\beta_j,\ 1-\hat\delta-k\,\sigma_{\hat\delta}(j))\,T_{\max}$ ;
  - $\sigma_{\hat\delta}(j) \approx \sigma(b_\parallel)/\lVert u\rVert \approx$ 0,6 % avant la TRN et 0,05 % au nœud 38 (jouet du cycle 1) ;
  - avec $k$ = 1–2, cela fait +0,6 à +1,2 % de réserve avant la TRN, pour un coût de quelques kg [SUPPOSÉ : par analogie avec les +3,8 kg de A″ à 2 %, non calculé].
  - Nouveau symbole : $\sigma_{\hat\delta}(j)$.
- Autres remèdes, au choix :
  - (b) $\delta$ comme état de l'EKF, qui garde la corrélation entre biais et $\delta$ ;
  - (c) exigence d'IMU $s_b \lesssim$ 30–50 µg, qui ramène au régime du 20 nov. (P1 : $\lvert\hat\delta-\delta\rvert$ p90 0,2 %) ;
  - (d) $\hat\delta$ tenu au prior jusqu'à la TRN. Mais A seul échoue au-delà de 0,7 %, donc il faut alors la réserve de (a).

## 4. Tirages de vérification proposés (après P3 ; ≤ 60 ; à hacher)

Les 9 graines de filet sont rejouées, plus 9 non-filets appariés (même strate de $\delta$) et 12 graines neuves à partir de 2400 [à vérifier libres].

| Test | Ce qu'il change | Ce qu'il tranche |
|---|---|---|
| T-oracle | $\hat\delta=\delta$ exact (petit patch : « dhat oracle ») | si les filets disparaissent, c'est $\hat\delta$ ; s'ils restent, ce sont les sauts de navigation |
| T-31 | même graines, prior et biais vrai à 31 µg | — |
| T-k | borne $1-\hat\delta-2\sigma_{\hat\delta}$ | remède (a), coût en ergols apparié |

**Prévision** : T-oracle et T-31 suppriment au moins 7 des 9 filets ; T-k en supprime au moins 6, pour +1 à +3 kg.
