# THEORIE_C1 — Théoricien, nuit du 20 nov. 2026, cycle 1

Sigles : EKF (filtre de Kalman étendu), RLS (moindres carrés récursifs), TOF (durée de vol), SCvx (programmation convexe séquentielle), RTI (itération temps réel), CP (Clopper-Pearson), MC (Monte-Carlo), TRN (navigation relative au terrain).
Notations : table de ROADMAP.md et LEMME_P25_DHAT (19 c2). **Nouveaux symboles** (à reporter) : $T^\star(c)$ (TOF minimale faisable du freinage quand la poussée réelle planifiée est bornée par $c\,T_{\max}$) ; $\eta:=-\,d\ln T^\star/d\ln c$ (élasticité) ; $c_0:=1-\beta$ ; $c'$, $c''$ (autorité réelle planifiée sous A′, A″) ; $\mu_T:=\ln(T_f/T^\star(c_0))$ (marge de TOF du nominal).

Prévisions écrites et hachées avant tout résultat de l'Expérimentateur : `PREVISIONS_C1.md` (sha256 37b3963c…, 02:21:26 CET). Plan du pilote de certificat : `PLAN_CERT.txt` (haché avant le 1er tirage), écart déclaré dans `PLAN_CERT_ECARTS.txt`.

---

## 1. Certificat exact $m_j$ sous A″

### 1.1 Les jsonl d'hier ne suffisent pas
- `A2P_P1/P3/P5.jsonl` (trace=1) contiennent par replanification : `j, h_m, innov, Dj, k, nu, err_r_m, err_v, ez_m, evz, sz_m`, plus `dh_plan` et `gplan`. [VÉRIFIÉ : lecture des clés de la 1re ligne de A2P_P1.jsonl]
- $m_j$ est la valeur d'un SOCP (`cert_run.py` du 17, mode `m`), qui demande à chaque replanification $(t_{j:},\hat x_j,\bar X,\bar W,\Delta_j,\mathrm{TF})$ : plan précédent décalé, état estimé, région de confiance, borne. **Rien de cela n'est dans les jsonl.** Le certificat ne peut donc pas être recalculé hors ligne.
- Deux options pour le cycle 2 :
  - (a) **Hook non intrusif** `cert_vert2.py` (écrit et testé ce cycle, ci-dessous) : à lancer tel quel par l'Ingénieur.
  - (b) Option de trace `dumpcert=1` dans `mc_final_vert2.py` : sauvegarder `t[j:]`, `xhj`, `Xs`, `W`, `Dj`, `TF[0]` et `DHP[0]` au 1er appel RTI de chaque replanification (l. 328), dans un `.npz` par graine (≈ 10 × 40 × 11 flottants, < 50 ko). Le Théoricien peut alors calculer $m_j$ hors ligne (≈ 1 s par replanification).

### 1.2 Pilote exécuté (rejeu, aucune graine nouvelle)
- **Script** : `work/cert_vert2.py`, adapté de `cert_run.py` du 17. Différences :
  - il appelle le `M.sub` d'origine ;
  - il reproduit les contraintes actuelles (plancher, `hsub`, porte, boîte SOFT) ;
  - la borne vaut `TF[0]` = min(1−β_j, 1−δ̂), donc $\rho_j$ est la marge exacte de la **vraie** référence A″, sans l'hypothèse d'écrêtage d'hier.
- **Identité** : ok, ergols et h_min sont identiques à A2P_P1 (2000–2002) et A2P_P3 (2000–2001), au chiffre près. [VÉRIFIÉ : sorties `log_*.txt` comparées aux jsonl]
- **Coût** : environ 45–55 s CPU par graine (+30 % par rapport au tirage seul).
- **Limites** :
  - les replanifications en mode `scvx` (saut de δ̂ > 0,005, en général au nœud 8) ne sont pas certifiées, car aucun appel RTI n'a lieu ;
  - $T_{\min}$ = 0 dans cette configuration ;
  - le facteur $(1+\alpha\bar a_{\max}T_j)$ est omis, comme au 17.

