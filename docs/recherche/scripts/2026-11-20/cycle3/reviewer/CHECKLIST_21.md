# Checklist de la nuit du 21 : confirmatoire de A″ (plan v2 + amendement v2a + addendum de prévision)

La nuit du 21 n'a qu'à suivre cette liste, dans l'ordre. **Rien d'autre ne tourne cette nuit-là.**

**Références** : `scratchpad/cycle2/reviewer/PLAN_CONFIRMATOIRE_A2P_v2.md` et `SHA_PLAN_v2.txt` ; `cycle2/ingenieur/AMENDEMENT_v2a.md` ; `ADDENDUM_PREVISION_v2.md`.

**À copier dans le dépôt AVANT la fin du run du 20**, puisque le scratchpad peut être effacé : `docs/recherche/scripts/2026-11-21/confirmatoire/`, avec le plan, l'amendement, l'addendum, la table, les scripts et `SHA_*`.

## A. Avant le premier tirage

1. [ ] **Copier le code** `CODE_CONFIRMATOIRE/` dans le dossier de travail `$W`, puis vérifier les sha :
   - `mc_final_vert2.py` : `48a7df2b…f6e5`
   - `mc_term_TR.py` : `57cbdfc8…a1f7`
   - `seq.py` : `e3928d65…`
   - `bstar.json` : `2aaabc61…`
2. [ ] **Copier `DELTAS_v2.csv`** et vérifier son sha : `d0b76ac6…68d9`.
3. [ ] **Rejouer le défaut** sur la graine 2000 : résultat identique à `A2P_P1` et `A2P_P4`, hors `cpu` et `t_replan_med_s`. Le rejeu doit être fait par **un agent différent de l'auteur du code**.
4. [ ] **Corriger `run_confirmatoire.sh`** selon l'amendement v2a :
   - A1 : `orb="Halo P3 L1"` ;
   - A2 : après chaque appel python, `|| { echo ERREUR; exit 1; }`, plus un contrôle « +10 lignes » à la fin de chaque bloc ;
   - A3 : `W` est un dossier neuf ; y copier les nominaux `nominal_NRHO_L2.pkl` et `nominal_Halo_P3_L1.pkl`.
   - Hacher le script corrigé, puis noter son sha et l'heure dans un amendement daté.
5. [ ] **Options**, à vérifier dans le script :
   - toutes les lignes : C et F du 19 + `dmf=1 tov=1 dtab=DELTAS_v2.csv sb=9.80665e-4` ;
   - A″ ajoute `dhat=3 dhf=rls gb=1 hsub=1` ;
   - le bras A n'ajoute rien ;
   - **ni `bframe`, ni `eu_ug`, ni C2.**
6. [ ] **Écrire $H_{\text{stop}}$** (heure du rapport moins 25 min) et l'heure de lancement dans l'amendement, **avant** de lancer.
7. [ ] **Hacher le script de statistiques**, écrit avant les tirages. Il reprend les définitions de `chk_c3.py` : CP unilatérale à 90 %, McNemar unilatéral, co-critères de la v0 §4 et taux de filet avec IC (amendement v2a C2).

## B. Lancement

8. [ ] Lancer `setsid nohup ./run_confirmatoire.sh &`.
   - Processus 1 : L2, graines 1100–1489.
   - Processus 2 : bras A sur 1100–1199, puis P3 sur 1500–1729.
   - Les deux sous `nice -n 10`.
9. [ ] **Pendant le run, regarder seulement** `progress.txt`, le nombre de lignes et les lignes « ERREUR ».
   - **Exception, la futilité** : compter les échecs du critère principal sur les 100 premiers tirages de L2. Si ≥ 3, arrêter L2.

## C. Arrêt et analyse

10. [ ] **À $H_{\text{stop}}$, tuer les deux processus.**
    - Le n analysé est celui des tirages contigus terminés.
    - Aucun tirage n'est refait, aucun n'est exclu.
    - Si une erreur systématique survient : amendement daté, puis reprise à la graine suivante.
11. [ ] **Statistiques**, avec le script haché, puis un **recalcul indépendant** par le Reviewer :
    - H1 (L2) : au plus 1 échec sur 390 ;
    - H1′ (P3) : 0 échec sur 230 ;
    - H2 : McNemar ;
    - co-critères, et résultats par strate de δ.
12. [ ] **Rapporter, quelle que soit l'issue** :
    - la trace de chaque échec ;
    - la prévision de l'addendum : P(≤ 1 échec en L2) ≈ 0,6 ; échec attendu du co-critère $h_{\min}$ ≥ 20 m.
13. [ ] **Écrire la portée de H1** (amendement v2a C1) : « biais d'accéléromètre constant dans le repère de navigation, classe 100 µg, cohérent avec le filtre ». Le biais lié à la poussée n'est pas couvert (TSITE contre S4).
