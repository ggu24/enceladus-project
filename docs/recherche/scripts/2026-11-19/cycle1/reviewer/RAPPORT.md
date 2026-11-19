# Rapport du Reviewer — nuit du 19 nov. 2026, cycle 1 (exécution)

Sigles : MC (Monte Carlo), EKF (filtre de Kalman étendu), TRN (navigation relative au terrain), SCvx (convexification successive), RTI (une itération par replanification), CP (Clopper-Pearson), IAC / JGCD (congrès / revue visés), MPC (commande prédictive). Notations : ROADMAP.md ; $\varsigma$ (écart de relaxation), $\chi = T_{\min}/T_{\max}$, $e_z$ (erreur verticale estimé − vrai à la porte). **Nouveau symbole** : $\delta_T$ (déficit relatif de poussée non modélisé, option `dthr`), distinct du saut $\delta$ du lemme P25.

## (1) Résumé en 5 lignes

1. Les deux plans (Expérimentateur, Ingénieur) étaient hachés **avant** le premier tirage ; j'ai vérifié moi-même, par rejeu, que les défauts des scripts modifiés reproduisent la configuration A d'origine (464/464 et 463/463 feuilles JSON), y compris après l'amendement de l'Ingénieur.
2. **Résultat majeur, exploratoire** : un déficit de poussée non modélisé de **2 %** fait échouer **30/30** tirages (30 crashs ; référence 30/30 réussis, McNemar exact $p = 2\cdot0{,}5^{30}$) : le nominal est à la borne de poussée sur 30 nœuds sur 40, et la réserve $\beta^\star$ = 3 % est **planifiée**, donc pas utilisable quand le déficit s'accumule.
3. $\chi$ = 0,6 avec $T_{\min}$ jusqu'au contact : 30/30 contre 30/30, mais **+4,0 kg** apparié [3,2 ; 4,7] (5 fois le nominal) ; le garde-fou s'est déclenché 1 fois par bras, **y compris à $\chi$ = 0** : sans lui, la configuration A exécute des commandes à $\varsigma$ = 0,27 (graine 1072, rejeu), contrairement à ce qu'on écrivait le 18.
4. Thèse de Ridderhof, ch. 2 lu : la marge de manette stochastique n'est **pas** nouvelle, et sa phrase sur la re-résolvabilité (§2.1) est l'objection la plus dure ; P25 = adaptation (avec Leung & Kolmanovsky 2023), énoncé de nouveauté révisé dans `NOUVEAUTE_v2.md`.
5. Manques v1.4 reclassés : n° 0 = déficit de poussée (1 nuit, à placer le 20), puis nouveauté, relief, voie verticale, P25 dans le code ; abandonner les 1000 tirages.

## (2) Affirmations

