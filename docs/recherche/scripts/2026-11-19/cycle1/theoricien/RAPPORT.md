# Rapport du Théoricien — nuit du 19 nov. 2026, cycle 1 (EXÉCUTION)

## (1) Résumé

1. **Q65, chiffre (b)** : avec la même porte (50 m, −1 m/s) et la même phase terminale que Klumpp, l'écart au nominal K − convexe passe à **21,8 kg** (24,7 kg avec la cible au site). Le **calage pèse 23,5 kg** (17,2 d'arrivée tardive + 6,3 d'allumage imposé). La « forme de loi » vaut **−1,7 kg**, c'est-à-dire qu'elle est indiscernable de zéro (optimum local de la SCvx, pas un effet de grille). Le « ≤ 1,6 kg » est à remplacer par « non mesurable (|·| ≲ 2 kg) ».
2. **Q65, chiffre (a)** : à armes égales (porte, terminal, réserve de 4,34 kg sur le même budget), le bord de $\mathcal K_G$ est dans **[287,5 ; 290) s**, donc **≥ 54 s de marge** sur la falaise de Klumpp (au lieu de ≥ 56,5 s). La Phase I relaxée donne un optimum strictement positif à 295 s pour 3 $t_f$, et à 300 et 310 s : c'est un majorant local, $\bar s\le295$ s. Le message « la falaise est propre à la loi classique » **tient**.
3. **Voie verticale** : le biais vertical de carte absorbe exactement un biais d'altimètre, **dans le mauvais sens** : $e_z=+1{,}00\,b_a$ et $\hat b_{c,z}$ décalé de $-0{,}99\,b_a$. Il y a inobservabilité conjointe exacte, et $\Delta h_{\min}\approx-b_a$, sans effet sur la vitesse de contact. Un facteur d'échelle de 1 % ralentit en revanche le contact de 0,054 m/s ; le PLAN de l'Expérimentateur prévoit l'inverse (vitesse « inchangée »).
4. **Réserve β et déficit δ** : « β absorbe δ ≤ β » n'est exact que si δ est estimé et compensé (journal du 12, monotonie). Dans la formulation codée ce soir (δ inconnu du guidage), β n'est jamais dépensé pour δ. Seule la libération de β* paie, soit 0,006 en moyenne sur l'arc saturé, contre 0,02 à couvrir. Je prédis `nu_max` > 1e-3 dans ≥ 80 % des tirages, et le PLAN prédit le contraire.
5. Prévisions chiffrées écrites et hachées à 02:26–02:27, avant tout résultat (`PREVISIONS_VERT.md`, `SHA_PREVISIONS.txt`). Le test le plus tranchant pour la théorie est le cas (vii) δ = 0,02.

## (2) Affirmations

