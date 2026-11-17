# Rapport du Théoricien — cycle 3, nuit du 17 nov. 2026 (phase exécution)

Dossier : `$SCRATCH/cycle3/theoricien/`, avec $SCRATCH = `/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad`. Tous les calculs ont tourné en `nice -n 19`. Le repo n'a pas été modifié.

Sigles :
- MC : Monte-Carlo ;
- RTI : Real-Time Iteration ;
- SCvx : programmation convexe séquentielle ;
- McNemar : test exact apparié sur les paires discordantes.

Notations : celles de `lemme_P25_v3.md` (cycle 2). Nouveaux symboles :
- $\rho_{k,c}$ : sensibilité du coût de porte à $\nu_{k,c}$, d'ordre 1, commande fixe ;
- $F_g(\tau)$ : poids corrigé de la gravité ;
- $t_{\min}(s)$ : temps minimal depuis l'allumage retardé de $s$.

## (1) Résumé en 5 lignes

1. **(d)** Les 16 cas à $\nu_{36}>10^{-3}$ du 16 nov. ont été rejoués et reproduits, sauf 145 à 0,15 m près.
   - V1 : 12 artefacts sur 14 ($E_{36}$ faisable) et 2 vraies infaisabilités (158 et 161, $E_{36}$ et $E_{38}$ infaisables, les deux crashs).
   - V1+β* : 2 artefacts sur 2.
   - Les 5 prédictions écrites avant le run sont confirmées.
2. **Effet de β\* une fois les artefacts retirés** : vraies infaisabilités 2/70 contre 0/70, McNemar exact $p=0{,}50$ (bilatéral). Ce n'est **pas significatif sur 70 paires**. La baisse 14 → 2 du $\nu_{36}$ brut vient pour 12/14 d'artefacts.
   - β\* réduit nettement les artefacts (11 contre 1 discordants, $p=0{,}006$) : il élargit la marge au nœud 36 ($\rho_{36}$ 0,0079 contre 0,0031).
3. **Prop. 6, $c=1{,}5$**, vérifiée avec les vraies matrices ZOH le long du nominal.
   - La formule « double intégrateur » sous-estime la vraie sensibilité de 1,54× en début d'horizon, car l'instabilité radiale ($\omega_G=9{,}53\cdot10^{-4}$ s⁻¹) donne une forme en $\sinh$.
   - Avec $c=1{,}5$, le poids est juste suffisant sur les intervalles des replanifications ($k\ge4$, ratio ≤ 0,996) et insuffisant de 1 à 4 % sur $k=0$–3 (SCvx initial).
   - Formule exacte à 1 % près : $F_g$ (§3.2).
4. **Effet numérique du poids** (rejeu des mêmes sous-problèmes, graines 145, 158, 161) : itérations Clarabel identiques (médiane 21–24, max 33–35), temps +0 à +17 %, ergols du plan identiques à 0,03 kg près. L'artefact de 145 disparaît ($\nu$ de 2,2e-3 à 2,8e-10). Les vraies infaisabilités restent ($\nu$ de 5,5e-3 à 1,3e-3).
   - Attention : avec des poids ∝ sensibilité, $\max\lvert\nu\rvert$ n'est plus comparable entre pondérations ; utiliser $E_j$.
5. **P63** : borne inférieure atteignable d'une loi à poussée fixe 0,97 ā.
   - Avec un allumage retardé de 200 s : 211,4–213,9 kg, soit **+0 à +1,2 %** sur l'optimum de 211,3 kg. La poussée fixe ne coûte presque rien si l'allumage est bien choisi.
   - Au même allumage que le convexe : 232–236 kg (+10 à +12 %).
   - Allumage à +300 s ou +400 s : infaisable (crash). Le minimum est donc au bord d'une falaise, et la marge d'allumage coûte environ 0,11 kg/s.
   - Un P63 loyal devrait donc se situer vers +2 à +8 % (`P63_THEORIE.md`).

## (2) Affirmations

