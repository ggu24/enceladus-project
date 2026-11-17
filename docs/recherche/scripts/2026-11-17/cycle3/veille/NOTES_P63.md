# NOTES_P63 — guidage de descente d'Apollo (Klumpp 1971) pour coder une loi classique loyale

Veille, cycle 3, 17 nov. 2026, écrit à 05:00 (Paris).

## Source et statut de lecture

- A. R. Klumpp, « Apollo Lunar Descent Guidance », MIT Charles Stark Draper Laboratory, rapport R-695, juin 1971 ; reprint Automatica 10(2):133–146, 1974 (doi:10.1016/0005-1098(74)90019-3).
- Version ouverte légale : archive de l'Apollo Lunar Surface Journal sur le site de la NASA, https://www.nasa.gov/wp-content/uploads/static/history/alsj/ApolloDescentGuidnce.pdf (aussi https://www.ibiblio.org/apollo/Documents/Apollo%20Lunar%20Descent%20Guidance.pdf). Notice NTRS : https://ntrs.nasa.gov/citations/19740044219 (notice sans PDF).
- **Attention, erreur dans le registre** : LITTERATURE.md ligne 111 (`klumpp1971`) pointe vers NTRS 19740004402, qui est en fait Brand, Brown & Higgins, « Unified Powered Flight Guidance » (Draper, juin 1973, navette) [VÉRIFIÉ : PDF téléchargé et pdftotext, page de titre, 69 p.]. Le bon lien est celui ci-dessus.
- Mode de lecture : `curl` refusé par le proxy (403 sur nasa.gov, ibiblio.org, webarchive.library.unt.edu). Lu par WebFetch en 5 passes couvrant tout le texte extrait (0–118 788 caractères, dont la passe offset 100 000 sur l'annexe de ciblage, Fig. 21–22). WebFetch rend un **résumé par un petit modèle**, sur un texte OCR où beaucoup d'équations sont abîmées. Les formules (7) et (12) ci-dessous sont des citations OCR **et** je les ai rederivées à la main (§2). Les autres chiffres sont [VÉRIFIÉ : WebFetch, section citée] mais non relus sur la page imprimée. Statut honnête : **lu en entier = partiel** (texte entier parcouru, pas page par page).

## 1. Phases et chiffres nominaux (Fig. 2, « Descent Phases »)

| Phase | Début | Durée | Cible |
|---|---|---|---|
| P63 freinage | allumage à ~492 km de portée oblique, ~15 km d'altitude, 11 min 31,3 s avant le contact, 16,2° d'angle central | ~514 s [OCR incertain] | point cible ~−541 m d'altitude (sous la surface, car cible « projetée » ~60 s en avant), 4 416 m de portée ; fin de P63 vers 7 800 m de portée oblique (Abstract) |
| P64 approche (« high gate ») | ~2,2 km d'altitude, 7,5 km de portée, $\dot h \approx -44$ m/s, 129 m/s vers l'avant | ~146 s | ~29 m d'altitude, 4,8 m de portée |
| P66 descente terminale | auto à ~30 m d'altitude, 11 m de portée (ou manuel en P64) | — | vitesse seule, pas de position |

- Ergols du freinage : « total propellant consumption of over 6 600 kg » ; guidage + ciblage d'Apollo « within 16 kg of an optimal trajectory satisfying the same throttling constraint » (Braking-phase Targeting Objectives, d'après Yang, réf. 8). **C'est le seul chiffre de sous-optimalité du papier : ~0,24 % au freinage, mais par rapport à un optimum soumis à la même contrainte de manette, pas à l'optimum libre.**
- Moteur DPS (Throttle Routine, Fig. 18) : poussée nominale 46 706 N ; butée mécanique ~93 % ; zone permise 11–65 % ; zone interdite 65–93 % (cavitation, rapport de mélange) ; impulsions de ~12,5 N, ~40 000 N/s ; constante de temps 0,08 s. Isp et débit non donnés.

## 2. Loi de guidage P63/P64 (« Guidance Equation Derivation », p. 13–18 ; Fig. 6 p. 23)

Repère de guidage (p. 9, 27) : $X_G$ vertical, $Z_G$ vers l'avant dans le plan LM–site (portée), $Y_G$ latéral ; re-dressé sur le site à chaque passe.

