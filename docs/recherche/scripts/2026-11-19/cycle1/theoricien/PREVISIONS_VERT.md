# Prévisions analytiques — voie verticale (Théoricien, 19 nov. 2026, cycle 1)

Écrit à 02:30 (heure de Paris), **avant** tout résultat de l'Expérimentateur sur les graines 1000–1059 ; haché (sha256 dans `SHA_PREVISIONS.txt`). Aucun tirage MC n'a été fait pour l'écrire.

Sigles : EKF (filtre de Kalman étendu), TRN (navigation par corrélation de terrain), IMU (centrale inertielle), MC (Monte-Carlo), SCvx (programmation convexe séquentielle).

**Nouveaux symboles** (absents de la table de ROADMAP.md) : $b_a$ (biais d'altimètre, m ; `abias`) ; $\eta_a$ (facteur d'échelle non modélisé, $h_{\text{mes}}=(1+\eta_a)h$ ; `asc` ; $\kappa$ et $s$ sont déjà pris) ; $e_z$, $e_{v_z}$ (erreur d'estime verticale **estimé − vrai**, convention de `eb = (xh - xt)` dans `mc_final.py`) ; $a_u$ (accélération non modélisée vue par le filtre) ; $\hat\delta$ (estimée embarquée du déficit). Le saut d'estimé est noté $\delta x_j$ (proposé le 17) pour éviter la collision avec le déficit $\delta$.

## 0. Modèle utilisé et validation

Je réduis l'EKF à 12 états de `mc_final.py` à son sous-bloc vertical : $(z, v_z, b_z^{\text{acc}}, b_{c,z})$ (position, vitesse, biais d'accéléromètre, biais vertical de carte). Je reprends les mêmes $Q$ (qa, qb, qm), le même $P_0$ (ser0n, sev0n, sb, ebsz = 60 m) et la même discrétisation (Van Loan, pas de 45 s). Les mesures sont celles du code :
- altimètre si $h<20$ km, avec $\sigma=1+0{,}01h$ et $H=$ radiale (`mc_final.py` l. 79-84) ;
- TRN-z si $h<30$ km, avec $\sigma=\max(20,\,0{,}005h)$ et $y=z+b_{c,z}$ (l. 85-90 ; htrn = 30 et ptrn = 0,005 de `run_nav.sh`).

Le profil $h(j)$ est tiré de la trace de la graine 960 (`NAV_iv.jsonl`). Le filtre étant linéaire, l'erreur moyenne due à un biais ne dépend pas du bruit : je la calcule exactement (`vert1d.py`, `vert1d_b.py` ; sorties `vert1d.out`, `vert1d_b.out`).

**Validation** [VÉRIFIÉ : `vert1d.out` contre `NAV_iv.jsonl`, 30 tirages] : à la porte, le modèle donne $\sigma_z$ = 2,72 m et $\sigma_{v_z}$ = 0,024 m/s ; le MC de référence donne std(gate_ez) = 2,49 m et std(gate_evz) = 0,024 m/s.

**Fait de code décisif** [VÉRIFIÉ : `mc_final.py` l. 98-133 et `mc_term_TR.py` l. 149-173] : sous la porte, la phase terminale n'utilise **pas l'altitude**. Elle asservit la vitesse estimée $\hat v = v+e_v$ (où $e_v$ est figé à la porte) sur $-1$ m/s. La vitesse de contact vraie vaut donc $v_z^{\text{contact}}\approx-1-e_{v_z}(\text{porte})$, et une erreur d'altitude n'agit que sur $h_{\min}$ (freinage) et sur la durée de la phase terminale. Aucune mesure n'est faite sous la porte : la « perte d'altimètre » n'a d'effet qu'au-dessus de 50 m.

## 1. Biais d'altimètre $b_a$ (`abias`)

