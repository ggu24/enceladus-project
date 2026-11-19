# Rapport Veille ciblée — cycle 3, nuit du 19 nov. 2026

## (1) Résumé

1. **Deux papiers neufs lus en entier, tous deux en accès ouvert et de 2025–2026** : Ueda et al. 2025 (*Acta Astronautica*, retour de vol du guidage de descente de SLIM, JAXA) et Gao et al. 2026 (*Chinese J. Aeronautics*, guidage convexe robuste aux incertitudes de masse et d'Isp, à horizon glissant). Les deux ont été lus par WebFetch : curl est bloqué sur ces hôtes.
2. **SLIM dimensionne son MC avec un écart d'accélération de poussée de 1σ = 1,67 %** (Tab. 7). Notre $\delta$ = 2 % vaut donc ≈ 1,2σ d'un lander réel de la même classe de moteur (≈ 500 N). **J'appelais δ = 2 % « pessimiste » au cycle 2 : c'est trop fort. 0,8 % (Apollo 14) est un écart observé, 2 % est un écart de conception plausible.**
3. Le levier de SLIM contre cet écart est **le temps** : la correction de l'heure d'allumage est apprise par régression (éq. 36). En vol, elle a valu −0,40 / −0,04 / −1,41 s, pour une vitesse terminale à 0,2 % près (Tab. 9–10). Sans elle, la reconstruction donne +41,8 % d'erreur en BST3 (Tab. 11). Avec P63 d'Apollo, c'est le 2e exemple de vol où le temps absorbe l'écart de poussée. **Aucune estimation de la poussée par l'IMU n'est décrite, et l'anomalie de tuyère à 50 m n'est pas traitée.**
4. Gao et al. robustifient le cône de glissement et le point terminal contre ±1,05 % d'accélération (±20 kg sur 1 905 kg) et ±5 % d'Isp, mais **pas l'autorité de poussée**. En boucle fermée, ils allongent le temps restant d'un cycle à chaque infaisabilité, sans certificat. C'est exactement la case vide que remplissent A″ et P25.
5. Phrase de positionnement proposée : « Les vols récents (Apollo 14, SLIM) absorbent l'écart de poussée par la durée ; le guidage robuste convexe le traite sur les contraintes d'état [Gao 2026] ; nous l'injectons dans la borne d'autorité avec un certificat de re-résolvabilité. »

## (2) Affirmations

1. SLIM : descente propulsée en 3 poussées séparées par 2 croisières de 45 s. Le guidage polynomial en temps adimensionné est recalculé une fois avant chaque poussée, puis suivi par une rétroaction PD. [VÉRIFIÉ : Ueda 2025, §2.1, éq. 15–25, §5.2, lu par WebFetch]
2. En BST3, les moteurs principaux tournent à 85 % de rapport cyclique en modulation d'impulsions, ce qui laisse 15 % pour le contrôle de translation. C'est une réserve fixe du même esprit que $\beta$. [VÉRIFIÉ : §2.1, Tab. 2] Le rapprochement avec $\beta$ est mon interprétation. [SUPPOSÉ]
3. La correction $\Delta T$ de l'heure de début de poussée est une régression d'ordre 3 avec interactions. Elle est apprise sur 500 cas, à partir de 8 entrées, dont $\Delta A$ (rapport de l'accélération de poussée à celle de la référence) et $\Delta m$. Sa borne basse est −10 s. [VÉRIFIÉ : éq. 36, Tab. 5–6, §3.3]
4. Le MC de vérification de SLIM prend $\sigma(\Delta A)=0{,}0167$ (adimensionné) et $\sigma(\Delta m)$ = 3,333 kg pour les 3 poussées. [VÉRIFIÉ : Tab. 7] Lire $\sigma(\Delta A)$ comme 1,67 % est ma lecture du « rapport ». [SUPPOSÉ : le texte ne donne pas de pourcentage]
5. En vol, $D-1$ (vitesse terminale) vaut +0,01 / +0,15 / −0,2 %, et $\Delta T$ vaut −0,401 / −0,039 / −1,411 s. [VÉRIFIÉ : Tab. 9–10]
6. Reconstruction sans correction d'heure : $D-1$ = +41,829 % en BST3. Avec correction : −0,248 %. [VÉRIFIÉ : Tab. 11–12] Les auteurs n'isolent pas la cause. L'attribuer aux états à l'allumage ($\Delta P_r$ = −679 m) est mon inférence. [SUPPOSÉ]
7. Le papier ne décrit aucune estimation en vol de la poussée ni de l'accélération de poussée par l'IMU. Il ne donne aucun chiffre de poussée réelle contre nominale et ne traite pas l'anomalie de tuyère. [VÉRIFIÉ : réponses explicites de WebFetch sur §4–5 et la fin du texte]
8. Anomalie de SLIM d'après la présentation de presse de l'ISAS du 26/12/2024 : une tuyère est perdue à ≈ 50 m, avec une « major reduction in thrust », non chiffrée. La cause est un allumage retardé du moteur −X sous chute de pression d'alimentation (blowdown), suivi d'une combustion violente. [VÉRIFIÉ : WebFetch, diapos 12, 14] Source d'agence non revue par les pairs, sans chiffre : preuve faible.
9. Gao 2026 : temps final fixe en boucle ouverte (éq. 28) ; incertitudes bornées sur la masse initiale (éq. 7) et sur $\alpha$, c'est-à-dire l'Isp (éq. 9) ; poussée supposée exacte. [VÉRIFIÉ : §2.2, §3.1, §3.2.1]
10. Gao 2026 traduit l'écart de masse en erreur d'accélération équivalente $\Delta a_k$ (éq. 52). Il ne robustifie que le cône de glissement ($c_{\text{new}}$, éq. 61–64) et le point terminal (éq. 54) ; les bornes de poussée (éq. 35–36) restent nominales. [VÉRIFIÉ : §3.2–4.3, réponse WebFetch ciblée]
11. Gao 2026, boucle fermée (Alg. 3) : nouvelle résolution toutes les 5 s ou 2 s. En cas d'infaisabilité, le temps restant $t_m$ est allongé d'un cycle, sans plafond donné. [VÉRIFIÉ : §4.4, §5.4]
12. Gao 2026, chiffres : 1 905 kg, $T_{\max}$ = 13 258 N, $T_{\min}$ = 4 972 N, ±20 kg et ±5 % sur $\alpha$, 0,03 s par SOCP et 0,18 s pour l'Alg. 2. Les résultats sont qualitatifs (figures) ; le nombre de tirages du MC n'est pas donné. [VÉRIFIÉ : Tab. 1, §5.1–5.4]
13. Limites déclarées par Gao : pas de preuve de convergence de l'Alg. 2 (« an open challenge », Annexe B) ; extension aux incertitudes de position et de vitesse non testée (§4.3). [VÉRIFIÉ]
14. La forme exacte de l'éq. 2 de Gao ($\lVert T\rVert$ ou $\lVert T\rVert^2$) est illisible dans l'extraction. [SUPPOSÉ : forme standard en norme]
15. Les moteurs principaux de SLIM sont de classe 500 N et pulsés. [SUPPOSÉ : d'après le titre de Goto et al., ASTJ 24 s80, non lu]

## (3) Résultats

| Papier | Chiffre utilisable | Pertinence Encelade |
|---|---|---|
| ueda2025slimpdg | $\sigma(\Delta A)$ = 1,67 % (conception) ; réserve fixe de 15 % en BST3 ; $\Delta T$ en vol ≤ 1,41 s ; $D-1$ ≤ 0,2 % | **5/5** : retour de vol récent, lander à moteurs de 500 N, levier temporel chiffré |
| gao2026robmass | ±1,05 % d'accélération et ±5 % d'Isp ; bornes de poussée non robustifiées ; repli par allongement de $t_m$ | **4/5** : antériorité directe, à citer comme ce que nous ne faisons pas |

**Ce que cela change.**
- **Dimensionnement de δ.** Je propose d'écrire : « 0,8 % : écart de vol observé sur le DPS d'Apollo 14 [avvenire1972] ; 1,67 % (1σ) : écart d'accélération de poussée de conception de SLIM [ueda2025, Tab. 7] ; δ = 2 % ≈ 1,2σ SLIM ». Le confirmatoire à 2 % reste le bon niveau principal. 0,8 % devient le « niveau vol » et −1 % la sur-poussée, comme dans l'angle (b) de l'Expérimentateur.
- **Alternative temps final libre.** Deux précédents de vol (P63, SLIM) absorbent l'écart par la durée, sans certificat. Le Gao 2026 fait de même en allongeant $t_m$. A″ garde $t_b$ fixe : il faut dire pourquoi. Notre $t_b$ est imposé par la chaîne orbite → sol, et P25 est démontré à TOF fixe. Le temps libre est mentionné comme extension.
- **Réserve fixe.** Les 15 % de SLIM sont du même ordre que β* au premier nœud (à vérifier dans bstar.json). Ce point est à citer pour justifier l'ordre de grandeur de $\beta$.

## (4) Ce qui n'a pas marché

- **Aucun PDF local.** iris.polito.it est refusé par le proxy (`connect_rejected`), doi.org renvoie 403, et J-STAGE est refusé par WebFetch (délai de permission). Semantic Scholar et OpenAlex sont refusés par le proxy. Les lectures sont donc des extractions WebFetch : symboles parfois abîmés, figures non vues.
- **Aucun retour de vol ouvert chiffrant la poussée réelle trouvé** pour SLIM (nozzle), IM-1/IM-2, Blue Ghost, Chang'e ou Chandrayaan-3. Les papiers les plus probables sont Goto et al. (propulsion de SLIM) et Ito et al. (GNC de SLIM), ASTJ 24 (2025), en accès restreint J-STAGE.
- L'API arXiv ne contient pas de papier LCvx/SCvx à temps final libre sous incertitude de poussée qui ne soit pas déjà au registre (kamath2025, calkins2022robust, ridderhof…).

## (5) Livrables

- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/veille/NOTES_C3.md
- /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/veille/RAPPORT.md

## (6) Papiers inaccessibles

- Goto, Michigami, Kawano, Furukawa, Sawai et al., « The Development and Operation of Propulsion System for SLIM », *Aerospace Technology Japan* 24 (2025) s80–s90, doi:10.2322/astj.24.s80. J-STAGE en accès restreint ; WebFetch refusé. [SUPPOSÉ : titre et résumé de la table des matières seulement] C'est le plus probable pour le chiffre de perte de poussée de la tuyère.
- Ito, Ueda, Yokota, Sakai, Hira… et al., « Development and Flight Results of GNC for the SLIM Pinpoint Moon Landing », *ASTJ* 24 (2025) s103–s112, doi:10.2322/astj.24.s103. Même statut.

## Lignes proposées pour LITTERATURE.md et A_TELECHARGER.md

**LITTERATURE.md (registre)**

| Clé | Papier (auteurs, titre, venue) | Année | Lien ou DOI | Catégorie | Problème attaqué | Ce qui bloque encore | Accès | PDF sur le Mac | Ajouté le |
|---|---|---|---|---|---|---|---|---|---|
| ueda2025slimpdg | S. Ueda, T. Ito, K. Yokota, S. Sakai, T. Ishida, Y. Miyazawa, K. Kushiki, S. Fukuda, S. Sawai (JAXA), « On-orbit operation results of the powered descent guidance algorithm for pinpoint lunar landing », Acta Astronautica 236:47–61 (version IAC-24,C1,4,3) | 2025 | https://www.sciencedirect.com/science/article/pii/S0094576525003911 (doi:10.1016/j.actaastro.2025.06.039, CC BY-NC-ND) | `07 GNC systeme - hardware, autonomie, missions` | Retour de vol de SLIM : guidage polynomial en temps adimensionné recalculé avant chacune des 3 poussées (éq. 15–25) ; heure d'allumage corrigée par régression sur $\Delta A$, $\Delta m$, états (éq. 36, Tab. 5) ; MC avec $\sigma(\Delta A)$ = 1,67 % (Tab. 7) ; en vol, $\Delta T$ ≤ 1,41 s et $D-1$ ≤ 0,2 % (Tab. 9–10), +41,8 % sans correction (Tab. 11) | Pas d'estimation IMU de la poussée ni de poussée réelle chiffrée ; anomalie de tuyère à 50 m hors du papier ; conclusion générique (§6) | intégral (WebFetch HTML, figures non vues) | à télécharger | 2026-11-19 |
| gao2026robmass | D. Gao, Y. Guo, E. Fadda, Y. Gong, C. Li, P. Brandimarte, « Robust powered descent guidance considering mass and fuel consumption uncertainties: A convex optimization approach », Chinese Journal of Aeronautics 39(3):103914 | 2026 | https://iris.polito.it/retrieve/handle/11583/3006559/958122 (doi:10.1016/j.cja.2025.103914, CC) | `04 Incertitude - robuste, covariance, chance constraints` | LCvx/SCP martien robuste au pire cas aux incertitudes de masse (±20 kg sur 1 905 kg, soit ±1,05 % d'accélération) et d'Isp (±5 %) : $\Delta a_k$ (éq. 52) resserre le cône de glissement et le point terminal (éq. 54, 61–64) ; horizon glissant de 5 s ou 2 s, $t_m$ allongé si infaisable (Alg. 3) | Bornes de poussée non robustifiées ; temps final fixe ; pas de preuve de convergence de l'Alg. 2 (Annexe B) ; résultats qualitatifs, MC sans statistique | intégral (WebFetch PDF, symboles abîmés) | à télécharger | 2026-11-19 |

**A_TELECHARGER.md (en attente)**

| Clé | Papier | Catégorie (dossier exact) | Nom de fichier | Type | Lien | Ajouté le |
|---|---|---|---|---|---|---|
| ueda2025slimpdg | Ueda et al. 2025, résultats en vol du guidage de descente propulsée de SLIM (Acta Astronautica, OA) | `07 GNC systeme - hardware, autonomie, missions` | `2025_Ueda_SLIM-powered-descent-guidance-flight-results.pdf` | elsevier | https://www.sciencedirect.com/science/article/pii/S0094576525003911 | 2026-11-19 |
| gao2026robmass | Gao et al. 2026, guidage convexe robuste aux incertitudes de masse et de consommation (CJA, OA) | `04 Incertitude - robuste, covariance, chance constraints` | `2026_Gao_robust-PDG-mass-fuel-uncertainty.pdf` | ouvert | https://iris.polito.it/retrieve/handle/11583/3006559/958122 | 2026-11-19 |
| goto2025slimprop | Goto et al. 2025, propulsion de SLIM (ASTJ 24 s80), non lu | `07 GNC systeme - hardware, autonomie, missions` | `2025_Goto_SLIM-propulsion-system.pdf` | payant | https://doi.org/10.2322/astj.24.s80 | 2026-11-19 |

## (7) Questions pour Aug

1. Acceptes-tu de remplacer « δ = 2 % est un cas extrême pessimiste » par « δ = 2 % ≈ 1,2σ de l'écart d'accélération de conception de SLIM (1,67 %) ; écart observé sur Apollo 14 : 0,8 % » ?
2. Peux-tu récupérer, via l'ISAE ou J-STAGE, Goto et al. et Ito et al. (*ASTJ* 24, numéro spécial SLIM) ? C'est là que la perte de poussée de la tuyère doit être chiffrée.
3. Faut-il une phrase « temps final libre » dans le papier ? SLIM, Apollo et Gao absorbent tous l'écart par la durée ; nous ne le faisons pas, faute de certificat P25 à TOF libre.
