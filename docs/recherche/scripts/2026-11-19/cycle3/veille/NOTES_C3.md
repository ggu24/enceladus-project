# Notes de lecture — Veille, cycle 3 (19 nov. 2026, 04:36–05:00 Paris)

Mode de lecture : les deux textes ont été lus **en entier par WebFetch**. Les sites ont refusé le curl : iris.polito.it en `connect_rejected`, doi.org en 403, J-STAGE refusé. Il n'y a donc **pas de PDF local** et pas de pdftotext. Chaque point cite la section, l'équation ou le tableau rapporté par l'extraction. Les symboles des équations sont parfois abîmés par l'extraction : je le signale à chaque fois.

Recherche : l'API arXiv (8 requêtes) n'a donné aucun papier pertinent qui ne soit pas déjà dans LITTERATURE.md. La recherche web a mené au numéro spécial SLIM d'Aerospace Technology Japan, vol. 24 (J-STAGE, accès restreint, inaccessible), puis à l'article Acta Astronautica en accès ouvert, et au dépôt IRIS de PoliTo pour Gao et al. Le grep sur LITTERATURE.md et A_TELECHARGER.md (« ueda », « gao », les deux DOI) ne trouve rien : ce sont deux papiers neufs.

---

## P1 — ueda2025slimpdg

S. Ueda, T. Ito, K. Yokota, S. Sakai, T. Ishida, Y. Miyazawa, K. Kushiki, S. Fukuda, S. Sawai (JAXA), « On-orbit operation results of the powered descent guidance algorithm for pinpoint lunar landing », *Acta Astronautica* 236 (2025) 47–61, doi:10.1016/j.actaastro.2025.06.039. Elsevier, CC BY-NC-ND, accès ouvert. Version conférence : IAC-24,C1,4,3,x86272.

- Texte intégral : https://www.sciencedirect.com/science/article/pii/S0094576525003911 (162 752 caractères, lus en deux passes : 0–100 000 puis 90 000–fin, jusqu'aux références 1–23).

**Problème et mission.** Il s'agit de l'atterrissage de précision de SLIM en janvier 2024. La descente propulsée compte 3 poussées (BST1–3) séparées par 2 croisières de 45 s, consacrées à la navigation par imagerie. Vient ensuite une descente verticale (Abstract, §2.1, Tab. 1–2).

**Méthode.**
- Guidage explicite polynomial en temps adimensionné, $t=\alpha(\tau)\tau$ (éq. 15–22) : polynômes de degré 4 et 3.
- La norme de l'accélération de commande est égale à $F/m$ (éq. 25). La poussée $F$ est celle que les propulseurs fournissent.
- Le temps final adimensionné $\tau_f$ est la solution d'un système d'équations (§3.1.2). Il n'est appelé ni « libre » ni « fixe ».
- Le guidage est calculé une seule fois, juste avant chaque poussée. Pendant la poussée, une rétroaction PD suit la trajectoire (§5.2).
- Moteurs principaux à 100 % de rapport cyclique en BST1–2 ; en BST3, 85 % en modulation d'impulsions, soit une marge de 15 % pour le contrôle de translation (§2.1, Tab. 2).

**Levier contre l'écart de poussée.** La correction $\Delta T$ de l'**heure de début de poussée** est prédite par une régression polynomiale d'ordre 3 avec interactions (éq. 36). Elle est apprise sur une base de 500 cas (Tab. 6). Ses 8 entrées sont listées au Tab. 5 :
- $\Delta A$, rapport de l'accélération de poussée à celle de la trajectoire de référence (adimensionné) ;
- $\Delta m$ ;
- les écarts de position et de vitesse.

La correction est bornée en bas à −10 s, parce qu'une correction négative raccourcit la croisière (§3.3).

**Incertitude de conception, dans le MC de vérification (Tab. 7).**
- $\sigma(\Delta A)=0{,}0167$, adimensionné, soit ≈ 1,67 % en lecture « rapport » (ma lecture : le texte ne donne pas de pourcentage).
- $\sigma(\Delta m)=3{,}333$ kg.
- La masse initiale est de 521,5 kg (Tab. 3), donc $\sigma(\Delta m)$ ≈ 0,64 % de la masse initiale (mon calcul).