Temps rapporté à la cible $T < 0$ (le point cible est à $T = 0$). Trajectoire de référence = quartique (Eq. 1) :
$$R_{\mathrm{ref}}(T) = R_{TG} + V_{TG}T + A_{TG}\tfrac{T^2}{2} + J_{TG}\tfrac{T^3}{6} + S_{TG}\tfrac{T^4}{24},$$
cibles $R_{TG}, V_{TG}, A_{TG}, J_{TG}, S_{TG}$ (position, vitesse, accélération, jerk, snap) chargées dans le LGC.

Loi implicite (Eq. 3) : $A_{CG} = A_{\mathrm{ref}} + K_V(V_{\mathrm{ref}}-V_G)/T + K_R(R_{\mathrm{ref}}-R_G)/T^2$ [forme SUPPOSÉE : équation illisible à l'OCR, le texte dit « $K_V$, $K_R$ gains sans dimension », période et amortissement réglés par Eq. 5–6].

**Loi explicite utilisée en vol (Eq. 7)**, accélération totale commandée (gravité comprise) :
$$A_{CG} = \frac{12\,(R_{TG}-R_G)}{T^2} + \frac{6\,(V_{TG}+V_G)}{T} + A_{TG}.$$
[VÉRIFIÉ : citation OCR « ACG = 12(RTG − RG)/T² + 6(VTG + VG)/T + ATG (7) » **et** dérivation à la main : on prend la quartique qui passe par $(R_G, V_G)$ à $T$ et par $(R_{TG}, V_{TG}, A_{TG})$ à 0, $J$ et $S$ libres ; avec $p = R_G - R_{TG} - V_{TG}T - A_{TG}T^2/2$ et $q = V_G - V_{TG} - A_{TG}T$, on obtient $JT^3 = 24p - 6qT$, $ST^4 = 24qT - 72p$, et $A(T) - A_{TG} = (6qT - 12p)/T^2$, ce qui donne exactement (7).] Signes : $T<0$, donc $6(V_{TG}+V_G)/T$ freine.

Poussée commandée : $\mathbf F_c = m\,(A_{CG} - \mathbf g)$ ; la **direction** de $\mathbf F_c$ va à l'autopilote ; son **module** (GTC, « guidance thrust command ») va à la routine de manette (§4). À poussée maximale, la direction reste celle de la loi (Fig. 6, Throttle Routine).

Correction du retard (Eq. 8–11) : $T_P = T + \mathrm{LEADTIME}$, LEADTIME ≈ 2,2 s ; Eq. (10) $A_{CG} = A_{TG} + J_{TG}\,T_P + S_{TG}T_P^2/2$ pour la référence ; Eq. (11) = Eq. (7) à coefficients corrigés, qui tend vers (7) quand $|T|\gg$ LEADTIME. **Inutile pour nous** si la simulation n'a pas de retard.

## 3. Choix du t_go : la cubique en jerk (Eq. 12, p. 18 ; Fig. 6)

$T$ est la racine de
$$J_{TGZ}\,T^3 + 6A_{TGZ}\,T^2 + (18V_{TGZ} + 6V_{GZ})\,T + 24\,(R_{TGZ} - R_{GZ}) = 0,$$
c'est-à-dire : on impose que **le jerk en portée ($Z$) de la quartique d'arrivée égale le jerk cible $J_{TGZ}$** (snap libre). [VÉRIFIÉ : citation OCR et Fig. 6 « JTGZ T³ + 6 ATGZ T² + (18 VTGZ + 6 VGZ) T + 24 (RTGZ − RGZ) » ; rederivé : avec les notations du §2, $J_{TG}T^3 = 24p - 6qT$, d'où la cubique.]

- Résolution : Newton à partir de l'estimée précédente (avancée du pas de guidage), arrêt quand $|\Delta T| < |T|/128$ (Fig. 6).
- Critère alternatif non volé (trop tard pour le logiciel) : quartique annulant l'erreur de position en portée, $S_{TGZ}T^4/24 + J_{TGZ}T^3/6 + A_{TGZ}T^2/2 + V_{TGZ}T + R_{TGZ} - R_{GZ} = 0$ (p. 18).
- **Point clé pour la loyauté** : ce n'est PAS « t_go tel que module demandé = poussée disponible ». Le t_go vient de la cible de jerk, et c'est le **ciblage hors ligne** (§5) qui règle $J_{TGZ}$ et la portée initiale pour que, sur le nominal, le module demandé reste au-dessus de la poussée max (saturé) puis redescende à 57 % deux minutes avant la fin.

## 4. Poussée tenue au maximum puis réduite (Throttle Routine ; Fig. 5, 17, 18, 20)

- « provide maximum thrust until the GTC falls below 57 % » : tant que le module demandé est au-dessus, le DPS reste à la butée (~93 %), la loi ne pilote que la direction.
- « When the resulting thrust would lie below or above the permitted-thrust region, THROT causes minimum or maximum thrust » ; hystérésis 57–65 % pour ne pas osciller entre la butée et la zone permise.
- « When throttle control is recovered, generation of a quartic is begun » : l'instant de reprise de la manette (« throttle control recovery », Fig. 20) est **la marge de temps** que le ciblage ajuste.
- Objectif : « a constant thrust level of about 57 % of rated thrust » pendant les ~2 dernières minutes de P63 ; « The targeting program achieves the two minute duration of constant thrust by adjusting the initial range. »
- Début : allumage au minimum de poussée, poussée et attitude constantes **26 s** (trim du vecteur poussée), ullage RCS 7,5 s avant (P63 Ignition Algorithm) ; puis montée à la butée.

## 5. Ciblage hors ligne du freinage (annexe, Fig. 22, Eq. 22.1–22.18) — lu par WebFetch offset 100 000

10 conditions : 7 en forme fermée (dont 3 dépendant d'une masse finale estimée), 3 itérées par simulation.
- Position et vitesse finales de P63 = état initial de P64 (Eq. 22.1).
- Direction de poussée finale à partir d'un tangage final « typically around 60° », choisi par essais pour minimiser les ergols (Eq. 22.2).
- Accélération finale à partir de la poussée finale (57 %), de la masse finale estimée et de la gravité (Eq. 22.3) ; débit final (Eq. 22.4).
- **Jerk final $Z$** fixé pour que la dérivée de la poussée soit nulle au terminus, « essentially $K\,F\,\dot m/M^2$ » avec un coefficient $K_J$ « typically 1.2 » qui tient compte de la composante $X_G$ de la poussée (Eq. 22.5) ; jerk $X$ et snap mis à 0 à la 1re itération (Eq. 22.6). [Physique : à poussée constante $F$, $\frac{d}{dt}(F/m) = F\dot m/m^2$ avec $\dot m$ le débit massique positif.]
- Boucle : cibles par matrice de transition 5×5 de la quartique (Eq. 22.7) → simulation → correction de la portée initiale pour caler l'instant de reprise de la manette (Eq. 22.8) → jerk/snap obtenus (Eq. 22.9 ; accord sur $J_Z$ « typiquement à sept décimales ») → masse finale corrigée par l'équation de Tsiolkovski (Eq. 22.11) → acc./jerk/snap corrigés (22.12–22.14) → tests sur $J_X$, $S_X$, $S_Z$ et sur l'instant de reprise (22.15–22.17) → entrées de l'algorithme d'allumage (22.18).
- P64 : cibles en forme fermée (Fig. 21, Eq. 21.1–21.7), trajectoire plane, terminus compatible avec P66 (pas de transitoire de tangage).

## 6. Algorithme d'allumage (Fig. 11, Eq. 11.x)

Calculé ~10 min avant ; simule la phase de 26 s à poussée min. puis appelle le guidage comme sous-programme ; « adjust GUIDTIME to correct the $Z_G$ component of position at GUIDTIME » (annule l'erreur en portée au début du guidage actif) ; correction de vitesse itérée 3 fois ; boucle externe sur l'instant d'allumage (Eq. 11.11–11.12) ; dispersions typiques ~2 s sur la durée de manette, transitoires ~2 mrad.

## 7. Recette « P63 loyale » pour notre chaîne (proposition, [SUPPOSÉ] à valider par l'Ingénieur)

Notations du repo ; nouveaux symboles signalés par (*).

1. Repère de guidage centré sur le site (carte) : $X_G$ = verticale locale, $Z_G$ = portée horizontale vers le site, $Y_G$ = latéral.
2. À chaque pas : résoudre la cubique (Eq. 12) en $T$ (*) par Newton, départ = $T$ précédent + pas, arrêt $|\Delta T| < |T|/128$ ; calculer $A_{CG}$ par (7) ; $\mathbf F_c = m(A_{CG} - \mathbf g_{\mathrm{CR3BP}})$ (gravité locale du modèle de guidage, Encelade + Saturne si présent dans le modèle de bord).
3. Manette : si $\|\mathbf F_c\| \ge F_{\mathrm{sat}}$ (*) avec $F_{\mathrm{sat}} = (1-\beta)\,\bar F$ (**même réserve $\beta$ que le convexe**, ici $\beta = 0{,}02995$ ou le profil $\beta^\star$), poussée $= F_{\mathrm{sat}}$ dans la direction de $\mathbf F_c$ ; sinon, poussée $= \|\mathbf F_c\|$ bornée par $[F_{\min}, F_{\mathrm{sat}}]$ ; hystérésis optionnelle (Apollo : 57–65 % ; pour nous sans zone interdite, on peut s'en passer ou garder une bande de quelques %).
4. Cibles : une cible de freinage « projetée » sous la porte molle (30 m / 0,5 m/s) comme Apollo vise ~60 s au-delà du high gate ; jerk cible $J_{TGZ}$ par la condition « dérivée de poussée nulle au terminus » ($\approx K_J F_{\mathrm{fin}}\dot m/m_{\mathrm{fin}}^2$, $K_J \approx 1{,}2$ comme point de départ) ; tangage final et $F_{\mathrm{fin}}$ (*) (Apollo : 57 % pendant 2 min) = **réglages pré-déclarés**, fixés par itération sur le nominal + graines d'exploration seulement (procédure Fig. 22 : simulation → correction de la portée initiale / de l'allumage).
5. Allumage : tir 1-D sur l'instant d'allumage pour annuler l'erreur en portée au début du guidage (Fig. 11), à refaire à bord à partir de l'état estimé (EKF), comme le convexe.
6. Phase terminale : sous la porte, la même logique « atterrir où l'on est » que le convexe (Apollo : P66 en vitesse seule, inclinaison ≤ 20°, ROD à constante de temps 1,5 s, Fig. 12–13).
7. Chiffre à surveiller : Apollo est à 16 kg (0,24 %) de l'optimum **sous la même contrainte de manette** ; l'écart à l'optimum libre n'est pas donné. Le critère du cycle (+5 à +25 % d'ergols) est donc plausible mais **non sourcé par Klumpp** ; la marge de la loi vient surtout de la durée à 57 % (2 min de vol à poussée réduite = pertes de gravité volontaires pour garder de l'autorité de manette).

### 7 bis. Variante à poussée strictement fixe (PEG de descente, Mahajan & Condon 2025, lu en entier)

Si l'on veut une loi « poussée fixe, direction seule commandée » sans le ciblage itératif d'Apollo, le PEG de descente donne une règle de t_go cohérente avec la poussée réellement disponible (AAS 25-844, NTRS 20250011251, Eq. 92) :
$$t_{go} = \frac{m\,c}{T}\left(1 - e^{-\|v_{go}\|/c}\right),$$
avec $T = (1-\beta)\bar F$ (poussée fixe après réserve), $c = I_{sp} g_0$, $v_{go}$ vitesse à gagner (Eq. 61) ; direction par loi tangente linéaire (Eq. 70–73) ; portée tenue par **modulation de la poussée** (Eq. 89–97 : $\Delta T = \frac{-T^2}{mc(1-e^{-v_{go}/c})}\frac{R}{V_h}\Delta\theta$) ou par correcteur couplé $(\Delta v_{go}, \Delta T)$ (Eq. 98–106) ; allumage par $\mathrm{TIG}_{new} = \mathrm{TIG}_{old} + \beta_{arc}/\dot\beta_{arc}$ (Eq. 85–88 ; leur $\beta$ est l'erreur d'arc, à ne pas confondre avec notre réserve $\beta$). Sur leur cas lunaire (Fig. 6–7) : erreurs finales −7,8 m, −0,71 m/s, −0,08° de pente, poussée ~1,65→1,68×10⁵ N sur ~7,5 min. **Pas de chiffre d'ergols ni de comparaison à l'optimum.** Pour nous : la modulation de portée consomme la réserve ; une version loyale garde $T \le (1-\beta)\bar F$ et ne module que vers le bas.

## 8. Limites (pour le papier)

- Loi sans optimalité ni garantie : tout repose sur un ciblage hors ligne itéré sur un nominal ; robustesse par marges de temps (reprise de manette), pas par contrainte.
- Repère plan, gravité lunaire quasi uniforme ; pour Encelade, la gravité de Saturne (marée) et la rotation entrent dans $\mathbf g$ et peuvent décaler la cible : à traiter dans $\mathbf g$ du modèle de bord.
- Le texte OCR ne donne pas les valeurs numériques des vecteurs cibles de P63, ni Isp/débit, ni budget de Δv par phase.
