# Critique croisée, cycle 1 — Reviewer (relecteur IAC/JGCD), 24 nov. 2026, ~02:45 Paris

Lus : `DIGEST_RAPPORTS.md` ; `theoricien/{S4_GUIDANCE_FORMULATION,S6_P25_v4,TABLE_NOTATIONS_v0_4,CRITIQUE}.md` (en entier) ; `experimentateur/q103/TABLE_Q103_paper.md`, `experimentateur/CRITIQUE.md` ; les trois PNG `experimentateur/figs/` (regardés) ; `ingenieur/{CRITIQUE,PREVISION_Q104_WVP}.md`, `NOMINAL_L2_sortie.txt`, `ANA_Q104_sortie.txt` (l. 1–40) ; `veille/c_2608.08921.txt` (en-tête). Code relu pour le §4 Navigation que j'ai dû écrire : `2026-11-21/cycle4/pilote/code/mc_final_vert2.py` l. 11–21, 30–32, 160–190, 203–219 ; `2026-11-22/confirmatoire/run_confirmatoire_v3.sh` l. 7–10.

Statut papier : **[PUBLIABLE]** = entre tel quel dans v0.4 ; **[À CONSOLIDER]** = entre avec réserve écrite ou après correction ; **[NON PUBLIABLE]** = reste hors du papier.

## (a) §4 et §6 du Théoricien

**§4 (S4_GUIDANCE_FORMULATION)** — vérifié par l'Ingénieur sur une trentaine de références, avec 3 corrections ; je n'ai rien trouvé de faux dans ce que j'ai recoupé (RUN3 l. 7–10, bstar, options). Lisible pour un relecteur IAC : **oui**. C'est le meilleur texte technique du papier. Objections :
1. Il remplit en fait le **§3 « Guidance chain »** de la v0.3 (SCvx, RTI, β*, garde-fou, nurel, phase terminale), pas le §4 « Navigation ». Je l'ai placé en §3 à l'assemblage et j'ai écrit un §4 Navigation court depuis le code.
2. Correction de l'Ingénieur à appliquer : le passage en SCvx complet se déclenche sur un saut de $\hat\delta$ > 0,005 (MF l. 389–390), pas sur un saut de $f_j$. Faite dans v0.4.
3. Longueur : environ 2,5 pages avec la table. Pour l'IAC, il faut garder (1), (5)–(10), la table 4 et la règle de libération. Les éq. (2) et (3) peuvent passer en annexe.
4. Citation [Açıkmeşe & Ploen 2007] : elle n'est pas au registre comme lue. Je la marque [ABSTRACT SEULEMENT, À LIRE].

Verdict : **[PUBLIABLE]** après la correction 2, qui est faite. Utilité 5.

**§6 (S6_P25_v4)** — algèbre de la Prop. 1 et Table 6 vérifiées deux fois (Expérimentateur, Ingénieur : écart 9·10⁻¹⁷). Lisible pour un relecteur IAC : **en partie**. Le §6.1 empile 8 hypothèses, (H1)–(H6), (Hδ) et (Hλ′), pour un lemme dont la preuve est ailleurs (LV2, « non relue ligne à ligne », note (a)). Un relecteur IAC lira les énoncés, pas les hypothèses.
- **Prop. 1 : à garder.** C'est la seule affirmation démontrée qui explique le mécanisme central du papier (« la réserve est consommée par le déficit estimé ») avec un chiffre (Table 6 : à δ̂ = 2 %, plus de libération après le nœud 32). Elle relie le §5 au §8. Le statut proposé est « une ligne + vérification numérique », ce qui est honnête. Deux réserves à écrire dans l'énoncé :
  - « valid in real-time-iteration mode » (Ingénieur : un saut de δ̂ > 0,005 passe en SCvx complet) ;
  - la définition de « reserve » pour δ̂ < 0 dans la légende (Expérimentateur).
- **Cor. 1 : à garder, mais court.** Il dit exactement ce que l'abstract affirme (« recursive feasibility is not established ») et pourquoi : la marge dépend de (C). Sans lui, la phrase de l'abstract n'a pas de support.
- **Prop. 2 : à retirer du corps du texte.** C'est une variante non testée. Je la ramène à une phrase de travail futur (« a window-limited release would keep (C) by construction; not tested »).
- **Lemma 1 (iii)** (version probabiliste, allocation convexe) : utile, car c'est la justification de β*. Mais sa preuve n'a pas été relue ce cycle : **[À CONSOLIDER]** tant que LV2 n'est pas relue ligne à ligne.
- **§6.5** (re-déclenchements, Fisher p = 0,091) : post hoc, chiffres [REPRIS] non recalculés ; à garder en 3 lignes.
- La phrase sur la zone muette (T5) entre en exploratoire, au chiffre strict de l'Expérimentateur : 100/3900 sans libération.

