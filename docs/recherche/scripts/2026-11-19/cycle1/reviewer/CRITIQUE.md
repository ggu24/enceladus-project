# Critique croisée, cycle 1 du 19 nov. (Reviewer, 03:28–03:45 CET)

**P1. δ = 2 % ⇒ 0/30 : la faiblesse de conception est réelle, une partie du crash vient d'un artéfact du filet.** Utilité 5.
- Le mécanisme de l'Expérimentateur (aff. 5) et celui du Théoricien (aff. 9 : libération ≈ 0,006 contre 0,02 à couvrir, manque ≈ 3,3 m/s) concordent avec mon bilan (≈ 19 contre 62 %·nœud). J'ai vérifié que le nominal est saturé sur les nœuds 9–39. **VÉRIFIÉ** (trois calculs indépendants, même conclusion).
- Les quatre artéfacts candidats, un par un :
  - (a) **Réserve scalaire planifiée, non libérable** : c'est la cause première. Défaut de conception de la configuration A.
  - (b) **t_b fixe** : il aggrave, car il supprime toute marge en temps. Un t_b libre ou glissant paierait le déficit en ergols. Non testé : **PLAUSIBLE**.
  - (c) **Débit qui suit la commande** (Isp −2 %) : effet de second ordre sur la faisabilité. L'accélération manquante est la même à débit réduit. Il ne fausse que le bilan d'ergols. **PLAUSIBLE**, non isolé.
  - (d) **azc = 0,04 m/s² du filet** : il ne cause pas l'échec, mais il fixe la vitesse au contact. Mon calcul (03:30) : au déclenchement, 300 m et −6,4 m/s, avec 0,98 × 500 N sur 2780 kg et g = 0,1133. La décélération nette maximale est de 0,063 m/s², donc une distance d'arrêt de 325 m, supérieure à 300 m. À pleine poussée verticale, le contact se ferait à ≈ 1,8 m/s, encore au-dessus de 1,5. Avec azc, on obtient 4,1 m/s, contre 4,4 observé. **VÉRIFIÉ : calcul**. Le tirage est donc perdu à l'arrivée au nœud 38 quel que soit azc (1,25 km du site, 9,8 m/s à l'horizontale). Mais « 30 crashs à −4,4 m/s » exagère la violence : sans azc, ce serait un contact dur à ≈ 2 m/s, loin du site.
- **Phrase défendable** : *"Because the thrust reserve is scheduled rather than available on demand and the braking duration is fixed, an unmodelled 2 % thrust deficit, measured by the accelerometer but ignored by guidance, made all 30 exploratory runs miss (fallback triggered at ≈ 300 m, 1.3 km short). The reserve protects replanning against navigation jumps, not against persistent actuator bias; on-line thrust estimation is required."*
- Verdict : comme résultat de robustesse, **[NON PUBLIABLE]** ; comme limite déclarée, **[À CONSOLIDER]**, à transformer en résultat avec remède. Il faut deux tests : δ_T critique, et poussée estimée ou réserve à la demande. Ma prévision, hachée : δ_T critique 0,5–1 %.

**P2. Garde-fou : à instrumenter, sans refaire tout le cumul.** Utilité 4. L'Ingénieur (A4–A5) et mon rejeu de 1072 trouvent le même résultat : ς = 0,274 exécuté, +3,9 kg. **VÉRIFIÉ** par deux rejeux indépendants. Nouveau point : le cas se produit avec ν ≈ 1,6e-11, donc **sur des sous-problèmes faisables**. Ce n'est pas le mécanisme « ν domine » du 18. L'hypothèse de l'Ingénieur (face optimale non unique, centre analytique du solveur) est **PLAUSIBLE**, non isolée.
- Le 350/350 n'est probablement pas touché : sur 1072, le contact est identique. Les ergols et la phrase « exact relaxation » le sont.
- Proposition (½ cycle) : rejouer en `guard=0` les 60 graines confirmatoires 730–789 avec la mesure de ς, puis déclarer la fréquence et le coût. Ne pas rejouer les 350.
- Papier : garde-fou actif dans la configuration finale, et la phrase *"every executed command was checked for exactness (2 of 660 plans re-solved)"* **[PUBLIABLE]** une fois le garde-fou figé.

**P3. Q65 (Théoricien).** Utilité 4.
- « Marge ≥ 54 s » avec la porte : **[À CONSOLIDER]**. Le résultat est nominal, sans cône, et le bord n'est encadré que par une Phase I locale (majorant 295 s non global).
- « La falaise est propre à la loi » : tient. **[PUBLIABLE]** comme constat nominal.
- « ≤ 1,6 kg de forme de loi » : **à retirer**. Le −1,7 kg montre surtout que la SCvx à calage imposé n'est pas globalement optimale (son problème contient Klumpp). À écrire : *"the remaining shape effect is not resolvable (−1.7 kg, local optimum)"*.
- Objection : le cône non convergé à t_f libre laisse (a) et (b) biaisés vers le haut d'une quantité inconnue. Aug juge ce cône nécessaire (mémoire, 18 nov.).

