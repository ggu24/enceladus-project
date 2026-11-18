# Ébauche d'abstract IAC 2027, v1.3 (Reviewer, nuit du 18 nov. 2026, cycle 2, 04:30)

*Diff v1.2 → v1.3 : (a) la proposition [11d] « about half … ignition margin » (nominal seul) est remplacée par la décomposition en boucle fermée de l'allumage oracle, marquée exploratoire ; (b) réplication K − A sur 30 graines neuves 930–959 ; (c) [5] reformulé après Q64 (équivalence `mc_final.py` / `mc_final_v2.py` par lecture du diff ET rejeu de 5 graines) ; (d) aucun chiffre de la courbe des seuils n'entre dans l'abstract (exploratoire, graines réutilisées). ≈ 370 mots.*

---

**Sequential convex guidance from Saturn–Enceladus libration-point orbits to the South Polar Terrain: a pre-registered Monte Carlo assessment with a navigation filter in the loop**

Landing on the South Polar Terrain of Enceladus from libration-point orbits requires guidance that connects a three-body orbit to a powered descent with little thrust margin. We present a chain of sequential convex problems, simulated in the Saturn–Enceladus circular restricted three-body problem: a deorbit burn targeted at periapsis by homotopy with an explicit convergence check [1]; a fixed-duration braking phase solved by successive convexification in a real-time-iteration scheme, with a scheduled thrust reserve [2]; a soft terminal gate 50 m above the site [gate]; and a vertical terminal phase. The vehicle, a 3 t lander with one 500 N engine (thrust-to-weight ratio 1.47), is a deliberately low-margin case. A 12-state extended Kalman filter with a map-tie bias, fed by altimetry and terrain-relative fixes, runs inside the loop [3].

Reliability was assessed by Monte Carlo campaigns, each pre-registered with frozen scripts and fresh seeds, from a near-rectilinear halo orbit about L2 and a period-3 halo orbit about L1 [4]. All runs met the primary criterion (soft contact, minimum height above 10 m, within 100 m of the target in the map frame): 350 of 350 from L2 (one-sided Clopper–Pearson lower bound 99.3 % at 90 % confidence) and 230 of 230 from the L1 halo (99.0 %) [5]. Minimum braking height was 20.8 m and maximum propellant 234.8 kg for a 274 kg budget [6]. Accuracy with respect to the true site is limited by the map-tie bias, not by guidance [7]. On 60 fresh paired seeds, a frozen Apollo-type explicit law (Klumpp's quadratic law with throttle saturation and on-board ignition timing from the filter estimate) also landed 60 of 60 but used 23.6 kg (10.7 %) more propellant (paired 90 % CI 22.8–24.4 kg), halving the margin to the budget [11b, 11c]. An exploratory truth-informed ignition oracle indicates that about 14.5 kg of this gap is the ignition margin the explicit law needs to stay robust; the remaining 8.7 kg is a lower bound on the cost of its fixed time-to-go structure [11d']. Forced activations of the fallback landed 60 of 60 runs [9]. Sensitivity to filter mistuning, altimeter loss and mass uncertainty, and the limits of the smooth-sphere truth model, are discussed [10].

---

## Chiffres : statut