Verdict : **[À CONSOLIDER]**. Prop. 1, Cor. 1 et Table 6 : **[PUBLIABLE]**. Lemma 1 (iii) : en attente de relecture de LV2. Prop. 2 : retirée. Utilité 5.

## (b) Tableau Q103 et figures

**TABLE_Q103_paper.md (E1)** — **[PUBLIABLE]**, utilité 5. Vérifié indépendamment par l'Ingénieur (relance identique, et recompte C2 L2 avec son propre code : 390/390, 370/390). Cohérent avec v0.3 (370/390). Objections :
1. Ajouter à la ligne C0 la note de `STATUT_PREREG_C0.md` (standard inférieur ; 440–499 était un bras de coût du filet, agrégé ensuite — précision de l'Expérimentateur).
2. Les lignes C3 « net seeds only » (13/25, borne 37,5 %) ne sont pas des estimations de fiabilité, mais une sous-population choisie : retirer leurs colonnes $\underline p_{90}$ (sinon un relecteur lira « 37,5 % »). Fait dans v0.4 (tirets).
3. La colonne « Propellant mean/max » mélange les tirages avec filet, relevés au déclenchement : la note le dit. Je la garde.

Conclusion de fond : **aucune campagne n'atteint 99 % au site vrai** (max 93,1 %). C'est ce qui rend l'objection n° 5 de ma relecture réelle ; le tableau à deux critères la traite honnêtement.

**F2 (fig_F2_chain.png)** — lisible, structure juste. **[À CONSOLIDER]** pour deux défauts :
- la case « Braking » dit « replans (1 RTI iter.) », alors que le §3 dit « at most three convex iterations » (MF l. 398) ;
- les termes de code (« A‴ », « fbv ») sont dans la figure. Il faut « release rule » et « modified net (pilot) », ou retirer fbv.

Utilité 4.

**F6 (fig_F6_H2_bw.png)** — **[PUBLIABLE]**, utilité 4. Comptes cohérents (67 + 30 + 1 + 2 = 100 ; 60 + 40 et 91 + 9 tirages par bras), N&B, et le critère $h_{\min}$ = 10 m tracé. Mineur : le titre contient « C1 » et « H2 », à définir dans la légende ; et le panneau (b) mélange $h_{\min}$ et la « h at trigger » des filets (symboles distincts, c'est dit).

**F7 (fig_F7_mechanism.png)** — **[PUBLIABLE avec étiquette post hoc]**, utilité 5 : c'est la figure qui montre le mécanisme (δ̂ sous-estimé dans 23/23 filets de C1, et ν qui franchit 10⁻³ aux nœuds 12–16 sous A″). La légende doit dire « post hoc, seen seeds ». Mineur : le texte du seuil chevauche des courbes.

## (c) Q104 : documenter, ne pas adopter

Vérifié trois fois : Ingénieur (prévision hachée à 02:18:06, avant tirage), Expérimentateur (recompte indépendant), Théoricien (borne d'arrêt à 0,02 m/s près). `wvp` rend $a_{\text{net}}$ = $a_{zc}$ et ne sauve qu'une graine sur 12, 5006, à 1,495 m/s pour une limite de 1,5 m/s. **Décision : documenter au §9 (A3 avec δ⁺, une phrase exploratoire), ne pas adopter `wvp`, pas de pré-enregistrement avant le 26.** La phrase du Théoricien est reprise. Ajout nécessaire : « selected on the final deficit estimate » (objection de l'Expérimentateur). I2/I3 : **[À CONSOLIDER → exploratoire]** ; utilité 4.

## (d) Iskender 2026

Antériorité partielle vérifiée par le Théoricien (éq. 12 et 17e lues). Le papier est rendez-vous orbital par tube MPC, sans estimation en ligne. **À citer au §6.6 (positionnement), pas au §1.** Il ne menace pas la contribution, et le citer au §1 lui donnerait un poids qu'il n'a pas. Phrase : « Worst-case thrust and mass uncertainty has been folded into the input tightening of a tube MPC for rendezvous [iskender2026], without online estimation. » Référence : O. B. Iskender, « Horizon-Dependent Tube MPC for Spacecraft Rendezvous on Elliptical Orbits with Conditional Robust Constraint Satisfaction », arXiv:2608.08921, 2026 (venue ASR selon V1 : [À VÉRIFIER]). V1 **[PUBLIABLE]**, utilité 4.

## Tableau des affirmations des autres rôles

| # | Verdict | Utilité | Statut papier | Objection principale |
|---|---|---|---|---|
| I1 code v4, rejeu 1129 0 diff | plausible (non rejoué) | 4 | — (méthode) | rien à citer |
| I2 wvp OFF identique, inerte si δ̂ ≤ 0 | vérifié (E, T) | 4 | [À CONSOLIDER] exploratoire | — |
| I3 Q104 8→9 / 7→8 | vérifié (E, T) | 4 | [À CONSOLIDER] exploratoire, §9 | sauvetage à 5 mm/s ; sélection sur δ̂ final |
| I4 nominal 216,8 kg | vérifié : `NOMINAL_L2_sortie.txt` l. 1 (211,335 + 5,439 = 216,774) | 5 | [PUBLIABLE] | cause de l'écart (grille du 11) plausible, non relue ; ne pas confondre avec la médiane `fuel_plan0` (216,9 / 217,1, E) |
| I5 `ok` = site vrai | vérifié (E : 0 sur 2682 ; T, I) | 4 | méthode | `ok` teste h_min > 0, pas > 10 : citer `stats_conf3.py` |
| E1 Q103 | vérifié (I) | 5 | [PUBLIABLE] | voir (b) |
| E2 manques du site vrai = navigation | plausible | 3 | [À CONSOLIDER] | écrire « associated with », pas « due to » (I) |
| E3 3277 après filet ; 17 graines vues ; F7(a) | plausible ; F7(a) vu sur la figure | 3 | [PUBLIABLE] (corrections de texte) | — |
| E4 figures | F2 [À CONSOLIDER], F6 [PUBLIABLE], F7 [PUBLIABLE + post hoc] | 4–5 | voir (b) | « 1 RTI iter. » faux |
| T1 §4 | vérifié (I) + 3 corrections | 5 | [PUBLIABLE] | placé en §3 |
| T2 150 N inactif | vérifié (I, E) | 4 | [PUBLIABLE] | corrigé au §2 |
| T3 β* 2,995 % | vérifié | 3 | [PUBLIABLE] | — |
| T4 §6 | Prop. 1 vérifiée ; Cor. 1 trivial depuis Lemma 1 ; LV2 non relue | 5 | [À CONSOLIDER] | voir (a) |
| T5 zone muette | vérifié (E, I) ; 100/3900 strict | 3 | [À CONSOLIDER] exploratoire | — |
| T6 24/25 avec a_net | plausible ; cohérent avec les a_net mesurés (I) | 3 | [PUBLIABLE] | — |
| T7 notations, g_E | vérifié pour g_E (I) ; 15 collisions non contrôlées par moi | 3 | appliqué (g_E, µg, Lemma → annexe, H_G, ε) | j'ai appliqué les points 1, 2, 5 et 7 ; pas les renommages N/D (point 6), car le lemme part en annexe |
| V1 Iskender | vérifié (T) | 4 | [PUBLIABLE] §6.6 | venue à vérifier |
| V2 Açıkmeşe/Carson inaccessibles | plausible | 5 | — | toujours bloquant |
| V3 aucun MC sous dispersion de poussée | plausible ; absence de preuve | 2 | [NON PUBLIABLE] comme affirmation | écrire « we found no » ou ne rien écrire |

## Retours reçus sur mes affirmations (et suite donnée)

- Théoricien : « consume » pour le déficit **non modélisé** (§1) n'est démontré que pour le déficit **estimé**. **Accepté** : le §1 de v0.4 dit maintenant « … is enough, in our measurements, to … ; under compensation, the reserve is consumed by the estimated deficit in closed form (Section 6) ». J'ai aussi ajouté « with additional solver iterations » dans la contribution 3.
- Théoricien sur l'objection 6 : garder la borne d'arrêt comme inéquation au §9 et mettre le lemme et la Prop. 3 en annexe. **Accepté**, c'est fait dans v0.4.
- Théoricien sur l'objection 7 : l'ablation doit porter sur $\beta_{36}$ et $\beta_{38}$. **Accepté** (MANQUES rang 23).
- Ingénieur et Expérimentateur sur R3 : 440–499 était un appariement déclaré dans le plan, pas une faute. **Accepté** : seule la phrase du §7.2 est fausse. La formulation de v0.4 dit « reused by design ».
