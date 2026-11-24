# Digest des 5 rapports, cycle 1 (24 nov.) — pour la critique croisée
Livrables complets dans scratchpad/cycle1/<rôle>/ : lis les fichiers cités, pas seulement ce digest.

## Ingénieur (ingenieur/)
I1. Code v4 reconstitué, sha identiques ; rejeu 1129 : 0 diff sur 3541 feuilles.
I2. Q104 patch `wvp` (priorité verticale sous saturation, OFF par défaut ; PATCH_wvp_Q104_git.diff) ; wvp=0 identique (1129, 5006) ; wvp=1 inerte si δ̂≤0 (5078, 5159).
I3. Exploratoire, 12 graines du pilote fbv à filet avec δ̂>0 (prévision hachée 02:18:06) : A″→A″+wvp 8→9 (principal), 7→8 (site vrai) ; seule sauvée 5006 à |v_z|=1,495 m/s (limite 1,5) ; fbv+wvp = fbv 12/12 ; coût +0,5 kg médian. a_net sous saturation remonte de 0,0385/0,0371 à 0,0400 m/s². Recommandation : documenter (A3 avec δ⁺), wvp optionnel, pas de pré-enregistrement avant le 26.
I4. Nominal : 216,8 kg (211,3 freinage + 5,44 désorbitation, t_b 1800 s, t_lead 960 s, mc_term_TR.py l. 40, 54–67) est le nominal de tous les MC ; 217,3 kg/≈2050 s vient d'une grille du 11 nov. (autre code, 70 itérations, bruit 2–4 kg, avant l'homotopie de désorbitation du 16). Le papier v0.3 l. 53 doit être remplacé (phrase proposée dans le rapport).
I5. Le champ `ok` du code = site vrai, pas le critère principal.

## Expérimentateur (experimentateur/)
E1. Q103 recalculé depuis les jsonl pour C0–C3 (q103/q103_deux_criteres.py) : tous les chiffres publiés au critère principal reproduits exactement ; site vrai : C0 L2 329/350 (CP90 92,0 %), P3 217/230, C1 L2 93/102, C2 L2 370/390 (93,1 %), P3 218/230, A″ 184/200, C3 A″ 365/400, fbv 23/25. Aucune campagne ≥ 99 % au site vrai. McNemar au site vrai : C1 28/1, C2 7/0, C3 11/0 → conclusions inchangées. `ok` = site vrai partout (0 désaccord sur 2682 tirages).
E2. Manques du site vrai en C2 : navigation (biais de carte, bh_err ≥ 77 m, 1 seul filet sur 20) ; réserve : 32/370 succès ont aussi bh_err ≥ 77 m.
E3. §8.5 : 3277 réussit sous A‴ APRÈS un filet (préciser). §8.4 : 17 graines vues, pas 15 (cohérent). F7(a) : δ̂16−δ négatif 23/23 (C1), 14/15 (C2).
E4. Figures : figs/fig_F2_chain.png, fig_F7_mechanism.png, fig_F6_H2_bw.png (N&B, ajoute h_min vs δ). Vérif des [REPRIS] §8.1–8.6 : aucun écart numérique.

## Théoricien (theoricien/)
T1. §4 rédigé depuis le code (S4_GUIDANCE_FORMULATION.md), 7 éq. sourcées fichier:ligne. Options réelles de C2 listées.
T2. Le « 150 N minimum thrust » du §2 v0.3 n'est pas une contrainte active (T_min=0, mc_term_TR.py l. 99–101).
T3. β* = 2,995 % jusqu'au nœud 24, puis 2,31/1,60/0,81/0 %.
T4. §6 P25 v4 (S6_P25_v4.md) : Lemma 1 ; Prop. 1 nouvelle (le déficit estimé consomme la réserve : η_j=[(β_j'−δ̂)⁺−(β_j−δ̂)⁺] min ā_k ; à δ̂=2 % la libération 32→38 est nulle) ; Prop. 2 (libération en fenêtre, garantit (C), non testée) ; Corollary 1 (nurel global : marge (f_{j+}−φ_r) min ā_k). Preuve du lemme v2 non relue ligne à ligne.
T5. Zone muette 1e-6 ≤ ν ≤ 1e-3 : 2,6 % des replanifications L2 A‴ exécutées sans libération (zone_nu.py).
T6. Manque 17 : citer 24/25 avec a_net (25/25 avec a_zc est juste pour une mauvaise raison).
T7. Notations : 15 collisions ; g_E = GM/R² faux (M = Saturne dans la note) ; lemme du filet → Lemma 2. TABLE_NOTATIONS_v0_4.md.

## Reviewer (reviewer/)
R1. §1 et §10 rédigés (PAPIER_S1_S10_v0_4.md), sans « first ».
R2. 34 références (REFERENCES_v0_4.md), 15 [À VÉRIFIER] (crossref 403).
R3. C0 : segment 190–419 pas haché avant tirage (plan écrit 02:17:26, 1er tirage 02:26:14, code haché 02:56 après) ; graines 440–499 déjà tournées en filet forcé (FB5F_L2.jsonl) ; 730–789 conforme. La phrase §7.1 « tous les plans hachés avant le premier tirage » est FAUSSE pour C0 (texte de remplacement : STATUT_PREREG_C0.md).
R4. 10 objections (RELECTURE_IAC_v0_3.md) : nouveauté (Açıkmeşe 2011), strapdown 4/20, C0, lander 3 t vs L4 ~800 kg chute libre, critère carte 100 m, §9 dilue (lemme en annexe), pas d'ablation réserve constante sous déficit, δ constant, chiffres, longueur.
R5. MANQUES_ENVOI_v1_8.md, PLAN_BILAN26.md.

## Veille (veille/)
V1. Lus en entier : Iskender 2026 ASR (arXiv:2608.08921, tube MPC rendez-vous elliptique, marge fixe au pire cas fonction de l'incertitude de poussée éq. 12, 17e ; repli LQR saturé §3.6 ; identification en ligne = travail futur §7) → antériorité PARTIELLE (réserve dépendant de l'incertitude de poussée), aucune pour δ̂ RLS / min(1−β,1−δ̂) / nurel. Winkler & Rao 2026 (arXiv:2604.23028, guidage désensibilisé, sans contraintes) → aucune. Basar & Ghosh 2025 ASR (arXiv:2403.12584, SMC, T/W 4,4) → aucune. + présentation NTRS SMART (Chadalavada 2025).
V2. Açıkmeşe 2011, Carson 2008, Carson 2013 Automatica, rapports JPL : toujours 403/sans PDF. « Carson 2006 AIAA GNC » est peut-être en fait ACC 2006.
V3. Aucun MC d'atterrissage avec taux de succès sous dispersion de poussée trouvé.