### 1.3 Résultats

**Échantillon** : 15 rejeux (graines 2000–2004 × δ ∈ {0 ; 0,8 ; 2} %), soit 140 replanifications avec $m_j$, dont 60 aux nœuds 28–38. Sources : `work/ana_cert.out` et `work/CERT_A2P_d*.jsonl`.

**Sauts certifiés aux nœuds 28–38** :

| δ | 28 | 32 | 36 | 38 | test L | C exact | hier (m_j du 17) |
|---|---|---|---|---|---|---|---|
| 0 | 5/5 | 5/5 | 5/5 | 5/5 | **100 %** (20/20) | 100 % | 97,5 % |
| 0,8 % | 5/5 | 5/5 | 5/5 | 4/5 | **95 %** (19/20) | 95 % | 94,5 % |
| 2 % | 5/5 | 5/5 | **1/5** | 3/5 | **70 %** (14/20) | 75 % | 72,7 % |

Hier, nœud par nœud à 2 % : 19 / 17,3 / 4,9 / 17,0 sur 20, soit 95 / 87 / 25 / 85 %. Aux nœuds 4–24, rien n'est certifié, quel que soit δ (r_j = 0), comme hier.

**Constat principal : $m_j$ ne dépend pas de δ sous A″.** À graine égale, $m_{28}$, $m_{32}$ et $m_{36}$ sont identiques à 1e-4 près entre δ = 0, 0,8 et 2 %. Par exemple, pour la graine 2000 au nœud 36 : 0,0025 / 0,0026 / 0,0028.
- C'est la confirmation empirique du lemme 0 : le déficit compensé ne crée pas de saut.
- L'hypothèse [SUPPOSÉ] d'hier (« utiliser les $m_j$ de A ») est donc **validée** sur 5 graines. Les médianes de $m_j$ sous A″ (0,0012 / 0,0005 / 0,0004 / 0 aux nœuds 28 / 32 / 36 / 38) sont du même ordre que celles du 17 (0,0013 / 0,0002 / 0,0004 / 0).

**Toute la perte vient de $\tilde\rho_j$** : médiane au nœud 32 de 0,0071 → 0,0031 ; au nœud 36 de 0,0080 → 0,0002 ; au nœud 38 de 0,0079 → 0,0002 (δ = 2 %).
- Ces valeurs correspondent aux $\tilde r_j$ médians d'hier : 0,311 / 0,001 / 0 %.
- À la graine 2003, $\rho_{36}=-0{,}0004<0$ : la référence elle-même viole la nouvelle borne, puisque δ̂ a monté entre les plans 32 et 36. Aucun $m\ge0$ ne passe alors, ce qui justifie le gel de δ̂ (voire un gel dès le nœud 32).

**Réserves** :
- 5 graines seulement : les intervalles de confiance sont larges (CP bilatéral à 90 % sur 14/20 : [0,49 ; 0,86]).
- Les replanifications en mode `scvx` (nœud 8, et nœud 4 pour certaines graines) ne sont pas instrumentées.
- **Demande au cycle 2** : `cert_vert2.py` sur 2005–2029 × 3 δ (75 rejeux, environ 60 min en un seul processus) pour atteindre 30 graines par δ.


---

## 2. Mécanisme A′ / A″ à TOF fixe

### 2.1 Énoncé
**Hypothèses.**
- (M1) Le freinage est planifié à TOF $T_f$ fixée (1 800 s, nominal L2 ; TF_TABLE du 18).
- (M2) La commande compensée reproduit la poussée réelle planifiée : $\hat\delta=\delta$ et (H7) de LEMME_P25_DHAT.
- (M3) $T^\star(c)$ est décroissante en $c$, d'élasticité $\eta>0$ près de $c_0$.