**Inobservabilité conjointe : oui, exacte.** On a $y_{\text{alt}}=z+b_a$ et $y_{\text{TRN},z}=z+b_{c,z}$. La direction $(\Delta z,\Delta b_{c,z},\Delta b_a)=(1,-1,-1)$ ne change aucune mesure. La seule autre source absolue sur $z$, la dynamique via le gradient de gravité $2GM/R^3\approx9\cdot10^{-7}$ s⁻², donne $3\cdot10^{-5}$ m/s² pour 30 m d'erreur, noyé dans le biais d'accéléromètre ($\sigma$ = 3e-4 m/s²). Le filtre range donc le biais entre $z$ et $b_{c,z}$ selon les seuls a priori. L'information de l'altimètre ($\sigma$ de 2 à 4 m en bas) écrase l'a priori de $b_{c,z}$ (60 m). [VÉRIFIÉ : `vert1d.out`]
- $e_z(\text{porte})=+1{,}0015\,b_a$ et $\hat b_{c,z}-b_{c,z}=-0{,}99\,b_a$ : **le biais vertical de carte absorbe le biais d'altimètre, mais avec le signe qui laisse l'altitude fausse.** L'estimée suit l'altimètre, pas la carte.
- $e_{v_z}(\text{porte})=2\cdot10^{-5}\,b_a$ m/s par mètre : rien.
- L'absorption est progressive pendant le freinage (fraction 0,37 au nœud 9, 0,65 au nœud 13, 0,91 au nœud 21, 0,99 au nœud 33). Les sauts induits aux replanifications restent $\le0{,}3\,b_a$ par replanification, dans l'enveloppe de $\beta^\star$ pour $b_a\le30$ m [SUPPOSÉ : comparé aux sauts de navigation de la trace, 40–250 m en haut].
- Ajouter $b_a$ comme état ne l'estimerait pas (direction inobservable) : cela rendrait seulement la covariance honnête ($\sigma_z\ge\sigma_{b_a}$ a priori).

**Prévisions** (apparié à la référence : $\Delta h_{\min}\approx-b_a$, car la porte vraie est à $50-b_a$ m). La référence config. A vaut $h_{\min}$ = 47,4 ± 6,7 m (min 23,4 m, 60 tirages `NAV_iv` + `A_930_959`). La colonne « fraction $h_{\min}<10$ » est la référence décalée de $b_a$ [VÉRIFIÉ : `href.npy`, calcul dans le texte du rapport].

| $b_a$ (m) | $h_{\min}$ moyen prévu | fraction prévue $h_{\min}<10$ m | $v_z$ contact | $t_{\text{term}}$ | ergols |
|---|---|---|---|---|---|
| −20 | ≈ 67 m | 0 | inchangé (−1,00 ± 0,03) | +20 s | ≈ +1,7 kg |
| +10 | ≈ 37 m | 0 (pire ≈ 13 m) | inchangé | −10 s | ≈ −0,9 kg |
| +20 | ≈ 27 m | ≈ 3 % (≈ 1/30) | inchangé | −20 s | ≈ −1,7 kg |
| +30 | ≈ 17 m | ≈ 10 % (≈ 3/30) | inchangé | −30 s | ≈ −2,6 kg |
| +40 | ≈ 7 m | ≈ 60 % | inchangé | −40 s | — |
| ≥ +50 | ≤ 0 | contact pendant le freinage (crash « surface_freinage ») | — | — | — |

Le coût d'ergols vient du stationnaire : $\dot m=mg/(I_{sp}g_0)\approx0{,}087$ kg/s à 2,8 t. Le critère « < 100 m du site » est inchangé, car $b_a$ est purement vertical. NEES : la composante verticale de NEES12 montera d'environ $(b_a/2{,}7)^2$ à la porte (≈ 14 pour 10 m) : **le filtre est faussement confiant**.

## 2. Facteur d'échelle $\eta_a$ (`asc`)

Le modèle est linéaire en $\eta_a$ [VÉRIFIÉ : `vert1d.out`, $\eta_a$ = 1 %] :
- à la porte, $e_z=-0{,}70$ m et $e_{v_z}=-0{,}054$ m/s par pour-cent : l'estimée descend plus vite que le vrai (retard du filtre sur un biais $\eta_a h$ qui décroît) ;
- au contact, $v_z\approx-1+5{,}4\,\eta_a$ m/s par pour-cent : **contact plus lent** pour $\eta_a>0$ (−0,95 m/s à 1 %, −0,73 m/s à 5 %), plus rapide pour $\eta_a<0$ (−1,27 m/s à −5 %) ;
- $\Delta h_{\min}\approx+0{,}7\,\eta_a$ m par pour-cent : négligeable ;
- en milieu de freinage, $e_z$ culmine à **+79 m par pour-cent** vers 10 km (nœud 13), puis décroît. Cela fait des sauts de replanification de quelques dizaines de m/% : [SUPPOSÉ] sans effet sur le succès jusqu'à quelques %, avec un coût en ergols < 1 kg.

