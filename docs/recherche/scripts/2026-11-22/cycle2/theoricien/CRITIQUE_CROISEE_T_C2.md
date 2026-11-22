# Critique croisée du cycle 2 (Théoricien, 22 nov., 03:45)

Aucune simulation, et rien d'ouvert dans `run_v3`.

## (1) Abstract v1.9 et plan du papier (Reviewer)

| Point | Verdict | Utilité | Objection |
|---|---|---|---|
| Abstract : « re-solves the braking problem at each navigation update » | **faux** : la replanification a lieu tous les 4 nœuds (180 s), plus au nœud 38, alors que les mesures arrivent à chaque nœud (45 s) [VÉRIFIÉ : `mc_final_vert2.py` l. 329, `replan = set(range(4, N-3, 4)) \| {N-2}`] | 5 | Écrire « re-solves the braking problem every fourth navigation update (180 s) ». |
| « adapts stochastic throttle margins (Ridderhof and Tsiotras) to replanning » | plausible, mais incomplet | 4 | La marge libérée vient de leung2023tdo (mécanisme de P25), et l'allocation de $\beta^\star$ se fait sur les sauts de navigation, pas sur la covariance de commande. Proposer « combines released margins [Leung] with navigation-sized throttle margins [Ridderhof] ». |
| « 12-state EKF with map-bias states » | plausible (9 états + 3 de biais de carte) | 3 | — |
| Portée de l'abstract (biais fixe dans le site ; strapdown 4/20 contre 18/20) | vérifié, conforme à R.7 | 5 | Il manque « TRN from 30 km » dans l'abstract, alors que R.7 le contient : à ajouter (6 mots). |
| Plan §6 : « rien de certifié avant le nœud 28 » | mot interdit (« certif ») | 4 | Écrire « the sufficient test covers no jump before node 28 ». |
| Plan §6 : « sous `nurel`, la condition (C) est nécessaire » | **faux** | 5 | Dans `P25_SECTION_v1/v2`, (C) est **suffisante**. La forme serrée de `NUREL_P25.md` inclut le test et n'est pas celle du papier. Pointer vers `cycle2/theoricien/P25_SECTION_v2.md`, pas vers la v1. |
| Plan §5 : « A‴ = A″ + `nurel` » | vérifié, cohérent avec ma v2 (borne produit renommée BP) | 4 | — |
| Plan §9 (limites) | incomplet | 4 | Il manque latence nulle, $J_2$ et marée au pôle (+1,3 % de $g$), déficit constant, pas de divert, et pas de contrainte de pointage : voir `PORTEE_HYPOTHESES.md` (16 points). Mentionner aussi le mécanisme latéral du filet comme limite du test (conservatif sur la latérale, prop. 4 inapplicable). |

## (2) NOUVEAUTE_v4 (Veille) et (Hλ)

| Point | Verdict | Utilité | Objection |
|---|---|---|---|
| Kerrigan & Maciejowski Th. 1 : $\rho>\lVert\lambda^*\rVert_D$ ; $\ell_1$ demande $\lVert\lambda^*\rVert_\infty$ ; une pénalité quadratique n'est pas exacte | plausible (lu par la Veille, cohérent avec la théorie de la pénalité exacte) | 5 | Le cadre est un QP. Pour notre SOCP, il faut la dualité forte, donc une qualification de Slater, absente près de la limite d'autorité. **(Hλ) mise à jour en (Hλ′)** (amendement v2.1 de `P25_SECTION_v2.md`). |
| Pénalité $\ell_1$ du code de l'atterrissage non localisée | **localisée** : `mc_term_TR.py` l. 130, `lam * cp.sum(cp.abs(nu))`, $\lambda = 10^3$ [VÉRIFIÉ] | 4 | — |
| Phrase EN : « whose reliability rests on the exact-penalty condition » | trop fort | 5 | L'infaisabilité n'est jamais manquée, quel que soit $\lambda$. La pénalité exacte ne sert qu'à exclure les fausses alarmes, et nous ne l'avons pas vérifiée pour $\lambda = 10^3$. Écrire « …used as an infeasibility detector (no infeasibility is missed; false alarms are excluded if the weight exceeds the dual bound [K&M 2000], which we have not verified) ». |
| « notre (Hδ⁺) joue le rôle de leur Hyp. 9 » | **faux** | 4 | L'hyp. 9 de quan2025prisoft borne le saut de la contrainte dure : c'est l'analogue du test de P25 ($m_j\le\mu_j$). (Hδ⁺) est une monotonie de la borne d'autorité ; elle n'a pas d'équivalent chez eux. |
| Point 4 : $\nu\ne0$ peut venir de la région de confiance | vérifié en principe | 4 | C'est aussi une source de fausses alarmes, donc dans le même sens que ci-dessus. |
| Açıkmeşe 2011 non lu | — | 5 | Ce reste bloque l'énoncé de nouveauté ; ne pas écrire « fixed robust partitions [Açıkmeşe 2011] » sans l'avoir lu. |

## (3) PREVISIONS_H5 (Expérimentateur)

- **« Premier saut TRN au nœud 25, juste avant la libération de $\beta^\star$ » : plausible, mais imprécis.** C'est moi qui l'ai écrit au cycle 1, et je le corrige. Le premier plan après le début de la TRN est le nœud 28 : le saut des mesures 25–28 est absorbé **au** nœud de la première libération, pas avant. Le vrai risque est double :
  - (i) $\mu_{28}=(\beta_{24}-\beta_{28})\bar a$ ≈ 0,69 % de $\bar a$ a été alloué pour des sauts de TRN petits, puisqu'avec la TRN à 30 km elle tourne depuis le nœud 4. Avec la TRN à 5 km, le saut horizontal du nœud 28 vaut environ 0,85–2 km à 1σ (jouet `obs_x` du 21 : $\sigma_r$ au nœud 24) ;
  - (ii) $\sigma_{\hat\delta}$ est 1,6 fois plus grand, donc il y a plus de déclenchements avant le nœud 28 sous NG, qui dépense $\beta$ sur la queue. C'est le scénario (C) de `NUREL_P25.md` §1.
- **« Corriger 1 km en 585 s demande ≈ 0,006 m/s², contre 0,12 m/s² de marge latérale » : conclusion plausible, raisonnement faux.**
  - L'horizon au nœud 28 est de 540 s (12 nœuds), et une correction de position de repos à repos demande $4d/T^2$ ≈ 0,014 m/s².
  - Le plan est saturé en norme : il n'existe pas de « marge latérale de 0,12 m/s² » libre.
  - Le test de P25 compare 0,014 à $\mu_{28}$ ≈ 0,0012 m/s² : il ne couvre pas ce saut.
  - En réalité, une correction orthogonale coûte environ $a_h^2/(2a)$ ≈ 0,014² / 0,35 ≈ 0,0006 m/s² < $\mu_{28}$. Elle est donc probablement faisable, à condition que la verticale ne sature pas (`FILET_LATERAL.md`).
  - Utilité 4. La prévision « A‴ 53/60 » reste raisonnable.

## Mise à jour de mes livrables

- `P25_SECTION_v2.md` : amendement v2.1, (Hλ) → (Hλ′).
- Rien d'autre à changer.
