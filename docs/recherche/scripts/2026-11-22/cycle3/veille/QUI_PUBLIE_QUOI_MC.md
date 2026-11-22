# Qui publie quoi en validation Monte Carlo de guidage de descente (Veille, cycle 3, 22 nov., 06:00)

**Source unique : les lignes de `docs/recherche/LITTERATURE.md`.** Aucun nouveau papier n'a été ouvert ce cycle : il était 05:58 au début du cycle, pour une limite à 06:10. Chaque chiffre renvoie à la section citée dans le registre. Les lectures ne sont pas refaites cette nuit.

| Réf. (registre) | Cadre | n MC | Taux publié | Borne ou intervalle ? | Pré-enregistrement ? |
|---|---|---|---|---|---|
| orphee2023glass (NASA MSFC, AAS GN&C 2023) | HLS, de la DOI au contact, EKF IMU + DSN + TRN + NDL | 2000 | 1 échec sur 2000 (tab. 8–9) | **Règle de dimensionnement** « 99,73 % avec 10 % de risque consommateur ». Aucun intervalle n'est rapporté pour le résultat. | Non |
| hanson2010mctp (méthode) | Taille d'échantillon des MC de conception | — | — | Plans à risque consommateur de 10 % (§4.1, tab. 2) | Lecture définie à l'avance, mais pas de pré-enregistrement |
| lee2023navtech (SPLICE, ASCEND 2023) | 6-DoF, 88 paramètres dispersés | 8000 | Environ −3 % de réussite à bruit ×100 (fig. 7) | Non | Non |
| adams2025slant (SPLICE, SciTech 2025) | NDL sur MNT, pôle Sud lunaire | 1000 | Divergence du filtre avec un terrain ellipsoïdal (fig. 11–16) | Non | Non |
| jung2024rlvmpg | SCvx de lanceur réutilisable, marge de poussée | 495 | 476/495 (§V) | Non | Non |
| konstantinidis2020 (Encelade) | TRN EKF-SLAM, G-FOLD | 1000 | 94,1 % (§V.D) | Non | Non |
| green2018acp | Estimation en vol de l'efficacité moteur | 2000 | Tab. 2–5 | Non | Non |
| ridderhof2019scitech / 2021 | Covariance steering, divert de type MSL | 2000 | Ergols (tab. 2.2) | Non | Non |
| johnson2020fp2dg | Mars habité, 6-DoF | 3000 | Ergols −11,5 % | Non | Non |
| steinfeldt2008gnc | 4 lois, navigation idéale | 1000 | Ratios d'optimalité | Non | Non |
| li2025throttle | SCvx sous panne de poussée connue | 1000 | 100 / 97,7 / 67,3 % (§6.2) | Non | Non |
| lishkova2024 | Divert sous bruit de navigation | 100 | 100/100 (§VI-A) | Garantie théorique $\alpha=0{,}7$, mais pas d'intervalle sur le MC | Non |
| capolupo2026julia (Argonaut) | 6-DoF, navigation par cratères, HDA | 1000 | — (temps de calcul, §3.6) | Non | Non |
| echigo2024dare | Bennu, contraintes en probabilité | 10 000 | — | Non | Non |
| caruso2025aerospace | Pôle Sud lunaire | 100 | Précision conservée | Non | Non |
| origer2024ett | Psyché ; alternative au MC (développement de Taylor) | — | 98 % (§3) | Bornes analytiques, pas de MC | Non |
| ueda2025slimpdg (JAXA SLIM) | Retour de vol | MC (tab. 7) | — | Non | Non |
| **Nous (v3)** | CR3BP, de la NRHO au sol, EKF, δ ±2 %, IMU 100 µg | 390 + 230 | 390/390 et 230/230 ; 193/200 apparié pour A″ | **Clopper-Pearson unilatérale à 90 % : 99,41 % et 99,00 % ; McNemar exact p = 0,0078** | **Oui** (plans hachés avant tirage) |

**Lecture.** Dans le registre, les papiers de 2022–2026 publient de 100 à 10 000 tirages, avec un taux ou une erreur brute.
- Aucun ne publie d'intervalle de confiance sur un taux de succès.
- Aucun ne déclare un pré-enregistrement.
- Le seul cadre statistique explicite est une règle de dimensionnement à risque consommateur de 10 % (orphee2023glass, qui suit hanson2010mctp).
- [SUPPOSÉ] Cette règle correspond exactement à une borne unilatérale de Clopper-Pearson à 90 %. Je ne l'ai pas vérifié dans le texte d'Orphee cette nuit.

**Phrase pour le papier (EN, sans « first »).**
> *Closed-loop landing-guidance studies typically report raw success rates from 10²–10⁴ Monte Carlo runs [konstantinidis2020; lee2023navtech; jung2024rlvmpg]; NASA practice sizes campaigns with a 10 % consumer-risk rule [hanson2010mctp; orphee2023glass]. We follow that rule, report one-sided 90 % Clopper–Pearson bounds, and fixed hypotheses, seeds and stopping rules before running the campaigns.*

**Réserve.** Le registre n'est pas une revue systématique. Les retours de vol (Mars 2020 LVS, CLPS, SLIM) ne publient pas de MC de succès avec un intervalle, d'après les lignes lues [SUPPOSÉ : non revérifié cette nuit].
