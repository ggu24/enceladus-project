# Score des prévisions hachées de l'Expérimentateur (PREVISIONS_PILOTE_FBV.md, sha e9f82030…, vérifié OK) — cycle 3, 23 nov. 2026
Source des valeurs observées : cycle2/ANA_FBV_sortie.txt (sha 673d1851…), strates_corrige_sortie.txt (cycle 3).

| # | Prévu | Observé | Verdict |
|---|---|---|---|
| P1 | filets 30 [20 ; 40] | 25 | dans l'intervalle (point surestimé de 5) |
| P2 | échecs 14 [8 ; 21], ≤ 1 hors filet | 12, 0 hors filet | tenu |
| P3 | fraction en échec 0,47 [0,30 ; 0,60], ≥ 80 % en $v_z$ | 12/25 = 0,48 ; 10/12 = 83 % avec $|v_z|>1{,}5$ | tenu |
| P4 | marge classe ≥ 90 % (P = 0,8) | 22/25 = 88 % (erreurs 5006, 5131, 5221) | raté de peu |
| P5 | fbv 0 ou 1 échec (P(0) = 0,6) | 0 | tenu |
| P6 | discordantes 13–14 contre 0, P(p<0,05) = 0,92 | 12 contre 0, p = 2,4e-4 | décision tenue, compte raté de 1 |
| P7 | ergols max 266 [258 ; 276] | 257,53 kg | raté (0,5 kg sous la borne basse) ; P(dépassement) = 0,15 → 0, cohérent |
| P8 | $h_{\min}$ > 10 m partout ; filet ne change pas $h_{\min}$ | min 18,7 / 32,0 m ; $h_{\min}$ identique A″/fbv sur 25/25 paires | tenu |
| P9 | contrôles identiques hors cpu, t_replan, fbtrace, fbv ; piège `fbv` | 10/10 à 0 différence ; 3 différences `/fbv/*` si non exclu | tenu (piège confirmé) |
| P10 | taux de filet D > B (≥ 0,5 pt) ; échecs fbv non concentrés | D 6,7 % vs B 6,0 % (+0,7 pt) ; 0 échec fbv | tenu au sens du haché ; **inversé** en partition disjointe (B− 8,0 % > D 6,7 %) |
| P11 | marge physique fbv > 0 pour tous (P = 0,85) | min +28,8 m, 0 négative | tenu |

Bilan : 8 tenues, 1 mitigée (P6 : décision juste, compte −1), 2 ratées de peu (P4, P7) ; P10 dépend de la définition des strates.
