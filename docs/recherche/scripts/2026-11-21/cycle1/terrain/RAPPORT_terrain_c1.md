# Terrain, cycle 1, 21 nov. 2026 : notes de travail

Textes extraits (pdftotext) dans `dl/` (PDF NTRS, non copiés dans le repo).

## Poussée du DPS d'Apollo (FTP, conditions d'entrée standard)
| Vol | Rapport NTRS | Poussée en vol | Écart vs prédiction | 3σ prédit | Écart vs réception |
|---|---|---|---|---|---|
| Apollo 12 | 19730078844 (Seto & Barrows 1972), §2 | 9734 lbf | — | — | −0,15 % |
| Apollo 15 | 19730023018 (Avvenire & Wood 1972), §2, §4 | 9807 lbf | +16 lbf (+0,16 %) | ±48 lbf (±0,49 %) | +0,16 % |
| Apollo 16 | 19740024177 (Avvenire 1974), §2, §4 | 9839 lbf | +33 lbf (+0,34 %) | ±48 lbf | +0,34 % |
| Apollo 14 (déjà lu le 19) | 19730021081 | — | +0,7 à +0,9 % | — | — |
Phase en manette : Apollo 12, erreur de poussée simulée < 90 lbf, dans le 3σ (§5) ; pas d'analyse à variance minimale, donc commande/réel non séparés.
Apollo 15 : temps de réponse manette ≈ 1 s (min → FTP) et 0,5 s (FTP → 59 %) (§9).

## IMU et repère du biais
- Apollo PGNCS (TN D-8227, Holley et al. 1976, NTRS 19760016247) : accéléromètres montés sur la plateforme stabilisée inertiellement → biais fixe dans un repère inertiel.
- Morpheus/ALHAT (Bishop et al., AIAA SciTech 2016, NTRS 20170009197) : éq. 17, 22–25, 73 : a_m = (I+Γa)(I+Sa)a + ba + η dans le repère boîtier IMU ; pa ∈ R^12 (biais, facteur d'échelle, désalignement) estimés ; état 49.
- SPLICE (Ward et al. 2024, NTRS 20230015916) : éq. 4, biais « given in the individual sensor frames » ; stats filtre gonflées ×10 (§V).
- Orion EFT-1 (Holt, NTRS 20140000697) : erreurs IMU en ECRV, constante de temps 2 h pour les biais (§III.A).
- Morpheus 1.5A (Devolites et al. 2013, NTRS 20140001490) : perte des données de l'unique IMU 0,6 s après décollage (vibro-acoustique) ; TT2 2011 : vanne de manette bloquée à 100 % + erreur de 90° dans un repère IMU.

## Besoins d'agence
- NASA SBIR 2026 INSITU.1.S26B « Fault Management Technologies for Autonomous Systems » (HigherGov, ouvert 21 avr. 2026, clos 21 mai 2026).
- NASA SMD Top 10 (été 2026), n° 9 « Autonomous Navigation Demonstration ».
- ESA 1-13392 (déjà connu) : réinitialisation de la navigation, scénarios Encelade.

## Actus
Voir rapport final (section 8).
