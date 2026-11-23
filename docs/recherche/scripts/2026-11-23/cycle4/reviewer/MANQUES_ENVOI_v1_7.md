# Ce qui manque pour l'envoi du papier IAC 2027 — v1.7 (Reviewer, 23 nov. 2026, cycle 4)

Remplace `scripts/2026-11-23/cycle1/reviewer/MANQUES_ENVOI_v1_6.md` (mise à jour courte : seuls les points qui changent sont détaillés ; les autres restent tels quels). Texte de référence : `PAPIER_IAC_v0_3.md` (même dossier).

## Fermés ou avancés cette nuit

| Rang | Manque (v1.6) | État au cycle 4 | Source |
|---|---|---|---|
| 2a | Incohérence abstract / nouveauté (« rests on ») | **fermé dans l'abstract** (v2.1 puis v2.2) ; **reste à aligner `NOUVEAUTE_v4.md` l. 19** | `cycle2/reviewer/PAPIER_IAC_v0_2_AJOUTS.md` l. 27 |
| 2b | menou2022 à citer | **fait** dans l'abstract et la phrase §2 du Théoricien ; PDF AAS toujours lu par WebFetch seulement | journal du 23, l. 75–78 |
| 2c | Blackmore 2010 à citer | **fait** (Tech Brief lu) ; JGCD complet toujours payant | journal l. 79 |
| 4 | T/W dans §8.6 / §9 | **fait** (règle hachée appliquée : « ne se transporte pas », aucun seuil) | v0.3 §8.6, §9 |
| 13 | $a_{zc}$ en §3 et §9 | **fait** (§3 : une phrase ; §9 : Lemma 1, condition (S), pilote P7, Prop. 3) | v0.3 §3, §9 |
| — | Abstract corrigé par le Théoricien (« terminal set », « only the pre-allocated thrust reserve is released (with additional solver iterations) ») | **fait** : v2.2, 285 mots | v0.3, abstract |

## Toujours ouverts

| Rang | Manque | Classe | Changement depuis v1.6 |
|---|---|---|---|
| 2 | Nouveauté face à Açıkmeşe 2011 / Carson 2008 (Q72) | **bloquant** | aucun : PDF non obtenu ; la nouveauté s'est rétrécie (Ménou), « first » interdit |
| 3 | Lander sans source publique (3 t, 500 N, 370 s) | **bloquant si non déclaré** | « representative » écrit dans l'abstract et le §2 ; poussée réelle d'ENCORE toujours attendue (Tomohiro) |
| 5 | Sections vides : §1, §3 (sauf filet), §4, §5 (sauf critère), §6, §10, limites génériques du §9 | important | §2 toujours partiel ; §9 avancé |
| 6 | Statut de pré-enregistrement de C0 | important | non vérifié |
| 7 | P25 sous `nurel` (§6) | important | non relu |
| 8 | Figures F2, F3 (titre), F6, F7 | important pour F6 | `fig23_pilote_fbv.png` et `fig23_q99_filet.png` produites (§9, à numéroter) |
| 9–12 | CLARABEL, longueur abstract, filets P3, clés BibTeX | mineur / important | ajouter à la vérification : li2026samds, menou2022aas, blackmore2010, Kulkarni IPPW 2018 (preuve faible) |

## Nouveaux points

| Rang | Manque | Classe | Qui |
|---|---|---|---|
| 14 | **Critère du papier** : site cartographié (principal) ou site vrai (Q103). v0.3 suit le pré-enregistrement (principal = cartographié, site vrai rapporté à part, jamais décisionnel) | **bloquant (décision d'Aug)** | Aug |
| 15 | `wcmd` ne compense pas $\delta>0$ sous saturation dans le filet (Q104) : v0.3 le **documente** (§9) ; corriger obligerait à rejouer | important | Aug |
| 16 | Nominal L2 : 216,8 kg (t_b = 1800 s, journal du 23) contre 217,3 kg / ≈ 2050 s (§2, TW_ENCORE) : harmoniser | mineur | Ingénieur, 0 calcul |
| 17 | Condition (S) : citer 24/25 ($a_{\text{net}}$) ou 25/25 ($a_{zc}$, qui classe 5006 dans le mauvais canal) ; et étiqueter la Remarque (a) « exploratoire » | mineur | Théoricien + Reviewer |
| 18 | Phrase de portée du pilote redondante avec P7 (« chosen on seeds already seen » deux fois) : fusionner à la mise en page sans toucher au sens du gabarit | cosmétique | Reviewer |
| 19 | Tableau §7.5 : C3 ajoutée (pilote, A″) ; note « paramètres choisis sur graines vues, A″ seulement » à mettre sous le tableau | mineur | Reviewer |
