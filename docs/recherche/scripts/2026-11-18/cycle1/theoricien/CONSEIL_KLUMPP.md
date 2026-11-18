# CONSEIL_KLUMPP — plage de paramètres de la routine de manette transposée à Encelade (Théoricien, nuit du 18 nov., cycle 1)

**Version 2, 02:30 (Paris)** : analytique, vérifiée sur un jouet. Le §0 est à lire en premier.

Pour l'Ingénieur (tâche (a)). Sigles : T/W (rapport poussée/poids), LM (module lunaire), CR3BP (problème restreint à trois corps).

## 0. En bref (à appliquer)

1. **Seuil et cible terminale.**
   - Prendre $\eta_f$ = 0,85–0,90 (0,85 est le mieux depuis le nœud 26 ; 0,90 est le mieux depuis l'allumage) et $\eta_{\text{sat}}=\eta_f+0{,}05$ (point de départ : 0,90 / 0,95, $\theta_f$ = 30°).
   - **Ne pas reprendre les 57 % d'Apollo** : sur le jouet, ils coûtent +19 % sur les 630 dernières secondes.
   - Le seuil $\eta_{\text{sat}}$ compte peu tant qu'il est voisin de $\eta_f$, à ±0,05 près. C'est **$\eta_f$ et la portée initiale qui règlent tout**.
2. **Bouton de ciblage.** C'est la portée initiale (ou, de façon équivalente, l'allumage), réglée par un tir 1-D.
   - Trop court d'environ 1 km : la loi reste saturée et touche le sol avec 40–90 m/s horizontaux. C'est une **falaise**, pas une dégradation douce.
   - Juste au-delà : la manette est reprise, mais $t_{\text{rec}}$ grimpe de 100 à 200 s par km de portée en plus, et les ergols de 1 à 3 kg/km.
   - **Viser la falaise + une marge.** Le $t_{\text{rec}}$ minimal obtenu est d'environ 170 s depuis l'allumage et d'environ 120 s depuis la fin de freinage : la cible de 60–120 s de l'angle est à la limite de ce que le jouet atteint.
3. **Inclinaison finale.** Garder $\theta_f\le30$–35°, pas les 60° d'Apollo.
4. **Jerk cible.** $J_{TGZ}=0$ suffit dans le jouet. L'éq. 22.5 donne environ $3\times10^{-6}$ m/s³, négligeable.
5. **Ordre de grandeur attendu au nominal sans bruit** : +4 à +7 % sur l'optimum convexe (voir §4, avec réserves).

**Nouveaux symboles** (à ajouter à la table de ROADMAP.md) :
- $\eta_{\text{sat}}$ : seuil de saturation. On tient $(1-\beta)T_{\max}$ tant que la poussée demandée par l'éq. 7 de Klumpp dépasse $\eta_{\text{sat}}(1-\beta)T_{\max}$, avec une hystérésis de +0,05 pour revenir en saturation. Le symbole est de la famille de $\bar\eta$ ; j'ai évité $\sigma$, déjà pris 6 fois.
- $\eta_f$ : fraction de poussée cible au terminus, $\lVert A_{TG}-\mathbf g\rVert m_f/((1-\beta)T_{\max})$.
- $\theta_f$ : inclinaison de la poussée cible sur la verticale.
- $t_{\text{rec}}$ : avance de la reprise de la manette sur la fin du guidage.
- $n_{\text{eff}}=(1-\beta)T_{\max}/(mg)$.
- $\delta$ : marge $\eta_{\text{sat}}-\eta_f$.
- $x_0$ : portée initiale le long de la surface.

Fractions **rapportées à $(1-\beta)T_{\max}$** ; ×0,97 pour les avoir en fraction de $T_{\max}$.

## 1. Pourquoi les chiffres d'Apollo ne se transposent pas

$n_{\text{eff}}$ vaut 1,43 à l'allumage et 1,53 en fin de freinage [VÉRIFIÉ : 0,97 × `P63_THEORIE.md` §1]. Le LM avait un T/W d'environ 3–4 en fin de P63 [SUPPOSÉ : 46,7 kN pour environ 8 t sous 1,62 m/s²].