## 3. Perte d'altimètre sous $h_\ell$ (`aloss`)

En dessous de $h_\ell$, seule la TRN-z reste. Elle ne fixe $z$ qu'à travers $\hat b_{c,z}$, déjà appris à ≈ 6–10 m [VÉRIFIÉ : `vert1d.out`].

| $h_\ell$ | $\sigma_z$ porte | $\sigma_{v_z}$ porte | fraction prévue $h_{\min}<10$ m (gaussien, $\sigma$ combinée avec la dispersion de référence 6,7 m) | $v_z$ contact |
|---|---|---|---|---|
| (aucune) | 2,7 m | 0,024 | 0 | −1,00 ± 0,024 |
| 300 m | 6,8 m | 0,034 | ≈ 0 | ± 0,034 |
| 1000 m | 12,5 m | 0,040 | ≈ 0,5 % (0/30 attendu) | ± 0,040 |
| 5000 m | 25 m | 0,042 | ≈ 8 % (≈ 2/30) | ± 0,042 |

Avec un biais : si $b_a\ne0$ et que l'altimètre est perdu, le biais déjà appris **reste** dans $z$ ($e_z\approx b_a$ à 1 % près pour $h_\ell$ = 300 m ou 1000 m). Perdre l'altimètre ne « guérit » pas le biais.

## 4. Aberrant non rejeté (+10 $\sigma$ au nœud $j_0$, `aout`)

[VÉRIFIÉ : `vert1d_b.out`] Effet à la porte :
- nœud 20 : $e_z$ = −1,1 m ;
- nœud 30 : $e_z$ = −2,5 m ;
- nœud 36 : $e_z$ = +0,1 m et $e_{v_z}$ = −0,047 m/s ;
- **nœud 38 : $e_z$ = +9,4 m** ;
- **nœud 39 : $e_z$ = +20,8 m**, $e_{v_z}$ = +0,094 m/s (contact ≈ −1,09 m/s).

Un aberrant tardif équivaut donc à un $b_a$ de 9 à 21 m : $h_{\min}$ baisse d'autant, avec une fraction $h_{\min}<10$ de 0 à 3 %. Un aberrant précoce est oublié.

## 5. Déficit de poussée non modélisé $\delta$ = 0,02 (`dthr`)

D'après le patch de l'Expérimentateur (`vert.diff`), la poussée réelle vaut $(1-\delta)\times$ la commandée, le débit est celui de la commande et le planificateur n'est pas informé. `dimu=1` (défaut) : l'IMU voit la vraie poussée et l'EKF reste juste ; `dimu=0` : l'EKF propage la commande.

### 5.1 « Une réserve $\beta$ absorbe un déficit $\delta\le\beta$ » : exact seulement si $\delta$ est estimé et compensé

Le journal du 12 (cycle 2) établit le résultat par monotonie : un plan fait avec $\lVert T\rVert\le(1-\beta)T_{\max}$ reste exécutable après une chute à $(1-\delta)T_{\max}$, si $\delta\le\beta$ **et si la commande est mise à l'échelle** $u/(1-\hat\delta)$, la panne étant « détectée aussitôt » (journal du 12, l. 12).

