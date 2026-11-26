# Digest des 5 rapports — cycle 1 du 26 nov. (critique croisée)
Livrables complets dans les dossiers de chaque rôle sous .../scratchpad/cycle1/.

## Expérimentateur (experimentateur/bilan_chiffres.py, bilan_sortie.txt, tableau_bilan.md, fig_bilan_cp.png)
- Script unique haché, relit les jsonl : aucun écart chiffré avec journaux 17–24/ROADMAP (arrondis seulement).
- Tableau 13 lignes (C0 L2 350/350 99,34 % ; site vrai 329 92,03 % ; ... C2 L2 390/390 99,41 %, site vrai 370 93,13 % ; C3 fbv 25/25 91,20 %).
- McNemar : H2 30–1 p=1,49e-8 (site vrai 28–1) ; H2′ 7–0 p=0,0078 ; H3 12–0 p=2,44e-4 (site vrai 11–0, 4,88e-4) ; Klumpp principal 0–0, site vrai K 3 contre A 1 p=0,31. Klumpp +23,63 kg IC90 [22,83 ; 24,44].
- Hachages : plans C1, C2, C3 identiques ; PREREG de C0 (440–499, 730–789) et Klumpp ≠ hachage enregistré (amendés dans le même fichier) ; 190–419 jamais haché.
- Campagne v4 (500–729, 230/230) absente des tableaux de synthèse.
- Prévisions : 10/12 par intervalle tenues, 7/9 probabilistes du bon côté, Brier 0,167 (9 prévisions).
- Questions : inclure v4 ? accepter « haché puis amendé » ? garder CP 91,2 % de C3 (graines à filet sélectionnées) ?

## Ingénieur (ingenieur/SECTION_REPRODUCTIBILITE.md, TABLE_SHA.md)
- 659 lignes SHA vérifiées : 470 OK, 91 OK_RELOC, 11 OK_PREFIXE, 24 VERSION_ANTERIEURE, 57 ABSENT (pkl, png, /tmp, variantes), 6 ÉCHEC tous hors confirmatoire.
- PREREG C0 concordent sur un préfixe (amendements en bas).
- Code du papier reconstruit (pilote + patch v4) ; rejeu exact (0 différence hors champs de temps) de C1 L2 1100, C2 L2 3100, C2 P3 3500, C3 5006 filet+fbv ; stats_conf3.py redonne STATS_conf3.txt octet pour octet.
- Code de C3 : mc_term_TR.py non patché (a3841b39) — mc_final_vert2.py patché.
- Toute la chaîne MC hors paquet ; versions non fixées (Python 3.13, CVXPY 1.9.3, CLARABEL 0.11.1) ; pytest 35 passed.
- C0 pas rejoué (autre code mc_final.py).

## Théoricien (theoricien/BILAN_SECTION_THEORIE.md, verif_lv2*, verif_filet*)
- 27 résultats inventoriés (T1–T27) avec statut.
- Relecture LV2 (lemme P25 v2) : juste, 6 retouches dont signe de δx^eff (= δx_j − Σ Φ D_k, LV2 l. 203 et ROADMAP l. 220 faux) ; LV2 l. 181 suppose une relaxation serrée (effet ~5e-5).
- (H3),(H4) automatiques ; seules (H2),(H5) restreignent.
- Filet : Prop. A.2 (i) fausse à la lettre si δ>0 (vraie pour δ ≤ 8,7 %) ; (ii) demande (k_fb−1)a_phys ≥ δ u_max (δ ≤ 12 %) ; seuil de couche limite a_zc/k_v et non a_net/k_v.
- Jouet P25 : 259 certificats vrais, 259 faisables ; conservateur (~60 % des non certifiés faisables).
- « Lemme A‴ » porte sur la variante borne produit, pas sur la chaîne A‴ testée ; (iii) esquisse.
- (Hλ′) « not checked » dans le papier alors que vérifié a posteriori sur 5–7 sous-problèmes (J22 l. 150).
- 16 collisions de notation (g_0, ω_G avec M au lieu de m, ā double sens, H1–H6 vs H1–H3...).

## Reviewer (reviewer/BILAN_blocs_reviewer.md, abstract_v2_3.txt)
- Blocs : en une page, ce qui a été faux (20 corrections, 10 prévisions manquées, 8 leçons), solide/fragile (20 lignes), abstract v2.3 (297 mots, site cartographié + site vrai 93,1 %, portée), manques, questions, suite.
- Survente : Klumpp +23,6 kg dû au calage (21,8 kg) → hors abstract ; fbv redescendu à [À CONSOLIDER] ; nouveauté vs Açıkmeşe/Carson [EXPLORATOIRE].
- IAC 2027 Poznań 27 sept.–1er oct. 2027 ; date limite abstracts probablement fin février 2027 [SUPPOSÉ] (28 fév. en 2025 et 2026 ; 400 mots).
- Papier v0.4 16 176 mots : longueur jugée bloquante.
- ROADMAP l. 60 porte encore 0,6–0,75 % (corrigé 0,55–0,7 % le 22).

## Veille (veille/RAPPORT_VEILLE.md)
- 3 papiers lus en entier : shrivastava2026hsk (arXiv:2610.12906, maintien à poste NRHO L1 Saturne–Encelade sous pannes de poussée, cite Boone et al.), shrivastava2026masto (arXiv:2611.30244, covariance steering à sauts dans SCvx*, marge u_max consommée par la rétroaction, hors ligne), wijayatunga2026cortex (arXiv:2602.12421, planifie à 0,8 a_max, suit à a_max ; 3e antériorité pratique de « réserve fixe libérée »).
- Thèse de Carson 2008 lue via WebFetch (résumé produit par l'outil, pas ligne à ligne) : partage fixe u_o/u_f, re-solvabilité sans slack, 10 % d'erreur de poussée + Kalman sur 1 trajectoire ; §7.3 limites : partage fixe, état connu. → formulation : « Carson réserve une autorité fixe ; nous la dimensionnons en ligne par l'estimé et la libérons ».
- IJRNC 2011 : abstract seulement. Nuccio ISSFD 2026 : lien ouvert Polimi trouvé (bloqué par proxy).
- Actus : SPLICE sur drone Alta-X (NASA Armstrong, 4 nov. 2026) ; atelier L4 ESA ESTEC 8–10 déc. 2026.