L'autorité réelle planifiée vaut :
$$c'=(1-\beta_j)(1-\hat\delta)\ \ (\text{A}'),\qquad c''=1-\max(\beta_j,\hat\delta)\ \ (\text{A}''),\qquad c_0=1-\beta_j\ \ (\text{nominal}).$$

**Proposition M.**
- (i) Si $\hat\delta\le\beta_j$ sur tout l'arc, alors $c''=c_0$ : le problème planifié par A″ (en poussée réelle) est **identique** au nominal. Sa faisabilité et ses ergols planifiés sont ceux de δ = 0 ; la seule différence est la commande moteur, $u/(1-\hat\delta)$.
- (ii) Sous A′, on a $c'=c_0(1-\hat\delta)$. Au premier ordre, A′ reste faisable sans commande virtuelle si et seulement si $\eta\,\hat\delta\lesssim\mu_T$.
- (iii) La réserve effectivement laissée aux sauts, en poussée réelle, vaut :
  - sous A′ : $(1-\delta)-c'=\beta_j(1-\delta)$, soit **toute** la réserve ;
  - sous A″ : $(\beta_j-\delta)^+$.

Autrement dit, A′ **ajoute** δ à la réserve (marge totale prise sur $T_{\max}$ : $\beta+\delta-\beta\delta$), tandis que A″ l'**inclut** dans la réserve (marge totale $\max(\beta,\delta)$). La phrase d'hier « A′ retire δ deux fois » est donc à reformuler : A′ fait payer δ à la **trajectoire**, A″ le fait payer à la **réserve**. A″ ne coûte plus rien à la trajectoire ; son coût se reporte sur le certificat aux nœuds où $\beta_j<\delta$.

*Preuve.*
- (i) et (iii) : algèbre sur `plan_bound` (`mc_final_vert2.py` l. 51-56) et `wcmd` (l. 59-64).
- (ii) : $c'$ est faisable si et seulement si $T_f\ge T^\star(c')=T^\star(c_0)(1-\hat\delta)^{-\eta}$ au premier ordre, c'est-à-dire si $\mu_T\ge-\eta\ln(1-\hat\delta)\approx\eta\hat\delta$. ∎ [VÉRIFIÉ : algèbre]

### 2.2 Chiffres
- **$T^\star$ dans le vrai problème** (SCvx `seq.brake`, N = 40 ; `2026-11-18/cycle1/theoricien/TF_TABLE.txt`) :
  - $T^\star(1)\in(1700;1740]$ s ;
  - $T^\star(0{,}97)\in(1750;1775]$ s ;
  - d'où $\mu_T\in[1{,}4\ ;2{,}8]$ % et $\eta\in[0{,}2\ ;1{,}5]$ (encadrement grossier : la table est discrète).