A1. Graines à $\nu_{36}>10^{-3}$ (trace, nœud 36) [VÉRIFIÉ : script en ligne sur `docs/recherche/scripts/2026-11-16/cycle3/reviewer/{V13,BS3}_L2.jsonl`, 70 lignes chacun] :
- V1 : 135, 142, 143, 145, 147, 149, 154, 158, 161, 162, 170, 179, 180, 181 ;
- V1+β\* : 149, 161.

A2. Le rejeu (`cert_run.py` + `mc_final.py` du cycle 2, `homot=0`, nominal seq.target en cache, sans ebias ni fb38, options C du 16 ; V1 sans bprof, donc β = 0,03 constant ; V1+β\* : `beta=0.02995 bprof=bstar.json`, identique à celui du 16) reproduit fuel et $h_{\min}$ à 0,01 près pour 15/16 cas. La graine 145 donne $h_{\min}$ 20,78 contre 20,63 m et $\nu_{36}$ 2,197e-3 contre 2,208e-3 ; son classement n'en dépend pas. [VÉRIFIÉ : `ana_d.txt`]

158 et 161 (V1) viennent du rejeu du cycle 2 (`cycle2/theoricien/CERT_V1_158_161.jsonl`, `homot=1`). Le nominal est identique au nominal seq.target à 1,9e-8 km près (`cycle1/ingenieur/REPRO.txt`), et les fuels sont identiques.

A3. Classement par $E_{36}$ ($\mathcal P_{36}$ linéarisé résolu avec $\nu=0$, 1re itération RTI) [VÉRIFIÉ : `ana_d.txt`] :
- artefacts : V1 12/14, V1+β\* 2/2 ;
- vraies infaisabilités : V1 158 et 161 seulement ($E_{36}$ et $E_{38}$ infaisables, $\nu_v=0{,}58$ et 0,55 m/s > $w_v$) ;
- dans les 14 artefacts, $\nu$ est une vitesse du repère du site : composante 3 pour 12 cas, composante 2 pour 179 V1 et 161 BS ; $\lvert\nu_v\rvert\le0{,}35$ m/s ;
- aucun $E_{38}$ infaisable hors 158 et 161.

Les prédictions D1–D5 de `PREDICTION_d.txt` sont toutes confirmées.

A4. Tests appariés sur 70 paires, McNemar exact [VÉRIFIÉ : `ana_d.py`] :

| Indicateur | V1 | V1+β\* | Discordants (V1 seul / β\* seul) | p bilatéral |
|---|---|---|---|---|
| Vraies infaisabilités | 2 | 0 | 2 / 0 | 0,50 |
| Artefacts | 12 | 2 | 11 / 1 | 0,0063 |
| $\nu_{36}$ brut | 14 | 2 | 12 / 0 | 0,0005 |

Les 2 crashs de V1 sont exactement les 2 vraies infaisabilités. Les autres échecs (152, 163, 181, critère `rh` du site vrai) sont communs aux deux variantes.

A5. **Lecture** : l'effet démontré de β\* porte sur l'indicateur (artefacts), pas sur la faisabilité.

Mécanisme proposé [SUPPOSÉ, cohérent avec la Prop. 6 (a)] : la marge libérée $\rho_{36}$ (0,0079 contre 0,0030–0,0039) permet à la porte d'être atteinte sans $\nu$. La condition (a) $d_{r,i}\ne0$ devient alors fausse.

Pour la faisabilité, 2 contre 0 ne prouve rien à 70 paires. Il faudrait environ 300 paires au taux de 3 % pour un p de l'ordre de 0,01 [SUPPOSÉ : ordre de grandeur, pas calculé exactement].

