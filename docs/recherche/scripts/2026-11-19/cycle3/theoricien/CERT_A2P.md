# CERT_A2P — certificat P25 pour A″ évalué sur des plans réels (Théoricien, cycle 3, 19 nov. 2026)

Scripts : `cert_a2p.py` → `cert_a2p.out` ; `cert_c.py` → `cert_c.out` (exécutés ce cycle, < 5 s chacun). Données : `CERT_L2.jsonl` (copie de `docs/recherche/scripts/2026-11-17/cycle2/theoricien/CERT_L2.jsonl` : 20 graines L2 × 10 replanifications, certificat exact $m_j$ calculé par `cert_run.py` du 17 avec les vraies matrices `A.zoh_holdT`, et marge $\rho_j=\min_k((1-\beta_j)\bar a_k-\bar\sigma_k)/\bar a_k$). Profil β* : `bstar.json` du 17 (2,995 % jusqu'au nœud 24 ; 2,31 / 1,60 / 0,81 / 0 % aux nœuds 28 / 32 / 36 / 38).

## 1. Ce qui est calculé
- **A″** : borne de planification $\min(1-\beta_j,\,1-\hat\delta_j)\,T_{\max}$, soit $\beta^{\text{eff}}_j=\max(\beta_j,\hat\delta^{\text{pl}}_j)$ ; commande compensée $u/(1-\hat\delta)$, jamais plafonnée puisque $(1-\beta^{\text{eff}})\le1-\hat\delta$.
- **Libération effective** : $\tilde r_j=\beta^{\text{eff}}_{j'}-\beta^{\text{eff}}_j$ (CRITIQUE du cycle 2, C1).
- **Marge de la référence sous la nouvelle borne** : la référence A″ est la référence du 17, écrêtée à $(1-\beta^{\text{eff}}_{j'})\bar a$. On en déduit exactement
  $$\tilde\rho_j=\min_k\max\big(a_k,\tilde r_j\big)=\max\big(\rho_j-(\beta^{\text{eff}}_j-\beta_j),\ \tilde r_j\big),\qquad a_k:=1-\beta^{\text{eff}}_j-\bar\sigma_k/\bar a_k .$$
  [VÉRIFIÉ : algèbre ($\min_k\max(a_k,c)=\max(\min_ka_k,c)$) ; SUPPOSÉ : forme écrêtée de la référence.] La variante « rigoureuse », sans hypothèse d'écrêtage (on garde seulement $\tilde r_j$ quand $\beta^{\text{eff}}_j>\beta_j$), donne les mêmes chiffres à 1 point près (`cert_a2p.out`, mode `rig`).
- **Test** : c'est le test L du 17, $m_j\le\tilde\rho_j$.
  - Le facteur $(1+\alpha\bar a_{\max}T_j)\le1{,}08$ est omis, comme au 17.
  - $m_j$ est le **saut de navigation de la configuration du 17**. Le lemme 0 (LEMME_P25_DHAT §2) dit qu'à état égal, sa loi est celle de A, puisque la partie biais de $\varepsilon$ ne crée pas de saut.
  - [SUPPOSÉ : à δ = 2 %, la trajectoire A″ diffère (plongée), donc les $m_j$ réels ne sont pas ceux-là.]
- **Modèle de $\hat\delta$** (DIM_DHAT) :
  - $\hat\delta=\delta+b+$ bruit RLS, avec un biais $b\sim\mathcal N(0;7{,}4\cdot10^{-4})$ constant par graine ;
  - gain plancher $g=0{,}3$ et $\sigma_w=4{,}4\cdot10^{-4}$ par nœud ;
  - 400 réalisations par saut ;
  - variante « gel » : $\hat\delta^{\text{pl}}_{38}=\hat\delta^{\text{pl}}_{36}$, recommandé au cycle 2 pour (H7).

## 2. Résultats (variante écrêtée, bruit de $\hat\delta$, gel au nœud 38)

Sauts certifiés, en nombre (espéré) sur 20 graines :

| δ | j = 4…24 | j = 28 | 32 | 36 | 38 | total /200 | nœuds 28–38 /80 | $\tilde r_j$ médian aux nœuds 28 / 32 / 36 / 38 (%) |
|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 19 | 20 | 19 | 20 | 39,0 % | **97,5 %** | 0,685 / 0,710 / 0,790 / 0,804 |
| 0,8 % | 0 | 19 | 20 | 19 | 17,6 | 37,8 % | **94,5 %** | 0,685 / 0,710 / 0,790 / **0,010** |
| 2 % | 0 | 19 | 17,3 | **4,9** | 17,0 | 29,1 % | **72,7 %** | 0,685 / **0,311** / **0,001** / **0** |

[VÉRIFIÉ : cert_a2p.out ; à δ = 0, on retrouve exactement la colonne L de `ana_L2.txt` du 17 (19/20/19/20, 0 aux nœuds 4–24)]

**Variantes** (`cert_a2p.out`, nœuds 28–38) :
- **sans gel au nœud 38** : 91,3 % à 0,8 % et **62,9 %** à 2 %. Le nœud 38 tombe à 15 et 8,8 sur 20, car $\tilde r_{38}=\hat\delta_{36}-\hat\delta_{38}<0$ une fois sur deux. **Le gel vaut 10 points à 2 %.**
- **sans bruit de $\hat\delta$** : 95,0 % et 73,8 %.

## 3. Lecture : ce que coûte le déficit
- **Nœuds 4–24** : rien n'est certifié, avec ou sans δ. β* y est constant, donc $r_j=0$ : c'est la limite connue de v2 (corollaire B, CRITIQUE du 17). Le déficit n'y change rien, car $\hat\delta\le\beta_j$ = 3 %.
- **À 0,8 %** (niveau Apollo 14 en valeur absolue) : la perte est **seulement au nœud 38**.
  - $\beta_{36}=0{,}81$ % ≈ δ, donc $\tilde r_{38}\approx0$.
  - On ne certifie que les sauts déjà absorbés par la boîte terminale ($m_{38}=0$ pour 18 graines sur 20, `CERT_L2.jsonl`).
  - Coût : 3 points de couverture.
- **À 2 %** : les nœuds 36 et 38 n'ont plus aucune libération, et le nœud 32 n'en a plus que 44 %. Sur les 80 sauts tardifs, 20 perdent leur certificat.
  - Ce sont les sauts **non triviaux** : au nœud 36, 19 → 5, il ne reste que les $m\approx0$.
  - Le certificat au nœud 38 ne tient que par l'absorption dans la boîte ($w_r$ = 30 m, $w_v$ = 0,5 m/s), et non par une réserve.
- **Règle générale** : sous A″, la marge physique totale est $\beta_0-\delta$ ; tout nœud $j$ tel que $\beta_{j'}\le\delta$ a $\tilde r_j=0$. Avec β*, cela fait :
  - 0 nœud pour $\delta<0{,}81$ % ;
  - 1 nœud (38) pour $0{,}81\le\delta<1{,}6$ % ;
  - 2 nœuds (36, 38) pour $1{,}6\le\delta<2{,}31$ %.
- **Faux positifs déjà connus du 17** (`ana_L2.txt`) : 9 sauts certifiés au nœud 36 ont $\nu>10^{-3}$. Ce n'est **pas** un défaut du certificat : (E), la faisabilité exacte de $\mathcal P_j$, y est vraie, et c'est la 1re itération pénalisée du SCvx qui renvoie $\nu>0$. Ils sont comptés comme certifiés ici aussi.

## 4. Limites
- $m_j$ ne vient que de 20 graines, sur la configuration du 17 (L2) et non sur la configuration A finale (`ebias=1`). [SUPPOSÉ : même ordre]
- Les $m_j$ sous A″ à 2 % ne sont pas mesurés. Pour cela, il faudrait instrumenter `mc_final_vert2.py` (dhat = A″) avec `cert_run.py`. **Proposition pour le run du 20** : 10 graines, environ 4 min ; c'est un calcul long, hors de mon budget de 2 min.
