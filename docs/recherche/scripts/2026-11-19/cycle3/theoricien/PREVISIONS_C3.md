# PREVISIONS_C3 — Théoricien, cycle 3 (écrites et hachées avant 04:55 Paris, 19 nov. 2026)

Critère principal = contact réussi ET h_min > 10 m ET < 100 m du site (repère carte). « Filet » = fb38. Fourchettes = ~80 % (jugement). Écarts d'ergols appariés, médiane ou moyenne de l'IC t comme dans stats_aprime.py.

Bases [VÉRIFIÉ : fichiers lus avant écriture] :
- cycle2/ingenieur/STATS_APRIME.txt : R3 (dhat=1, 2 %, 1000–1029) 30/30, +4,03 kg [2,43 ; 5,63], h_min min 10,2 m, 2 filets, ν_max med 5,9e-9 ; R2 (A′, δ=0) +0,01 kg.
- cycle2/experimentateur/STATS_SEUIL.txt (1030–1059) : 30/26/9/0 à δ = 0/0,5/1/1,5 % ; filets 0/10/30/30 ; crashs 0/3/21/29 ; ν_max med 3e-9/2,9e-3/9,5e-2.
- A″ = dhat=1 sur les nœuds où β_j ≥ δ̂ (borne identique) ; diffère seulement aux nœuds 32–39 à 2 % (β_j < δ̂), où le plan devient honnête.

## (a) Ingénieur, graines 2000–2029, n = 30
| Cas | réussite | ergols vs réf. δ=0 (A ou A″ δ=0) | h_min med / min | ν_max med | tirages ν_max>1e-4 | filet | crash |
|---|---|---|---|---|---|---|---|
| A″, δ = 2 % | 30/30 [28–30] | +4,0 kg [+2,5 ; +5,5] | 40 m [32–48] / 14 m [8–25] | 1e-8 [1e-9 ; 1e-5] | 6 [2–12] | 1 [0–3] | 0 [0–1] |
| dhat=1, δ = 2 % | 30/30 [28–30] | +4,0 kg [+2,5 ; +5,5] | 39 m [32–48] / 12 m [8–25] | 6e-9 [1e-9 ; 1e-6] | 2 [0–5] | 2 [0–4] | 0 [0–1] |
| A″ − dhat=1 apparié, 2 % | — | +0,1 kg [−0,8 ; +1,0] | — | — | — | — | — |
| A″, δ = 0 | 30/30 [29–30] | +0,02 kg [−0,3 ; +0,4] (≤ +1 kg : oui, p ≈ 0,95) | 48 m [44–52] / 32 m [22–38] | 4e-9 | 0 [0–2] | 0 [0–1] | 0 |
| A″, δ = 0,8 % | 30/30 [29–30] | +1,6 kg [+0,8 ; +2,6] | 45 m [38–50] / 22 m [12–32] | 5e-9 | 0 [0–3] | 0 [0–2] | 0 |
- Critère de l'angle (≥ 29/30 à 2 % sans crash, ≤ +1 kg à 0) : prévu atteint, p ≈ 0,75. Risque principal : un h_min < 10 m isolé à 2 % (déjà 10,2 m en R3).
- Le seul effet visible attendu de A″ vs dhat=1 : ν > 0 affiché aux nœuds 32–38 sur quelques tirages (ce que dhat=1 cachait par saturation), sans effet sur la réussite.

## (b) Expérimentateur, A sans remède, graines 2060–2089, n = 30
| δ | réussite | site vrai | ν_max med | filet | crash | ergols vs δ=0 apparié |
|---|---|---|---|---|---|---|
| −1 % (sur-poussée) | 30/30 [28–30] | 28 [25–30] | 5e-9 [1e-9 ; 1e-6] | 0 [0–2] | 0 [0–1] | −1,5 kg [−2,8 ; −0,3] |
| 0 (réf.) | 30/30 [29–30] | 28 [25–30] | 3e-9 | 0 [0–1] | 0 | — |
| +0,8 % | 15/30 [8–22] | 14 [7–21] | 4e-2 [1e-2 ; 8e-2] | 24/30 [16–30] | 12/30 [5–20] | +1 kg [−2 ; +5] |
- Mode d'échec attendu à +0,8 % : filet au nœud 38 puis vz/vh au contact ou rh > 100 m. Enveloppe : asymétrique, la sur-poussée est bénigne (la replanification réduit la poussée, toujours faisable) ; le déficit est le côté dangereux.

## (c) Mes propres calculs (certificat P25 pour A″, ce cycle)
Fraction des sauts certifiés (test L, m_j ≤ ρ̃_j) sur les 20 graines × 10 nœuds du 17 :
- δ = 0 : identique au 17 (≈ 39 %, 0 aux nœuds 8–24).
- δ = 0,8 % : nœuds 28–36 inchangés ; nœud 38 ρ̃ ≈ 1e-4 → certification seulement si m_38 ≈ 0 : ≈ 50 % [0–100 %] à 38 ; total ≈ 34 % [28–39].
- δ = 2 % : 28 inchangé (19/20), 32 (r̃ = 0,31 %) 16/20 [10–20], 36 (r̃ = 0) 2/20 [0–8], 38 ≈ 10/20 [0–20] ; total ≈ 24 % [15–32].
- Proposition C (β₀ → β₀ + δ_prior) : coût ergols au nominal +3 kg [+1 ; +7] à δ_prior = 2 %, +1 kg [+0,3 ; +2,5] à 0,8 % ; couverture retrouvée aux nœuds 28–38 à 100 % de celle de δ = 0 si β* est simplement décalé de δ_prior.
