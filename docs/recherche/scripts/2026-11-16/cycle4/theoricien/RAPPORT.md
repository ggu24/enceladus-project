# Cycle 4 (16 nov.), Théoricien : Q50, contrefactuel `smapz=0` et EKF à biais TRN (L2, V1 + β*)

**(1) Résumé.**
- Contrefactuel : sur la graine 109, annuler le biais vertical de carte (`smapz=0`, horizontal inchangé) fait passer $h_{\min}$ de **5,93 à 37,12 m** et $e_{v_z}$ à la porte de +0,149 à −0,023 m/s. Le mécanisme du cycle 3 (biais TRN vertical → erreur de vitesse verticale) est donc confirmé.
- Avec l'EKF à biais TRN (`ebias=1`, 3 états $\hat b_c$), la graine 109 remonte à **19,33 m** et passe le critère pré-enregistré. Le biais vertical estimé vaut −89,3 m (vrai −95,8 m, $\sigma$ 6,5 m).
- Sur les graines appariées 40–59 : NEES6 moyen aux nœuds 28–39 de **6,9 contre 142,7** (attendu 6 ; intervalle à 95 % pour 20 graines : [4,6 ; 7,6]). $e_{v_z}$ rms à la porte : 0,028 contre 0,091 m/s. $h_{\min}$ min : 31,8 contre 19,7 m. Critère : 19/20 contre 18/20. Ergols : +0,30 kg en moyenne.
- Le biais horizontal reste quasi inobservable : $\sigma_{b_h}$ passe de 40 à 37,7 m (médiane, nœud 39). Le `rh` vrai baisse de 9,5 m en médiane, sans que ce soit significatif (p = 0,26). La graine 42 échoue toujours sur `rh` (100,9 m).
- Contrepartie : $\nu_{36}>10^{-3}$ sur 2/20 graines (40 et 57) contre 0/20 sans `ebias`.

**(2) Affirmations.**
- A1. Non-régression : sans `ebias`, les graines 109 et 40 reproduisent `BS_L2.jsonl` champ par champ, hors `cpu` et `t_replan_med_s` [VÉRIFIÉ : `st.txt`].
- A2. `smapz=0` sur la graine 109 : $h_{\min}$ 37,12 m (contre 5,93), $e_z$ −1,61 m, $e_{v_z}$ −0,023 m/s. Le NEES6 reste élevé (50,3), à cause du seul biais horizontal. Graines témoins 41, 42, 111 : $h_{\min}$ 46,0, 41,1 et 47,6 m (contre 38,0, 19,7 et 52,5) ; la 42 échoue toujours sur `rh` [VÉRIFIÉ : `st.txt`]. Pour la 111 ($b_z$ > 0), annuler le biais *baisse* $h_{\min}$ de 4,9 m : le signe compte [VÉRIFIÉ].
- A3. `ebias=1` sur la graine 109 : $\hat b_{c,z}$ passe de −101 m (nœud 16) à −89,3 m (nœud 39), avec $\sigma_{b_z}$ de 60 à 6,5 m. NEES6 aux nœuds 28–39 : 2,8 contre 168,8. $e_{v_z}$ à la porte −0,011 m/s [VÉRIFIÉ : `st2.txt`]. Le $h_{\min}$ reste sous celui du contrefactuel (19,3 contre 37,1 m) : erreur résiduelle sur $b_z$ de 6,5 m et sauts de commande [SUPPOSÉ].
- A4. Graines 40–59 : NEES12 (12 états, attendu 12) médian 11,5 et max 25,5. $(b_z-\hat b_{c,z})/\sigma_{b_z}$ rms 0,81. Le filtre est cohérent [VÉRIFIÉ]. La valeur $q_c=10^{-6}$ m²/s est [SUPPOSÉ], sans étude de sensibilité.
- A5. Biais horizontal : l'écart médian $|b_h-\hat b_{c,h}|$ vaut 48,2 m pour $|b_h|$ = 57,8 m, et `rh` carte augmente de 2,7 m en médiane. La légère information horizontale viendrait de l'inclinaison de la verticale locale vue par l'altimètre loin du site [SUPPOSÉ : non isolé].
- A6. $\nu_{36}>10^{-3}$ sur les graines 40 (1,5e-3) et 57 (2,4e-3), sans perte de $h_{\min}$ (31,8 et 46,0 m). Hypothèse : correction verticale tardive de $\hat b_c$, qui déplace l'estimée [SUPPOSÉ].

**(3) Tableau** (graines 40–59, $n$ = 20 appariées, V1 + β*, porte molle, biais de carte 40/60 m ; `st.txt`, `st2.txt`)

| | `ebias=1` | BS_L2 (sans biais estimé) |
|---|---|---|
| succès vrai ET $h_{\min}$ > 10 m (Wilson 95 %) | 19/20 [0,764 ; 0,991] | 18/20 [0,699 ; 0,972] |
| $h_{\min}$ min/méd (m) ; graine 109 | 31,76/48,82 ; 19,33 | 19,68/45,06 ; 5,93 |
| NEES6, nœuds 28–39 : moyenne ; médiane/max par graine | 6,9 ; 6,1/19,2 | 142,7 ; 129,3/499,0 |
| porte : $e_z$ rms/max (m) ; $e_{v_z}$ rms/max (m/s) | 3,27/8,53 ; 0,028/0,070 | 5,75/14,05 ; 0,091/0,191 |
| `rh` vrai méd/max ; `rh` carte méd/max (m) | 53,0/100,9 ; 24,2/67,7 | 62,0/128,7 ; 20,6/34,6 |
| ergols méd/max (kg) ; marge à 274 kg | 220,85/226,36 ; 47,6 | 220,21/225,22 ; 48,8 |
| $\nu_{36}>10^{-3}$ | 2/20 (40, 57) | 0/20 |

**(4) Échecs / limites.** 20 graines seulement : la différence de critère (1 graine, la 57, à `rh` ≈ 100 m) n'est pas significative. Pas de sensibilité à $q_c$, ni à des $\sigma$ de carte mal connus (ici, la covariance initiale est égale à la vraie : cas favorable). Pas de MC `ebias` sur les graines 60–119 ni sur P3. Les graines témoins du contrefactuel sont choisies à la main (|$b_z$| élevé).

**(5) Livrables** (ce dossier) : `mc_ekf.py` (options `ebias`, `qm`, `ebs`, `ebsz`), `mc_term_TR.py`, `bstar.json`, `nominal_NRHO_L2.pkl`, `run.sh`, `progress.txt`, `NR.jsonl`, `Z0.jsonl`, `EB.jsonl`, `log_*.txt`, `st.py`/`st.txt`, `st2.py`/`st2.txt`.
Nouveaux symboles : $b_c$ (biais de carte vrai, 3 composantes, repère du site, déjà `BMAP`), $\hat b_c$ (son estimée), $\sigma_{b_h}$ et $\sigma_{b_z}$ (écarts-types estimés), $q_c$ (densité de marche aléatoire, m²/s), NEES12.

**(6) Questions pour Aug.**
- Q1. Adopter `ebias=1` par défaut pour le run du 17 ? C'est le seul changement qui rend l'EKF cohérent (NEES6 ≈ 6).
- Q2. Faut-il ajouter $\nu_{36}$ au critère, puisque `ebias` le fait passer de 0 à 2 sur 20 sans perte d'altitude ?
- Q3. Le site vrai reste hors de portée à ±40 m (biais horizontal inobservable) : faut-il une mesure absolue (balise, amer connu), ou juger la précision dans le repère carte ?