A6. Sensibilités vraies de la porte à $\nu_k$ (Ad de `A.zoh_holdT` le long du nominal, norme $\ell_1$ dans le repère du site, $w_G=0{,}1$) [VÉRIFIÉ : `sens_prop6.txt`, `sens_grav.txt`] :
- vitesse : $\rho_v$ va de 27,24 ($k=0$, $\tau=1755$ s) à 1,46 ($k=36$) et 0,55 ($k=38$) ;
- position : $\rho_r\le0{,}26$ ;
- masse : nul pour la porte ; seul le terme d'ergols joue, à 0,1 < 1 ;
- canal « borne de poussée » ($\nu_z<0$ relâche $\sigma\le\bar a(1-(z-\bar z))$ si saturée) : jusqu'à 27,5 à $k=0$, mais 0,17 au nœud 36.

Rapport $\rho_v/(\lambda_k/\lambda)$ avec $c=1{,}5$ :
- 1,03 et 1,01 aux nœuds $k=0$ et 1 ;
- de 0,99 à 0,67 ensuite ;
- 0,67 au nœud 36 ;
- canal borne : 1,04 au maximum ($k=0$–3), 0,996 à $k=4$.

A7. La formule gravitaire 1-D $F_g(\tau)=w_G\big(\tfrac{S_{x,v}}{S_{x,r}}\tfrac{\sinh\omega_G\tau}{\omega_G}+\cosh\omega_G\tau\big)$, avec $\omega_G=9{,}53\cdot10^{-4}$ s⁻¹, reproduit $\rho_v$ à 1 % près sur tout l'horizon. On a $\max_k\max(\rho_v,\rho_b)/F_g\le1{,}064$ : le canal borne dépasse $F_g$ d'au plus 6 %, sur $k=0$–3. Il faut donc $c'\ge1{,}1$. [VÉRIFIÉ : `sens_grav.txt`]

A8. Ces $\rho$ sont des **bornes inférieures** des multiplicateurs de la dynamique. Elles donnent une condition **nécessaire** d'exactitude, $\lambda_k>\rho_k$, car la réoptimisation de la commande ne peut que creuser le gain. Le seuil exact est $\lVert y_k\rVert_\infty$, non borné ici. [SUPPOSÉ : argument de sous-optimalité, voir §3.2]

