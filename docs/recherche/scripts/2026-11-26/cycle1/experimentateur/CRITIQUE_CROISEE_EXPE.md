# Critique croisée — Expérimentateur, cycle 1, 26 nov. 2026

## Abstract v2.3 du Reviewer, chiffre par chiffre
| Chiffre | Verdict | Preuve |
|---|---|---|
| 99/102, borne 93,6 % | VÉRIFIÉ | bilan_sortie.txt §3 (93,57 %) |
| 390/390, 99,41 % ; 230/230, 99,00 % | VÉRIFIÉ | §3 |
| site vrai 93,1 % (370/390) | VÉRIFIÉ | §3 (93,13 %) |
| 7 → 0, McNemar p = 0,0078 (200 paires) | VÉRIFIÉ | §4 |
| « no measurable propellant cost » | VÉRIFIÉ | A‴ − A″ = −0,49 kg, IC 90 % t [−0,99 ; +0,01], n = 200, médiane 0,00 |
| « tolerated only 0.55–0.7 % » | RECALCULABLE, mais formulation FAUSSE | voir plus bas |

**Le « 0,55–0,7 % ».** On le recalcule avec `recalc_chiffres.py` §7, sans simulation. C'est le point où le taux de succès passe à 50 %, obtenu par interpolation linéaire entre deux points : 0,5 % (graines 1030–1059) et 0,8 % (graines 2060–2089). Ce ne sont pas les mêmes graines, et chaque point n'a que n = 30.
- Critère principal : 26/30 à 0,5 %, 9/30 à 0,8 %, d'où 0,69 %.
- Principal sans filet : 19/30 à 0,5 %, 0/30 à 0,8 %, d'où 0,56 %.
- Les IC à 90 % des deux points sont larges : [72 ; 95] % et [17 ; 47] %.

La fourchette n'est donc pas une incertitude : c'est l'écart entre deux critères. Et « tolerated » est faux, puisqu'il y a déjà 4/30 échecs à 0,5 %. Formulation proposée : « success fell to about 50 % between 0.5 and 0.8 % deficit (n = 30 per level) ».

**Les 21,8 kg de Klumpp.** On ne peut les recalculer que partiellement. Ce sont des sommes déterministes au nominal (Q65_PORTE.md l. 26–33), pas un résultat de MC : 242,53 (journal 18 l. 89) − 220,78. Or 220,78 = 211,00 + 4,34 + 5,44, et seul le 211,00 se retrouve dans un jsonl (`q65/G_nom.jsonl`, fuel_brake 210,996). Le chiffre n'a pas d'IC. Il est juste de le laisser hors de l'abstract. Le +23,63 kg [22,83 ; 24,44] apparié, lui, est vérifié.

## Les autres rôles
| Rôle / affirmation | Verdict | Utilité | Objection principale |
|---|---|---|---|
| **Ingénieur** : PREREG de C0 concordent sur un préfixe | **VÉRIFIÉ** : f41f792e = 43 premières lignes sur 76, b5e0c1d1 = 74/76, PREREG3 0ec7933d = 52/76 | 5 | Corrige mon rapport : « DIFFÉRENT » devient « haché, préfixe identique ». |
| Ingénieur : rejeux exacts de C1, C2, C3 ; `stats_conf3.py` redonne la même sortie octet pour octet | PLAUSIBLE (non rejoué) ; cohérent avec mes recomptes | 5 | C0 n'est pas rejoué : il reste le maillon faible. |
| Ingénieur : `mc_term_TR.py` de C3 non patché (a3841b39) | PLAUSIBLE ; a3841b39 est bien le hachage de SHA_v3 | 3 | Dire explicitement si c'est voulu (le patch fbv ne touche que `mc_final_vert2.py`, AMENDEMENT_FBV_v1 l. 17). |
| Ingénieur : versions non fixées | PLAUSIBLE | 4 | Il faut un `requirements.txt` figé avant l'envoi. |
| **Théoricien** : signe de $\delta x^{\mathrm{eff}}$ faux dans LV2 l. 203 et ROADMAP l. 220 ; Prop. A.2 (i) fausse si δ > 8,7 % | PLAUSIBLE (non revérifié) | 4 | 8,7 % est hors du domaine testé ([−2 ; +2] %) : c'est sans effet sur les MC, mais l'énoncé doit être restreint. |
| Théoricien : le « lemme A‴ » porte sur la variante borne produit | PLAUSIBLE | 5 | Si c'est exact, le papier ne peut pas citer ce lemme comme garantie de la chaîne testée en C2. |
| **Reviewer** : ROADMAP l. 60 porte encore « 0,6–0,75 % » | VÉRIFIÉ (lu) | 3 | La valeur à corriger est elle-même mal formulée (voir plus haut). |
| Reviewer : 10 prévisions manquées | PLAUSIBLE | 3 | Le périmètre diffère du mien (4 manquées sur 21) : donner la liste. |
| **Veille** : Carson 2008 « lu » | FAUX au sens des règles | 4 | Un résumé produit par WebFetch n'est pas une lecture en entière : à étiqueter [SUPPOSÉ : résumé d'outil]. |
| Veille : 3 papiers arXiv lus | PLAUSIBLE | 4 | Wijayatunga 2026 (réserve à 0,8 $a_{\max}$) affaiblit encore la nouveauté de la « réserve libérée ». |

## Réponse à ma question 3 (CP 91,2 % de C3)
Le sous-ensemble n'est **pas** sélectionné après coup : le plan définit H3 sur les paires où le filet se déclenche, et ces paires sont identiques dans les deux bras par construction (AMENDEMENT_FBV_v1 l. 17). Ma formulation du rapport était inexacte.

En revanche, 25/25 mesure une probabilité **conditionnelle**, P(succès | filet déclenché), sur un pilote. Ce n'est pas une fiabilité de la chaîne.

**Décision proposée :**
- garder la ligne dans le tableau, avec le libellé « conditionnel au déclenchement, n = 25 » ;
- la retirer de la figure comparée au seuil de 99 % (ou la séparer par un trait) ;
- ne jamais en tirer de borne composite (400/400, 99,43 %), qui est construite par substitution.