| # | Chiffre / phrase | Tag | Preuve / objection |
|---|---|---|---|
| [1]–[3], [gate] | homotopie, $t_b$ = 1800 s, porte 50 m, EKF 12 états | [VÉRIFIÉ] | v1.2 (`mc_term_TR.py` l. 39, 69, 71) |
| [5] | 350/350, 99,3 % ; 230/230, 99,0 % | [VÉRIFIÉ] | `stats_k.py` (cycle 1). « each pre-registered » : vrai campagne par campagne ; le cumul n'a été pré-enregistré que le 18 (le dire dans le corps). Q64 : `mc_final.py` (sha a7ec109b…) et `mc_final_v2.py` ne diffèrent que par `aimmap` (défaut 0) et la capture d'exception (0 ligne `exc` dans `C_L2.jsonl`) [VÉRIFIÉ : diff relu, 21 lignes] + 5 graines × 463 champs identiques [VÉRIFIÉ : `Q64.txt`] ⇒ « two script revisions, identical behaviour » [PUBLIABLE] |
| [6] | 20,8 m ; 234,8 kg | [VÉRIFIÉ] | v1.2 ; « fallback never triggered » retiré (vérifié L2 seulement) |
| [7] | biais de carte | [VÉRIFIÉ] | 329/350 (v1.2), chiffre gardé pour le corps |
| [11b] | +23,6 kg [22,8 ; 24,4], 10,7 % | [VÉRIFIÉ] | confirmatoire 730–789 (cycle 1). **Réplication exploratoire** 930–959 : K − A = +23,17 kg [22,09 ; 24,26], A 30/30, K 30/30 [VÉRIFIÉ : `chk.py` recalcul indépendant] — à citer dans le corps comme réplication, pas comme preuve |
| [11c] | marge 22 kg contre 47 kg | [VÉRIFIÉ] | max observé sur 60 (descriptif) |
| [11d'] | ≈ 14,5 kg de marge d'allumage ; 8,7 kg résiduels | **[FRAGILE]** | exploratoire (graines 930–959, n = 30), oracle à fuite déclarée (succès jugé sur la vérité), grille 2 s puis 1 s (biais ≤ 1 s × 1,9 kg/s ≈ 1,9 kg), monotonie supposée, oracle non réalisable. « lower bound » justifié par : l'oracle absorbe la dispersion tirage par tirage (K-oracle 230,6 kg sous EKF contre 230,0 kg au nominal, alors que A passe de 216,8 à 221,9 kg) ⇒ le résidu est sous-estimé. Si un contrôle confirmatoire ne tourne pas avant le 25 : écrire « an exploratory oracle suggests that most of this gap… » |
| [9] | 60/60 forcés | [VÉRIFIÉ] | v0 |
| [10] | « discussed » | [VÉRIFIÉ : formulation sans promesse] | rien n'a tourné : « quantified » interdit |
| — | courbe des seuils η (0,86–0,90) | **[NON PUBLIABLE dans l'abstract]** | exploratoire ; pour le corps (§5) avec la mention « exploratory seeds » |

## Plan du papier (6 sections)

1. **Introduction et positionnement.** Encelade, orbites de Boone, faible T/W ; Steinfeldt 2008 (Apollo vs SOCP, sans borne ni navigation), Johnson 2020, Calkins 2022 (navigation dans la boucle), Lu 2018/2023/2024 (allumage optimal, [SUPPOSÉ : abstracts seulement]). Pas de « first ».
2. **Modèle.** CR3BP Saturne–Encelade, lander ENCORE (≈ 3 t, 500 N, $I_{sp}$ ≈ 370 s, T/W 1,47, 274 kg) [VÉRIFIÉ : CONTEXTE.md], modèle de vérité sphère lisse, EKF 12 états à biais de carte.
3. **Chaîne convexe.** Désorbitation par homotopie (6,584 m/s, [VÉRIFIÉ]), freinage SCvx/RTI à $t_b$ fixe, réserve $\beta^\star(t)$, porte molle, filet ; certificat de faisabilité P25 et diagnostic ℓ1 [FRAGILE : Q56 incomplète].
4. **Fiabilité (confirmatoire).** Protocole pré-enregistré, critère principal, 350/350 et 230/230 [VÉRIFIÉ], pires cas [VÉRIFIÉ], précision limitée par la carte [VÉRIFIÉ], Q64 [VÉRIFIÉ].
5. **Comparaison avec une loi explicite de type Apollo.** Loi figée (Klumpp 1971, manette, allumage sur la demande $\eta \ge 0{,}88$), MC apparié 60/60, +23,6 kg [VÉRIFIÉ] ; réplication +23,2 kg [VÉRIFIÉ, exploratoire] ; falaise d'allumage (nominal : pose à 233,0 s, échoue à 233,5 s [VÉRIFIÉ, cycle 1]) ; courbe des seuils : 0,86/0,87/0,88 → 30/30, 0,89 → 28/30, 0,90 → 25/30 ; ergols des succès 250,6 / 247,9 / 245,1 / 240,3 / 237,2 kg [VÉRIFIÉ : recalcul, exploratoire] ; décomposition oracle 14,5 / 8,7 kg [FRAGILE].
6. **Discussion et limites.** Pourquoi le convexe n'a pas de falaise à $t_f$ libre (PROP_FALAISE : conjecture [FRAGILE]), modèle de vérité, sensibilités non faites, temps de calcul [NON PUBLIABLE], graines réutilisées.