**Résultats du MC.**
- Terminal BST3 : $\Delta P_\varepsilon$ de moyenne −3,47 m et d'écart-type 49,7 m ; $\Delta V_r$ de moyenne 0,027 m/s et d'écart-type 0,081 m/s (Tab. 8).
- Précision en vitesse « within 1 % », corrections $\Delta T$ « within 6 s » (§3.3).

**Résultats de vol.**
- $D-1$ (vitesse terminale réelle sur vitesse adimensionnée, moins 1) : +0,01 / +0,15 / −0,2 % sur BST1–3 (Tab. 9).
- $\Delta T$ en vol : −0,401 / −0,039 / −1,411 s (Tab. 10).
- Reconstruction sans correction : $D-1$ = **+41,8 %** en BST3 (Tab. 11). Avec correction : +0,014 / +0,149 / −0,248 % (Tab. 12).
- Sans la correction d'heure, BST3 aurait donc manqué de décélération (§3.2.1 : $D>1$ signifie une décélération insuffisante). La cause n'est pas isolée par les auteurs. Mon inférence : les états à l'allumage, avec $\Delta P_r$ = −679 m (Tab. 11).

**Ce qui manque.**
- **Aucune estimation en vol de la poussée par l'IMU** n'est décrite (2 IMU, filtres principal et de secours, §4).
- **Aucun chiffre de poussée réelle contre nominale** n'est donné (§4–5).
- **L'anomalie de tuyère à ≈ 50 m n'est pas traitée** : le papier s'arrête à la fin de BST3, à 4,7 km.
- **Pas de section « travaux futurs »** : la conclusion (§6) est générique.

**Pertinence pour δ.**
1. Chiffre de conception : $\sigma(\Delta A)$ = 1,67 %. Notre $\delta$ = 2 % vaut ≈ 1,2σ du MC de SLIM. **Ce n'est pas un cas extrême pessimiste.**
2. SLIM corrige l'écart d'accélération par le **temps**, c'est-à-dire l'heure d'allumage : c'est l'analogue de P63, qui avance la remise des gaz.
3. Les moteurs principaux de SLIM sont de classe 500 N, en modulation d'impulsions, comme ENCORE (≈ 500 N). [SUPPOSÉ : titre de Goto et al., ASTJ 24 s80, non lu]

**Catégorie.** `07 GNC systeme - hardware, autonomie, missions`.

---

## P2 — gao2026robmass

D. Gao, Y. Guo, E. Fadda, Y. Gong, C. Li, P. Brandimarte, « Robust powered descent guidance considering mass and fuel consumption uncertainties: A convex optimization approach », *Chinese Journal of Aeronautics* 39(3) (2026) 103914, doi:10.1016/j.cja.2025.103914.

- Éditeur : Elsevier, pour CSAA/BUAA. Accès ouvert, licence CC (variante non précisée sur la notice).
- PDF de l'éditeur déposé sur IRIS PoliTo : https://iris.polito.it/retrieve/handle/11583/3006559/958122 (25 p., lu jusqu'à l'annexe B et aux références 1–40).

**Problème.**
- Descente propulsée martienne en 3-DoF : sol plat, gravité constante, sans traînée (§2.1, éq. 1).
- Débit massique $\dot m=-\alpha\lVert T\rVert$ (éq. 2). L'extraction est ambiguë, avec un possible carré parasite ; la forme standard en norme est la plus probable. [SUPPOSÉ]
- Poussée bornée, $T_{\min}\le\lVert T\rVert\le T_{\max}$ (éq. 5).
- **Temps final fixe** en boucle ouverte (éq. 28, §3.1).

