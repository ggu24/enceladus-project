# Prévisions du Théoricien pour le pilote A″ / A″ + `fbv=1` (graines 5000–5399) — 23 nov. 2026, cycle 2

Écrit **avant** de lire tout résultat du pilote (je n'ai ouvert ni `progress.txt`, ni `log_A2_p*.txt`, ni aucun jsonl de l'Ingénieur du cycle 2). Haché : `PREVISIONS_PILOTE_FBV.sha256`.
Plan : `PLAN_FILET_FBV_24_v0.md` + `AMENDEMENT_FBV_v1.md` (bras 2 rejoué sur L1 = graines à filet, et L2 = 10 contrôles).
Scripts : `pred_pilote.py` (prédictive bêta-binomiale, aucun appel au simulateur), `filet1d_fbv.py` (canal vertical 1-D avec et sans `fbv`).

## 0. Bases (sources)

- Bras A″ du v3 (`2026-11-22/confirmatoire/res/CONF3_A2.jsonl`) : 200 tirages ; 15 filets ; **7 échecs de filet** (5 × vz+vh+rh, 1 × vz+rh, 1 × vh) ; 8 filets rattrapés ; **9 échecs `rh` sans filet** [VÉRIFIÉ : comptage python des champs `fb38`, `ok`, `why`].
- Chaînes A‴ du v3 : `rh` sans filet 19/389 (L2), 12/227 (P3) ; filets rattrapés en échec `rh` : 1583, 3311 → 2/36 filets récupérés (toutes chaînes, rejeux `fbv` inclus) [VÉRIFIÉ : même comptage].
- Rejeux `fbv` (9 graines vues) : ergols 241,7–261,0 kg, moyenne 251,0, écart-type 6,6 ; coût du filet (ergols − ergols au déclenchement) 30,5–50,5 kg ; $t_{\text{term}}$ 354–554 s [VÉRIFIÉ : `cycle1/experimentateur/issues_sortie.txt` et `fuel_brk` + 5,44 kg des jsonl].
- Canal vertical 1-D : `fbv` atteint la frontière physique $s_0^2\le v_{\text{td}}^2+2a_{\max}h_0$ à 0,01 m/s près ($s^\star$ = 7,15 m/s à 370 m, 7,51 à 410 m ; 6,96 et 7,31 à $\delta$ = +2 %) ; le filet d'origine atteint sa frontière à $a_{zc}$ (5,64 / 5,92 m/s) [VÉRIFIÉ : `filet1d_fbv_sortie.txt`]. Le plus grand $s_0$ des 43 filets connus : 6,74 m/s (3222) ; le plus grand $a_{\text{req}}$ (vers 20 m) : 0,063 m/s² (1534, chaîne P3), sous $a_{\max}$ = 0,066.

## 1. Prévisions chiffrées (intervalles prédictifs à 80 % sauf mention)

| # | Quantité | Point central | Intervalle 80 % | Commentaire |
|---|---|---|---|---|
| T1 | Filets déclenchés dans le bras A″ (sur 400) | **30** | 20–43 | taux 15/200 ; Reviewer : 24–36 |
| T2 | Échecs **du filet** dans le bras A″ (vz/vh) | **14** | 7–23 | 7/15 en v3 |
| T3 | Échecs **totaux** du bras A″ | **33** | 22–46 | **≈ 18 échecs `rh` sans filet** (navigation, ≈ 5 %) s'ajoutent : je prévois que « échecs A″ tous par le filet » (Reviewer) est **faux** |
| T4 | Canal des échecs du filet A″ | ≥ 80 % avec `vz` dans `why` | — | marge $h-(s^2-v_{\text{td}}^2)/(2a_{zc})<0$ ; ≈ 1 sur 10 en `vh` seul (type 3187) |
| T5 | Échecs du bras A″ + `fbv` (sur L1) | **2** | 0–4 | P(0 échec) ≈ 0,12 |
| T6 | Canaux des échecs `fbv` | `rh` ≈ 1,5 (concordants : échouent aussi en A″) ; `vz` ≈ 0,3 ; `vh` / `pas_pose` ≈ 0,3 ; `ergols` ≈ 0,1 | — | **aucun échec `vz` si $s_0<7{,}0$ m/s au déclenchement** (lemme §2 de `LEMME_FILET.md`) |
| T7 | Ergols max du bras `fbv` | **267 kg** | 262–273 | queue : filets à grand $r_h$ au déclenchement (type 1148 : 593 m ; 1513 : 921 m) |
| T8 | P(au moins un dépassement de 274 kg) | **0,08** (0,05–0,15) | — | Reviewer : 0,2 ; condition de dépassement ≈ $t_{\text{term}}\gtrsim$ 650 s |
| T9 | P(H3 : McNemar exact unilatéral < 0,05, b ≥ 5) | **0,93** si le run est valide ; **0,88** sans condition | — | Reviewer : 0,8 ; b ≈ 13 attendu, c ≈ 0–1 |
| T10 | $\lvert v_z\rvert$ au contact, bras `fbv` | 0,3–1,05 m/s | — | ≈ 1 m/s (descente à $V_G$) sauf contact pendant le stationnaire (type 3214 : 0,32) |
| T11 | $v_h$ au contact, bras `fbv` | max ≤ 0,2 m/s | — | 9 rejeux : ≤ 0,104 |
| T12 | $t_{\text{term}}$ du bras `fbv` | médiane 440 s ; max 560–650 s | — | modèle §3.3 de `LEMME_FILET.md` |
| T13 | Contrôles L2 avec filet | 0 ou 1 (attendu 0,75) | — | invalidation : P ≤ 0,03 |

## 2. Réfutations possibles (ce qui me donnerait tort)
- Un échec `vz` du bras `fbv` avec $s_0<6{,}9$ m/s à $h_0>350$ m et $\delta\le$ 2 % : le lemme de suffisance serait faux dans le simulateur 3-DoF (erreur d'estime, couche limite, couplage horizontal).
- Plus de 2 échecs `vh` dans le bras `fbv` : l'autorité horizontale retirée pendant le freinage (jusqu'à 0) n'est pas rattrapée dans le stationnaire.
- Aucun échec `rh` sans filet dans le bras A″ : mon taux de 5 % (v3) ne se transporte pas à la table `SeedSequence(20261130)`.
