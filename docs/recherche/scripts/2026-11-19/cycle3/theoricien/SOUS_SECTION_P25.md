### Faisabilité des replanifications et réserve de poussée (P25)

À chaque nœud de replanification $j$, la chaîne résout le sous-problème convexe $\mathcal P_j$ depuis l'état estimé $\hat x_j$, avec la borne de poussée $(1-\beta_j)\,T_{\max}$ et une commande virtuelle $\nu$ pénalisée. Une replanification est *saine* si $\mathcal P_j$ est faisable avec $\nu=0$. La réserve $\beta_j$ décroît avec le temps ; sa libération $r_j=\beta_{j'}-\beta_j$, entre deux plans $j'$ et $j$, paie la correction du saut de navigation $\delta x_j=\hat x_j-\bar x_j$, où $\bar x_j$ est l'état prédit par le plan précédent.

**Énoncé démontré.** Linéarisation autour du plan précédent, hypothèses (H1)–(H5) de la note : dynamique affine exacte, masse découplée, boîte terminale $(w_r,w_v)$, plancher d'altitude aux nœuds. Soit $m_j(\delta x_j)$ la correction de commande minimale, rapportée à $\bar a=T_{\max}/m$, qui ramène le saut dans la boîte terminale ; c'est un problème convexe de petite taille. Si
$$m_j(\delta x_j)\,(1+\alpha\bar a_{\max}T_j)\le r_j\min_k\bar a_k ,$$
alors $\mathcal P_j$ est faisable sans commande virtuelle. Une borne fermée $g_j(\delta x_j)\ge m_j$ permet de dimensionner $\beta$ hors ligne. Les fonctions $F_j(r)=P(g_j\le r)$ sont log-concaves ; l'allocation $\beta^\star$ qui maximise $\sum_j\log F_j(r_j)$ à budget $\beta_0$ fixé est donc un problème concave.

**Déficit de poussée.** On estime le déficit $\hat\delta$ par l'accéléromètre (moindres carrés récursifs), puis on planifie avec $\min(1-\beta_j,1-\hat\delta_j)\,T_{\max}$ en commandant $u/(1-\hat\delta)$ (configuration A″). L'énoncé reste vrai avec $\beta^{\text{eff}}_j=\max(\beta_j,\hat\delta_j)$ et la libération $\tilde r_j=\beta^{\text{eff}}_{j'}-\beta^{\text{eff}}_j$. La partie de $\delta-\hat\delta$ due au biais résiduel d'accéléromètre n'engendre aucun saut supplémentaire (preuve par soustraction des dynamiques estimée et de référence).

**Ce que montrent les plans réels.** On a évalué le certificat exact $m_j$ sur 200 replanifications (20 graines), avec la loi de $\hat\delta$ et un gel de $\hat\delta$ au dernier nœud. Il certifie 97,5 % des sauts des nœuds 28–38 à $\delta=0$, 94,5 % à $\delta=0{,}8$ % et 72,7 % à $\delta=2$ %. Le déficit consomme la réserve une pour une : tout nœud tel que $\beta_{j'}\le\delta$ perd sa libération, soit les nœuds 36 et 38 à 2 %. Aucune replanification antérieure au nœud 28 n'est certifiée, avec ou sans déficit : $\beta^\star$ y est constant. Leur faisabilité repose sur la liberté de remodeler la trajectoire, que le certificat ne capture pas, et elle n'est établie que par Monte-Carlo.

**Limites.**
- Le résultat est déterministe et local : linéarisation, couplage de masse négligé.
- La version probabiliste repose sur une borne de Boole et sur une loi gaussienne des sauts calculée par un filtre linéaire.
- Les $m_j$ proviennent de plans sans déficit ; leur loi sous A″ à 2 % n'est pas mesurée.
- La phase terminale (< 50 m) et le filet de sécurité ne sont pas couverts.
- Une couverture complète sous déficit exige de connaître le déficit avant la phase de remodelage. On ajoute alors $\hat\delta^{\text{pl}}_0=\delta_{\text{prior}}$ à la réserve, sous la forme $1-(1-\beta_j)(1-\hat\delta^{\text{pl}}_j)$, avec $\hat\delta^{\text{pl}}$ non croissant. La couverture revient alors à 97,5 % pour tout $\delta\le\delta_{\text{prior}}$, au prix de +0,9 kg d'ergols au nominal pour $\delta_{\text{prior}}=0{,}8$ % et de +5,2 kg pour 2 % (plan déterministe) ; ce schéma n'a pas encore été testé en Monte-Carlo.