**Incertitudes bornées, non probabilistes (§2.2).**
- Masse initiale : $W_a\le\Delta m_{\text{wet}}\le W_b$ (éq. 7).
- Coefficient de consommation, c'est-à-dire l'Isp : $\alpha=\bar\alpha+\Delta\alpha$, $F_a\le\Delta\alpha\le F_b$ (éq. 9).
- L'écart de masse s'accumule le long de la trajectoire (éq. 10–12).
- **La poussée elle-même est supposée exacte** (§2.2.1, §3.2.1).

**Méthode.**
- Relaxation LCvx avec $\Gamma\ge\lVert T\rVert$ (éq. 14). Changement de variables $z=\ln m$, $u=T/m$ (éq. 15–16). Bornes de poussée par développement de Taylor (éq. 21–23). SOCP (Second-Order Cone Program) avec bloqueur d'ordre zéro (éq. 33–40). Itérations séquentielles (Alg. 1, éq. 41–43, convergence en Annexe A).
- Robustification au pire cas : l'écart de masse devient une erreur d'accélération équivalente $\Delta a_k$ (éq. 52), puis une boîte d'erreur de position (éq. 51, 53).
- Le cône de glissement est resserré, $c_{\text{new}}$ (éq. 61–64), et le point terminal est décalé à la verticale du site (éq. 54). L'ensemble est itéré dans l'Alg. 2, avec $\varepsilon=10^{-3}$.
- **Les bornes de poussée (éq. 35–36) ne sont pas robustifiées.**
- Boucle fermée à horizon glissant (Alg. 3, §4.4) : l'Alg. 2 est résolu de nouveau toutes les 5 s ou 2 s (§5.4).
- **En cas d'infaisabilité, le temps restant $t_m$ est allongé d'un cycle et le problème est résolu de nouveau** (Alg. 3, étapes 12–13), sans plafond indiqué.

**Chiffres.**
- Lander : $m_{\text{wet}}$ = 1 905 kg, $m_{\text{dry}}$ = 1 400 kg, $T_{\max}$ = 13 258 N, $T_{\min}$ = 4 972 N, $\alpha=5{,}09\cdot10^{-4}$ s/m, $N$ = 100 (Tab. 1, §5.1).
- Incertitudes testées : $\Delta m_{\text{wet}}=\pm20$ kg, soit **±1,05 % de la masse, donc ±1,05 % d'accélération à poussée égale** (mon calcul) ; $\Delta\alpha=\pm5$ % $\bar\alpha$ (§5.2.2–5.2.3).
- Temps de calcul : 0,03 s par SOCP, 0,09 s pour l'Alg. 1, 0,18 s pour l'Alg. 2 (CVX/SDPT3, i9), plus 2–3 s de transformation CVX (§5.2).
- Le guidage déterministe viole le cône et percute le sol sur une partie des tirages. La version robuste au pire cas (WC-RO) les tient tous (Fig. 11–22). Ces résultats sont **qualitatifs** : pas de tableau de carburant ni d'erreur.
- MC en boucle fermée : nombre de tirages non donné, aucune statistique chiffrée (Fig. 31–34).

**Ce qui bloque d'après les auteurs.**
- Pas de preuve de convergence de l'Alg. 2 : « an open challenge » (Annexe B).
- L'extension aux incertitudes de position et de vitesse est seulement argumentée (§4.3).
- Le temps restant conditionne la faisabilité (§4.4).
- Le coût de la transformation CVX (§5.2).
- Pas de section « travaux futurs » explicite.

**Pertinence pour δ.**
- Leur $\Delta a_k$ issu de $\Delta m$ est exactement un déficit d'accélération du type $\delta$, du même ordre (≈ 1 %).
- Leur remède protège les **contraintes d'état** (cône, point terminal) mais **pas l'autorité de poussée**. Leur garantie est en boucle ouverte, au pire cas sur la boîte.
- Leur repli en boucle fermée, allonger $t_m$, est un « temps final libre » heuristique sans certificat. **C'est l'espace qu'occupent A″ (borne d'autorité resserrée par $\hat\delta$) et P25 (certificat de re-résolvabilité).**

**Catégorie.** `04 Incertitude - robuste, covariance, chance constraints`.