1. Le sous-bloc vertical linéaire de l'EKF à 12 états reproduit le MC de référence : $\sigma_z$ porte 2,72 m (MC 2,49 m), $\sigma_{v_z}$ 0,024 m/s (MC 0,024). [VÉRIFIÉ : `vert1d.out` contre `2026-11-18/cycle3/experimentateur/final/NAV_iv.jsonl`]
2. Sous la porte, la loi terminale n'utilise pas l'altitude ; $v_z^{\text{contact}}\approx-1-e_{v_z}(\text{porte})$ avec $e=\hat x-x$ figé. [VÉRIFIÉ : lecture `mc_term_TR.py` l. 149-173, `mc_final.py` l. 238-245]
3. $(\Delta z,\Delta b_{c,z},\Delta b_a)=(1,-1,-1)$ est inobservable (altimètre $z+b_a$, TRN $z+b_{c,z}$). Le gradient de gravité (9e-7 s⁻²) est négligeable devant $\sigma_b$ = 3e-4 m/s². [VÉRIFIÉ : algèbre + `vert1d.out` : $e_z$ = 1,0015 $b_a$, $\hat b_{c,z}-b_{c,z}$ = −0,9885 $b_a$]
4. Facteur d'échelle $\eta_a$ = 1 % : à la porte, $e_z$ = −0,70 m et $e_{v_z}$ = −0,054 m/s ; contact −0,946 m/s. En milieu de freinage, $e_z$ culmine à +79 m. [VÉRIFIÉ : `vert1d.out`]
5. Perte de l'altimètre sous 300 / 1000 / 2000 / 5000 m : $\sigma_z$ porte = 6,8 / 12,5 / 15,7 / 25 m. [VÉRIFIÉ : `vert1d.out`, `vert1d_c.out`]
6. Aberrant +10 σ non rejeté : au nœud 38, $e_z$ porte = +9,4 m ; au nœud 39, +20,8 m ; aux nœuds ≤ 30, < 3 m. [VÉRIFIÉ : `vert1d_b.out`]
7. Avec `dimu=0`, un δ = 0,02 donne $e_z$ = +21 m et $e_{v_z}$ = +0,33 m/s à la porte, soit un contact prévu ≈ −1,34 m/s. [VÉRIFIÉ : `vert1d_b.out`, profil $a_z$ de `nominal_NRHO_L2.pkl`] (cas non tiré dans le PLAN)
8. Le nominal L2 est saturé ($\lVert T\rVert/T_{\max}$ ≈ 1) des nœuds 9 à 39, avec un trou balistique aux nœuds 3–8. [VÉRIFIÉ : lecture de `cycle1/experimentateur/final/nominal_NRHO_L2.pkl` par une commande Python en ligne, non sauvegardée ; poussée ≈ 0,167–0,179 m/s², composante verticale de −0,03 à +0,144 m/s²]
9. « β absorbe δ ≤ β » est exact si la commande est mise à l'échelle par $1/(1-\hat\delta)$ (journal du 12, cycle 2, l. 12). Sans compensation, la condition suffisante est une libération cumulée ≥ δ sur l'arc saturé, et β* n'offre que ≈ 0,006 depuis le nœud 8. Manque net ≈ 3,3 m/s ; certificat P25 (cor. 2) en échec d'un facteur ≈ 4 au nœud 28. [VÉRIFIÉ : calcul à la main sur `bstar.json`, lemme_P25_v2.md cor. 2] [SUPPOSÉ : pas de jeu dans la SCvx hors de la boîte de porte]
10. Le profil β* protège un δ = 0,02 détecté et compensé jusqu'au nœud 27 seulement ($\beta_j\ge0{,}02$). [VÉRIFIÉ : `bstar.json`]
11. `q65.py` (défaut `gate=0`) reproduit `seq.brake` : 219,653 kg, ν = 5,237e-12, 10 itérations. [VÉRIFIÉ : `q65/CHK.jsonl` contre `FALAISE.jsonl` l. 3]
12. Attribution à la porte, totaux : 220,78 → 237,99 → 244,26 kg, contre Klumpp 242,53 kg. [VÉRIFIÉ : `q65/G_nom.jsonl` ; K : journal/2026-11-18.md l. 89]
13. Discrétisation : $N$ = 80 contre 40 à calage imposé, −0,03 kg. [VÉRIFIÉ : `q65/G_N80.jsonl`]
14. Le −1,7 kg prouve que la SCvx à calage imposé n'est pas globalement optimale : son problème contient la trajectoire de Klumpp (même borne $(1-\beta)T_{\max}$). [VÉRIFIÉ : logique + `mc_klumpp.py` l. 2-3] [SUPPOSÉ : la trajectoire de Klumpp vérifie la porte à < 50 m près, dans la tolérance de rejeu]
15. Bord de $\mathcal K_G$ (porte + $m_{\text{term}}$ = 4,34 kg) : faisable à 280, 285 et 287,5 s (273,76 kg au total, sous 274) ; SCvx infaisable à 290 s pour $t_f$ = 2300 et 2350 s. [VÉRIFIÉ : `q65/G_fal.jsonl` ; point 287,5 s dans `q65/G_ph1b.jsonl`]
16. Phase I relaxée (poussée à la masse minimale atteignable, sans plancher ni région de confiance), après 3 relinéarisations :
    - à 295 s : $\sum\lvert\nu\rvert$ = 1,28e-2 / 1,26e-3 / 2,05e-3 pour $t_f$ = 2250 / 2350 / 2450 s ;
    - à 300 s : 2,33e-3 ;
    - à 310 s : 1,24e-2 ;
    - défaut de linéarisation < 1e-12.

    [VÉRIFIÉ : `q65/G_ph1.jsonl`, `G_ph1b.jsonl`] Globalité non prouvée. [SUPPOSÉ]
