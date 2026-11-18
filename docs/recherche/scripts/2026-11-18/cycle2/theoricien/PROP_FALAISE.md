# PROP_FALAISE — falaise d'allumage : convexe et Klumpp (Théoricien, cycle 2, mise à jour 04:35 Paris)

**Statut : partie (ii) de la conjecture de 04:18 RÉFUTÉE numériquement ; partie (i) confirmée avec une correction (le mur est un mur d'ergols, pas de poussée seule).** Ce n'est pas une démonstration : c'est un balayage SCvx en boucle ouverte, nominal L2 sans bruit, avec une grille en $t_f$ grossière.

## Repères

- $s$ = décalage d'allumage, compté depuis $t_0$. $t_0$ est **l'allumage nominal du convexe**, et non l'apoapse : `cycle1/ingenieur/mc_klumpp.py:19`. Les « 233,0 / 233,5 s » de Klumpp et le $s$ de `tf_sweep.py` ont donc la même origine. [VÉRIFIÉ : lecture du code]
- $t_f = s + T_B$ est l'arrivée, comptée depuis $t_0$ ; $T_B$ est la durée de combustion.
- Le sous-problème `seq.brake` (`seq.py:43-102`) se règle ainsi :
  - poussée bornée par $(1-\beta)T_{\max}$, avec $\beta = 0{,}03$ ;
  - arrivée au site à vitesse nulle (`seq.py:79`) ;
  - contrainte de surface linéarisée ;
  - $m \ge m_{\text{dry}}$.
  La valeur « 268,561 kg » est la saturation $m_0 - m_{\text{dry}}$ des cas infaisables (`TF_TABLE.txt:3`).
- Faisabilité : $h_{\min} > -10$ m, $\|\nu\|_\infty < 10^{-6}$, écart de rejeu < 50 m et < 0,5 m/s (`seq.py:102`).
- Klumpp : pose si l'allumage est à 233,0 s, échoue à 233,5 s (`CONTEXTE.md:24`).
- Oracle en boucle fermée : allumage moyen 234,1 s, retard moyen 7,9 s (`ingenieur/ANA_ORACLE.txt:3-4`).

## Résultats (`theoricien/FALAISE.jsonl`, `tf_sweep.py` avec $\beta=0{,}03$, $N=40$, 40 itérations)

| $s$ (s) | $t_f$ (s) | faisable | ergols de freinage (kg) |
|---|---|---|---|
| 226 | 1800 | non | — |
| 233,5 | 1800,5 | non | — |
| **233,5** | **1900,5** | **oui** | **219,65** |
| 240 | 1900 | oui | 221,01 |
| 250 | 1900 / 2000 | non / oui | — / 232,54 |
| 260 | 1900 / 2000 / 2100 / 2200 | non / non / oui / oui | — / — / 243,50 / 248,72 |
| 270 | 2200 | oui | 253,01 |
| 280 | 2300 | oui | 261,20 |
| **290** | 2250 / **2300** / 2400 | non / **oui** / oui | — / **266,56** / 268,36 |
| 293 | 2300 | non | — |
| 295 | 2250 / 2300 / 2350 | non | — |
| 300 | 2350 / 2400 / 2500 | non | — |

[VÉRIFIÉ : sortie de `tf_sweep.py`, 24 points, entre 10 et 50 s CPU chacun]

## Proposition (énoncé corrigé)

Soit $\mathcal K$ l'ensemble des allumages $s$ (sur l'arc balistique du nominal) pour lesquels il existe un $t_f$ tel que `brake` soit faisable avec $(1-\beta)T_{\max}$ et $m \ge m_{\text{dry}}$.

**(P) Sur la grille testée, $\mathcal K \supset [0 ;\,290]$ s et $293 \notin \mathcal K$ (pour $t_f = 2300$ s).** Le bord vaut $s^\star \in [290 ;\,293)$ s. [VÉRIFIÉ : table ci-dessus. Le « $\notin$ » est SUPPOSÉ hors grille, voir les limites.]

