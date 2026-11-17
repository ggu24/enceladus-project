# Rapport de la Veille, cycle 3 (17 nov. 2026)

## (1) Résumé en 5 lignes
- Klumpp, « Apollo Lunar Descent Guidance » (R-695, 1971 / Automatica 1974) trouvé en version ouverte légale (archive ALSJ sur nasa.gov) ; lu par WebFetch en 5 passes sur tout le texte (curl bloqué par le proxy) ; formules (7) et (12) rederivées à la main ; `NOTES_P63.md` écrit à 05:00.
- **Le lien du registre `klumpp1971` est faux** : NTRS 19740004402 = Brand, Brown & Higgins 1973, « Unified Powered Flight Guidance » (navette).
- 2e document : Mahajan & Condon 2025, PEG (Powered Explicit Guidance) amélioré pour l'ascension/descente planétaire (AAS 25-844, NTRS), lu en entier (pdftotext) : loi à poussée fixe, t_go par l'équation de Tsiolkovski, allumage et portée par modulation de poussée ; **aucun chiffre d'ergols ni comparaison à l'optimum** : le critère « chiffres d'ergols » de (2) n'est pas rempli.
- Thèse de Ridderhof : nouvelle tentative (page entité DSpace via WebFetch ; curl vers repository.gatech.edu et smartech.gatech.edu refusé par le proxy) : pas de PDF. En passant : la version auteur de Ridderhof & Tsiotras, SciTech 2019 (« Minimum-fuel Powered Descent in the Presence of Random Disturbances », doi:10.2514/6.2019-0646) est ouverte sur le NSF PAR (par.nsf.gov/servlets/purl/10107521) : entrée `ridderhof2018` de PAPIERS_A_TROUVER à corriger (non lue, abstract seulement).
- Ce que ça change : la loi « loyale » de type P63 = loi explicite quadratique en temps (Eq. 7), t_go par la cubique de jerk (Eq. 12), poussée tenue à la butée tant que le module demandé la dépasse, puis manette ; tout le réglage (jerk cible, poussée finale, portée initiale) est un **ciblage hors ligne itéré sur le nominal** : à pré-déclarer.