A9. Rejeu « hors boucle » des sous-problèmes (graines V1 161, 158, 145 ; à chaque appel de `sub`, le même $\mathcal P_j$ est résolu avec poids uniforme puis avec $\lambda_k$ de l'Ingénieur, $c=1{,}5$) [VÉRIFIÉ : `ana_num.txt`] :
- statuts « optimal » partout ;
- itérations Clarabel : médiane 21/21, 24/24, 22/22 ; max 34/34, 34/33, 34/35 ;
- temps médian : 0,28/0,33, 0,28/0,27, 0,32/0,33 s ;
- ergols du plan : écarts ≤ 0,03 kg ;
- nœud 36 de 145 : $\nu$ de 2,2e-3 à 2,8e-10, la porte prend 18 m et 0,07 m/s ;
- 158 et 161 : $\nu_{36}$ de 5,8e-3 à 1,8e-3 et de 5,5e-3 à 1,3e-3 (encore > 1e-3, cohérent avec $E_{36}$ infaisable) ;
- nœud 38 (poids 1) inchangé.

A10. En boucle fermée (Ingénieur, `cycle3/ingenieur/NUWK_smoke.jsonl`, `NUWK_E2_190.jsonl`, données lues, pas rejouées) :
- graine 190 : $\nu$ jusqu'à 7,2e-3 aux nœuds 16–24, avec $E_{16}$, $E_{20}$, $E_{24}$ infaisables, et `t_replan_med` 2,4 s contre 0,74 s (REF_190) ;
- graines 216 et 238 : $\nu\le5{,}5\cdot10^{-9}$ partout.

Explication [SUPPOSÉ, compatible avec A9] : quand $\mathcal P_j$ est vraiment infaisable, un poids ∝ sensibilité déplace $\nu$ des intervalles précoces, à fort levier, vers des intervalles tardifs. $\max\lvert\nu\rvert$ grandit alors à coût pondéré à peu près égal. **$\max\lvert\nu\rvert$ n'est donc plus un indicateur comparable** : le critère « $\nu_{36}\sim0$ » de (b) doit s'appuyer sur $E_{36}$.

Le triplement du temps de replanification n'apparaît pas hors boucle (A9). Il vient probablement de la trajectoire différente, avec plus d'itérations ou de rejets de la trust region [SUPPOSÉ].

A11. Nominal L2 [VÉRIFIÉ : lecture de `nominal_NRHO_L2.pkl`] :
- profil max (nœuds 0–2, environ 133 s), balistique (nœuds 3–8, environ 265 s), max (nœuds 9–39, 1395 s) ;
- 211,34 kg, soit 1534 s de pleine poussée ;
- $n=$ T/W de 1,47 à 1,58.

A12. Borne loyale à poussée fixe : $\dot m(1-\beta)t_{\min}(s)$. La commande temps-minimal est à pleine poussée sur tout l'arc, donc réalisable à poussée fixe : la borne est atteignable [SUPPOSÉ : à la discrétisation ZOH près ; argument de principe du maximum, pas démontré pour ce modèle].

Au même allumage ($s=0$) : $t_{\min}\in[1737{,}5;\,1768{,}75]$ s, soit 232,2 à 236,4 kg (+9,9 à +11,9 %). À $s=200$ s : $[1581;\,1600]$ s, soit 211,4 à 213,9 kg (+0,0 à +1,2 %). À $s=400$ s : infaisable même avec 1700 s. [VÉRIFIÉ : `P63_BOUND.jsonl`, `log_P63.txt`]

À $s=100$ s : 213,9 à 227,2 kg (2 pas de bisection seulement). À $s=300$ s : infaisable même avec 1800 s. « Infaisable » peut aussi refléter un défaut de convergence du SCvx [SUPPOSÉ] ; c'est corroboré par le crash `P63_nom_ign300` de l'Ingénieur. [VÉRIFIÉ : `log_P63_100.txt`, `log_P63_300.txt`]

**Falaise** : le minimum d'ergols est à moins de 100 s de la limite de faisabilité. Une marge d'allumage $\Delta s$ coûte environ $0{,}11\,\Delta s$ kg : c'est un coût intrinsèque et loyal de la poussée fixe sous dispersions.

A13. Le profil max–balistique–max de l'optimum vient presque entièrement de l'heure d'arrivée imposée (TB = 1800 s depuis l'allumage nominal). Avec un T/W d'environ 1,5, l'optimum en ergols à temps libre est quasi temps-minimal, donc à pleine poussée continue. [VÉRIFIÉ pour la conséquence chiffrée, A12 ; mécanisme SUPPOSÉ]

A14. Ordres de grandeur analytiques [VÉRIFIÉ : quad scipy, `P63_THEORIE.md` §2] :
- brûler à travers l'arc balistique coûte environ +29 kg (+14 %) ;
- la réserve de 3 % coûte +2 à 3 m/s à altitude tenue (environ 1 %, 2 kg), et environ +7 % sur une composante verticale ($n/(n-1)$ de 3,12 à 3,34).

## (3) Résultats et pertinence pour Encelade (1–5)

### 3.2 Réponse sur la Prop. 6 (poids par intervalle)

