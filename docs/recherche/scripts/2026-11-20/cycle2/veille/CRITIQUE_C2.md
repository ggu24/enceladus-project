# Critique croisée du cycle 2 par la Veille (20 nov. 2026, vers 04:55 Paris)

## 1. Source : biais résiduel d'accéléromètre après calibration en vol

**Document.** NASA MSC, *Apollo 11 Mission Report*, MSC-00171 (nov. 1969), NTRS 19700008096.
- PDF ouvert : https://ntrs.nasa.gov/api/citations/19700008096/downloads/19700008096.pdf (359 p.)
- Absent de LITTERATURE.md et de PAPIERS_A_TROUVER.md (grep sur l'ID et le titre).
- Clé proposée : `msc1969a11mr`.
- Catégorie : `07 GNC systeme - hardware, autonomie, missions`.
- **Lecture** : PDF téléchargé et passé par pdftotext. Seule la **section 9.6** (guidage, navigation et contrôle du module lunaire, §9.6.5–9.6.6 et tables 9.6-VI à 9.6-IX) a été lue en entier. Le rapport complet de 359 p. ne l'a pas été : le document ne compte donc pas comme « lu en entier ».

**Valeurs.** Les tables donnent des cm/s², avec 1 cm/s² ≈ 1020 µg. Les résidus en µg sont ma conversion.
- **Plateforme PGNCS du module lunaire (LM)**, Table 9.6-VI, historique avant vol, écart-type sur l'échantillon : X 0,09, Y 0,02, Z 0,12 cm/s², soit ≈ 90 / 20 / 120 µg. Valeurs chargées pour le vol : +0,66 / +0,10 / +0,20 cm/s². [VÉRIFIÉ : q.txt l. 8905–8920]
- **Calibration en vol, PGNCS** (§9.6.5) : une mise à jour du biais d'accéléromètre a été faite **avant le désamarrage**, en vol balistique, donc avant l'allumage de la descente propulsée.
- **Table 9.6-VII**, historique du biais en vol, X/Y/Z en cm/s² :

  | Ligne | X | Y | Z |
  |---|---|---|---|
  | Valeur chargée pour le vol | +0,66 | +0,10 | +0,20 |
  | Valeur mise à jour | +0,66 | +0,04 | +0,03 |
  | Moyenne en vol avant la mise à jour | +0,63 | +0,04 | +0,03 |
  | Moyenne en vol après la mise à jour | +0,67 | +0,07 | −0,01 |

  Résidu après mise à jour (moyenne après moins valeur mise à jour) : 0,01 / 0,03 / 0,04 cm/s², soit **≈ 10 / 31 / 41 µg**. Sans la mise à jour, l'erreur aurait été de 0,03 / 0,06 / 0,17 cm/s², soit ≈ 31 / 61 / 173 µg sur Z. [VÉRIFIÉ : l. 8950–8962 ; résidu = mon calcul]
- **Système de guidage de secours (AGS, inertiel strapdown)**, §9.6.6 : les biais ont été calculés en vol balistique à partir des données de vitesse et des compensations connues du calculateur.
  - Écart entre la calibration avant installation et la mesure en vol balistique : Y −24 µg, Z −18 µg (X illisible dans l'OCR).
  - Capacité à 3σ de cet écart : **185 µg**.
  - Stabilité entre avant la descente et après l'ascension : écarts de −28 µg en X (Y et Z illisibles), pour une capacité à 3σ de **60 µg**.
  - Valeur finale de calibration : −17 / −66 µg, sur 15 échantillons (Table 9.6-IX).

  [VÉRIFIÉ : l. 8565–8625, 8988–9010 ; plusieurs chiffres de ces tableaux sont abîmés par l'OCR]

**Conclusion pour le papier** [PLAUSIBLE, sur un seul vol en 1969, avec une plateforme stabilisée PGNCS et un strapdown AGS] :
- un biais d'accéléromètre calibré en vol balistique avant l'allumage laisse un résidu de **l'ordre de 10 à 40 µg** ;
- la capacité de stabilité à 3σ d'un strapdown de l'époque est de 60 µg ;
- 300 µg dépasse la capacité à 3σ de l'écart entre le sol et le vol *sans* calibration en vol (185 µg) : c'est un **cas de calibration ratée** ;
- **$s_b$ = 100 µg est donc conservateur, de l'ordre de 2,5 à 10 fois le résidu observé.**

**Les deux références déjà au registre** :
- `avvenire1972a14dps` (NTRS 19730021081, 73 p.) : j'ai cherché « acceleromet », « bias », « PIPA » et « IMU » dans pdftotext. Le document **ne chiffre pas** le biais d'accéléromètre. Il utilise l'accélération de poussée tirée des Δv de l'ordinateur de guidage du LM (LGC), avec un résidu de moyenne nulle (Fig. 3, l. 829–840), et les biais qu'il cite sont ceux des capteurs de pression. [VÉRIFIÉ : grep]
- `sell2013msl` : **pas au registre**, seulement dans PAPIERS_A_TROUVER. La notice NTRS n'a pas de PDF : non vérifiable.
- **Corollaire utile pour la méthode** : à bord d'Apollo, l'efficacité du moteur était reconstruite *après* le vol à partir des Δv mesurés par l'IMU, sur une IMU calibrée avant l'allumage. Biais et efficacité sont séparés par la **chronologie** : le biais est estimé moteur éteint, l'efficacité moteur allumé. C'est l'argument à citer pour justifier (H8) du Théoricien.

## 2. Expérimentateur, STATS_S.txt
| Résultat | Statut | U | Objection principale |
|---|---|---|---|
| S1 (δ = 2 %, $e_u$ = 100 µg défavorable, prior 100 µg) : 29/30, seul échec 2015 à $h_{min}$ = 8,8 m | V (fichier) | 5 | Échec de justesse sous le seuil de 10 m. S1 − P1 McNemar p = 1, mais $h_{min}$ −7,1 m [−18,1 ; +3,9] : ça tient, sans marge. Le biais fixé à +100 µg défavorable correspond à 2,5 à 10 fois le résidu d'Apollo 11 : c'est un pire cas, pas un cas nominal. |
| S2/S3 (IMU classe 100 µg, δ = 0) : 30/30 pour A″ et pour A ; S3 − R0 +0,10 kg | V | 5 | La décision « A ne dépend pas de la classe d'IMU » est bien appuyée. Le NEES9 médian de 7,7–8,0 est cohérent. |
| S4 (300 µg, prior 300 µg) : 4/19 | V | 4 | **Même avec un prior cohérent**, A″ s'effondre. DIAG_S4 montre une rotation de l'axe de poussée de 65 à 105° entre les nœuds 4 et 38, avec $e_\parallel$ qui passe de ≈ 300 à ≈ −100 µg et $e_\perp$ qui croît. C'est l'argument du Théoricien : biais lié au corps contre état fixe dans le repère du site. **Défaut structurel de l'EKF**, à corriger par un biais dans le repère du corps avant tout test au-delà de 100 µg. Le régime est hors du réalisme (§1), donc ce n'est pas bloquant pour le confirmatoire. |

## 3. Reviewer, PLAN_CONFIRMATOIRE_A2P_v2.md (branche H : $s_b$ = 100 µg cohérent dans les deux bras)
- **Statut** : P→V, en accord avec §1. **Utilité** : 5.
- **Objection** : 100 µg tiré ~N(0, σ²) donne des biais au-delà de 200 µg dans environ 5 % des tirages. Or S4 montre que la méthode casse vers 300 µg à cause du défaut du repère. Le confirmatoire peut donc être tiré vers le bas par des tirages à 2σ qui n'ont pas de réalisme physique (Apollo 11 : résidu inférieur à 41 µg).
- Deux options :
  - (i) garder 100 µg et l'annoncer comme conservateur, en citant MSC-00171 Table 9.6-VII ;
  - (ii) tronquer à ±3σ en le déclarant.
- Le risque L2 (P ≈ 0,6 de ≤ 1 échec) est cohérent avec S1.

## 4. Théoricien, NOTE_C2.md
| Affirmation | Statut | U | Objection |
|---|---|---|---|
| Lemme 0′ : garantie si et seulement si le biais est couvert par le prior (H8) | P (esquisse, partie [SUPPOSÉ]) | 5 | « Si et seulement si » est trop fort : S4 échoue *avec* (H8) nominalement satisfaite (prior cohérent à 300 µg). (H8) est nécessaire mais pas suffisante tant que le biais est modélisé dans le repère du site. |
| Il faut $\sigma_b^{post}\lesssim$ 17 µg au nœud 32 pour libérer 0,3 % | P | 4 | C'est le niveau du résidu d'Apollo 11 (10–41 µg) : exigence serrée, et l'approximation de $\tau$ ≈ 280 s n'est pas vérifiée. À mesurer sur les traces de l'EKF. |
| Biais lié au corps contre biais dans le repère du site, rotation d'environ 50° en phase terminale | P→V | 5 | Corroboré par DIAG_S4 (rotations de 65 à 105°), donc plus fort que les 50° supposés. Remède proposé : 3 états de biais dans le repère du corps, avec δ̂ hors de l'EKF. Cohérent avec la pratique Apollo : biais estimé moteur éteint. |
| P25 v2 : positionnement face à NPO-42754 (borne estimée multiplicative et certificat mesuré) | V (conforme aux critiques Veille et Reviewer) | 5 | Ajouter la citation MSC-00171 pour (H8). Préciser que la couverture est marginale et qu'elle repose sur 5 graines. |
| Aucune prévision S1–S4 (écart déclaré) | V | 3 | Bonne pratique. |
