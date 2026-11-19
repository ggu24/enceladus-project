# PREVISIONS_C2 — prévisions chiffrées du Théoricien, cycle 2 (écrites et hachées avant 04:00, 19 nov. 2026)

Critère principal = contact réussi ET h_min > 10 m ET < 100 m du site (repère de la carte). « Filet » = déclenchement de fb38. Intervalles = fourchette à ~80 % (jugement).

Bases :
- [VÉRIFIÉ : STATS_VERT.txt du cycle 1, graines 1000–1029] ν_max à δ = 2 % : médiane 0,401 ; à 3 % : 0,724. Pente ≈ 0,32 par %, ν_max s'annule par extrapolation linéaire vers δ ≈ 0,76 %.
- Borne nécessaire en budget de Δv : δ_max ≈ 0,6 % (CRITIQUE du cycle 1). Le jeu précoce du plan (ν = 0 jusqu'au nœud 12 même à 2 %) la relâche un peu.
- Contrôle `dhat` (commande compensée seule) sur 1000–1004 : 4/5 réussis, +1,9 à +4,0 kg (hors graine 1000), h_min abaissé (13 m et 22 m).
- DIM_DHAT.md : σ_ε ≈ 8·10⁻⁴, déficit transitoire 0,15–0,31 m/s.

## (a) Expérimentateur — sans remède, graines 1030–1059 (n = 30 par cas)

Hypothèse : comportement en seuil, avec un seuil de 50 % de réussite à **δ ≈ 0,75 %** (fourchette 0,55–1,0 %). Le seuil est donc localisé dans [0,5 ; 1 %].

| δ | réussite (principal) | ν_max médiane [fourchette des médianes] | filet fb38 | crash |
|---|---|---|---|---|
| 0 | 30/30 [28–30] | ~1e-8 [1e-9 ; 1e-6] ; max ≤ 5e-3 | 0/30 | 0 |
| 0,5 % | 27/30 [22–30] | 3e-3 [1e-8 ; 3e-2] | 1/30 [0–4] | 0 [0–1] |
| 1 % | 4/30 [0–12] | 0,08 [0,03 ; 0,15] | 15/30 [5–30] | 5/30 [0–15] |
| 1,5 % | 0/30 [0–2] | 0,24 [0,17 ; 0,30] | 30/30 [25–30] | 25/30 [15–30] |

- Mode d'échec attendu à 1 % : surtout rh > 100 m (erreur de porte ~250–400 m, sans crash).
- Mode d'échec attendu à 1,5 % : surtout vz/vh (crash au contact après le filet, comme à 2 %).
- Ergols : décroissants avec δ, de −2 à −7 kg à 1,5 % (le moteur n'achève pas le freinage).

## (b) Ingénieur — A′ (δ̂ dans la borne de planification (1−β_j)(1−δ̂)T_max + commande compensée u/(1−δ̂) + garde-fou), graines 1000–1029

| Cas | réussite | ergols, écart apparié contre la même config. sans δ̂ (médiane [fourchette]) | h_min médiane / min | ν_max médiane | filet |
|---|---|---|---|---|---|
| δ = 2 % | **29/30 [26–30]** | +3,5 kg [+2 ; +5] contre la réf. δ = 0 (VERT_iv) | 44 m [38–50] / 18 m [8–30] | ≤ 1e-6 (max ≤ 2e-2) | 0/30 [0–2] |
| δ = 0 | **30/30 [28–30]** | **+0,1 kg [−0,4 ; +0,8]** (≤ +1 kg) | 47 m [44–51] / 30 m [20–35] | ~1e-8 | 0/30 |

- Le critère de l'angle (≥ 25/30 à 2 %, coût ≤ +1 kg à 0) est prévu **atteint**, avec une probabilité subjective de ≈ 0,8.
- Risque principal : un h_min < 10 m isolé à 2 %. Le contrôle compensé seul avait donné h_min de 13 m ; la borne (1−δ̂) devrait le relever, mais ce n'est pas certain.
- Si A′ est exécuté avec δ̂ borné à [0 ; 0,2] au lieu de bornes symétriques : à δ = 0, E[δ̂] ≈ +2·10⁻⁴ et le coût est inchangé à 0,1 kg près.