1. **Il n'y a pas de falaise de coût dans $\mathcal K$.** Le coût au plus petit $t_f$ faisable de la grille croît régulièrement, d'environ 1,2 kg par seconde d'allumage, entre 233,5 et 290 s :
   - 219,7 kg à 233,5 s ;
   - 232,5 kg à 250 s ;
   - 243,5 kg à 260 s ;
   - 266,6 kg à 290 s.

   Le $t_f$ minimal faisable recule d'environ 1 s par seconde d'allumage au-delà de 230 s. Au bord, la contrainte active est la masse sèche : 266,6 kg sur 268,56 kg disponibles. Avec la désorbitation de 5,44 kg (`TF_TABLE.txt:1`), on arrive à 272,0 kg sur un budget de 274 kg.
   - Le bord de $\mathcal K$ est donc un **mur d'ergols** : il apparaît quand la combustion pleine poussée la plus courte qui annule la vitesse consomme tout le propergol.
   - [VÉRIFIÉ : chiffres] [SUPPOSÉ : interprétation de la contrainte active ; les multiplicateurs n'ont pas été extraits]
2. **La saturation ne distingue pas le bord.** Toutes les solutions faisables, y compris celle à 233,5 s, sont saturées sur 38 ou 39 nœuds sur 40 (champ `thr`). Le profil de commande optimal pour la consommation est « pleine poussée, puis un nœud partiel » partout dans $\mathcal K$. L'indice « saturé partout » de la conjecture (fait 3 de la version de 04:18) n'est donc pas un signe de proximité du bord. [VÉRIFIÉ : champ `thr`]
3. **Réfutation de (ii).** La falaise de Klumpp, à 233,0–233,5 s, se trouve à **au moins 56,5 s** d'allumage avant le bord de $\mathcal K$ (290 − 233,5). Au bord, le convexe dépense **≈ 47 kg de plus** qu'à 233,5 s (266,6 contre 219,7 kg), mais il pose encore.
   - L'oracle en boucle fermée, à 234,1 ± 9,6 s, place lui aussi la falaise de Klumpp loin du bord.
   - La falaise est donc **propre à la loi** (calage cubique de $t_{go}$, reprise de manette avant la porte, cible haute) et non physique.
   - [VÉRIFIÉ : boucle ouverte sans bruit, avec la réserve de mission ci-dessous]
4. **Corollaire, une correction au fait 1 de la version de 04:18.** L'indépendance du coût vis-à-vis de l'allumage à $t_f$ fixé ne tient que pour $s \lesssim 200$ s. À $t_f = 1800$ s, l'allumage à 226 s est déjà infaisable. Le décalage de 226 s exige $t_f \gtrsim 1850$–1950 s.

## Limites (pourquoi ce n'est pas une preuve)

- **Infaisabilité.** Un « non » de SCvx en 40 itérations n'est pas un certificat d'infaisabilité : la région de confiance peut simplement s'effondrer. Seuls les « oui » sont des certificats, après rejeu non linéaire. Le bord $s^\star \ge 290$ s est donc sûr ; $s^\star < 293$ s ne l'est pas. Dans tous les cas, la marge est **d'au moins 56,5 s**. [SUPPOSÉ pour la borne supérieure]
- **Grille en $t_f$.** Elle a un pas de 50 à 100 s. Les ergols « au bord » sont des majorants du minimum en $t_f$ (environ 1 à 3 kg d'erreur possible). [SUPPOSÉ]
- **Problèmes différents.**
  - Le convexe vise directement le site, sans porte haute, sans cône de descente et sans phase terminale.
  - Klumpp vise la porte haute, puis enchaîne sur la phase terminale.
  - Le convexe suppose une borne uniforme $(1-\beta)T_{\max}$ et ne tient aucune réserve d'ergols.

  La marge réelle du convexe en mission serait donc plus petite que 56 s. Elle reste très probablement > 30 s : le nominal à 233,5 s laisse environ 49 kg de marge, et chaque seconde coûte environ 1,2 kg. [SUPPOSÉ]
- **Robustesse.** Cette étude se limite au nominal L2 sans bruit ; un seul $\beta$ a été testé.

## Lien avec P25

Le certificat $m_j$ de P25 doit être relu comme une distance au mur **d'ergols** de $\mathcal K$, et non à un mur de poussée [SUPPOSÉ]. La pente d'environ 1,2 kg/s donne une conversion directe entre marge d'ergols et marge d'allumage. Cette conversion est à vérifier en boucle fermée sur les graines 930–959.
