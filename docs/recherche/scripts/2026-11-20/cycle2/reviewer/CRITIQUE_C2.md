# Critique croisée du cycle 2 (Reviewer, 20 nov. 2026, 04:45–04:55 Paris)

Sources et conventions :
- recalculs indépendants : `reviewer/chk/chk_c2.py` (définitions de `chk_c1.py`), sortie dans `CHECKS_C2.txt` ;
- bornes de Clopper-Pearson (CP) unilatérales à 90 % ;
- IC à 90 % (t de Student) sur les paires.

## 1. Recalcul indépendant de S1–S4

**Statut : vérifié.** Les chiffres concordent tous avec `STATS_S.txt`.

| Série | Conditions | Graines | Résultat |
|---|---|---|---|
| S1 | $e_u$ = 100 µg, prior du filtre 100 µg, $\delta$ = 2 % | 2000–2009 de `Tiii.jsonl` (cycle 1) + 2010–2029 de `S1.jsonl` | 29/30. Seul échec : 2015, $h_{\min}$ 8,79 m. Filet 2. **8/30 sous 20 m** : 2001, 2002, 2006, 2008, 2010, 2012, 2015, 2018. $\hat\delta$ final 1,95 % |
| S2 | A″, classe 100 µg cohérente, $\delta$ = 0 | 2060–2089 | 30/30. **Garde-fou déclenché dans 2 tirages** (non signalé dans STATS_S) |
| S3 | A, mêmes conditions | 2060–2089 | 30/30 |
| S4 | 300 µg cohérent, $\delta$ = 2 % | 20 graines (4/19 dans le rapport) | **4/20**, 16 crashs dont 3 sous la surface |

**Comparaisons appariées :**

| Paire | Critère principal | Ergols | $h_{\min}$ |
|---|---|---|---|
| S1 − P1 | — | −0,89 kg [−1,51 ; −0,27] | −7,1 m [−18,1 ; +3,9] |
| S2 − R0 | — | −0,21 kg | −0,84 m |
| S3 − R0 | — | +0,10 kg | −0,25 m |
| S1 − E4 | 11 contre 1, McNemar p = 0,01 | — | — |

**Lecture de S1 − E4** : rendre le prior du filtre cohérent fait passer de 19/30 à 29/30.

## 2. Le plan v2 ($s_b$ = 100 µg) et le lemme 0′

**(H8), la consistance du filtre, est satisfaite par construction.** Le biais vrai est tiré selon le prior du filtre (`sb`), donc le plan v2 est compatible avec (H8).

Deux réserves :
- (i) Le biais du simulateur est fixe dans le repère du site. Il ne tourne pas avec l'axe de poussée. L'objection « repère corps » du Théoricien n'est donc **pas testée** par le confirmatoire : c'est une limite à déclarer.
- (ii) **La condition (c) du lemme n'est pas satisfaite à 100 µg.** Elle demande $\sigma_b^{\text{post}}$ ≲ 17 µg au nœud 32, avec k = 3. Avec l'approximation du Théoricien (marquée [SUPPOSÉ]), $\sigma_b^{\text{post}} \approx s_b(1+t/\tau)^{-1/2}$ et τ = 280 s :
  - nœud 32 (t ≈ 1440 s) : 40 µg à 100 µg, contre 12,5 µg à 31 µg ;
  - nœud 38 : 37,5 µg à 100 µg.

  **À 100 µg, le certificat P25 de la fin du freinage n'est donc pas couvert par le lemme 0′.** Le papier doit présenter la couverture P25 comme **mesurée** sous 31 µg (`CERT_ELARGI`) et non comme garantie à 100 µg. Ou bien il faut mesurer $\sigma_b^{\text{post}}$ dans les traces de S2. Cela ne change rien au critère MC du confirmatoire, qui n'utilise pas le certificat.

