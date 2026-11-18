# Ce qui manque au papier d'application n° 1 — v1.3 (Reviewer, nuit du 18 nov. 2026, cycle 3, 05:00–05:25 CET)

*Mise à jour de `cycle1/reviewer/MANQUES_PAPIER_v1.md` (v1.1, dont §0 bis, §0, §1–3 restent valables sauf corrections ci-dessous ; copie : `MANQUES_PAPIER_v1_1_copie.md`, même dossier). Ce cycle traite les manques **n° 3 (sensibilité navigation)** et **n° 6 (poussée minimale)**. Tous les chiffres de ce cycle sont **exploratoires** (graines 960–989, pré-enregistrement `experimentateur/PLAN.txt` sha256 6de8c398…, écrit 04:37:12, avant le 1er tirage), recalculés par `reviewer/chk_c3.py` (indépendant de `stats_k.py`).*

Sigles : MC (Monte Carlo), EKF (filtre de Kalman étendu), TRN (navigation relative au terrain), NEES (erreur d'estimation normalisée au carré), CP (Clopper-Pearson), LCvx (convexification sans perte), SCvx (convexification successive). Notations : $h_{\min}$, $r_h$, $\beta^\star$, $\nu_j$ (ROADMAP.md) ; **nouveaux symboles** : $\rho_1 = t_{\min} T_{\max}$ (poussée minimale), $g_k = (\sigma_k - \lVert u_k\rVert)/(T_{\max}e^{-z_k})$ (écart de relaxation au nœud $k$, en fraction de $T_{\max}$).

## 0. Ce qui est couvert par ce cycle

| # | Manque | Statut v1.3 | VÉRIFIÉ (comment) | FRAGILE / objection |
|---|---|---|---|---|
| 3a | Filtre optimiste sur le biais de carte (vérité ×2, EKF inchangé) | **EN PARTIE** | voir §1 (cas i) | le critère principal ($r_h$ carte) y est **aveugle par construction** (`REVIEW_PLAN_C3.txt` A3) ; l'information est dans le site vrai |
| 3b | Filtre pessimiste (EKF ×2) | **EN PARTIE** | §1 (cas iii) | — |
| 3c | Bruit TRN vrai ×2, filtre inconscient | **EN PARTIE** | §1 (cas ii) | n'attaque pas l'altimètre |
| 3d | Biais / perte d'altimètre, perte de TRN, cadence, erreur de poussée, masse incertaine, $s_b$ et erreur d'allumage dissociées du $P_0$ | **OUVERT** | aucune option n'existe sauf `sub` (cadence plus fine) ; altimètre supposé non biaisé, masse connue (`mc_final.py` l. 41, 81–83, 230) | c'est la **voie verticale**, la seule qui menace $h_{\min}$ : à faire avant d'écrire « robust to navigation errors » |
| 6 | Poussée minimale | **EN PARTIE, nettement avancé** | borne LCvx au nominal ET aux replanifications, même réserve (diff relu) ; nominaux 0 / 0,1 / 0,2 / 0,4 / 0,6 / 0,7 ; MC 30 graines à 0,2 (+0,4 si fini) ; §2 | le cas MC (0,2) **ne mord pas** ; relaxation **non exacte sur des nœuds planifiés** (exacte sur les commandes exécutées) ; phase terminale et filet hors borne |
| 1-K | Asymétrie de borne basse avec Klumpp (10 % pour K, 0 pour A, D3) | **FAIT (nominal)** | nominal $t_{\min}$ = 0,1 : 216,776 kg contre 216,774 kg [VÉRIFIÉ : `ingenieur/nom_tmin.jsonl`] : l'asymétrie vaut 2 g, sans effet sur +23,6 kg | MC à 0,1 non tourné |

## 1. Sensibilité navigation (configuration A, NRHO L2, 30 graines appariées 960–989)

Contrôle de défaut identique : graine 960, `mc_final.py` d'origine contre `mc_final_trnx.py` trnx = 1 : 41 champs, 0 différence hors cpu [VÉRIFIÉ : recalcul].

| Cas | Principal | CP inf. 90 % | Site vrai | $h_{\min}$ min | Ergols méd. / max | $r_h$ vrai méd. / max | NEES12 / NEES6 porte (moy.) | Δ ergols apparié (IC t 90 %) |
|---|---|---|---|---|---|---|---|---|
| (iv) réf. 40/60 | 30/30 | 92,6 % | 30/30 | 23,4 m | 221,8 / 228,1 kg | 48,2 / 98,8 m | 11,5 / 5,6 | — |
| (i) vérité 80/120 | 30/30 | 92,6 % | **20/30** | 23,6 m | 221,9 / 228,2 kg | 80,1 / 195,3 m | **15,8** / **9,8** | +0,26 [−0,06 ; +0,59] kg ; $r_h$ vrai +38,9 m |
| (iii) EKF 80/120 | **29/30** | 87,6 % | 28/30 | 25,2 m | 221,8 / 227,8 kg | 51,4 / 114,1 m | 10,8 / 4,9 | +0,01 [−0,06 ; +0,09] kg ; 1 discordance (974) |
| (ii) TRN vrai ×2 | 30/30 | 92,6 % | 26/30 | **16,1 m** | 222,0 / 228,5 kg | 59,5 / 113,6 m | **28,1** / **12,4** | −0,10 [−0,59 ; +0,38] kg ; $h_{\min}$ −1,1 m moy., −12,9 m pire paire |

[VÉRIFIÉ : `reviewer/chk_c3.py`, recalcul indépendant, mêmes nombres que les champs bruts]. Détail des points saillants :
- **(i)** : précision carte inchangée ($r_h$ carte méd. 23,0 contre 23,7 m) et site vrai dégradé : le biais horizontal n'est presque pas estimé, $\lVert b_h - \hat b_h\rVert / \lVert b_h\rVert$ médian = 0,93 (iv) et 0,91 (i) [VÉRIFIÉ : calcul sur `bh_err_m`, `bmap_h_m`] ⇒ le critère principal (repère carte) est **insensible** à ce défaut, comme objecté avant les tirages (A3). NEES hors de l'intervalle de cohérence (15,8 > 13,5) : le filtre ne se sait pas faux, attendu.
- **(iii)** : **le seul échec du cycle, graine 974** : contact sain ($h_{\min}$ 48,8 m, $v_z$ −1,005 m/s), $r_h$ carte 114,5 m, $r_h$ vrai **70,9 m** ; le filtre prudent a sur-attribué l'écart au biais ($\hat b_h$ = 128 m pour $b_h$ = 54,6 m vrai). C'est un échec **du critère en repère carte**, pas un crash, et sur le site vrai ce tirage réussit. Prévision du plan (« 29–30/30 ») tenue. Ne pas le cacher : écrire « one map-frame miss (114 m) with a safe touchdown 71 m from the true site ».
- **(ii)** : marge verticale entamée : graine 986, $h_{\min}$ 16,1 m (23,4 m en iv, déjà la pire), erreur de navigation à la porte 121,5 m contre $\sigma$ annoncé 55,5 m (2,2 σ) ; NEES12 = 28 : filtre nettement incohérent, et pourtant 0 échec. C'est le cas le plus informatif sur la marge : le seuil de 10 m est à 6 m.
- Le filet (fb38) ne s'est déclenché dans aucun cas ; 0 exception.

Intervalle attendu des NEES moyens sur 30 graines si le filtre est cohérent : NEES12 dans [10,5 ; 13,5], NEES6 dans [5,0 ; 7,0] (χ², approximation normale).

## 2. Poussée minimale

**Nominal** (L2, $t_b$ = 1800 s fixe, sans bruit ; `ingenieur/nom_tmin.jsonl` et `reviewer/tmin_chk/out_06_07.txt`) :

| $t_{\min}$ | 0 | 0,1 | 0,2 | 0,4 | 0,6 | 0,7 |
|---|---|---|---|---|---|---|
| ergols totaux (kg) | 216,774 | 216,776 | 216,777 | 216,784 | 217,532 | 220,767 |
| surcoût (kg) | — | 0,002 | 0,003 | 0,010 | 0,76 | 3,99 |
| nœuds à la borne | 0 | 1 | 6 | 7 | 14 | 17 |
| $\max_k g_k$ | 1,0e-6 | 1,5e-6 | 8,8e-8 | 1,1e-6 | 5,7e-6 | 8,0e-7 |

[VÉRIFIÉ : lecture des jsonl ; 0,6 et 0,7 exécutés par moi, < 1 min, copie isolée]. **Pourquoi c'est gratuit jusqu'à 0,4** : la borne ne mord que sur l'arc balistique des nœuds 3–8 ; la somme des fractions de poussée reste 34,08 (0 / 0,2 / 0,4) [VÉRIFIÉ : recalcul] et le rapport du vecteur primer y vaut 0,9995–1,000 (`theoricien/PRIMER.json`, ligne k = 3–8, $\mathrm{d}M/\mathrm{d}f$ = 0,0106 kg) [VÉRIFIÉ : lecture] : arc **quasi singulier**, dû au jeu de $t_b$ fixe. Ce n'est pas une propriété de la méthode : avec $t_b$ = 2400 s et $t_{\min}$ = 0,8, le Théoricien trouve $g$ = 4,5e-2 (relaxation non exacte au nominal) (`theoricien/TF_TMIN.jsonl`) [VÉRIFIÉ : lecture ; non relu en détail].

**MC à $t_{\min}$ = 0,2 et 0,4** (`ingenieur/TMIN0.2_L2_960_989.jsonl`, `TMIN0.4_…`, appariés à (iv)) : 0,2 → 30/30 principal et site vrai, $h_{\min}$ min 26,5 m, Δ ergols +0,07 kg [−0,16 ; +0,30] ; 0,4 → 30/30 principal, 29/30 site vrai, $h_{\min}$ min 32,7 m, Δ ergols **+0,85 kg [+0,27 ; +1,43]** (significatif, alors que le nominal ne coûte que 0,01 kg : en boucle fermée, l'arc balistique sert à absorber les dispersions et la borne basse le rigidifie [SUPPOSÉ : mécanisme]) ; 0 discordance ; commande exécutée : $\lVert T\rVert/T_{\max} \ge t_{\min}$ (0,2000 / 0,4000) partout, $\max g$ exécuté ≤ 6,9e-6 ; **mais $\max g$ planifié 0,75–0,95** sur tous les tirages [VÉRIFIÉ : `chk_c3.py`]. Localisation (un sous-problème, `reviewer/gapchk.py`) : au plan initial $j$ = 0, nœuds 0–8, $\sigma$ = 0,97 $T_{\max}$ (plafond de la réserve) avec $\lVert u\rVert$ ≈ 0,07, $\nu$ = 2e-3 ; **identique à $t_{\min}$ = 1e-9** ⇒ préexistant, pas créé par la borne basse [VÉRIFIÉ : exécution]. Mécanisme [SUPPOSÉ] : quand $\nu > 0$, brûler de la masse desserre la borne haute linéarisée $\sigma \le (1-\beta)T_{\max}e^{-z_r}(1-(z-z_r))$ et réduit la pénalité ℓ1 (λ = 1e3) plus que le coût en ergols : relaxation perdante dès que le sous-problème est « mou » — parent de la Prop. 6.

## 3. Ce qui reste (classé, pour les nuits 19–25)

1. **Voie verticale** (3d) : biais d'altimètre non modélisé (1–2 % de $h$), perte d'altimètre sous 1 km, perte de TRN, erreur de poussée −1 à −3 % (mange $\beta^\star$ = 3 %), masse ±1 %. 5 cas × 30 tirages ≈ 50 min sur un cœur. **Sans eux, pas de phrase « robust to navigation errors ».**
2. **Poussée minimale qui mord** : MC 30 graines à $t_{\min}$ = 0,6 (cohérent : poids en fin de freinage = 2783 × 0,1135 / 500 = 0,63 $T_{\max}$ [VÉRIFIÉ : calcul]) ; phase terminale et filet bornés ou chiffrés.
3. **Relaxation** : localiser $g_k > 10^{-3}$ dans le MC (nœud, $j$, $\nu$) ; montrer qu'aucun nœud non exact n'est exécuté **par principe** (ou qu'il l'est parfois) ; énoncer la condition (ν = 0 ⇒ exacte ?) avec le Théoricien.
4. Inchangés depuis v1.1 : n° 2 (Ridderhof non lu), 4 (lander sourcé), 7 (relief), 8 (temps de calcul), 11 (Q56 / Prop. 6 avec $\Phi$), 12 (artéfacts : masse connue, erreur gelée en phase terminale).

## 4. Ce que le papier peut affirmer sur la robustesse navigation

| # | Affirmation candidate (anglais du papier) | Verdict | Preuve / raison |
|---|---|---|---|
| R1 | "350/350 pre-registered runs from L2 met the primary criterion (≥ 99.3 % at 90 %), with the filter matched to the error model." | **[PUBLIABLE]** | cumul cycle 1 ; la mention « matched » est obligatoire |
| R2 | "Doubling the true map-tie bias (filter unaware) caused no failure in 30 paired runs; map-frame accuracy is unchanged, while true-site accuracy degrades (20/30 within 100 m)." | **[À CONSOLIDER]** | exploratoire (960–989) ; vrai, mais à présenter comme limite de la navigation (critère carte insensible par construction), pas comme robustesse du guidage |
| R3 | "The chain is robust to filter mistuning." | **[NON PUBLIABLE]** | 3 cas sur la carte et le TRN seulement, n = 30 (borne 92,6 %), aucun cas sur la voie verticale ; et le critère principal est aveugle au cas (i) |
| R4 | "With the filter tuned ×2 pessimistic, 29/30 met the primary criterion (one 114 m map-frame miss, safe touchdown); with TRN noise ×2 unknown to the filter, 30/30, worst minimum braking height 16 m; propellant shifts below 0.6 kg." | **[À CONSOLIDER]** | exploratoire, n = 30 (borne 92,6 % / 87,6 %) ; à écrire **avec** l'échec 974 et le 16 m, jamais « no failure » |
| R5 | "Accuracy relative to the true site is limited by the map-tie bias, not by guidance." | **[PUBLIABLE]**, renforcé | (iv) contre (i) : $r_h$ carte inchangé (23,0 / 23,7 m), $r_h$ vrai +38,9 m apparié ; biais horizontal estimé à 7–9 % près seulement de son amplitude |
| R6 | "A minimum thrust of up to 40 % of $T_{\max}$ costs < 0.01 kg on the nominal; 60 % costs 0.8 kg, 70 % 4.0 kg." | **[À CONSOLIDER]** | nominal seul ; dire que la gratuité vient d'un arc quasi singulier dû à $t_b$ fixe |
| R7 | "With $T_{\min} = 0.2\,T_{\max}$ in closed loop, 30/30 runs, +0.07 kg." | **[À CONSOLIDER]** | exploratoire, et la borne ne mord que sur l'arc balistique |
| R8 | "The relaxation was lossless along all solutions." | **[NON PUBLIABLE]** | faux sur les nœuds planifiés ($g$ jusqu'à 0,95) ; publiable seulement : "lossless on every executed command (max gap 5e-6 $T_{\max}$)" **[À CONSOLIDER]** tant que le mécanisme n'est pas localisé |
| R9 | "NEES consistent at the gate in the matched case (mean 11.5 for 12 states)." | **[PUBLIABLE]** (exploratoire) | (iv) 11,5 / 5,6 dans [10,5 ; 13,5] / [5,0 ; 7,0] ; (i) 15,8 et (ii) 28,1 incohérents, à dire |
| R10 | "A minimum thrust of 40 % of $T_{\max}$ in closed loop: 30/30, +0.85 kg (paired 90 % CI 0.27–1.43)." | **[À CONSOLIDER]** | exploratoire ; ne mord que sur l'arc balistique ; le cas qui mord (0,6) n'a pas tourné en MC |
| R11 | "Fallback never triggered under navigation mistuning." | **[À CONSOLIDER]** | vrai sur 4 × 30 + 2 × 30 tirages exploratoires ; dit seulement que les cas sont doux |

**Phrase proposée pour [10] de l'abstract v1.3** (remplace « Sensitivity … discussed ») : *"In exploratory paired runs, doubling the map-tie bias or the terrain-fix noise unknown to the filter, or doubling the filter's assumed bias, produced one map-frame miss with a safe touchdown in 90 runs; true-site accuracy, not landing safety, is what degrades. A minimum thrust of 40 % of the maximum cost under 1 kg."* Verdict **[À CONSOLIDER]** : exploratoire, et la voie verticale (altimètre) n'est pas testée — si elle ne l'est pas avant le 25, garder « discussed ».

## 5. Corrections de ma relecture d'avant tirages (`REVIEW_PLAN_C3.txt`)
- A3 (« le critère principal ne peut presque pas échouer en (i) ») : **confirmé** en (i) (30/30, $r_h$ carte inchangé). Mais un échec du même type est venu de **(iii)** (filtre pessimiste), que je n'avais pas prévu : un filtre prudent peut déplacer le point de pose loin du site **de la carte** en sur-estimant le biais.
- B4 : le coût du nominal (0,01 kg à 0,4) **sous-estime** le coût en boucle fermée (+0,85 kg à 0,4).
