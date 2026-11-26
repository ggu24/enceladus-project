# Contexte commun — nuit du 26 nov. 2026, cycle 1 (phase BILAN)

Repo cloné (NE PAS MODIFIER) : /home/claude/enceladus-project, branche claude/recherche-quotidienne.
Dossier de travail : /tmp/claude-0/-home-claude-enceladus-project/f01efc5d-13f1-558d-b7bc-83507324f538/scratchpad/cycle1/<rôle>/

## Projet
Projet 3A ISAE-SUPAERO d'Augustin Day (Aug), encadré par Tomohiro Ishizuka et Stéphanie Lizy-Destrez : guidage convexe (SCvx/LCvx, 3-DoF, repère du site) d'un lander (≈ 3 t, 500 N, Isp 370 s, inspiré d'ENCORE/TUM) depuis les orbites halo/NRHO de Boone et al. (ASR 2026) jusqu'au pôle Sud d'Encelade ; vérité CR3BP Saturne–Encelade (SEMpy). Visée : papier IAC 2027.
Phase de la nuit : BILAN (run du 26 nov.). « Problème choisi » vide dans CONSIGNES.md → depuis le 17 nov., la nuit travaille sur le n° 1 de DECISION.md (pris par défaut) : papier d'application, chaîne convexe orbite de Boone → sol du pôle Sud, EKF dans la boucle, MC pré-enregistrés, sous-section P25 (réserve de poussée, déficit de poussée estimé en ligne).

## À lire (dans le repo)
- docs/recherche/ROADMAP.md (état au 24, tableau « Où on en est », plan)
- docs/recherche/journal/2026-11-17.md … 2026-11-24.md (résultats ; le 24 en premier)
- Plan du bilan : docs/recherche/scripts/2026-11-22/cycle2/reviewer/PLAN_BILAN_26.md et docs/recherche/scripts/2026-11-24/cycle1/reviewer/PLAN_BILAN26.md
- Papier v0.4 : docs/recherche/scripts/2026-11-24/cycle1/reviewer/PAPIER_IAC_v0_4.md ; manques : MANQUES_ENVOI_v1_8.md ; références : REFERENCES_v0_4.md ; statut C0 : STATUT_PREREG_C0.md
- Q103 (deux critères) : docs/recherche/scripts/2026-11-24/cycle1/experimentateur/q103/
- Résultats confirmatoires : scripts/2026-11-21/confirmatoire/RESULTATS_L2A.md, scripts/2026-11-22/cycle3/reviewer/RESULTATS_v3.md, scripts/2026-11-23/cycle3/reviewer/RESULTATS_FBV.md ; stats : scripts/2026-11-22/confirmatoire/stats_conf3.py
- Code de la chaîne : scripts/2026-11-21/cycle4/pilote/code/ (mc_final_vert2.py, mc_term_TR.py) + patch v4 scripts/2026-11-23/cycle3/ingenieur/PATCH_code_papier_v4.diff
- QUESTIONS.md (Q70–Q109), PROBLEMES.md, DECISION.md, LITTERATURE.md (ne pas reprendre un papier déjà listé)
- Notations : section Notations de docs/maree-saturne-modele-dynamique.md + table de ROADMAP.md

## Résumé des résultats clés (au 24 nov.)
- C0 (config A, 17–18 nov.) : L2 350/350, P3 230/230 (critère carte) ; pré-enregistrement de standard inférieur (plan non haché).
- C1 (21 nov., A″) : H1 rejetée (futilité, 99/102, CP 93,6 %), H2 confirmée (A″ 30 contre A 1, p=1,5e-8) ; P3 224/230.
- C2 (22 nov., A‴ = A″ + nurel) : H1 acceptée L2 390/390 (CP 99,41 %), H1′ P3 230/230 (99,00 %), H2′ 7 contre 0 (p=0,0078).
- C3 (23 nov., pilote fbv) : H3 acceptée, 25/25 contre 13/25 sur les paires à filet (p=2,4e-4).
- Site vrai : meilleure borne CP 93,1 % (C2 L2 370/390).
- Klumpp : MC apparié 60 paires, 60/60 contre 60/60, +23,6 kg.
- Théorie : P25 (couverture, condition (C)), Prop. 1 (un déficit estimé consomme la réserve), lemme 0′ (prior EKF doit couvrir le biais), lemme du filet / borne d'arrêt, condition (S).
- Fragile : nouveauté face à Açıkmeşe, Carson & Bayard 2011 (IJRNC) et thèse de Carson 2008 (non lus, 403) ; biais IMU strapdown (4/20 à 300 µg) ; lander sans source publique (L4 ≈ 800 kg ?) ; réglage non transportable en T/W ; filet non convexe ; faisabilité récursive sous nurel non établie ; papier v0.4 trop long (~16 000 mots), §2 et §5 manquants.

## Règles
- Ne modifie pas le repo ; ne pousse rien. Travaille dans ton dossier de travail (scripts, patchs git diff, figures, notes).
- Source chaque affirmation (lien, fichier:ligne, ou sortie d'un script exécuté). Distingue [VÉRIFIÉ : comment] de [SUPPOSÉ].
- Maths en $…$ et $$…$$ (jamais \( \) ni \[ \]). Sigles définis. Notations existantes. Français.
- Papiers : arXiv, NTRS, HAL se lisent en entier via `curl -L -o fichier.pdf <url>` + `pdftotext`. Un papier compte comme lu seulement s'il a été lu en entier ; chaque affirmation tirée d'un papier cite section/équation/figure. Sources légales uniquement. Citations < 15 mots.
- Papier inaccessible : chercher une version ouverte légale ; sinon abstract, tag [SUPPOSÉ : abstract seulement], et section « Papiers inaccessibles » (réf. complète, DOI/lien tenté, blocage, pourquoi il compte).
- 2 cœurs CPU seulement sur la machine, partagés entre 5 agents : pas de MC lourd (≤ 10 min CPU par agent), utilise `nice`.
- Vérifie `TZ=Europe/Paris date` régulièrement ; HEURE LIMITE ABSOLUE du rapport : 03:15 (Paris).

## Format du rapport (message final)
(1) résumé en 5 lignes ; (2) affirmations numérotées taguées [VÉRIFIÉ : comment] ou [SUPPOSÉ], avec source ; (3) résultats (chiffres, preuves) ; (4) ce qui n'a pas marché et pourquoi ; (5) livrables (chemins) ; (6) papiers inaccessibles ; (7) questions pour Aug.
