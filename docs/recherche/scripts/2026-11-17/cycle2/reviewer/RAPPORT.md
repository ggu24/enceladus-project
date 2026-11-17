# Rapport Reviewer, cycle 2, nuit du 17 nov. 2026 (rendu ~03:55, heure de Paris)

Sigles : MC (Monte Carlo), EKF (Extended Kalman Filter), CP (Clopper-Pearson), JGCD (Journal of Guidance, Control, and Dynamics), IAC (International Astronautical Congress), NEES (Normalized Estimation Error Squared). Notations : $h_{\min}$, $r_h$ (carte / site vrai), $\nu_j$, $\beta^\star$, $b_h$ (biais horizontal de la carte, **nouveau symbole** dans ce rapport : $b_h = P_h\,b$, `bmap_h_m`).

## (1) Résumé en 5 lignes
1. **Figure 1 du papier faite** : `fig_confirmatoire.py` (arguments : deux jsonl + PNG de sortie) → `fig_confirmatoire.png` (195 Ko, 150 dpi, 4 panneaux : poses dans le repère carte, erreur site vrai contre biais de carte, FDR de $h_{\min}$, ergols contre 274 kg).
2. **PREREG2 relu (03:47–03:55), acceptable pour lancer** ; réserve majeure sur (a) : le forçage teste le filet depuis des états **plus hauts** (235–295 m) que les déclenchements naturels (200–236 m) ; (b) est un test apparié pré-enregistré à **témoin historique**, pas un second confirmatoire, et son McNemar est sans puissance (témoin 100 %).
3. **Loi classique (guid=eg) aujourd'hui = homme de paille involontaire** : elle s'écrase sur le nominal **sans bruit** (saturation 1,6–3,2 $u_{\max}$). Il manque le mode Apollo « poussée max + reprise » et le choix de l'allumage. Bug `np.trapz` (numpy 2.5.3) signalé, déjà corrigé par l'Ingénieur.
4. `PLAN_FIGURES.md` : 6 figures + 3 tables (F1 géométrie, F2 architecture, F3 profils nominaux, T1 paramètres, F4 = figure 1, T2 confirmatoire, F5 P25/filet, T3 convexe contre classique, F6 NEES/sensibilité) avec sources vérifiées.
5. Observation nouvelle : 4 tirages sur 460 ont $h_{\min}$ < 30 m (sous la porte avant la phase finale), dont 3 sont des tirages $\nu_{36} > 10^{-3}$.

## (2) Affirmations
1. FINAL_L2 / FINAL_P3 : 230/230 au critère carte chacun, site vrai 215 et 217/230, 0 crash, $h_{\min}$ min 23,8 / 20,8 m, ergols max 230,6 / 234,8 kg, NEES12 moyen à la porte 12,24 / 12,01. [VÉRIFIÉ : `stats.py` du cycle 1 ré-exécuté à 03:43]
2. Le jsonl ne journalise que des **normes** (`rh_map_m`, `td.rh`, `bmap_h_m`), pas les composantes horizontales ; la figure (a) est reconstruite par la loi des cosinus dans un repère aligné sur le biais, **repliée** ($y \ge 0$). Inégalité triangulaire satisfaite par les 460 tirages. [VÉRIFIÉ : `mc_final_v2.py` l. 257-262 ; contrôle numpy]
3. Erreur au site vrai et $|b_h|$ : corrélation 0,77 (L2) et 0,74 (P3) ; les 15 et 13 tirages hors site vrai ont tous $|b_h| \ge 56$ m. [VÉRIFIÉ : numpy sur FINAL_*.jsonl]
4. Les séries L2 et P3 ont le même biais de carte par graine (graine 190 : $|b_h|$ = 139,97 m dans les deux) : séries non indépendantes. [VÉRIFIÉ : jsonl]
5. $h_{\min}$ < 30 m : L2 graines 279 (23,8 m), 388 (27,4 m) ; P3 402 (20,8 m), 207 (29,8 m) ; 279, 402 et 207 sont dans les listes $\nu_{36} > 10^{-3}$. [VÉRIFIÉ : jsonl + sortie de stats.py]
6. Le forçage `fbth=-1` déclenche bien le filet au nœud 38 (`not (nuv <= -1)` toujours vrai). [VÉRIFIÉ : `mc_final_v2.py` l. 202, 248]
7. Déclenchements naturels (16 nov., `cycle4/reviewer/FB5_V1.jsonl`, n = 5, $\nu_{38}$ = 1,7e-3 à 1,1e-2) : $h$ = 200–236 m (médiane 210 m) ; forcés (`FB5F_V1.jsonl`, n = 20) : 236–295 m (médiane 265 m). [VÉRIFIÉ : champ `fb38.h_m`]
8. Pendant le filet, l'erreur de navigation est gelée (`terminal_pv` reçoit `eb` constant, jusqu'à 700 s) ; contact détecté contre une sphère. [VÉRIFIÉ : `mc_final_v2.py` l. 99-130]
9. `run_eg` : mêmes conditions initiales, même biais de carte, même EKF, même porte, même phase finale ; séquence de bruit différente (pas de 5 s contre nœuds de 45 s). [VÉRIFIÉ : `mc_final_v3.py` l. 175-235 contre l. 255-350]
10. `EG_nom.jsonl` (navigation parfaite) : `egtf=opt` crash ($t_{go}$ 1410 s, infaisable prédit, $\max\|u\|/u_{\max}$ 1,62, erreur de porte 35 km) ; `egtf=fixed` crash (3,21 ; 340 m ; $h_{\min}$ −18,8 m). [VÉRIFIÉ : lecture du fichier à 03:48]
11. numpy 2.5.3 n'a plus `np.trapz` ; `mc_final_v3.py` l'utilisait, corrigé en `np.trapezoid` à 03:48. [VÉRIFIÉ : `python -c`, grep]
12. Apollo P63 freinait à poussée maximale fixe, la loi ne commandant que la direction, avec reprise de poussée (Klumpp 1974). [SUPPOSÉ : souvenir, papier non relu cette nuit]
13. Avec 0 crash sur n tirages forcés : P(crash | activation depuis un état typique) ≤ 3,8 % (n = 60) ou 4,5 % (n = 50) à 90 %. [VÉRIFIÉ : $1-0{,}1^{1/n}$]

