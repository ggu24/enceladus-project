# RAPPORT — Théoricien, cycle 2 (nuit du 19 nov. 2026), rendu vers 03:55

## (1) Résumé en 5 lignes

1. **Filtre de $\hat\delta$ dimensionné** (DIM_DHAT.md, remis à 03:43). L'écart-type $\sigma_\varepsilon\approx8\cdot10^{-4}$ vient pour l'essentiel du biais d'accéléromètre résiduel ; il est corrélé à ≈ 0,95 avec l'erreur de biais de l'EKF, et cette partie ne crée **aucun saut** : l'ajouter aux sauts de navigation serait un double comptage. Recommandation : RLS de gain $\max(1/k;0{,}3)$, bornes symétriques.
2. **P25 avec $\hat\delta$ démontré** (lemme 0, lemme 1-δ̂, corollaires A et B, proposition C). La libération effective vaut $\tilde r_j=r_j(1-\hat\delta_{j'})-(1-\beta_j)\Delta\hat\delta_j$. En régime, le bruit de $\hat\delta$ consomme 11–15 % de chaque libération avec $g$ = 0,5, et 2–4 % avec un RLS de plancher 0,1.
3. **Correction de ma critique du cycle 1.** Borne $(1-\beta_j)(1-\hat\delta)$ et commande compensée laissent la même capacité exécutée que sans remède, $(1-\beta_j)(1-\delta)\bar a$. A′ est exact, mais **faisable seulement par remodelage** : toute hausse de $\hat\delta$ après l'allumage est prélevée une pour une sur β*, soit ≈ 4 m/s de capacité planifiée à 2 %, contre ≈ 1,5 m/s libérés.
4. **Test a posteriori sur 13 tirages R1 de l'Ingénieur.** Si $\hat\delta$ est déjà présent au plan $j=4$ : 0/6 filet, ν_max médian $9\cdot10^{-4}$. S'il ne l'est pas : 7/7 filet, ν_max médian $6\cdot10^{-2}$. C'est la signature prévue.
5. **Prévisions (a) et (b) écrites et hachées à 03:43.** Ma prévision (b) de 29/30 à δ = 2 % est probablement optimiste, pour la raison du point 3, que je n'avais pas vue avant le hachage. Je ne la révise pas.

## (2) Affirmations

- **A1.** Observation $y_k=\delta-e_u/\lVert u\rVert-\langle\eta_a,u\rangle/\lVert u\rVert^2$, avec $\sigma_w=4{,}4\cdot10^{-4}$ par nœud.
  - [VÉRIFIÉ : `cycle1/ingenieur/dhat/mc_final_vert2.py` l. 45, 56-61 (diff) ; `dim_dhat.out`]
- **A2.** Écart tardif $0{,}02-\hat\delta$ sur 5 graines : écart-type $7{,}8\cdot10^{-4}$, dont ≈ $7{,}4\cdot10^{-4}$ de biais ($\lvert e_u\rvert\sim1{,}3\cdot10^{-4}$ m/s²). Ce terme n'est réductible ni par le gain ni par la durée.
  - [VÉRIFIÉ : DHAT_1000_1004.jsonl, n = 5 ; SUPPOSÉ : représentatif]
- **A3.** Gain $g$ : bruit blanc en régime $\sigma_w\sqrt{g/(2-g)}$ et transitoire $\bar a\Delta t\delta/g$, soit 0,31 m/s à 2 % avec $g$ = 0,5 et 0,15 m/s en RLS. Les bornes [0 ; 0,2] biaisent $\hat\delta$ de $+2\cdot10^{-4}$ à δ = 0.
  - [VÉRIFIÉ : dim_dhat.out (simulation scalaire, 20 000 tirages)]
- **A4 (lemme 0).** Sous A′, l'écart vrai − estimé suit la même dynamique qu'en A. La composante de $b_a-\hat b$ le long de $u$ disparaît de la dérive estimé − plan. Le saut vaut $\delta x^{\text{nav}}+\delta x^{\tilde\varepsilon}$, où $\tilde\varepsilon$ ne contient que le transitoire et le bruit blanc filtré.
  - [VÉRIFIÉ : algèbre sur le code ; SUPPOSÉ : premier ordre, $\lVert u\rVert$ constant par nœud]
- **A5.** Seul vrai risque de double comptage : réinjecter $\hat\delta$ dans l'EKF (`dimu=0`, ou un état δ à côté de $b_a$). δ et $b_{a,\parallel}$ ne sont pas séparables sur l'arc saturé, où la direction de $u$ est fixe.
  - [VÉRIFIÉ : algèbre]
- **A6 (lemme 1-δ̂).** Certificat $[m_j(\delta x^{\text{nav}})+\bar m_j(\delta x^{\tilde\varepsilon})](1+\alpha\bar a_{\max}T_j)\le\tilde r_j\min\bar a$. La preuve passe par la sous-additivité de $m_j$ et reprend v2 §4.4. La masse plus faible due au débit compensé est d'effet favorable sur la faisabilité.
  - [VÉRIFIÉ : preuve écrite dans LEMME_P25_DHAT.md]
- **A7.** En régime, les sauts $\delta x^{\tilde\varepsilon}$ sont à 3σ de 0,014 m/s et 1,3 m sur 180 s, contre une boîte de 0,5 m/s et 30 m : ils sont absorbés.
  - [VÉRIFIÉ : lemme_check.out ; boîte `mc_term_TR.py:73`]
- **A8 (corollaire B).** Avec β* ($r_j=0$ pour $j\le24$), une marche $\Delta\hat\delta\approx\delta$ rend $\tilde r_{j_1}<0$. La capacité exécutée sous A′ est identique à celle obtenue sans remède. A′ ne réussit que si le plan peut se remodeler.
  - [VÉRIFIÉ : algèbre ; `cycle2/ingenieur/CHK_FEAS.txt` (faisable depuis l'allumage à 2 %, +6,7 kg) ; VERT_vii trace (jeu ≈ 0,6 m/s au nœud 12)]
- **A9.** Sur R1 (A′, δ = 2 %, graines 1000–1012), on oppose les tirages avec $\hat\delta^{\text{pl}}_4>0$ (n = 6) à ceux avec $\hat\delta^{\text{pl}}_4=0$ (n = 7) :
  - filet : 0 contre 7 ;
  - ν_max médian : $8{,}7\cdot10^{-4}$ contre $6{,}0\cdot10^{-2}$ ;
  - réussis (champ `ok`) : 5 contre 4.
  - [VÉRIFIÉ : split_r1.out ; exploratoire, vu après mon hachage, groupes non randomisés]
- **A10 (proposition C).** Avec un $\hat\delta^{\text{pl}}$ non croissant, initialisé à une borne a priori, $\tilde r_j\ge0$ partout et le certificat est rétabli. Cela équivaut à $B_0\to B_0+\delta_{\text{prior}}$ ; c'est le cas R4′ (`dh0=0.02`) de l'Ingénieur.
  - [VÉRIFIÉ : algèbre ; SUPPOSÉ : coût en ergols non chiffré]
- **A11.** À budget fixe de 3 %, aucune réallocation de β* ne couvre la marche de δ = 2 % : elle coûte ≈ 4 m/s, pour 1,5 m/s libérables. La seule réallocation utile vise la partie blanche, environ $10^{-3}$ par libération. Baisser le gain après convergence est moins cher.
  - [VÉRIFIÉ : calcul ; SUPPOSÉ : arc saturé sans remodelage]

## (3) Résultats

- **Dimensionnement** : voir le tableau de DIM_DHAT §2. Pertinence Encelade : 4. Un accéléromètre de qualité navigation suffit ; la limite vient du biais, pas du bruit.
- **Lemme** : LEMME_P25_DHAT.md. Pertinence : 5, car c'est le cœur de la sous-section P25 du papier.
- **Phrase démontrée pour le papier** : LEMME §5. Le certificat s'applique avec la libération effective. Le biais résiduel ne crée aucun saut. Le déficit consomme la réserve une pour une : il n'est couvert que s'il est connu avant la phase remodelable, par exemple calibré pendant la désorbitation.
- **Prévisions** (PREVISIONS_C2.md, sha256 `5e629b7a…19606`, 03:43:35) :
  - (a) seuil sans remède de 50 % de réussite à δ ≈ 0,75 % ; 0,5 % → 27/30, 1 % → 4/30, 1,5 % → 0/30 ;
  - (b) A′ : 29/30 à 2 %, +0,1 kg à δ = 0.
  - Confrontation au rapport final des agents.

## (4) Ce qui n'a pas marché

- **Ma prévision (b) est probablement fausse à δ = 2 %.** J'avais traité le transitoire en Δv exécuté (0,3 m/s) au lieu de la marche de la borne (≈ 4 m/s de capacité planifiée).
  - J'ai trouvé l'erreur en écrivant le corollaire B, à 03:47, puis en lisant le PLAN amendé de l'Ingénieur, qui avait fait le même constat sur ses tirages.
  - Mes prévisions étaient déjà hachées : je ne les révise pas, puisque j'ai vu R1 avant toute révision.
- Le coût en ergols de la proposition C n'est pas chiffré.
- La version probabiliste avec des $\Delta\hat\delta_j$ corrélés n'est pas traitée ; la borne de Boole reste valable.

## (5) Livrables (chemins absolus)

- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/theoricien/DIM_DHAT.md
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/theoricien/PREVISIONS_C2.md
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/theoricien/SHA_PREVISIONS_C2.txt
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/theoricien/LEMME_P25_DHAT.md
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/theoricien/dim_dhat.py (+ dim_dhat.out)
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/theoricien/lemme_check.py (+ lemme_check.out)
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle2/theoricien/split_r1.py (+ split_r1.out)

**Nouveaux symboles** : $g_k$, $g_{\min}$, $\sigma_w$, $e_u$, $\sigma_\varepsilon$, $\Delta V_\varepsilon$, $\hat\delta_k$, $\hat\delta^{\text{pl}}_j$, $\Delta\hat\delta_j$, $\tilde r_j$, $\tilde\mu_j$, $\tilde\varepsilon_k$, $\bar m_j$, $\delta_{\text{prior}}$, $S_{j_1}$ (jeu du plan).

## (6) Papiers inaccessibles

Aucun papier consulté ce cycle. Prékopa 1973 reste inaccessible (cf. v2).

## (7) Questions pour Aug

1. Une calibration de la poussée pendant la désorbitation (nœuds 0–2, à ≈ $T_{\max}$) est-elle réaliste pour ENCORE ? Elle certifie le remède (proposition C, R4′).
2. Le papier doit-il revendiquer la tolérance à un déficit **estimé** (avec un plan j = 4 informé), ou seulement documenter la limite $\delta\lesssim\delta_{\max}$ sans remède ?
3. Faut-il ajouter un plan supplémentaire juste après la 1re poussée ? Il est peu coûteux, et le corollaire B le recommande.
