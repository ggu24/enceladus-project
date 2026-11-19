# PROP_C — proposition C chiffrée : réserve redimensionnée pour le déficit de poussée (Théoricien, cycle 3, 19 nov. 2026)

Sources :
- `propc.py` → `propc.out` : SCvx depuis l'état d'allumage nominal NRHO L2, même protocole que `cycle2/ingenieur/chk_feas.py`, $\beta_0$ = 2,995 % constant sur le plan comme le plan initial de A.
- `alloc/l4_alloc.py` : copie de `docs/recherche/scripts/2026-11-16/cycle1/theoricien/l4_alloc.py`, allocation log-concave à budget fixe, `eps=0.05 eN=0 jmin=28`. Le nominal utilisé est `nominal_NRHO_L2.pkl` de `cycle2/ingenieur/work`. **Contrôle de défaut** : à $B_0$ = 3 %, il reproduit `bstar_B0.03_j28.json` octet pour octet (`cmp` : IDENTIQUE) [VÉRIFIÉ].
- `cert_c.py` → `cert_c.out` : couverture, même méthode que CERT_A2P.md.

Deux lectures de « $B_0\to B_0+\delta_{\text{prior}}$ » :
- **C1** : même règle A″, $\beta^{\text{eff}}=\max(\beta_j,\hat\delta)$, mais β* réalloué à budget $B_0+\delta_{\text{prior}}$.
- **C2** (proposition C du cycle 2) : réserve additive $1-(1-\beta^\star_j)(1-\hat\delta^{\text{pl}}_j)$ avec $\hat\delta^{\text{pl}}_0=\delta_{\text{prior}}$, puis $\hat\delta^{\text{pl}}_j=\min(\hat\delta^{\text{pl}}_{j'},\hat\delta_j+\kappa\sigma_\varepsilon)$, où $\kappa\sigma_\varepsilon$ = 0,24 % ($3\sigma$, DIM_DHAT).

## 1. Profils réalloués (C1) [VÉRIFIÉ : alloc/bstar_B*_j28.json]

| $B_0$ | β aux nœuds 0–24 / 28 / 32 / 36 / 38 (%) | $F_j$ (borne fermée $g_j$, 16 nov.) aux nœuds 28 / 32 / 36 / 38 | $\prod F_j$ |
|---|---|---|---|
| 3 % (β*) | 2,995 / 2,31 / 1,60 / 0,81 / 0 | 0,30 / 0,31 / 0,20 / 0,19 | 0,0034 |
| 3,8 % | 3,79 / 2,97 / 2,08 / 1,05 / 0 | 0,43 / 0,48 / 0,36 / 0,33 | 0,024 |
| 5 % | 5,00 / 3,96 / 2,87 / 1,47 / 0 | 0,58 / 0,63 / 0,61 / 0,61 | 0,137 |

La borne fermée $g_j$ est très conservatrice : $F_j\approx0{,}2$–0,3 à 3 %, contre 97,5 % de sauts certifiés par le $m_j$ exact.

## 2. Couverture du certificat exact, nœuds 28–38 (80 sauts) [VÉRIFIÉ : cert_c.out]

| Variante | δ = 0 | δ = 0,8 % | δ = 2 % |
|---|---|---|---|
| A″, β* ($B_0$ = 3 %) | 97,5 % | 94,5 % | 71,9 % |
| C1, $B_0$ = 3,8 % | 100 % | 99,5 % | 83,4 % (nœud 36 : 9,7/20) |
| C1, $B_0$ = 5 % | 100 % | 100 % | 95,8 % ($\tilde r_{38}=0$) |
| C2, $\delta_{\text{prior}}$ = 0,8 % | 97,6 % | 97,5 % | (hors hypothèse δ ≤ δ_prior) |
| C2, $\delta_{\text{prior}}$ = 2 % | 97,6 % | 97,6 % | **97,5 %** |

- **C1 ne règle pas le nœud 38.** Sous A″, $\tilde r_{38}=\max(\beta_{36},\hat\delta)-\hat\delta=0$ dès que $\beta_{36}\le\delta$. Seul un $\beta_{36}>\delta+r_{38}$ le règle. L'allocation donne $\beta_{36}\approx0{,}28\,B_0$ (1,05 % à 3,8 %, 1,47 % à 5 %), donc il faut $B_0\gtrsim(\delta+0{,}8\ \%)/0{,}28$, soit ≈ 10 % à δ = 2 % [VÉRIFIÉ : rapport des profils ; extrapolation linéaire SUPPOSÉE]. Le certificat au nœud 38 n'y tient que par la boîte.
- **C2 restaure exactement la couverture de δ = 0** pour tout $\delta\le\delta_{\text{prior}}$ : $\tilde r_j\ge r_j(1-\hat\delta^{\text{pl}})$, car $\Delta\hat\delta^{\text{pl}}\le0$ (proposition C).

## 3. Coût en ergols au nominal (δ = 0), plan déterministe [VÉRIFIÉ : propc.out ; référence 216,432 kg, ν ≈ 7e-12]

| Cas | $\delta_{\text{prior}}$ = 0,24 % | 0,8 % | 2 % |
|---|---|---|---|
| Statique : borne $(1-\beta_0)(1-\delta_{\text{prior}})$ sur tout le vol (≈ C1 jusqu'au nœud 28 ; majorant de C1) | +0,16 kg | **+1,03 kg** | **+6,72 kg** |
| C2 libéré au nœud 4 jusqu'à 0 (δ̂ convergé sur la 1re poussée) | +0,06 kg | +0,79 kg | +5,10 kg |
| C2 libéré au nœud 4 jusqu'au résidu κσ = 0,24 % | — | **+0,92 kg** | **+5,16 kg** |

Tous les cas ont $\nu\le2\cdot10^{-10}$ (faisables). Les SCvx « libérés » s'arrêtent à 30 itérations (plafond) : les coûts sont donc des **majorants** de l'optimum [SUPPOSÉ : non convergé au sens strict].

Lecture :
- **Le coût de C2 est presque entièrement payé pendant la 1re poussée (nœuds 0–2).** La libérer au nœud 4 ne rend que 0,24 kg sur 1,03 (0,8 %) et 1,6 kg sur 6,7 (2 %). La géométrie de l'arc balistique 3–8 est déjà fixée par une 1re poussée réduite, et le freinage saturé 9–39 en hérite.
- **Remède suggéré** (non testé, SUPPOSÉ) : appliquer $\delta_{\text{prior}}$ seulement à l'arc saturé, avec une borne variable dans le temps dans le plan 0. La 1re poussée ($\hat\delta$ y est mesuré) reste à $(1-\beta_0)$. Le coût devrait alors tomber vers la valeur « libérée », voire au-dessous.
- **Sous déficit réel δ = δ_prior**, C2 vole avec la capacité $(1-\beta^\star)(1-\delta)$ et garde toute la réserve β* pour la navigation.
  - Le coût déterministe à δ = 2 % est +6,7 kg (le même plan que le cas statique, `CHK_FEAS.txt` de l'Ingénieur : 223,15 kg).
  - En MC, la variante voisine R4′ (`dh0=0.02`, A′) a coûté +12,5 kg, 29/30 (`STATS_APRIME.txt`), mais avec le repli (b) défectueux.
  - Comparaison : `dhat=1` (≈ A″) coûte +4,0 kg à 2 %, 30/30, avec une couverture de 72 % seulement.

## 4. Recommandation
- **Pour le papier** : A″ (coût ≈ 0 à δ = 0, P25 avec $\beta^{\text{eff}}$) **et** C2 avec $\delta_{\text{prior}}$ = 0,8 %, soit l'enveloppe « de vol » d'Apollo 14 en valeur absolue.
  - Coût au nominal : ≤ +0,9 kg (0,4 % des 216 kg) ; couverture du certificat restaurée à 97,5 % pour |δ| ≤ 0,8 %.
  - Au-delà, A″ continue de fonctionner (MC) sans certificat complet aux nœuds 36–38.
- $\delta_{\text{prior}}$ = 2 % coûte 5–7 kg au nominal (2,4–3,1 % des ergols, environ un quart de la marge de 274 − 221 ≈ 53 kg) : c'est cher pour un gain de certificat sur deux nœuds.