1. Plan de l'Expérimentateur : sha256 079964858c64… conforme ; écrit 02:21:13, haché 02:21:21, premier tirage 02:21:21 (CHK1000) puis 02:22:08. [VÉRIFIÉ : sha256sum, horodatages, `experimentateur/progress.txt`]
2. Plan de l'Ingénieur : sha256 c286440e… conforme, haché 02:22:56, premier tirage 02:24:01 ; amendement 1 (défaut de `tfloor`, poussée dirigée vers le sol) écrit et re-haché à 02:28:45 (f7f20d21…), avant la relance de 02:28:45 ; le texte de l'amendement dit « 02:31 » (heure fausse, ordre respecté). [VÉRIFIÉ : sha256sum, `ls --time-style`]
3. `mc_final_vert.py` sans option = `mc_final.py` d'origine (a7ec109b) sur la graine 1000 : 464 feuilles, 0 différence ; mon rejeu = celui de l'Expérimentateur. [VÉRIFIÉ : `chk/cmp.py`]
4. Original A = scripts tmin du 18 = scripts du garde-fou (ancien et nouveau `tfloor`) à `guard=0, tmin=0` sur la graine 1060 : 463 feuilles, 0 différence ; `garde.diff` appliqué par moi sur `base/` redonne `work/` octet pour octet. [VÉRIFIÉ : rejeux et `git apply`] Limite : identité à la précision des champs arrondis, pas binaire.
5. Les 9 tirages T06 communs à la version abandonnée et à la relance sont identiques (ergols, $v_z$, plancher) : l'amendement n'a rien changé sur eux. [VÉRIFIÉ : comparaison des jsonl]
6. La phase verticale de A est commandée en vitesse ($v_z = -1$ m/s quel que soit $h$ estimé, contact = événement sur la vérité) : une erreur d'altitude n'agit que sur $h_{\min}$ du freinage et sur la durée de la descente. [VÉRIFIÉ : `mc_term_TR.py` l. 149–171 ; le Théoricien arrive au même constat, `theoricien/PREVISIONS_VERT.md` l. 19]
7. $\delta_T$ = 2 % : 0/30 au critère principal et au site vrai, 30/30 crashs, filet 30/30 (déclenché au nœud 38 vers 270–350 m, ~1,25 km du site ; contact à $v_z$ médian −4,4 m/s, min −5,6 ; 1,3–2,2 km du site) ; $\nu$ non nul dès le nœud 16 et croissant jusqu'à 0,40 (traces 1000–1001). Prévision du plan (« 28–30/30 ») fausse. [VÉRIFIÉ : `chk_stats.py vert`]
8. Le nominal A est à ≥ 99,9 % de la poussée maximale sur les nœuds 9–39 (30/40). [VÉRIFIÉ : `chk/nominal_NRHO_L2.pkl`]
9. Mécanisme : la réserve planifiée n'est libérée qu'aux nœuds 28–38 ; elle ne peut pas compenser un déficit persistant ; $\delta_T$ critique estimé à 0,5–1 % (prévision hachée 02:39:54, `SHA_PREVISION_DT.txt`). [SUPPOSÉ : bilan d'impulsion grossier]
10. Référence (iv), 30/30 : principal 30/30 (CP 90 % inf. 92,6 %), site vrai 28/30 (1000 et 1016, contacts sains à 123 et 118 m du site vrai), $h_{\min}$ min 31,0 m, NEES12 porte moyen 12,2. [VÉRIFIÉ : `chk_stats.py vert`]
11. T06 ($\chi$ = 0,6) contre T00, 30 paires : 30/30 et 30/30 principal, 0 crash, 0 discordance ; Δ ergols +4,00 kg, IC 90 % [+3,24 ; +4,75] ; $v_z$ et $h_{\min}$ inchangés ; $\lVert T\rVert/T_{\max} \ge 0{,}600$ exécuté ; plancher terminal 4/30. Prévision P4 du plan ([+0,3 ; +1,5]) fausse, P2 (0 déclenchement en T00) fausse de justesse. [VÉRIFIÉ : `chk_stats.py garde`]
11 bis. Graine 1072 rejouée sans garde-fou (= configuration A, cf. aff. 4) : une commande exécutée à $\varsigma$ = 0,274, 3,9 kg de plus qu'avec garde-fou, contact identique. « Relaxation exacte sur toutes les commandes exécutées » (18 nov.) est donc faux en général ; les 350 confirmatoires en contiennent probablement quelques-unes. [VÉRIFIÉ : rejeu `chkI/g0_1072.jsonl` ; extrapolation SUPPOSÉ]
11 ter. Biais d'altimètre (1 % + 5 m), 30/30 : 29/30 principal (échec 1002 : 100,4 m du site de la carte), site vrai 25/30 ; $e_z$ +4,26 m apparié, $h_{\min}$ −3,4 m [−4,0 ; −2,8], rh vrai +20,5 m ; **la précision horizontale se dégrade** (rh carte médian 51 m contre 23 m) et le filtre devient très incohérent (NEES12 moyen 53 pour 12), car le biais vertical de carte est mal estimé (erreur médiane 20 m contre 3,4 m). Mécanisme du passage vertical → horizontal [SUPPOSÉ : non élucidé]. [VÉRIFIÉ : `chk_stats.py vert`]
12. Le « échoue avant / passe après » du garde-fou vient d'un cas jouet (`it0=1`, SCvx d'allumage tronqué : $\varsigma$ exécuté 0,40 → 2e-7). Dans le MC ($it0$ = 12), le SCvx d'allumage converge ($\varsigma$ 4e-8 à 3e-7). [VÉRIFIÉ : `ingenieur/test_garde.py` l. 3, 15 ; jsonl]
13. Ridderhof, ch. 2 : la marge protège la saturation d'une loi affine $u=\bar u+K\tilde x$ (éq. 2.3, 2.8, Th. 2.3.5) ; marge $\delta_R$ symétrique sur les deux bornes (éq. 2.37), rayon de boule borné par un $\chi^2_3$ (Lemme 2.3.4) ; marge croissante en fin de trajectoire (§2.4, commentaire de la Fig. 2.8) ; ≈ 12 kg (4,7 %) gagnés sur une marge constante (§2.4). [VÉRIFIÉ : lecture des p. 23–44]
14. Ridderhof §2.1 (p. 23) : la marge donne une garantie probabiliste de re-résolvabilité si la trajectoire est re-résolue, sans preuve ; §1.1.1 (p. 5) renvoie à Açıkmeşe, Carson & Bayard 2011 (réf. [34]). « recursive » et « replan » : 0 occurrence dans la thèse. [VÉRIFIÉ : lecture + grep sur le texte entier ; contenu de [34] SUPPOSÉ]
15. Le mécanisme « marge libérée entre deux pas » est déjà chez Leung & Kolmanovsky 2023 (Th. 15, Rem. 17). [VÉRIFIÉ : `lemme_P25_v2.md` §6, pas le papier ; même conclusion côté Veille, `veille/NOTES_RIDDERHOF.md` §4]
16. Faits venus de la **mémoire** du projet (pas de la session) : Aug juge le cône d'approche nécessaire et les conditions de contact « absolument à régler » (18 nov.), et veut comparer les orbites de départ, en particulier la butterfly. Je m'en sers pour classer les manques n° 10, 15 et 16. [SUPPOSÉ : mémoire]