**Les 8/30 tirages de S1 sous 20 m.**
- Ils ne demandent **pas** de nouveau co-critère. Le co-critère « $h_{\min}$ ≥ 20 m sur ≥ 99 % », déjà dans la v0 §4 et la v1, est repris par la v2 et rapporté quelle que soit l'issue.
- Ils imposent en revanche une **révision de la prévision**, faite dans `ADDENDUM_PREVISION_v2.md` (04:50, avant tout tirage, plan haché inchangé) :
  - je prévois maintenant l'échec de ce co-critère, avec 95–97 % de tirages au-dessus de 20 m ;
  - pour le critère principal, je garde P(≤ 1 échec sur 390) ≈ 0,6, dans [0,4 ; 0,8]. Le calcul de Poisson donne 0,8 ; je reste plus bas, car la graine 2015 n'a passé le seuil que de 1,2 m.

## 3. Nom d'orbite

L'Ingénieur a raison :
- `orb="halo P3"` provoque un KeyError ;
- la bonne clé est **`"Halo P3 L1"`** ;
- son essai à blanc est OK.

Statut : **[VÉRIFIÉ : lecture de `dry/` et de l'amendement]**.

**Je valide l'amendement v2a** (A1 à A3), en particulier A2 : un échec de python ne doit plus être silencieux. C'est une erreur de ma part dans `run_confirmatoire.sh` : je l'ai écrit sans essai à blanc.

## 4. Verdicts sur les rapports du cycle 2

| Agent | Affirmation | Statut | Utilité | Objection | Verdict |
|---|---|---|---|---|---|
| Expérimentateur | S1 29/30 avec prior cohérent ; S2 et S3 30/30 ; S4 4/19 | **vérifié** (S4 : 4/20 à 04:44) | 5 | S1 utilise un biais **fixe et défavorable**, et non tiré ; 2 déclenchements du garde-fou dans S2, non rapportés | [À CONSOLIDER] → confirmatoire |
| Expérimentateur | La configuration A ne dépend pas de la classe d'IMU à $\delta$ = 0 | **vérifié** sur 30 paires | 5 | $\delta$ = 0 seulement ; L2 seulement | [À CONSOLIDER] |
| Ingénieur | Code fusionné, défaut identique (CHK P1/P4) | **plausible**, non rejoué par moi | 5 | — | [PUBLIABLE] (méthode) une fois rejoué |
| Ingénieur | Amendement v2a (orbite, échec silencieux, dossier de travail) | **vérifié** (lecture du dossier `dry/`) | 5 | — | adopté |
| Ingénieur | β* alloué sur L2 et réutilisé pour P3 | **vérifié** (cmp) | 3 | à déclarer dans le papier | — |
| Théoricien | Lemme 0′ : une borne seulement si l'IMU est couverte par le prior | **plausible** ; la décroissance de $\sigma^{\text{post}}$ est [SUPPOSÉ] | 5 | (c) non satisfaite à 100 µg (§2) ; à mesurer sur les traces | [À CONSOLIDER] |
| Théoricien | Objection « biais lié à la poussée contre repère du site » | **plausible**, non mesurée | 4 | sérieuse en phase terminale, mais c'est elle qui n'utilise pas l'accéléromètre dans notre modèle | [À CONSOLIDER] (limite déclarée) |
| Théoricien | Certificat élargi sur 30 graines : 94,2 % [89,3 ; 97,2] à $\delta$ = 0, 70,0 % à 2 % ; $m_j$ indépendant de $\delta$ (médiane 1e-5) | **plausible** (`CERT_ELARGI.out` lu, non recalculé) | 5 | **c'est moins que les 97,5 % annoncés le 19**, à cause du nœud 36 (80 %) ; « 100 % » sur 5 graines est remplacé par 94 % sur 30 | [À CONSOLIDER] : chiffres à reprendre dans P25 v2 |
| Théoricien | P25 v2 : positionnement (pas de « first », couverture marginale) | **conforme** à l'énoncé v2 | 4 | il cite « 100 / 95 / 70 % » (5 graines) : à remplacer par 94,2 / — / 70,0 % (30 graines) | à corriger |
| Théoricien | Aucune prévision S1–S4, déclaré | conforme | — | — | — |
| Veille | Aucun livrable dans `cycle2/veille/` à 04:44 | — | — | critère (e) de l'ANGLE, 2 papiers lus, **non atteint** d'après les fichiers | — |
| Reviewer (moi) | `run_confirmatoire.sh` | **faux** sur le nom d'orbite et sur la détection d'échec | — | corrigé par l'amendement v2a | — |
