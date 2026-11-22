# Plan du papier IAC 2027 (Reviewer, 22 nov. 2026, cycle 2, 03:38 Paris)

**Titre provisoire** : *Sequential convex guidance from libration-point orbits to Enceladus' south pole, with navigation in the loop and thrust-deficit compensation*. Le titre ne change pas, quelle que soit l'issue du v3 (règle 7 du gabarit).

**Format** : ≈ 10 pages IAC, 8 figures (F1–F8 de `cycle1/experimentateur/PLAN_FIGURES.md`).

**Légende de l'état** : **A** = acquis ; **V3** = attend le confirmatoire v3 (gabarit `cycle1/reviewer/GABARIT_RESULTATS_v3.md`) ; **M** = manquant. Chemins relatifs à `docs/recherche/`, sauf mention contraire.

**Sigles** : CR3BP (problème restreint à trois corps), SCvx (convexification successive), EKF (filtre de Kalman étendu), TRN (navigation relative au terrain), MC (Monte Carlo), T/W (rapport poussée/poids).

| § | Section (pages) | Message | Chiffres et figures | Source | État |
|---|---|---|---|---|---|
| 1 | Introduction (1) | Atterrir au pôle Sud d'Encelade depuis une orbite de libration ; la difficulté est l'interface entre estimation et guidage à faible marge d'autorité. Contributions : la chaîne, deux campagnes MC pré-enregistrées, et le mécanisme « réserve consommée par un paramètre estimé ». | — | `LITTERATURE.md` ; énoncé de nouveauté v2 (ROADMAP « Antériorité ») | **M** : énoncé face à Açıkmeşe et al. 2011 (Q72, non lu), Carson 2008, Ridderhof 2021, Gao 2026, li2025throttle (contraste « panne connue »), quan2025prisoft |
| 2 | Mission et dynamique (1) | CR3BP Saturne–Encelade, orbites de Boone NRHO L2 et halo P3 ; lander ≈ 3 t, 500 N, Isp 370 s, T/W 1,47 (bas par rapport aux landers publiés : 1,8–3,3) | **F1** (L2 + P3, phases) ; ΔV et ergols nominaux | `docs/maree-saturne-modele-dynamique.md` ; `cycle1/experimentateur/TW_ENCORE.md` | **A** pour le texte ; F1 partielle |
| 3 | Chaîne de guidage (1,5) | SCvx de freinage à horizon fixe, replanifications RTI (une itération par replanification), réserve β\*, garde-fou sur la relaxation, phase terminale, filet du nœud 38 | **F2** (schéma) ; garde-fou : 2 plans refusés sur 660 | ROADMAP (lignes « Garde-fou », « Poussée minimale ») ; `scripts/2026-11-19/cycle1/ingenieur/garde.diff` | **A** ; F2 **M** (dessin) |
| 4 | Navigation (1) | EKF à 12 états (biais de carte), TRN active sous 30 km, altimètre ; modèle de biais d'IMU fixe dans le repère de navigation, dit « plateforme stabilisée » | NEES ; voie verticale en annexe **S1** | ROADMAP (lignes « Voie verticale », « Classe d'IMU », « Biais lié au véhicule ») | **A** |
| 5 | Déficit de poussée et compensation (1) | Sans remède, seuil de 0,55–0,7 % ; A″ = borne $\min(1-\beta_j,1-\hat\delta)T_{\max}$ + RLS ; ablation : la borne donne +9,6 m de $h_{\min}$ ; A‴ = A″ + `nurel` | **F5** ; ablation | `cycle1/experimentateur/CHIFFRES_CLES.md` l. 29, 50 ; ROADMAP (« Ablation de A″ ») | **A** |
| 6 | Re-résolvabilité avec réserve (P25) (1) | Test suffisant par replanification : 97,5 / 94,5 / 72,7 % des sauts aux nœuds 28–38 ; rien de certifié avant le nœud 28 ; sous `nurel`, la condition (C) est nécessaire | Tableau de couverture ; proposition N (NL) en perspective | `cycle1/theoricien/P25_SECTION_v1.md` ; ROADMAP (« Certificat P25 ») | **A** pour le texte, avec les phrases ⟨CONF⟩ à aligner sur le gabarit ; NL en perspective seulement |
| 7 | Méthodologie MC pré-enregistrée (0,5) | Plans hachés avant tirage, graines réservées, borne CP unilatérale à 90 %, futilité, $H_{\text{stop}}$, recalcul indépendant, rejeu du défaut | Tableau des campagnes | `scripts/2026-11-21/cycle4/reviewer/PLAN_CONFIRMATOIRE_A3P_v3.md` ; `scripts/2026-11-22/confirmatoire/AMENDEMENT_v3_LANCEMENT.md` ; `cycle1/reviewer/AUDIT_PREREG_v3.md` | **A** |
| 8.1 | Configuration A à poussée nominale (0,5) | L2 350/350 (borne 99,34 %), P3 230/230 | **F3**, titre à corriger | `cycle1/experimentateur/CHIFFRES_CLES.md` l. 24 ; `fig_confirmatoire_350.png` | **A** ; titre de F3 à corriger |
| 8.2 | Loi classique de Klumpp (0,3) | +23,6 kg [22,8 ; 24,4] pour Klumpp, dû au calage | **F4** | ROADMAP (« Loi classique de Klumpp ») | **A** |
| 8.3 | Première campagne, A″ (0,7) | H1 rejetée par futilité (99/102, borne 93,6 %) ; H2 confirmée (32 → 3, p = 1,5e-8) ; P3 224/230 ; tous les échecs passent par le filet | **F6** (à créer depuis les jsonl) | `scripts/2026-11-21/confirmatoire/RESULTATS_L2A.md` ; `cycle2/reviewer/RESULTATS_ABSTRACT_v1_8_REMPLI.md` (21 nov.) | **A** ; F6 à refaire sans simulation |
| 8.4 | Diagnostic et remède, post hoc (0,5) | Fuite du biais d'IMU dans $\hat\delta$ (cause établie dans les graines vues) ; `nurel` : pré-pilote + pilote, 100/100 contre A″ **98/100** | **F7** | journal du 21, cycles 3–4 ; `scripts/2026-11-21/cycle4/pilote/` | **A** ; corriger 97 → 98 dans la ROADMAP |
| 8.5 | Seconde campagne, A‴ (0,7) | H1 / H1′ / H2′ selon le gabarit ; co-critères (c), (j) | Tableau R.6 ; F7 + panneau A‴ (au plus tard le 26) | `run_v3/` ; `stats_conf3.py`, `chk_conf3.py`, `recalc_v3_rev.py` | **V3** |
| 8.6 | Exploratoires (0,4) | Repère du biais d'IMU (4/20 contre 18/20) ; `htrn=5` ; temps de calcul (médiane 0,28 s par replanification, pire appel non mesuré) | Tableau | ROADMAP ; `cycle1/ingenieur/TEMPS_CALCUL.txt` ; `cycle2/reviewer/PREVISIONS_HTRN5.md` | `htrn=5` et temps par appel : **M** (cycle 3) |
| 9 | Limites (0,4) | 3-DoF ; strapdown non couvert ; pas de relief ; T/W non balayé ; masse connue ; phase terminale commandée en vitesse ; β\* alloué sur L2 ; ergols et $h_{\min}$ relevés au filet | — | `scripts/2026-11-19/cycle1/reviewer/MANQUES_PAPIER_v1_4.md` n° 12 ; `cycle1/reviewer/MANQUES_PAPIER_v1_5.md` | **A** pour le texte ; F8 (T/W) **M** (le 23) |
| 10 | Conclusion (0,2) | Selon l'issue du v3 (table « Centre de l'abstract » du gabarit) | — | — | **V3** |

## Ordre d'écriture (24–25)

1. §7, §2, §3 et §4 : acquis, sans dépendance au résultat.
2. §8.1 à §8.4.
3. §8.5 et §10, dès que le gabarit est rempli.
4. §1 en dernier : la nouveauté dépend de Q72.