## (2) Affirmations
1. [VÉRIFIÉ : PDF NTRS téléchargé par curl, pdftotext, page de titre et préface] NTRS 19740004402 est « Unified Powered Flight Guidance », Brand, Brown, Higgins, Draper, juin 1973, NAS9-10268, 69 p. ; pas Klumpp. LITTERATURE.md:111 est à corriger.
2. [VÉRIFIÉ : API NTRS] La notice NTRS de Klumpp est 19740044219 (reprint, sans PDF).
3. [VÉRIFIÉ : WebFetch, Eq. (7) citée à l'OCR + dérivation à la main, NOTES_P63.md §2] Loi explicite : $A_{CG} = 12(R_{TG}-R_G)/T^2 + 6(V_{TG}+V_G)/T + A_{TG}$, $T<0$.
4. [VÉRIFIÉ : WebFetch, Eq. (12) et Fig. 6 + dérivation] $T$ racine de $J_{TGZ}T^3 + 6A_{TGZ}T^2 + (18V_{TGZ}+6V_{GZ})T + 24(R_{TGZ}-R_{GZ}) = 0$, Newton, arrêt $|\Delta T|<|T|/128$.
5. [VÉRIFIÉ : WebFetch, « Throttle Routine »] « provide maximum thrust until the GTC falls below 57 % » ; zone permise 11–65 %, interdite 65–93 %, hystérésis 57–65 % ; poussée nominale 46 706 N.
6. [VÉRIFIÉ : WebFetch, « Braking-phase Targeting Objectives »] ergols du freinage > 6 600 kg ; Apollo à 16 kg d'un optimum « satisfying the same throttling constraint » ; 57 % de poussée constante pendant ~2 min, obtenus en ajustant la portée initiale.
7. [VÉRIFIÉ : WebFetch offset 100 000, annexe Fig. 22] ciblage du freinage : 10 conditions, 7 en forme fermée, 3 itérées par simulation ; jerk final $Z$ ≈ $K_J F\dot m/M^2$, $K_J$ « typically 1.2 » ; tangage final ~60° choisi par essais pour minimiser les ergols.
8. [VÉRIFIÉ : WebFetch, Fig. 2] P63 : allumage ~15 km d'altitude, ~492 km de portée, ~514 s [OCR incertain] ; P64 : 2,2 km, 7,5 km, −44 m/s, 129 m/s, ~146 s ; P66 à ~30 m.
9. [VÉRIFIÉ : pdftotext, Mahajan & Condon 2025, Eq. 92] $t_{go} = \frac{mc}{T}(1-e^{-v_{go}/c})$ à poussée constante ; portée par $\Delta T$ (Eq. 97) ou correcteur couplé (Eq. 98–106) ; allumage par Eq. 85–88.
10. [VÉRIFIÉ : image de la p. 20, Fig. 6–7] cas lunaire : erreurs finales −7,77 m, −0,709 m/s, −0,076°, 0,0013° d'arc ; poussée ~1,65–1,68×10⁵ N pendant ~7,5 min. Aucun chiffre d'ergols dans le papier [VÉRIFIÉ : lecture intégrale].
11. [VÉRIFIÉ : WebFetch sur par.nsf.gov/servlets/purl/10107521] version auteur ouverte de Ridderhof & Tsiotras, SciTech 2019, doi:10.2514/6.2019-0646. [VÉRIFIÉ : WebFetch purl/10200059] Exarchos, Theodorou & Tsiotras, JGCD 2018 (doi:10.2514/1.G003598), ouvert sur NSF PAR, compare à une loi « Apollo-style » bornée en poussée (abstract seulement, 2018 donc hors fenêtre 2022–2026).
12. [SUPPOSÉ] Le critère du cycle « +5 à +25 % de l'optimum » n'est pas sourcé par Klumpp : son 16 kg compare à un optimum soumis à la même contrainte de manette.

## (3) Fiches

### klumpp1971 (relu, statut partiel → quasi intégral)
- Problème : guider le LM de l'orbite de descente au contact (P63 freinage, P64 approche, P66 terminale) avec un calculateur de 1969.
- Motivation : loi explicite simple, robuste aux dispersions, compatible avec la zone interdite du DPS et la visibilité du site.
- Méthode : quartique de référence en temps rapporté à la cible ; loi explicite (Eq. 7) ; t_go par la cubique de jerk (Eq. 12) ; poussée max. jusqu'à GTC < 57 % ; ciblage hors ligne itératif (Fig. 22) ; allumage calculé à bord (Fig. 11).
- Chiffres : >6 600 kg au freinage ; 16 kg de l'optimum sous même contrainte ; 57 % pendant 2 min ; LEADTIME 2,2 s ; 26 s à poussée min. après allumage.
- Limites : aucune garantie, ciblage nominal itéré, marges en temps (reprise de manette) ; gravité uniforme ; valeurs numériques des cibles non données dans l'OCR.
- Ce que ça change : fournit la loi classique loyale (a) avec ses réglages à pré-déclarer ; corrige l'idée du cycle 2 (« t_go tel que module demandé = disponible ») : chez Apollo le t_go vient du jerk cible, la saturation est voulue au début.
- Pertinence Encelade : 4/5. Catégorie : `08 Revues et bases` (inchangée). Éditeur : MIT Draper / Automatica (Pergamon/Elsevier). DOI : 10.1016/0005-1098(74)90019-3. PDF ouvert : https://www.nasa.gov/wp-content/uploads/static/history/alsj/ApolloDescentGuidnce.pdf. Lu en entier : partiel (texte entier via WebFetch résumé, pas page à page ; équations OCR).

### mahajan2025peg
- Problème : étendre le PEG de la navette (poussée fixe, loi tangente linéaire, t_go par Tsiolkovski) à l'ascension/descente planétaire.
- Motivation : HLS/NRHO (orientation de la ligne des apsides), atterrissage précis (portée et allumage), traînée martienne.
- Méthode : dérivation PMP (Eq. 1–24), prédicteur-correcteur généralisé par quadrature (Algo 1), cibles d'apsides (Eq. 77–84), allumage (Eq. 85–88), portée par modulation de poussée (Eq. 89–106), traînée (Mars ascension, Copernicus).
- Chiffres : seulement Fig. 6 (−7,8 m, −0,71 m/s) ; aucun ergols, aucune comparaison, aucun MC.
- Limites : gravité plate pour les costates, petits angles, pas de navigation, cas unique, pas de descente martienne simulée (seulement ascension).
- Ce que ça change : règle de t_go cohérente à poussée fixe (Eq. 92) pour une 2e loi classique ; la modulation de portée doit rester sous $(1-\beta)\bar F$ pour être loyale.
- Pertinence Encelade : 3/5. Catégorie : `07 GNC systeme - hardware, autonomie, missions`. Éditeur : AAS/AIAA Astrodynamics Specialist Conference 2025, préprint AAS 25-844. DOI : aucun trouvé. PDF : https://ntrs.nasa.gov/api/citations/20250011251/downloads/PEG_ASC25_Mahajan.pdf. Lu en entier : oui.

### Lignes prêtes à coller
LITTERATURE.md « Registre » (remplacer la ligne 111 de klumpp1971) :
```
| klumpp1971 | A. R. Klumpp, « Apollo Lunar Descent Guidance », MIT Draper R-695 (1971) ; Automatica 10(2):133–146 (1974) | 1971 | https://www.nasa.gov/wp-content/uploads/static/history/alsj/ApolloDescentGuidnce.pdf (doi:10.1016/0005-1098(74)90019-3 ; notice NTRS 19740044219) | `08 Revues et bases` | Guidage P63/P64 : loi explicite quadratique en temps (Eq. 7), t_go racine de la cubique de jerk (Eq. 12), poussée max. jusqu'à commande < 57 % puis manette (Throttle Routine), ciblage hors ligne itéré (Fig. 22) ; >6 600 kg au freinage, à 16 kg de l'optimum sous même contrainte de manette | Aucune garantie ; robustesse par marges de temps ; cibles réglées sur le nominal ; gravité uniforme. Référence classique loyale (a) | partiel (WebFetch, texte entier, équations OCR) | à télécharger | 2026-11-17 |
| mahajan2025peg | B. Mahajan, G. L. Condon, « Enhancements to Space Shuttle Powered Explicit Guidance for Planetary Ascent and Descent », AAS 25-844 (AAS/AIAA Astrodynamics Specialist Conf. 2025), NTRS 20250011251 | 2025 | https://ntrs.nasa.gov/api/citations/20250011251/downloads/PEG_ASC25_Mahajan.pdf | `07 GNC systeme - hardware, autonomie, missions` | PEG à poussée fixe pour la descente : t_go par Tsiolkovski (Eq. 92), allumage (Eq. 85–88), portée par modulation de poussée (Eq. 89–106) ; −7,8 m / −0,71 m/s au contact lunaire (Fig. 6) | Aucun chiffre d'ergols, pas de comparaison à l'optimum, pas de MC ni de navigation ; costates à gravité plate | intégral (arXiv/NTRS, pdftotext) | à télécharger | 2026-11-17 |
```
A_TELECHARGER.md « En attente » :
```
| klumpp1971 | Klumpp 1971, guidage de descente lunaire d'Apollo (R-695 / Automatica 1974) | `08 Revues et bases` | `1971_Klumpp_apollo-lunar-descent-guidance.pdf` | ouvert | https://www.nasa.gov/wp-content/uploads/static/history/alsj/ApolloDescentGuidnce.pdf | 2026-11-17 |
| mahajan2025peg | Mahajan & Condon 2025, PEG amélioré pour ascension et descente planétaires (AAS 25-844) | `07 GNC systeme - hardware, autonomie, missions` | `2025_Mahajan_peg-planetary-ascent-descent.pdf` | ouvert | https://ntrs.nasa.gov/api/citations/20250011251/downloads/PEG_ASC25_Mahajan.pdf | 2026-11-17 |
| ridderhof2019scitech | Ridderhof & Tsiotras 2019, descente à ergols minimaux sous perturbations aléatoires (SciTech, version auteur NSF PAR) | `04 Incertitude - robuste, covariance, chance constraints` | `2019_Ridderhof_min-fuel-descent-random-disturbances.pdf` | ouvert | https://par.nsf.gov/servlets/purl/10107521 | 2026-11-17 |
```

## (4) Ce qui n'a pas marché
- curl refusé (403 proxy) vers nasa.gov, ibiblio.org, webarchive.library.unt.edu, par.nsf.gov, repository.gatech.edu, smartech.gatech.edu ; ntrs.nasa.gov passe. Klumpp lu donc par WebFetch (résumé par modèle) : pas une lecture page à page.
- Pas trouvé de papier 2022–2026 « loi à poussée fixe / Apollo hors Lune avec chiffres d'ergols » lisible : Chadalavada et al. 2025 (IPPW, NTRS 20250001233, SCP vs guidage polynomial sur Mars) n'est qu'un résumé étendu de 2 p. sans chiffres ; Mahajan & Condon 2025 retenu faute de mieux.
- Thèse de Ridderhof : toujours pas de PDF.

## (5) Livrables (dans /tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle3/veille/)
- NOTES_P63.md (formules, sections, recette de loi loyale, variante PEG)
- RAPPORT.md (ce fichier)
- dl_klumpp/k.pdf (= Brand et al. 1973, mauvais document du registre), dl_peg/peg.pdf, peg.txt, pg-20.png, dl_scp/scp.pdf (résumé IPPW)

## (6) Papiers inaccessibles
- ridderhof2021throttle (JGCD 44(3), doi:10.2514/1.G005400) : AIAA payant ; NSF PAR cherché sans résultat ; thèse (repository.gatech.edu, entité 496aad2f-56ee-4c7d-8b83-86d61e8de4ca) : page lue, aucun lien de PDF exposé, bitstream refusé par le proxy. Compte pour la nouveauté de β*.
- Chadalavada et al. 2025, « Successive Convexification in Human Mars EDL Simulations » : seulement un résumé étendu (2 p.) ; le papier complet serait la vraie comparaison polynomial (Apollo-like) vs SCP sur Mars.

## (7) Questions pour Aug
1. Pour la référence classique (a) : loi Apollo à cubique de jerk (fidèle mais ciblage itératif à régler) ou PEG à t_go de Tsiolkovski (poussée fixe pure, plus simple) ? Je recommande Apollo comme loi principale (c'est « la » référence que les relecteurs attendent), réglée sur graines d'exploration et pré-déclarée.
2. Peux-tu télécharger depuis ton navigateur la thèse de Ridderhof (lien dans A_TELECHARGER.md) et le PDF Klumpp de l'ALSJ pour une relecture page à page des équations ?