## (3) Résultats

| Résultat | Chiffre | Preuve | Pertinence Encelade (1–5) |
|---|---|---|---|
| Déficit de poussée 2 % non modélisé | **0/30** contre 30/30 (apparié) ; 30 crashs, contact −4,4 m/s, à 1,3–2,2 km du site | aff. 7–9 | **5** : T/W 1,47, réserve 3 %, nominal à la borne ; c'est la première faiblesse de conception trouvée par un MC |
| Voie verticale (altimètre) | (v) 29/30 principal, $h_{\min}$ −3,4 m, précision horizontale ×2 dégradée, NEES 53 ; (vi) 30/30 mais $h_{\min}$ min 15,7 m, $e_z$ ±40 m ; critère aveugle à $e_z$ en phase terminale | aff. 6 ; `REVIEW_PLANS.txt` E2–E4 | 4 |
| $\chi$ = 0,6 jusqu'au contact | 30/30 ; +4,0 kg [3,2 ; 4,7] ; garde-fou 1/30 par bras, dont 1 à $\chi$ = 0 | aff. 11 | 4 (Q70 : 0,6 ≈ maximum compatible avec une descente à vitesse constante, poids ≈ 0,63 $T_{\max}$) |
| Défauts identiques | 464/464, 463/463 ×2 | aff. 3–5 | 3 (hygiène) |
| Antériorité de $\beta^\star$ / P25 | idée non nouvelle ; adaptation | aff. 13–15, `NOUVEAUTE_v2.md` | 4 |
| Manques v1.4 | 16 manques classés, plan des nuits 20–23 | `MANQUES_PAPIER_v1_4.md` §3 | 4 |

**Objection la plus dure (JGCD)** : « $\beta^\star$ est la marge de Ridderhof & Tsiotras, P25 le mécanisme de Leung & Kolmanovsky ou un resserrement de contraintes de MPC robuste, le certificat ne couvre que 13 % des replanifications sous une hypothèse (H2) que le code viole, $\beta^\star$ n'améliore pas la fiabilité, et (depuis ce soir) une réserve de 3 % ne sauve pas un déficit de 2 %. » Réponse : P25 devient une sous-section d'analyse ; la contribution est la chaîne et le MC pré-enregistré ; tester un remède (poussée estimée, libération à la demande) avant le 25.