17. Cône de 45° sous 1 km : sans effet à calage de Klumpp (234,516 kg dans les deux cas : la solution y descend déjà à 76–90°). À $t_f$ libre, il serait actif (élévations de 16–28° sous 800 m), mais la SCvx avec cône n'a pas convergé : **non résolu**. La ligne $t_f$ libre et le bord sont donc sans cône ; un cône les renchérirait, ce qui ferait baisser (b) et (a) d'une quantité non mesurée. [VÉRIFIÉ : `q65/G_cone2.jsonl`, `G_cone3.jsonl`] [SUPPOSÉ : sens de l'effet]
18. Contrôle de sensibilité de la Phase I : au point faisable 287,5 s, $\sum\lvert\nu\rvert$ = 1,5e-9 (≈ 0). [VÉRIFIÉ : `q65/G_ph1b.jsonl`]

## (3) Résultats

- **Q65 — chiffres corrigés pour le papier** (pertinence Encelade 4/5 : ce sont deux phrases du papier v1.4) :
  - (a) « au nominal, le convexe à $t_f$ libre, à la même porte et avec la même phase terminale, pose encore avec un allumage jusqu'à **≥ 287,5 s** (Klumpp : 233,0 s), soit **≥ 54 s de marge** ; le bord est un mur d'ergols, majoré localement par Phase I à ≤ 295 s » ;
  - (b) « K − convexe au nominal ≈ **21,8 kg**, entièrement dû au calage (≈ 23,5 kg) ; la forme de la loi n'a pas d'effet mesurable (−1,7 kg, dans le bruit d'optimalité locale de la SCvx) ».
  - Le message « la falaise est propre à la loi classique » tient, et « l'écart vient du calage » est renforcé.
  - Détail : `Q65_PORTE.md`.
- **Voie verticale — prévisions** (pertinence 5/5 : Q68, robustesse de navigation dans le papier). Tableaux complets dans `PREVISIONS_VERT.md`. Pour les cas du PLAN :

| Cas du PLAN | Prévision |
|---|---|
| (v) asc = 0,01, abias = 5 | $e_z$ = +4,3 m ; $\Delta h_{\min}$ ≈ −4,3 m ; contact ≈ −0,95 m/s |
| (vi) aloss = 2000 | $\sigma_z$ = 15,7 m ; filtre cohérent ; 0–1 tirage avec $h_{\min}<10$ |
| (vii) δ = 0,02 | `nu_max` > 1e-3 dans ≥ 80 % ; repli ≥ 30 % ; +5 à +15 kg ; $h_{\min}$ −10 m |
| (viii) aberrant au nœud 38 | $e_z$ = +9,4 m |

- **Formulation proposée pour le papier (P25)** : « une réserve β protège contre un déficit δ ≤ β détecté et compensé (borne de planification $(1-\beta_j)(1-\hat\delta)T_{\max}$) ; un déficit non estimé n'est rattrapé que par la libération de la réserve, qu'il faut alors dimensionner sur δ et non sur les seuls sauts de navigation ». Recommandation : un estimateur $\hat\delta$ = poussée mesurée / commandée (l'IMU la voit, `dimu=1`) dans la boucle. Il est trivial à coder.

## (4) Ce qui n'a pas marché

- **Cône à $t_f$ libre non résolu** : le second temps de la SCvx n'accepte aucun pas, même avec Δ = 20. Reste à faire : homotopie en angle. Le cône est inactif au calage de Klumpp, donc le chiffre (b) n'en dépend que par sa ligne $t_f$ libre.
- **Cône, 1re tentative** : la SCvx avec le cône dès la référence initiale (arc balistique interpolé) est infaisable à chaque itération. Les nœuds de référence sous la surface tombaient dans le domaine du cône. Corrigé en deux temps (porte seule, puis cône), avec une région de confiance initiale large au second temps.
- **Deux files d'attente de calculs bloquées** : `pgrep -f run2.sh` reconnaissait sa propre ligne de commande. Elles ont été tuées et relancées à 02:48 : environ 5 min perdues.
- **Certificat d'infaisabilité seulement local** (relinéarisation de la gravité) et seulement pour les $t_f$ testés. Un certificat global demanderait une borne de Grönwall sur l'erreur de linéarisation (comme le lemme P25 v2, §4.1), qui n'est pas faite.
- Prévisions δ (§5.2) à **confiance faible** : je n'ai pas modélisé le repli fb38=5 ni la façon dont la pénalité $\ell_1$ répartit le manque.

## (5) Livrables

- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/theoricien/PREVISIONS_VERT.md (+ SHA_PREVISIONS.txt)
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/theoricien/Q65_PORTE.md
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/theoricien/vert1d.py, vert1d_b.py, vert1d_c.py, sorties vert1d.out, vert1d_b.out, vert1d_c.out, href.npy
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/theoricien/q65/q65.py (+ mc_term_TR.py, seq.py, nominal_NRHO_L2.pkl copiés de cycle1/experimentateur/final), sorties CHK.jsonl, G_nom.jsonl, G_N80.jsonl, G_fal.jsonl, G_ph1.jsonl, G_ph1b.jsonl, G_cone*.jsonl, log_g*.txt
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle1/theoricien/RAPPORT.md

## (6) Papiers inaccessibles

Aucun papier n'a été consulté ce cycle (travail de calcul et de code).

## (7) Questions pour Aug

1. Le papier doit-il présenter « β protège contre δ » sous la forme compensée ($\hat\delta$ estimé par l'IMU, borne $(1-\beta_j)(1-\hat\delta)$) ? C'est exact et peu coûteux (+0,2 kg pour un δ connu dès l'allumage, journal du 12). Le cas non compensé que l'on teste ce soir relève plutôt d'une erreur de modèle.
2. Garde-t-on la porte et la phase terminale dans la référence convexe du papier (220,78 kg au nominal au lieu de 217,85 kg), pour que toutes les comparaisons avec Klumpp soient à armes égales ?
3. Un biais d'altimètre est absorbé par le biais vertical de carte avec un signe défavorable, et cela ne peut pas se corriger par estimation (inobservable). Faut-il une hypothèse de capteur explicite dans le papier (étalonnage de l'altimètre, $|b_a|\le$ quelques m) ou une contrainte de $h_{\min}$ avec marge $\ge3\sigma_{b_a}$ ?