- $\lambda_k=\lambda\max(1,1{,}5\,w_G(\tau_kS_{x,v}/S_{x,r}+1))$ **suffit au sens nécessaire** sur tous les intervalles vus par les replanifications ($k\ge4$). Il ne suffit pas, de 1 à 4 %, sur $k=0$–3 : le SCvx initial et le canal « borne de poussée ».
- La marge diminue en remontant l'horizon : 1,5 au nœud 36, mais seulement 1,04 à 1,00 à $k=4$. La raison est la croissance en $\sinh(\omega_G\tau)$, due au gradient radial, que la formule double intégrateur ignore.
- Proposition : $\lambda_k=\lambda\max(1,c'F_g(\tau_k))$, avec $F_g$ de A7 et $c'=1{,}2$ à $1{,}5$. Le poids maximal vaut alors 33 à 41 au lieu de 26,5. Variante minimale : formule double intégrateur avec $c=1{,}6$.
- Ce sont des conditions **nécessaires** (A8). L'exactitude se vérifie par $E_j$, pas par $\max\lvert\nu\rvert$ (A10).
- Effet numérique (A9) : aucun signe de dureté hors boucle, avec les mêmes itérations, des temps ±17 % et les mêmes ergols. Un poids jusqu'à 27× ne change pas le conditionnement de Clarabel : il équivaut à un coefficient d'objectif de 2,7e4 contre 100 pour les ergols.
- Le seul effet visible est en boucle fermée (A10, graine 190) : des $\nu$ précoces sur de vraies infaisabilités ($E_{16}$–$E_{24}$), et une replanification ×3. C'est à surveiller dans le MC (b), avec `einfo=2` sur quelques graines.

- (d), classement des 16 cas et test : **5** (c'est la phrase P25 du papier : « β\* supprime l'artefact ; l'effet sur la faisabilité vraie n'est pas démontré à n = 70 »).
- Prop. 6 corrigée par la gravité ($F_g$, $c\ge1{,}1$, ou $c\ge1{,}6$ avec la formule DI) : **4**.
- Effet numérique (aucune dureté hors boucle ; $\max\lvert\nu\rvert$ à remplacer par $E_j$) : **4**.
- P63 (borne de 232 à 236 kg au même allumage) : **4** (fixe l'échelle de loyauté du point (a)).

## (4) Ce qui n'a pas marché

- `p63_bound.py` : deux faux départs, `ld` étant un dataclass gelé et `seq.brake` renvoyant un tuple. Corrigés.
- Lenteur : environ 1 min par appel SCvx sous une charge de 5 à 6. Grille réduite à $s\in\{0,200,400\}$ s, bisection à 31 s près, soit environ ±4 kg.
- $t_{\min}(s)$ n'est encadré qu'à 31 s près. Le cas $s<0$ (allumage plus tôt) n'a pas été calculé.
- Ni la condition suffisante d'exactitude ($\lVert y_k\rVert_\infty$, multiplicateurs de Clarabel) ni la boucle fermée avec $F_g$ n'ont été calculées, faute de temps.

## (5) Livrables (`$SCRATCH/cycle3/theoricien/`)

- (d) : `PREDICTION_d.txt` (écrit avant le run), `run_d.sh`, `cert_run.py`, `mc_final.py`, `mc_term_TR.py`, `seq.py` (copies du cycle 2), `CERT_BS16.jsonl`, `CERT_V116.jsonl`, `log_CERT_*.txt`, `ana_d.py`, `ana_d.txt`.
- Prop. 6 : `sens_prop6.py`, `sens_prop6.txt`, `sens_grav.txt`, `nuw_num.py`, `run_num.sh`, `NUM_V1.jsonl`, `ana_num.py`, `ana_num.txt`.
- P63 : `P63_THEORIE.md` (pour l'Ingénieur), `p63_bound.py`, `run_p63.sh`, `P63_BOUND.jsonl`, `log_P63.txt`, `log_P63_ref.txt`, `log_P63_100.txt`, `log_P63_300.txt`.

## (6) Papiers inaccessibles

Aucun papier lu à ce cycle : ce n'était pas ma tâche.

## (7) Questions pour Aug

1. Le papier doit-il dire « β\* supprime les artefacts de l'indicateur ν » (démontré, p = 0,006) plutôt que « β\* évite les infaisabilités » (2 contre 0, non démontré) ? Faut-il un MC dédié d'environ 300 paires pour la seconde phrase ?
2. Pour la Prop. 6, préfères-tu le poids exact par la gravité $F_g(\tau)$ ou la formule double intégrateur avec $c=1{,}6$ ? Les deux sont nécessaires, pas suffisantes.