## (3) Résultats (pertinence Encelade 1–5)
- Figure 1 (F4) prête, script commitable : **5** (première figure du papier, montre les deux critères et la marge en ergols de 39–43 kg).
- Panneau (b) : l'erreur au site vrai est le biais de carte transmis, ce qui justifie le critère principal « repère carte » de façon visuelle : **4**.
- PREREG2_REVIEW : qualification de Q49 (filet « sûr depuis un état typique », pas « validé ») et de Q52 (non-infériorité + test apparié à témoin historique) : **4**.
- EG_REVIEW : évite d'écrire une comparaison convexe contre classique gagnée contre une loi mal employée : **5** pour le JGCD, 3 pour l'IAC.
- $h_{\min}$ < 30 m sur 4/460, liés à $\nu_{36}$ : **3** (relie P25 à la marge au sol ; à suivre par le Théoricien en (c)).

## (4) Ce qui n'a pas marché
- Pas de vrai nuage 2D des poses : les composantes ne sont pas journalisées. Patch de journalisation fourni (`log_xy.patch`, 3 lignes, syntaxe vérifiée, non exécuté) ; le script de figure les utilise automatiquement si elles sont présentes. Avec des données dépliées, il faudra élargir `ylim` du panneau (a) (aujourd'hui −52 à 125 m).
- Je n'ai pas pu juger la loi classique sur ≥ 10 graines : à 03:48, seul le nominal avait tourné (et s'écrasait).
- Aucun résultat de (a) ni de (b) à 03:49 (lanceurs en attente de la fin du balayage $q_c$) : la relecture porte sur le protocole seulement.

## (5) Livrables (dans `/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad/cycle2/reviewer/`)
- `fig_confirmatoire.py`, `fig_confirmatoire.png` (195 Ko)
- `PREREG2_REVIEW.txt` (horodaté 03:47–03:55)
- `EG_REVIEW.md`
- `PLAN_FIGURES.md`
- `log_xy.patch` (+ `patch/a`, `patch/b`) : journalise `xf_h_m` et `bmap_xy_m` dans `mc_final_v2.py`
- `RAPPORT.md` (ce fichier)

## (6) Papiers inaccessibles
Aucun papier tenté ce cycle. Klumpp 1974 (Automatica 10(2), *Apollo lunar descent guidance*) est la référence à lire avant d'écrire la loi classique ; NTRS a une version (rapport MIT/NASA) [SUPPOSÉ : non vérifié cette nuit].

## (7) Questions pour Aug
1. Quel site le papier vise-t-il : celui de la carte (critère principal actuel, et aimmap=1 devient le bon choix) ou des coordonnées d'éphémérides (et le site vrai devient le critère principal, 93–94 % aujourd'hui) ?
2. La référence classique : E-guidance (Cherry) ou guidage quadratique d'Apollo P63/P64 (Klumpp) avec phase à poussée maximale ? Je recommande la seconde : c'est celle que les relecteurs connaissent.
3. Accepte-t-on d'écrire « filet sûr depuis un état typique du nœud 38 » (ce que (a) peut démontrer) plutôt que « filet validé », tant qu'un test sur les états durs (200–235 m) n'a pas été fait ?