Une manette à 57 % donne $0{,}57\times1{,}53=0{,}87<1$ : elle ne porte pas le véhicule.

## 2. Bornes analytiques

**(B1) Autorité verticale.**
$$\eta_f\,n_{\text{eff}}\cos\theta_f>1.$$
À $n_{\text{eff}}$ = 1,53, la fraction minimale vaut :

| $\theta_f$ | 0° | 20° | 30° | 45° |
|---|---|---|---|---|
| $\eta_f$ minimal | 0,65 | 0,69 | 0,75 | 0,92 |

À l'allumage ($n_{\text{eff}}$ = 1,43), ces valeurs deviennent 0,70 / 0,75 / 0,81 / 0,99.

Le jouet montre que cette borne n'est **pas** une condition d'arrivée à la porte. Avec 0,85 à 45°, ou 0,57 à 25°, il arrive, car le terminus est atteint à $T=-8$ s. C'est une condition **d'autorité pour la phase suivante** (approche ou descente verticale) et pour rejeter les dispersions.

**(B2) Reprise.**
- La demande suivie sur la quartique tend vers $\eta_f$, donc il faut $\eta_{\text{sat}}\gtrsim\eta_f$.
- **Correction par le jouet** : même $\eta_{\text{sat}}$ = 0,84 < $\eta_f$ = 0,85 reprend la manette, car la demande *traverse* $\eta_f$ en descendant au moment de la reprise.
- Ergols identiques à 0,01 kg près (84,28–84,29 kg) pour $\eta_{\text{sat}}\in[0{,}84 ; 0{,}95]$ à $\eta_f$ = 0,85 [VÉRIFIÉ : `KLUMPP_SCAN.jsonl`, lignes 1–5].
- La borne vraie est donc $\eta_{\text{sat}}\gtrsim\eta_f-\varepsilon$. La marge $\delta$ ne sert qu'à l'hystérésis sous bruit.

**(B3) Coût de la manette réduite.** Pendant $t_{\text{rec}}$, en freinage horizontal à altitude tenue (0,772 kg par m/s) :
$$\Delta v_{\text{rec}}=g\,t_{\text{rec}}\Big[\eta_f n-n\sqrt{(\eta_f n)^2-1}/\sqrt{n^2-1}\Big].$$

| $\eta_f$ | 0,95 | 0,90 | 0,85 | 0,80 | 0,75 |
|---|---|---|---|---|---|
| 60 s | 0,3 kg | 0,7 kg | 1,1 kg | 1,5 kg | 2,1 kg |
| 120 s | 0,6 kg | 1,3 kg | 2,1 kg | 3,0 kg | 4,2 kg |

En vertical, annuler $V_z$ coûte $V_z\,\eta n/(\eta n-1)$ : +26 % à 0,90 et +88 % à 0,80. La reprise doit donc se faire quand $|v_z|$ est faible.

## 3. Jouet (vérification)

Script : `klumpp_toy.py` (même dossier). Modèle :
- plan, Encelade sphérique à deux corps, **sans Saturne ni rotation** ;
- loi éq. 7, $t_{go}$ par la cubique éq. 12 (Newton, arrêt à $|\Delta T|<|T|/128$), manette ci-dessus ;
- cible : porte (0 ; 30 m), $V_{TG}=(0;-0{,}5)$ m/s, $A_{TG}$ = poussée $\eta_f$ inclinée de $\theta_f$ plus la gravité, $J_{TGZ}=0$ ;
- arrêt à $T>-8$ s.

Les cas sont :
- « Allumage » : $h$ = 38,7 km, $v_h$ = 190, $v_z$ = −88,5 m/s, $m$ = 2994,6 kg ;
- « Nœud 26 » : $t_{go}$ = 630 s du nominal convexe, $h$ = 2,23 km, portée 24,6 km, $v_h$ = 82,6 m/s, $v_z\approx0$, $m$ = 2870 kg. Le convexe brûle 86,8 kg de là à la fin.

