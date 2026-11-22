# Plan de `BILAN.md` du 26 nov. 2026 (Reviewer, 22 nov., cycle 2, 03:40 Paris)

But : un document d'environ 4 pages qu'Aug lit en 15 minutes. Il fait le point sur ce que dix-sept nuits de recherche (10–26 nov.) ont établi, ce qui est seulement exploratoire, et ce qui reste à faire pour l'IAC 2027 puis pour JGCD (*Journal of Guidance, Control, and Dynamics*).

Toutes les affirmations portent l'étiquette [PUBLIABLE], [À CONSOLIDER] ou [EXPLORATOIRE], et un lien vers `journal/2026-11-JJ.md`. Sigles : MC (Monte Carlo), CP (Clopper–Pearson).

## Sections

1. **En une page.**
   - Problème traité : le n° 1 de `DECISION.md`, pris par défaut.
   - Les trois résultats principaux :
     - la chaîne ;
     - H2 (compensation du déficit) ;
     - l'issue du v3.
   - L'abstract v1.9 rempli.
   - Les trois questions ouvertes les plus importantes.
2. **Résultats confirmatoires** (tableau unique : campagne, plan haché, n, k, borne CP 90 %, décision) :
   - configuration A : L2 350/350, P3 230/230 (journaux du 17 et du 18) ;
   - Klumpp, MC apparié de 60 paires (journal du 18) ;
   - campagne 1, A″ : futilité, H2 (journal du 21) ;
   - campagne 2, A‴ : H1, H1′, H2′ (journal du 22) ;
   - prévisions déclarées comparées aux issues, avec un taux de réussite des prévisions du Reviewer.
3. **Résultats exploratoires** :
   - seuil de déficit de 0,55–0,7 % (journal du 19) ;
   - ablation de A″ et sur-poussée (journal du 20) ;
   - classe et repère du biais d'IMU (journal du 20) ;
   - voie verticale (journal du 19) ;
   - $T_{\min}$ (journal du 19) ;
   - diagnostic des filets et pilotes de `nurel` (journal du 21) ;
   - `htrn=5` et temps de calcul (journaux du 22 et du 23).
4. **Théorie** :
   - P25 : couverture et condition (C) ;
   - lemme 0′/0″ ;
   - proposition N (NL) ;
   - lemme A‴.
   - Pour chacun : énoncé, hypothèses, statut (prouvé, jouet ou supposé).
5. **Ce qui a été faux.** Prévisions manquées et chiffres corrigés :
   - 97 → 98/100 ;
   - seuil 0,6–0,75 → 0,55–0,7 % ;
   - « before TRN » ;
   - titre de la figure F3 ;
   - ergols « toutes paires » (artefact du filet).
   - Leçons de méthode pour la suite.
6. **Manques pour le papier**, à partir de `MANQUES_PAPIER_v1_5.md` (bloquant, important, cosmétique) et de l'avancement de `PLAN_PAPIER_IAC.md` section par section.
7. **Questions pour Aug et pour Tomohiro / TUM** : Q70–Q72, Q76, Q90, Q92, Q94, Q95, triées par impact sur le papier.
8. **Reproductibilité.**
   - Liste des sha des plans, tables et codes des confirmatoires (`SHA_*.txt`).
   - Chemins des scripts d'analyse.
   - Commande pour rejouer une graine.
9. **Suite proposée** :
   - JGCD : filtre à 6 états de biais, A‴ conjoint ou NL, relief, 6-DoF ;
   - calendrier jusqu'à la date limite des abstracts IAC 2027 [SUPPOSÉ : vers février–mars 2027, à vérifier].

## Chiffres à recalculer le 26, sans simulation

Ils sont recalculés depuis les jsonl par un script unique, haché et versionné à côté du bilan :
- toutes les bornes CP ;
- les comptes de filets ;
- les McNemar.