## (4) Ce qui n'a pas marché et pourquoi

- **Deux erreurs de ma part, corrigées et datées** (`REVIEW_PLANS.txt` §C) : (i) j'ai d'abord lu la graine 1000 comme un échec du critère principal (le champ `why` du code teste le site vrai) ; (ii) j'ai prédit des déclenchements systématiques du garde-fou à partir d'un test jouet à SCvx tronqué. La version hachée à 02:26:51 garde mes prévisions d'origine.
- Ma prévision E5 sur $\delta_T$ (« filet plus fréquent en fin de freinage ») était bien trop optimiste, comme celle du plan. Ma prévision « +2 à +4 kg » à $\chi$ = 0,6 est tenue (+4,0), mais pour une raison que je n'avais pas (je l'avais tirée de la graine 1060).
- Relecture faite **après** le premier tirage (les plans ont été figés à 02:21 et 02:22, avant le début de ma relecture) : mes objections servent à l'interprétation et au cycle suivant, pas à amender les plans.
- SciTech 2019 pas lu en entier (abstract, §I, plan) : je laisse la lecture complète à la Veille.

## (5) Livrables (chemins absolus)

- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/reviewer/REVIEW_PLANS.txt (+ SHA_REVIEW_PLANS.txt)
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/reviewer/CHECKS.txt
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/reviewer/chk_stats.py
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/reviewer/chk/cmp.py (et run_chk.sh, rejeux orig_1000, vert_1000, orig_1060 ; chkI/work2_g0_1060.jsonl)
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/reviewer/MANQUES_PAPIER_v1_4.md (+ SHA_PREVISION_DT.txt)
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/reviewer/NOUVEAUTE_v2.md
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/reviewer/rid_ch2.txt, rid_ch2b.txt (texte extrait, pour la critique croisée)

## (6) Papiers inaccessibles

- Açıkmeşe, Carson & Bayard, « A robust model predictive control algorithm for incrementally conic uncertain/nonlinear systems », IJRNC 21(5):563–590, 2011, doi:10.1002/rnc.1613 : non cherché ce soir, éditeur Wiley (bloqué par le proxy) ; **antériorité possible de P25**, à demander à Aug.
- Ridderhof & Tsiotras, JGCD 44(3):537–547, 2021 (doi:10.2514/1.G005400) : pas le PDF, mais la thèse ch. 2 déclare reposer dessus (ch. 2, première ligne).
- Richards & How (resserrement de contraintes, MPC robuste) ; Ono & Williams / Blackmore (allocation de risque) : cités de mémoire [SUPPOSÉ], non cherchés.

## (7) Questions pour Aug

1. **Déficit de poussée** : quelle dispersion de poussée pour ENCORE (±1 %, ±3 % ?) — c'est le chiffre qui décide si le résultat 0/30 est un cas réaliste ou un cas de rupture. Et : accepte-t-on d'ajouter une estimation de poussée (l'accéléromètre la voit) ou une réserve libérable à la demande, au prix d'une nouvelle configuration A et d'un nouveau confirmatoire ?
2. Valides-tu l'énoncé de nouveauté révisé (`NOUVEAUTE_v2.md` §5) qui cite Ridderhof et Leung & Kolmanovsky et ne revendique plus la réserve ?
3. Peux-tu obtenir Açıkmeşe, Carson & Bayard 2011 (IJRNC) ?
4. Le plan des nuits 20–23 (`MANQUES_PAPIER_v1_4.md` §3) met la butterfly le 21 : la garder là, ou la monter (tu y tiens) ?
5. Faut-il rejouer (ou instrumenter) les 350 tirages confirmatoires pour mesurer $\varsigma$ exécuté ? Sans garde-fou, la graine 1072 exécute une commande à $\varsigma$ = 0,27 (3,9 kg de plus, contact identique) : le 350/350 n'est sans doute pas touché, mais les ergols et la phrase « exact relaxation » le sont (½ nuit).
