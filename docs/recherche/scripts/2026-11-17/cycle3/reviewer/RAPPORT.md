# Rapport du Reviewer, cycle 3 (nuit du 17 nov. 2026, rendu vers 05:05 CET)

## (1) Résumé en 5 lignes
1. Avec les vraies matrices ZOH, le poids de $\nu$ par intervalle (`nuwk`, $c$ = 1,5) couvre tous les nœuds de replanification $j \ge 4$ (nœud 36 : 2,18 donné, 1,46 requis), mais pas le plan initial $j = 0$ (rapport 1,03) : la forme double intégrateur de la Prop. 6 sous-estime le poids requis de 54 % à $\tau$ = 1755 s, à cause du gradient de gravité radial.
2. (b) a été lancé avec $c$ = 1,5 avant que l'alerte n'arrive. Il reste valide pour ses critères pré-déclarés (nœud 36). La limite doit être déclarée et $c$ ne doit pas changer en cours de run.
3. Le résultat principal du papier reste le confirmatoire du cycle 1 (+ (c)). (b) ne couvre que L2 et ne peut donc pas le remplacer. Il doit être rapporté en entier, comme correctif secondaire. La règle de présentation n'a pas été écrite avant le 1er tirage de (b) : on peut l'ajouter tant que personne n'a regardé V4_L2.jsonl, en le disant.
4. `mc_p63.py` : aucune fuite de la vérité vers l'estimé, et l'appariement des conditions initiales et de la carte est exact. Trois points de loyauté restent à fixer avant le MC : réserve constante de 3 % contre le profil $\beta^\star$ du convexe, choix de la plus grande racine de $t_{go}$, et réglage à faire hors des graines 190–229.
5. J'ai écrit l'ébauche d'abstract IAC (≈ 305 mots) sur les seuls résultats vérifiés, avec un tableau de 10 points à consolider, et mis à jour `MANQUES_PAPIER.md`.

## (2) Affirmations
1. Avec $c$ = 1,5, le poids requis divisé par le poids donné vaut 1,03 / 0,96 / 0,79 / 0,69 / 0,67 / 0,55 aux nœuds $j$ = 0 / 4 / 16 / 28 / 36 / 38. [VÉRIFIÉ : `chk/wcheck.py`, nominal NRHO L2, `A.zoh_holdT`, norme ℓ1 par colonne de $\mathrm{diag}(1/S_x)\,C\,\Phi(t_N,t_{k+1})\,\mathrm{diag}(S_x)$, multipliée par $w_G$]
2. Le rapport entre le poids requis et la forme double intégrateur va jusqu'à 1,543 ($j$ = 0) et tombe à 1,006 au nœud 36. [VÉRIFIÉ : même script]
3. La rotation $C$ du repère du site vaut diag(−1, 1, −1). La norme ℓ1 n'en est pas changée, donc pas de facteur $\sqrt3$. [VÉRIFIÉ : impression de `seq.model.C`]
4. Avec les options par défaut, `mc_final_v4.py` donne les mêmes sorties que v3 sur la graine 190 (seuls `cpu` et `t_replan_med_s` diffèrent). [VÉRIFIÉ : comparaison des clés de ID_190 et REF_190]
5. Sur la fumée `nuwk=1 einfo=1` (graines 190, 216, 238) : E36 = E38 = faisable et $\nu_{36} \le 3{,}4\cdot10^{-10}$. [VÉRIFIÉ : NUWK_smoke.jsonl]
6. `einfo` ne change pas la trajectoire : NSKIP est restauré, LAST est réécrit, et ni TF ni les générateurs aléatoires ne sont touchés. [VÉRIFIÉ : lecture du code]
7. Dans P63, les tirages de l'état vrai, de la carte, de $e_0$ et du biais suivent le même ordre et les mêmes générateurs que v4. Les bruits de navigation divergent ensuite. [VÉRIFIÉ : lecture du code, l. 80–81 de P63 contre l. 273–297 de v4]
8. P63 utilise une valeur de $\beta$ constante (0,02995), alors que le profil `bstar.json` du convexe descend à 0 au nœud 38. [VÉRIFIÉ : `bstar.json`, `mc_p63.py`]
9. Test de Fisher unilatéral, 10/230 contre 2/230 : p = 0,018. [VÉRIFIÉ : scipy]
10. Les 10 premiers tirages de (c) (440–449) ont tous posé, avec $h_{\min}$ ≥ 46,5 m et $r_h$ carte ≤ 42,8 m. [VÉRIFIÉ : lecture de C_L2.jsonl ; descriptif partiel]
11. Les mesures de P63 arrivent jusqu'à 1 s en retard (20 s en vol balistique) par rapport aux instants du convexe ; l'effet devrait être faible. [SUPPOSÉ]

## (3) Résultats (pertinence Encelade 1–5)
- Correction quantitative de la Prop. 6 avec la vraie dynamique (tableau ci-dessus) : 4/5. Elle conditionne la façon d'énoncer la proposition dans le papier.
- Règle de présentation cycle 1 / (b), pour éviter le p-hacking : 5/5, voir `PREREG3_REVIEW.txt` R1–R4 et A1–A3.
- Revue de P63 (L1–L9) : 4/5.
- Abstract v0 et tableau des points à consolider : 5/5.

## (4) Ce qui n'a pas marché
- L'alerte U1 (passer à $c$ = 2) est arrivée après le lancement de (b) à 05:00:46. Pas de dégât sur les critères de (b), mais la configuration corrigée garde une limite au plan initial.
- La règle R3 n'a pas été inscrite dans PREREG3 avant le 1er tirage.
- Je n'ai relancé aucun tirage complet : la fumée de l'Ingénieur est lue, pas reproduite.

## (5) Livrables (dans `$SCRATCH/cycle3/reviewer/`)
`PREREG3_REVIEW.txt`, `CODE_REVIEW.txt`, `ABSTRACT_IAC_v0.md`, `MANQUES_PAPIER.md` (avec la section « Mise à jour du cycle 3 »), `chk/wcheck.py`.

## (6) Papiers inaccessibles
Aucun nouveau. Ridderhof & Tsiotras 2021 et la thèse restent non lus (voir cycles 1–2).

## (7) Questions pour Aug
1. Valides-tu la règle « le cycle 1 reste le résultat principal ; la configuration corrigée ne devient principale qu'après un confirmatoire P3 neuf » ?
2. Pour P63, quelle réserve veux-tu : la même réserve constante, ou le même profil $\beta^\star$ que le convexe (voir L3) ?
3. Q52 (où le site est-il défini) conditionne toujours la phrase [7] de l'abstract.
