# Prévisions du plan de vérification des filets (Expérimentateur, cycle 2, 21 nov., écrites AVANT tout tirage)

Hypothèse principale (H1, `DIAG_FILET.md` §4) : le filet de A″ vient du **biais vrai** d'accéléromètre de 100 µg dont la composante le long de la poussée (indicateur : verticale $b_z$ > 0, plus l'horizontale) fuit dans l'observation RLS de $\hat\delta$ (`mc_final_vert2.py` l. 107–109) ; $\hat\delta$ est sous-estimé de 0,4–1,1 % aux nœuds 12–20, la commande $u/(1-\hat\delta)$ sous-livre, la réserve $\beta_j$ (3 % → 0 entre les nœuds 24 et 38) ne suffit plus, les sous-problèmes deviennent infaisables dès les nœuds 24–28 ($\nu$ > 1e-3) et le filet se déclenche au nœud 38. Ni $\lvert\delta\rvert$ ni `dmf` n'y jouent.

Unité : « filet » = `fb38` non nul. Filets de référence (confirmatoire) : 1129, 1169, 1173, 1115, 1148 ; témoins sans filet : 1126 ($b_z$ = 104 µg, $\hat\delta$ −0,38 % au nœud 16, presque-filet), 1153 ($b_z$ = 191 µg), 1132 ($b_z$ = −128 µg).

| Bloc | Facteur changé (un seul) | Tirages | Prévision sous H1 | Ce qui réfute H1 |
|---|---|---|---|---|
| R0 | aucun (1173) | 1 | ligne identique à CONF_L2 (filet, mêmes $\nu$, $h$ à 1e-6 près) | toute différence ⇒ le rejeu n'est pas fiable : arrêter et ne rien conclure |
| F1 | `sb=3e-4` (prior ET biais vrai 31 µg) | 8 | **0 ou 1 filet sur les 5 filets** ; 0/3 témoins ; $\hat\delta$ au nœud 16 à mieux que −0,25 % | ≥ 3/5 filets persistent |
| F2 | `dmf=0` | 5 | **≥ 4/5 filets persistent** | ≤ 2/5 persistent (alors `dmf` compte) |
| F3 | `sbf_ug=30.59` (prior 31 µg, biais vrai 100 µg) | 8 | ≥ 4/5 filets persistent **et** ≥ 1 des 2 témoins à $b_z$ > 100 µg devient filet (prior trop étroit, comme E4 : 18/30) | ≤ 2/5 persistent |
| F4 | `sb=3e-4 sbf_ug=100` (biais vrai 31 µg, prior 100 µg) | 5 | **0 ou 1 filet sur 5** | ≥ 3/5 persistent (alors c'est le prior, pas le biais) |
| F5 | $\delta$ = 0 (`dtab=VERIF_DELTA0.csv`) | 8 | **≥ 3/5 filets persistent** (le mécanisme ne dépend pas de $\delta$) ; témoins inchangés | ≤ 1/5 persiste (alors $\delta\ne 0$ est nécessaire ; cohérent avec S2 0/30) |
| F6 | $\hat\delta$ figé à $\delta$ vrai (`dhf=ema dhg=0 dh0=δ`) | 4 | **0 ou 1 filet sur 4** (la fuite dans $\hat\delta$ est le médiateur) | ≥ 3/4 persistent (alors le biais agit par la navigation/le guidage, pas par $\hat\delta$) |
| N_H | graines neuves 2400+ avec $b_z$ > 100 et $b_h$ > 150 µg, base du confirmatoire | 10 | **3 à 7 filets** (taux observé sur ce profil : 6/12) | ≤ 1 filet |
| N_L | graines neuves avec $b_z$ < −50 µg | 10 | **0 filet** (au plus 1) | ≥ 2 filets |

Probabilités subjectives (Expérimentateur) : H1 dans son ensemble 0,55 ; F1 conforme 0,75 ; F6 conforme 0,55 (je ne suis pas sûr que la médiation passe seulement par $\hat\delta$ : le bras A sans $\hat\delta$ a aussi un filet à $\delta$ = 0,24 %, graine 1148) ; F5 conforme 0,5 ; N_H ≥ 3 filets 0,65 ; N_L ≤ 1 filet 0,85.

Analyse prévue (avant tirage) : par bloc, nombre de filets sur les graines de référence comparé à la prévision ; tableau apparié graine × facteur ($\nu_{24}$, $\nu_{28}$, $h_{38}$, erreur de $\hat\delta$ au nœud 16 et 20) ; N_H contre N_L par Fisher exact unilatéral (prévu : p < 0,05 si ≥ 4 filets en N_H et 0 en N_L). Aucune autre série ne sera ajoutée après lecture sans être déclarée post hoc.

## Addendum 03:2x (critique croisée, avant tout tirage)

- **Bloc T-k** (proposé par le Théoricien) : borne $\min(1-\beta_j,\ 1-\hat\delta-2\,\sigma_{\hat\delta}(j))\,T_{\max}$. Ici, $\sigma_{\hat\delta}(j)=\sqrt{c^\top P_{bb}\,c}/(L\lVert u\rVert)$, avec $c$ la direction de la commande du plan courant au nœud $j$ (repère synodique) et $P_{bb}$ la covariance EKF du biais. Patch de 3 lignes (`tk/tk.diff`), compilé avec `py_compile`, option `ksig` (0 par défaut : chemin identique ; pas de marge à l'allumage, où $\sigma$ = 0). On le tire sur les 5 graines-filets.
- **Ma prévision : 0 à 2 filets supprimés sur 5**, contre ≥ 6/9 pour le Théoricien. Raison : avant la TRN, $\hat\delta+2\sigma$ ≈ 0,9–1,5 % + 1,15 % reste sous $\beta_j$ = 3 %, donc la marge est inactive aux nœuds 8–24, là où $\hat\delta$ est faux. Elle ne mord qu'aux nœuds 28–36, où $\sigma$ est déjà réduit. Ergols : +0 à +1 kg.
- **N_L** passe de 10 à 6 graines (2400, 2401, 2404, 2405, 2406, 2408), d'où une prévision de 0 filet sur 6 (au plus 1). Budget total : 60.