[VÉRIFIÉ : `IGN_SCAN.txt` (allumage) et `KLUMPP_SCAN.jsonl` (nœud 26, 15 réglages, grille de 0,25 km, après correction de la courbure à 02:29)]

| Départ | $\eta_{\text{sat}}/\eta_f/\theta_f$ | $x_0$ minimal qui pose | ergols | $t_{\text{rec}}$ | à 1 km (0,25 km) de moins |
|---|---|---|---|---|---|
| Allumage | 0,95 / 0,90 / 30° | 162 km | **223,8 kg** | 171 s | sol à 40 m/s |
| Allumage | 0,92 / 0,85 / 30° | 165 km | 230,6 kg | 448 s | sol à 48 m/s |
| Allumage | 0,88 / 0,80 / 25° | 167 km | 237,5 kg | 553 s | sol à 63 m/s |
| Nœud 26 | 0,84–0,95 / 0,85 / 25° | 23,75 km | 84,3 kg | 37–41 s | sol |
| Nœud 26 | 0,92 / 0,85 / 35° | 24,0 km | 84,3 kg | 55 s | sol |
| Nœud 26 | 0,95 / 0,90 / 25° | 23,75 km | 85,2 kg | 115 s | sol |
| Nœud 26 | 0,90 / 0,80 / 25° | 24,0 km | 86,7 kg | 112 s | sol |
| Nœud 26 | 0,75 / 0,70 / 20° | 24,25 km | 90,2 kg | 136 s | sol |
| Nœud 26 | 0,61 / 0,57 / 25° (Apollo) | 25,75 km | **100,3 kg (+19 %)** | 309 s | sol |

Depuis le nœud 26, le convexe CR3BP consomme 86,8 kg. La comparaison n'est pas loyale : le modèle diffère et le jouet s'arrête à $T=-8$ s, à 34 m d'altitude. Seul l'écart **relatif** entre les réglages compte.

## 4. Lecture pour l'Ingénieur

- La loi de Klumpp **pose** dans le jouet si la portée initiale est réglée à la falaise + une marge.
- Le meilleur cas depuis l'allumage (223,8 kg) est à **+5,9 % de 211,3 kg**. Ce chiffre n'est **pas loyal** au sens strict, car le modèle est différent (pas de Coriolis, alors que $2\omega v\approx0{,}02$ m/s² à 190 m/s, soit environ 18 % de $g$) [SUPPOSÉ : ordre de grandeur, $\omega=5{,}3\times10^{-5}$ rad/s].
- Ce que le jouet montre de façon robuste :
  - (i) la falaise en portée ;
  - (ii) $\eta_f$ haut, 0,90, est meilleur que bas ;
  - (iii) le seuil $\eta_{\text{sat}}$ est secondaire ;
  - (iv) $t_{\text{rec}}$ est très sensible à $x_0$ : environ 100–200 s/km.
- Sous dispersions de navigation de 0,3 à 1,5 km (scénarios A/B), il faut une marge de 1 à 2 km en portée, soit environ +2 à +5 kg en plus, et un $t_{\text{rec}}$ de plusieurs centaines de secondes. **Une replanification de la portée (ou de l'allumage) depuis l'estimé EKF est donc indispensable**, sinon la loi tombera de la falaise sur une fraction des tirages [SUPPOSÉ, à tester sur 900–929].
- Dans le vrai repère de la chaîne, la falaise correspond à un retard d'allumage (le `p63ign` d'hier) : 1 km de portée à environ 190 m/s, c'est environ 5 s d'allumage. Cela concorde avec la « fenêtre d'allumage d'environ 3 s » de la poussée fixe d'hier : la modulation de la manette ne fait que **décaler la falaise**, elle ne la supprime pas. Ce sont les ergols *au-delà* de la falaise qui croissent doucement [SUPPOSÉ : transposition].