Dans notre formulation du soir, le guidage ne connaît pas $\delta$. Le plan $j$ promet $(1-\beta_j)\bar a_k$ et l'exécuté vaut $(1-\delta)(1-\beta_j)\bar a_k$. **La réserve n'est jamais « dépensée » pour $\delta$** : le déficit se voit comme une suite de sauts $\delta x_j$ que seule la *libération* $\mu_j=(\beta_{j'}-\beta_j)\min_k\bar a_k$ du lemme P25 peut payer.

Ordre de grandeur : sur l'arc saturé (nominal : $\lVert T\rVert/T_{\max}$ = 1,000 aux nœuds 9–39, $\bar a$ = 0,167 → 0,179 m/s² ; [VÉRIFIÉ : `nominal_NRHO_L2.pkl`]), entre deux replanifications (180 s), le saut vaut $\lvert\delta v\rvert\approx\delta\bar a\,\Delta t$ = **0,63 m/s** et $\lvert\delta r\rvert\approx\tfrac12\delta\bar a\Delta t^2$ ≈ **57 m**, dans le sens de la poussée. Le certificat de P25 (cor. 2) à $j$ = 28 ($T_j$ = 540 s) donne $g_j\approx4{,}8\cdot10^{-3}$ m/s², contre $\mu_{28}=0{,}0069\,\bar a\approx1{,}2\cdot10^{-3}$ : **échec d'un facteur 4**. Aux nœuds 12–24, $\mu_j=0$ (profil plat).

En bilan de $\Delta v$, depuis le dernier nœud de croisière (8) : la libération moyenne de $\beta^\star$ sur les nœuds 9–39 vaut 0,006, contre un manque de 0,02. Le manque net est ≈ $\sum_k[(1-\beta_8)-(1-\delta)(1-\beta_k)]\bar a_k\,45\,\text{s}$ ≈ **3,3 m/s**. L'arc est saturé et $t_f$ est fixé dans les replanifications : il n'y a pas d'autre jeu que la boîte de porte (0,5 m/s, 30 m).

**Réponse à la question** :
- avec $\hat\delta$ compensé et une borne $(1-\beta_j)(1-\hat\delta)\bar a$ (ou $\beta_j\ge\delta$ pour tout $j$), $\beta$ absorbe exactement $\delta\le\beta$ ;
- avec le profil $\beta^\star$ libéré vers 0, la protection d'un $\delta$ = 0,02 apparu en vol ne tient que tant que $\beta_j\ge0{,}02$, c'est-à-dire **jusqu'au nœud 27** ($\beta$ = 0,0231 aux nœuds 28–31, puis 0,016, 0,0081 et 0) ;
- sans compensation (cas codé ce soir), $\beta$ n'absorbe pas $\delta$. Il faut une libération cumulée $\ge\delta$ sur l'arc saturé, que $\beta^\star$ ne fournit pas (0,006).

### 5.2 Prévisions pour `dthr=0.02` (`dimu=1`)

- `nu_max` > 1e-3 dans **≥ 80 %** des tirages (référence : médiane 4e-9, max 1,6e-3). La commande virtuelle doit apparaître dès les replanifications 12–24.
- Repli fb38 déclenché au nœud 38 dans **une fraction notable (≥ 30 %)** [SUPPOSÉ : dépend de la façon dont la pénalité $\ell_1$ et la région de confiance répartissent le manque].
- Sans repli, à la porte vraie : l'arc ouvert 38 → porte (90 s, $a_z\approx0{,}14$ m/s²) donne $\Delta v_z\approx-0{,}25$ m/s et $\Delta z\approx-11$ m. Avec la dispersion de référence, $h_{\min}$ moyen ≈ 36 m et fraction $h_{\min}<10$ ≈ 1–2 %. À cela s'ajoute la part du manque de 3,3 m/s non absorbée en amont, qui peut rendre la porte manquée en vitesse horizontale de l'ordre du m/s, rattrapée par la loi terminale ou le repli.
- Contact : la boucle terminale ($k_v$ = 0,3) ramène l'excès de 0,25 m/s en ≈ 4–5 s (autorité $(1-\delta)\cdot1{,}47g-g\approx0{,}06$ m/s²) ; l'erreur statique vaut $\delta g/((1-\delta)k_v)$ = 0,008 m/s. D'où $v_z^{\text{contact}}\approx-1{,}01$ m/s (`dimu=1`, l'estimée suit le vrai).
- Ergols : au moins **+2 %** par l'Isp effective (≈ +4,5 kg sur 222 kg), plus le manque et éventuellement le stationnaire de repli. Prévision : **+5 à +15 kg**, sous le budget de 274 kg.
- Succès (critère principal) : **≥ 27/30** [SUPPOSÉ, confiance faible : l'issue dépend du repli fb38=5, que je n'ai pas modélisé].

### 5.3 Si `dimu=0` (l'EKF propage la commande)

On ajoute $a_u=-\delta a_z(t)$ sur la voie verticale, avec le profil nominal $a_z$ de −0,03 à +0,144 m/s². [VÉRIFIÉ : `vert1d_b.out`] À la porte, $e_z$ = **+21 m** et $e_{v_z}$ = **+0,33 m/s** ; le biais d'accéléromètre estimé n'en capte que la moitié (1,5e-3 contre 2,9e-3 m/s²). L'estimée est plus haute et plus lente que le vrai, d'où :
- $h_{\min}$ ≈ 47 − 21 − 11 ≈ 15 m, avec une fraction $h_{\min}<10$ de **≈ 30 %** ;
- $v_z^{\text{contact}}\approx-1-0{,}33-0{,}01\approx$ **−1,34 m/s** (limite à 1,5) ;
- NEES très au-dessus de 3.

C'est le cas le plus dangereux : le filtre est cohérent avec lui-même mais faux.

## 6. Ce qui ferait mentir ces prévisions

- Un $h_{\min}$ non atteint près de la porte (le décalage $-b_a$ suppose que le minimum est dans les dernières centaines de mètres).
- Une SCvx qui trouverait un jeu que j'ignore (boîte de porte plus large en pratique, plancher) : dans ce cas `nu_max` resterait petit en 5.2.
- Une fonction `hgt` différente de l'altitude radiale de l'altimètre (je suppose la même).

## 7. Addendum (02:27) — prévisions pour les cas exacts du PLAN de l'Expérimentateur

J'ai lu `cycle1/experimentateur/PLAN.txt` (pas les résultats). Calcul : `vert1d_c.py`, sortie `vert1d_c.out`. Écarts appariés à (iv).

| Cas | Prévision Théoricien | Diffère du PLAN ? |
|---|---|---|
| (v) asc = 0,01, abias = 5 | $e_z$ porte = **+4,3 m** (5 + 1 % : la part d'échelle vaut −0,7 m à la porte, pas +1–3 m) ; $\Delta h_{\min}\approx-4{,}3$ m (médiane ≈ 44 m, min ≈ 19 m) ; **$v_z$ contact ≈ −0,95 m/s** (plus lent de 0,054 m/s, par $e_{v_z}=-0{,}054$) ; $\hat b_{c,z}$ décalé de −23 m en fin (absorbe $b_a$ + $\eta_a h$) ; ergols ≈ −0,4 kg ; NEES vertical modéré (≈ 2,5 en $z$, ≈ 5 en $v_z$) ; principal 30/30 | oui sur $v_z$ (le PLAN dit « inchangé ») et sur $e_z$ (PLAN +6 à +8) |
| (vi) aloss = 2000 | $\sigma_z$ porte = **15,7 m**, $\sigma_{v_z}$ = 0,042 m/s ; filtre cohérent (NEES ≈ nominal) ; fraction $h_{\min}<10$ ≈ 1,6 % par tirage (0 ou 1 sur 30) ; quantile 5 % de $h_{\min}$ ≈ 19 m ; dispersion de $v_z$ contact ± 0,04 | $\sigma_z$ plus grand que le PLAN (5–10 m) |
| (vii) dthr = 0,02 | voir §5.2 : `nu_max` > 1e-3 dans ≥ 80 % des tirages, repli fb38 ≥ 30 %, ergols +5 à +15 kg, $h_{\min}$ médiane −10 m environ, $v_z$ ≈ −1,01 m/s, principal ≥ 27/30 [confiance faible] | oui : le PLAN dit « β* = 3 % > δ, la réserve couvre au premier ordre ». Je prédis le contraire (§5.1) : sans compensation, la libération de β* (0,006 en moyenne sur l'arc saturé) ne couvre pas δ = 0,02 |
| (vii') dthr = 0,03 | même mécanisme, plus fort : arc ouvert 38 → porte −17 m et −0,38 m/s ; ergols ≥ +7 kg ; repli majoritaire | — |
| (viii) aout = 38, +10 σ | $e_z$ porte = **+9,4 m** ; $\Delta h_{\min}\approx-9{,}4$ m ; $e_{v_z}$ ≈ +0,005 m/s (contact inchangé) ; principal 30/30 (pire $h_{\min}$ ≈ 14 m) | non |

Le test le plus tranchant est **(vii)**. Si `nu_max` reste < 1e-3 et le repli à 0–4, ma §5.1 est fausse pour notre code : il existe un jeu que j'ignore (plancher, boîte, répartition SCvx). Il faudra le trouver avant d'écrire « β absorbe δ » dans le papier.