**P4. Nouveauté : garder une fusion.** La phrase de la Veille est exacte sur Ridderhof, et sa note §4.5 cite aussi Leung & Kolmanovsky. La mienne (`NOUVEAUTE_v2` §5) met la chaîne en contribution principale et P25 en adaptation.
- À garder : ma structure (« first chain… », pas « novel reserve »), plus la description de la Veille du mécanisme différent (replanification sous sauts EKF, libération, allocation log-concave). Citer **Ridderhof [JGCD 2021] et Leung & Kolmanovsky 2023**.
- À retirer : « garantir en probabilité la faisabilité ». Le certificat couvre ≤ 13 %, H2 est violée, et P1 montre que la réserve ne couvre pas un biais.
- Verdict : **[À CONSOLIDER]** jusqu'à la lecture d'Açıkmeşe-Carson-Bayard 2011 (Wiley, à demander à Aug).

**P5. Biais d'altimètre : mécanisme vertical expliqué, transfert horizontal non.** Le Théoricien démontre l'inobservabilité conjointe (z, b_c,z, b_a) = (1, −1, −1) : e_z = +1,00 b_a. **VÉRIFIÉ** par l'algèbre et vert1d, cohérent avec le +4,26 m mesuré. Le NEES de 53 est attendu, puisque le filtre ne modélise pas le biais.
- Le +20 m horizontal reste **inexpliqué**. Hypothèse la plus simple, non testée : la composante radiale du TRN et de l'altimètre n'est pas exactement verticale dans le repère du site (H = vecteur radial estimé), et le biais vertical de carte faux est corrélé dans P aux biais horizontaux.
- Test de moins de 2 min pour le prochain cycle : rejouer 1002 avec abias seul, puis asc seul. Le Théoricien prévoit que le facteur d'échelle porte l'effet sur v_z.
- Verdict pour (v) : **[À CONSOLIDER]**, à présenter comme « biais ≈ bruit, absorbé par le biais de carte, dans le mauvais sens ».

**Autres résultats : verdicts**

| Résultat | Statut | Utilité | Verdict |
|---|---|---|---|
| Défauts identiques (Exp. 39 champs ; Ing. 41 ; moi 464 et 463 feuilles) | VÉRIFIÉ | 3 | [PUBLIABLE] (méthode) |
| (vi) perte d'altimètre sous 2 km : 30/30, h_min min 15,7 m, σ_z 15,8 m, NEES 12 | VÉRIFIÉ ; prévision du Théoricien juste | 4 | [À CONSOLIDER] ; phrase : *"losing the altimeter below 2 km left 6 m of clearance margin"* |
| χ = 0,6 : 30/30, +4,0 kg [3,1 ; 4,9], contact −1,03 à −0,97 m/s | VÉRIFIÉ | 4 | [À CONSOLIDER] (exploratoire) ; χ < mg/T_max ≈ 0,62 est **[PUBLIABLE]** (physique) |
| 1er itéré SCvx inexact 60/60, plan rendu exact | VÉRIFIÉ | 3 | [PUBLIABLE] comme remarque |
| Veille : Lee 2023, Adams 2025 ; aucun chiffre publié sur biais d'altimètre ou déficit de poussée | non relu par moi | 3 | absence de preuve, pas preuve d'absence |
| Objection à l'Expérimentateur : « la navigation n'est pas en cause » en (vii) | — | — | vrai seulement avec dimu = 1 ; avec dimu = 0, le Théoricien prévoit e_z = +21 m |

**Plan révisé des nuits 20–25 (à valider par Aug)**
- **20 : P1 seul, sur deux cœurs.**
  - (i) δ_T critique : 0,5 / 1 / 1,5 %, 30 graines neuves chacun, dans la plage 1100+ déclarée exploratoire ou 1090–1099.
  - (ii) Remède : facteur de poussée estimé par l'accéléromètre (moindres carrés sur commande et mesure), T_max du planificateur multiplié par (1 − δ̂). En variante, libération de β à la demande quand ν_j > 0.
  - (iii) MC apparié 30 graines à δ = 2 % avec le remède, plus le défaut identique.
  - Veille : Açıkmeşe 2011, si Aug le fournit.
- **21 : finir P1 et P2.** Confirmatoire pré-enregistré de la configuration A′ (remède + garde-fou), au moins 60 graines (1100+), avec le site vrai en co-principal. Rejeu ς des graines 730–789 (P2).
- **22 : T/W (n° 4) et temps de calcul (n° 8).** Butterfly en demi-nuit si possible : Aug y tient.
- **23 : relief simplifié (n° 7)**, avec l'altimètre sur relief, qui remplace le biais constant. Cône à t_f libre (P3) si la SCvx converge.
- **24–25 : écriture.**
- Retirés : 1000 tirages, IPOPT (au profit de P1). Si une nuit tombe : sacrifier le relief en boucle fermée (le garder en discussion), jamais P1.
- Risque : le confirmatoire A′ remplace-t-il le 350/350 ? Non. Il faut présenter le 350/350 « à poussée nominale » et A′ comme la configuration finale robuste. C'est une décision d'Aug.
