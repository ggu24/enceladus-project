# Critique croisée — Veille, cycle 3 (19 nov., 05:40)
Sources : les RAPPORT.md des 4 agents (résumés), STATS_A2P.txt ; littérature : SLIM [U] (ueda2025), Gao 2026 [G26], Apollo 14 [A14], Green 2018 [G18], Ridderhof [R].

## (D1) A″ prêt pour un confirmatoire ? Oui, avec hsub, et la non-isolation n'est pas bloquante.
- **Vérifié** (STATS_A2P l. P1–P5, recalculé par le Reviewer). 30/30 à 2 %, h_min ≥ 24,4 m ; −0,01 kg [−0,10 ; +0,07] à δ = 0 ; **30/30 à 0,8 % pour +1,10 kg [+0,73 ; +1,47] contre A à 0**. Utilité 5. Le résumé de la consigne dit 28/28 : le fichier final dit 30/30, il faut garder 30/30.
- **Objection.** Le gain sur `dhat=1` (+10,4 m de h_min) mélange trois changements : la borne, le RLS et gb/hsub. Ce n'est pas bloquant pour un confirmatoire de **configuration**, car on certifie le paquet. C'est en revanche bloquant pour toute phrase du papier qui attribuerait le gain à la borne. Il faut un MC d'ablation de 30 graines le 20 (A″ avec le filtre du 1er ordre ; `dhat=1` avec le RLS), ou écrire « paquet A″ ».
- **hsub : le garder.** Il ne coûte rien et vaut 0 m d'écart entre nœuds et continu (P1, P3, P5). Sur un relief réel au pôle Sud, c'est la seule garantie entre deux nœuds. Le Reviewer a raison de dire qu'il n'a pas sauvé 1021.
- Point à surveiller : à δ = 0, la borne $1-\hat\delta$ est active au nœud 38 (STATS_A2P, post hoc P3). Le bruit de $\hat\delta$ dépasse donc $\beta_{38}$. C'est sans effet ici, mais le confirmatoire doit enregistrer le nombre de nœuds où la borne est active.

## (D2) Formulation de δ dans le papier — corriger un piège de signe
- **Vérifié** (Expérimentateur, Reviewer) : sur-poussée de 1 % bénigne (30/30, −1,34 kg) ; déficit de 0,8 % → 9/30 avec 19 crashs. Utilité 5.
- **Mon objection, sur ma propre formulation du cycle 2.** Apollo 14 est une **sur-poussée** de +0,8 % [A14 Tab. 3], donc le cas bénin. Aucun vol que j'ai lu ne documente un **déficit** chiffré. Le déficit de SLIM, la tuyère à 50 m, n'est pas chiffré (briefing ISAS, preuve faible).
- Formulation proposée : « La poussée réelle s'écarte de la poussée calibrée de l'ordre du pourcent : +0,8 % en vol sur le DPS d'Apollo 14 [A14] ; σ = 1,67 % sur l'accélération de poussée dans le MC de conception de SLIM [U, Tab. 7]. L'effet est asymétrique : une sur-poussée de 1 % est bénigne, un déficit de 0,8 % fait échouer 21 tirages sur 30 sans remède. »
- Ne pas écrire « 0,8 % de déficit observé en vol ». Écrire « 0,8 %, ordre de grandeur de vol, en déficit ».

## (D3) C2 avec δ_prior = 0,8 % : l'adopter, en option nommée, et non par défaut dans le confirmatoire du 21
- **Plausible** (Théoricien : calcul sur 200 replanifications réelles, non relu ligne à ligne par moi). Utilité 4.
- Arguments pour : 97,5 % de couverture restaurée pour +0,9 kg ; c'est une marge **consommée** par l'actionneur au sens de Ridderhof [R ch. 2] ou de la partition $U_o+U_f$. C2 sépare proprement la réserve « actionneur » de la réserve « navigation » libérée par P25 : c'est la meilleure histoire pour le papier.
- **Objection.** C2 n'a **pas été simulé**. Le +0,9 kg est une prédiction, et la couverture à δ = 2 % > δ_prior n'est pas restaurée.
- Il faut un MC exploratoire de C2 le 20 (30 graines, δ ∈ {0 ; 0,8 ; 2 %}) avant de le figer. Sinon, le confirmatoire du 21 teste A″ seul et C2 reste une « variante certifiée » en discussion.
- Rappel : aucun saut n'est certifié aux nœuds 4–24. P25 n'y couvre rien, et le papier doit le dire tel quel.

## (D4) Rejeu ς : une note dans P25 suffit
- **Vérifié** (Expérimentateur et Reviewer, n = 35–47) : 2 plans sur 517 avec ς > 1e-4 (graines 752 et 764, nœud 4, RTI, ν ≈ 1e-11), 1,94 et 0,85 kg, critère inchangé. Utilité 3.
- Il faut le quantifier dans le papier comme limite de la relaxation exacte : elle n'est garantie qu'à convergence, pas au 2e sous-problème RTI. Ajouter ς ≤ 1e-4 comme co-critère enregistré, ce que fait déjà le plan du Reviewer.

## (D5) Plan du confirmatoire du 21 : d'accord, avec trois ajouts
1. **δ uniforme [−2 ; +2] %** couvre ≈ ±1,2σ de SLIM. Ajouter une **strate déficit [0,5 ; 2] %** d'au moins 100 graines : c'est la moitié dangereuse, et la moitié sur-poussée gaspille de la puissance statistique.
2. **Canal d'observabilité de $\hat\delta$** [G18 §IV]. Le simulateur suppose une masse parfaite et aucun biais d'accéléromètre (`mc_final_vert2.py:56-61`, cycle 2). Pour le 20 : test de 5 à 10 graines avec un biais axial de 1e-3 m/s² (≈ 0,6 % de $\delta$) et une erreur de masse de 1 %, sans quoi un relecteur GNC objectera.
3. **Bras A apparié (100 graines) : l'enregistrer aussi sous δ < 0** pour publier l'asymétrie.
- Manque pour le 20 : l'ablation (D1), le MC de C2 (D3), le test de biais (D5.2) et le hachage du plan avant le 21.
- Pour la littérature, citer [G26] comme « robuste aux contraintes d'état, autorité nominale, repli par allongement du temps » : c'est le contraste direct avec A″ et P25.
