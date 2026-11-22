# Pourquoi une vitesse latérale de quelques m/s vers 400 m déclenche le filet du nœud 38 (Théoricien, 22 nov., cycle 2)

Le constat de départ est celui de l'Expérimentateur au cycle 2, rapporté par le coordinateur : les filets naissent d'une vitesse latérale d'environ 6 m/s vers 390 m, avec $\hat\delta$ sous-estimé de 0,5 à 1 %, médiane −0,67 % au nœud 16. Je ne l'ai pas revérifié, et je n'ai lu ni `run_v3` ni aucun jsonl.

## Argument : le cône de poussée

Notons $a=\lVert u\rVert\le c\,\bar a$ l'accélération de poussée, avec $a_v$ et $a_h$ ses composantes verticale et horizontale ($a_h^2+a_v^2\le c^2\bar a^2$).

1. **La verticale est prioritaire.** En fin de freinage, il faut tenir la gravité ($g$ = 0,1135 m/s²), annuler la vitesse verticale et rester au-dessus du plancher. Avec $\bar a$ = 0,1755 m/s² en fin de freinage (profil `obs6.py`), le rapport $g/\bar a$ vaut 0,65 : la composante verticale prend déjà la majeure partie de l'autorité.
2. **Ce que coûte la latérale.** À $a_v$ fixé, demander $a_h$ coûte $c\bar a-\sqrt{c^2\bar a^2-a_h^2}\approx a_h^2/(2c\bar a)$ d'autorité. Ce coût est quadratique : il est faible pour 1–2 m/s et grandit vite au-delà.
3. **Ce que coûte une erreur sur $\hat\delta$.** Elle retire $(\delta-\hat\delta)\bar a$ d'autorité *réelle* à un plan qui croit l'avoir. Ce retrait est linéaire, et il porte sur la norme, donc d'abord sur la verticale qui sature.
4. **Le filet.** Il se déclenche quand l'autorité laissée par la verticale ne suffit plus à annuler la latérale, plus la position, avant la porte.

## Jouet 2-D (`lat2d.py`, sortie `lat2d_sortie.txt`)

Mise en place :
- départ à $h_0$ = 390 m, avec $v_z$ = −5 m/s [SUPPOSÉ : ordre de grandeur tiré du profil $h_{36}$ = 667 m, $h_{38}$ = 261 m] ;
- porte à 30 m : $\lvert v\rvert$ dans ±0,5 m/s autour de $(0,-1)$ m/s, position à ±10 m [SUPPOSÉ : la porte du code n'a pas été relue] ;
- $T$ = temps restant ;
- on cherche la fraction minimale $c^\star$ de $\bar a$ qui rend le problème faisable (bissection sur un SOCP).

[VÉRIFIÉ : `lat2d_sortie.txt`]

| $T$ | $v_x$ = 0 | 2 | 4 | **6** | 8 m/s |
|---|---|---|---|---|---|
| 90 s, porte libre | 0,967 | 0,968 | 0,977 | **0,998** | 1,036 |
| 90 s, porte fixe | 0,967 | 0,969 | 0,983 | **1,013** | 1,057 |
| 135 s, porte fixe | 0,844 | 0,848 | 0,859 | 0,879 | 0,907 |

- **Disponible.** L'autorité utilisable vaut $1-\beta-(\delta-\hat\delta)$, soit environ 0,98–0,99 aux nœuds 36–38 ($\beta$ = 0,81 % puis 0) pour une erreur sur $\hat\delta$ de 0,5–1 %.
- **Lecture.** Avec 90 s restants depuis 390 m, la verticale seule demande 0,967 de l'autorité. Une vitesse latérale de 6 m/s ajoute 3 à 4,6 points ($c^\star$ = 0,998–1,013) : l'autorité est épuisée. Une erreur de 0,5–1 % sur $\hat\delta$ suffit alors à basculer, alors qu'avec $v_x$ ≤ 2 m/s il reste 1–2 points de marge.
- **Sensibilité.** À 135 s, il reste environ 10 points de marge et rien ne bascule. Le mécanisme exige donc un plan **en retard sur la verticale**, et c'est précisément ce que produit un déficit non vu pendant le freinage.
- **Une vitesse latérale imprévue coûte peu.** Ajouter 1 m/s à 6 m/s ne coûte que 0,4 point à 90 s (1,013 → 1,017), et 2,8 points à 135 s (0,879 → 0,907). Ce qui déclenche le filet est la conjonction de trois choses : peu de temps, verticale saturée, latérale de l'ordre de 6 m/s.
- **Limites.** 2-D, gravité constante, porte supposée. Le jouet montre un mécanisme plausible ; il ne dit rien des taux.

## Le test de P25 couvre-t-il ce mécanisme ?

- **Lemme 1 (déterministe) : oui, formellement, mais avec du conservatisme.**
  - L'écart d'exécution dû à $\hat\delta$ entre dans $\delta x^{\text{eff}}$ (prop. 3).
  - Le test exige $m_j\le\mu_j$ avec l'inégalité triangulaire : il traite la correction latérale comme si elle coûtait $\lVert\Delta u\rVert$, alors que son vrai coût est d'environ $\lVert\Delta u\rVert^2/(2\lVert\bar u\rVert)$ (point 2). Il est donc **conservatif** sur la latérale.
  - Il est en revanche exact sur la composante alignée, qui est celle que l'erreur sur $\hat\delta$ retire.
  - Avec $\mu_{38}$ = 0,81 % de $\bar a$, il échoue pour ces tirages. C'est cohérent avec la couverture de 72,7 % des sauts des nœuds 28–38 à $\delta$ = 2 %.
- **Prop. 4 (probabiliste) : non.**
  - Le défaut dû à $\hat\delta$ n'est ni centré ni exogène : il a un signe systématique (erreur négative), et il dépend du profil $\beta$ à travers la réserve consommée. (H6) est violée.
  - La couverture probabiliste de P25 ne compte que les sauts de navigation. Elle ne prédit pas ces filets.
- **Ce qui couvrirait le mécanisme.**
  - (i) Un test non conservatif sur la latérale, c'est-à-dire résoudre $\mathcal P_j$ lui-même, ce que fait `nurel` à bord.
  - (ii) Une réserve séparée pour le moteur, qui empêche la saturation verticale : la variante BP (borne produit).
  - (iii) Une porte plus haute, ou un temps restant plus long au même point, qui redonne de la marge verticale (ligne $T$ = 135 s).
- **Pour le papier.** « The safety-net events are consistent with an authority shortfall: once the vertical channel saturates late in the burn, a residual lateral velocity of a few m/s exhausts the remaining thrust cone. Lemma 1 bounds this case only conservatively, and the Gaussian version (Prop. 4) does not apply because the deficit-estimate error is biased. » Le qualificatif « consistent » vaut parce qu'il n'y a pas de test causal déclaré (règle R.4).