- **Modèle réduit** (`work/reduit_2d.py`, plan 2-D, gravité effective $g-v_x^2/R$, minimum d'ergols, TOF fixe, Encelade, T/W = 1,47) :
  - $\Delta V$ = 239 m/s, qui retrouve les $\int\bar a\,dt\approx240$ m/s de DIM_DHAT ;
  - $T^\star(0{,}97)$ = 1 484 s, $T^\star(0{,}9622)$ = 1 501 s, $T^\star(0{,}9506)$ = 1 527 s ;
  - **$\eta$ = 1,38**. [VÉRIFIÉ : exécuté, 12 s]
- **Application à δ = 2 %** : $\eta\hat\delta\approx2{,}8$ % $\ge\mu_T$. A′ est au bord de la faisabilité ou au-delà : SCvx avec commande virtuelle ou collé au plancher, donc plongée. A″ n'est pas touché.
- **Application à δ = 0,8 %** : $\eta\hat\delta\approx1{,}1$ % $<\mu_T$. A′ reste faisable, mais près du bord. Le surcoût est raide près de $T^\star$ : 212,4 → 220,1 kg entre 1 800 et 1 775 s pour β = 3 %, d'après TF_TABLE.
- **Cohérence avec les données** :
  - A′ oracle : altitude −19 et 28 m aux nœuds 12–28, et environ 10 kg de plus qu'A″ oracle (journal du 19, l. 255) ;
  - **trace appariée A″** : à δ = 2 % (P1), l'altitude aux nœuds 16–32 est **plus haute** que celle de δ = 0 (P3), de +13 / +34 / +59 / +57 / +43 m en médiane (+0,2 à +2,9 %). Il n'y a aucune plongée. [VÉRIFIÉ : script de lecture des traces, ce cycle]
- **Ce qui reste [SUPPOSÉ]** :
  - $\eta$ et $\mu_T$ du vrai problème ne sont connus qu'à l'encadrement de TF_TABLE près ;
  - test proposé : refaire TF_TABLE avec $T_{\max}\times0{,}98$ (`tf_sweep.py`, 3 à 5 points de $t_f$, environ 20 s chacun) et vérifier $T^\star(0{,}9506)\gtrsim1\,800$ s.

---

## 3. A″ en sur-poussée et biais d'accéléromètre

### 3.1 δ < 0
- **Borne** : $\min(1-\beta_j,1-\hat\delta)=1-\beta_j$ partout, y compris au nœud 38 (min(1 ; 1,02) = 1). Le RLS est borné à [−0,05 ; 0,10] : pas de saturation à −2 %.
- **Commande compensée** : $u/(1+\lvert\hat\delta\rvert)$, soit une poussée réelle ≈ $u$.
- **Débit** :
  - avec `dmf=1`, débit réel ≈ débit planifié ;
  - avec `dmf=0`, le débit vaut $\sigma/(1+\lvert\hat\delta\rvert)$, soit un Isp gratuit de |δ|.
- **Défaut « poussée vraie non plafonnée »** : sans effet une fois δ̂ convergé. Avant convergence (1er nœud poussé), la poussée vraie vaut $(1-\beta)(1+\lvert\delta\rvert)\le0{,}989$ : pas de dépassement.
- **Certificat** : $\beta^{\text{eff}}_j=\max(\beta_j,\hat\delta)=\beta_j$, donc identique à δ = 0. La sur-poussée ne consomme aucune libération et supprime même le bruit de δ̂ au nœud 38.
- **Prévisions chiffrées** : `PREVISIONS_C1.md`.

### 3.2 Biais résiduel $e_u$
- **Effet sur δ̂** : $\hat\delta=\delta-e_u/\lVert u\rVert$, avec $\lVert u\rVert\approx0{,}17$ m/s².
  - 100 µg donnent une erreur de **0,58 %**, 300 µg une erreur de **1,73 %** ;
  - l'erreur est constante, donc non filtrable.
- **Résiduel actuel**, pour comparaison : l'écart-type de δ̂ final à δ = 0 vaut 4,0e-4 (A2P_P3), d'où $\lvert e_u\rvert\lesssim7$ µg (1σ, partie blanche comprise). 100 µg représentent donc environ 14σ du résiduel actuel.
- **Issue** : elle dépend de l'injection.
  - (I) **Biais sur le seul canal δ̂.** Le déficit non compensé vaut $\tilde\varepsilon=e_u/\lVert u\rVert$, et A″ se comporte comme A sans remède à $\delta=\tilde\varepsilon$.
    - Le saut associé vaut environ $\tilde\varepsilon\bar a\Delta$ = 0,18 m/s et 16 m sur 180 s à 100 µg (lemme 0, borne double intégrateur).
    - Le certificat des nœuds 32–38 est perdu dès que $\tilde\varepsilon$ dépasse $\tilde r_j\approx0{,}3$–$0{,}8$ %.
  - (II) **Biais vrai de l'accéléromètre** (navigation et δ̂). Par le lemme 0, l'estimé suit le plan le long de $u$ ; l'écart vrai − estimé est celui de A avec ce biais, et l'EKF l'apprend par la TRN. Le certificat est inchangé, aux sauts d'apprentissage du biais près.

---

## 4. Dimensionnement du confirmatoire du 21 (pour le Reviewer)

Tous les chiffres viennent de scipy, `beta.ppf(0.10, n−k, k+1)`. [VÉRIFIÉ : exécuté]

### 4.1 Taille de l'échantillon
- **Taille minimale pour ≥ 99 %** (CP unilatérale à 90 %) :
  - 0 échec : **n = 230** ;
  - ≤ 1 échec : **n = 388** ;
  - ≤ 2 échecs : n = 531.
- **Puissance du plan « 0 échec »** à n = 270 : P(succès du plan) = 0,26 / 0,58 / 0,76 si le vrai taux vaut 99,5 / 99,8 / 99,9 %.
- **Puissance du plan « ≤ 1 échec »** à n = 388 : P = 0,42 / 0,82 / 0,94 à 99,5 / 99,8 / 99,9 %. [VÉRIFIÉ : binom.cdf exact]
- **Recommandation : n = 390 par orbite, règle ≤ 1 échec.** Un seul échec ne tue pas la revendication.

### 4.2 Strates de δ
- **Tirage** : δ « uniforme stratifié » sur [−2 ; +2] %, $\delta_i=-2+4(i-\tfrac12+u_i)/n$ %, avec $u_i\sim\mathcal U(-\tfrac12,\tfrac12)$ et l'ordre permuté par graine.
- **Effectif de la strate de déficit [0,5 ; 2] %** : exactement 0,375 n, soit **146 graines** à n = 390. Avec 0 échec dans la strate, la borne conditionnelle vaut ≥ 98,4 % (≥ 97,75 % pour 101 graines). Avec un tirage i.i.d. à n = 300, P(≥ 100 dans la strate) = 0,94 seulement ; il faut donc stratifier.
- **Revendications à déclarer séparément** :
  - « ≥ 99 % pour δ ~ U[−2 ; 2] % » (inconditionnelle) ;
  - « 0 échec sur la strate de déficit » (rapportée, non testée à 99 %).

### 4.3 Co-critères et modèle de débit
- **Co-critères** :
  - principal inchangé (contact ET h_min > 10 m ET < 100 m du site dans le repère de la carte) ;
  - **rapportés** : taux h_min > 20 m (CP bilatéral à 90 %), taux de filet (fb38), crash = 0, ergols max < 274 kg, ergols par strate, n_fallback, $\max\varsigma$.
- **Débit** : `dmf=1` obligatoire pour δ < 0, sinon les ergols ne sont pas interprétables. Pour δ > 0, choisir et déclarer :
  - `dmf=1` : déficit de débit, Isp constant ;
  - ou le pire cas `dmf=0`.
  - Option recommandée : un patch `dmf=2` (débit réel si δ < 0, commandé si δ > 0), pire cas ergols des deux côtés, à vérifier identique au défaut sur une graine.

### 4.4 Budget et règles d'arrêt
- **Budget** :
  - 390 × 25 s / 2 cœurs ≈ 1,35 h par orbite ;
  - L2 + P3 = 780 graines, soit ≈ 2,7 h (≈ 3,3 h à 30 s/tirage), dans les 5 h, avec la marge du filet et des rejeux ;
  - graines prises dans 1100–1999 (900 disponibles), avec 120 de marge.
  - Le pilote de certificat sur 10 graines (≈ 25 min) se fait au cycle 2 du 20, pas le 21.
- **Règles d'arrêt** :
  - aucun arrêt pour succès ;
  - futilité si ≥ 3 échecs sur les 100 premiers. P(≥ 3 | p = 0,998) = 0,0011, P(≥ 3 | p = 0,995) = 0,014, P(≥ 3 | p = 0,97) = 0,58. [VÉRIFIÉ : binom.cdf exact]
  - un crash ou un $\max\varsigma>10^{-4}$ non rattrapé est analysé après coup, sans modifier le code ;
  - plan haché avant la 1re graine ; une graine qui plante est comptée comme échec, pas rejouée.
