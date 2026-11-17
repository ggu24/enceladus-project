# Relecture de la loi classique (option `guid=eg`, Ingénieur cycle 2) : référence loyale ou homme de paille ?

*Reviewer, cycle 2, nuit du 17 nov. 2026, ~03:50 (Paris). Fichier relu : `$SCRATCH/cycle2/ingenieur/mc_final_v3.py` (version de 03:45, l. 137–235 ; `run_eg`) et sa première sortie `EG_nom.jsonl`. Le code évolue pendant la nuit : cette relecture porte sur cet état-là.*

Sigles : EKF (Extended Kalman Filter), ZEM/ZEV (Zero-Effort Miss / Zero-Effort Velocity), $t_{go}$ (temps restant), T/W (rapport poussée/poids), MC (Monte Carlo). Notations : $u$ accélération de poussée, $g$ accélération gravitationnelle + termes du repère tournant, $X_G$ état de la porte (30 m, 0,5 m/s).

## 1. Ce qui est loyal [VÉRIFIÉ : lecture du code]

- **Même tirage initial** : même générateur `rng` (dispersion de l'état vrai), même `rm` (biais de carte), même `rn` pour $e_0$ (l. 179–187, identiques à `run()` l. 255–265). Les bruits de mesure et d'accéléromètre sont tirés dans un autre ordre (pas de 5 s contre nœuds de 45 s) : **l'appariement porte sur les conditions initiales et le biais de carte, pas sur la séquence de bruit**. À écrire ainsi dans le papier.
- **Même navigation** : même `MEAS` toutes les 45 s, même `Phi_Q`, `prop_est`, biais d'accéléromètre, EKF 12 états avec biais de carte.
- **Même porte et même phase finale** : cible `M.XG` puis `M.terminal` (V1, « atterrir où l'on est ») ; `kp` lu dans la ligne de commande, donc `kp=0` si on passe les options C de `CMD_FINAL.txt`. Vérifier que la commande eg contient bien `kp=0` (défaut du code : 0,02).
- **$t_{go}$ non naïf** : minimisation de $\int_0^T \|u\|\,d\tau$ sous saturation prédite $\le 0{,}95\,T_{\max}/m$ (l. 151–169), puis loi recalculée toutes les 5 s, coefficients gelés sous 10 s. C'est plus favorable à la référence qu'un $t_{go}$ fixe d'Apollo.
- Bug `np.trapz` (absent de numpy 2.5.3 installé) que j'avais signalé : **déjà corrigé** en `np.trapezoid` (l. 155, 172) [VÉRIFIÉ : grep à 03:48].
- Unités : test d'arrêt `hs_ < -1e-3` en km = 1 m sous la surface, cohérent avec le commentaire [VÉRIFIÉ : `hgt` en km, `mc_term_TR.py` l. 164].

## 2. Ce qui en fait aujourd'hui un homme de paille (à corriger avant toute comparaison)

Premiers résultats, nominal en navigation parfaite (`EG_nom.jsonl`) [VÉRIFIÉ : lecture du fichier] :

| variante | $t_{go}$ initial | faisable prédit | $\max\|u\|/u_{\max}$ | saturations | issue |
|---|---|---|---|---|---|
| `egtf=opt` | 1410 s | **non** | 1,62 | 43 | crash, erreur porte 35 km, $h_{\min}$ −7,3 m |
| `egtf=fixed` (t_f convexe) | 1800 s | — | 3,21 | 60 | crash, erreur porte 340 m, $h_{\min}$ −18,8 m |

Une loi qui s'écrase sur le **nominal sans bruit** ne peut pas figurer comme référence : un relecteur dira, à raison, « vous avez battu une loi mal employée ». Causes probables [SUPPOSÉ : à confirmer par l'Ingénieur] :

1. **Saturation de poussée non traitée par la loi.** À T/W 1,47, la loi à accélération linéaire en temps demande jusqu'à 1,6–3,2 $u_{\max}$ ; on écrête la norme, la loi ne le sait pas. Apollo (P63) ne fonctionnait pas ainsi : phase de freinage à **poussée maximale fixe**, la loi ne commandant que la direction, puis « throttle recovery » quand la demande redescend sous ~57 % (Klumpp 1974, *Apollo lunar descent guidance*, Automatica 10 — [SUPPOSÉ : non relu cette nuit]). Une référence loyale doit avoir ce mode : $\|u\| = u_{\max}$, direction = celle de la loi, $t_{go}$ ajusté pour que la reprise de poussée arrive avant la porte.
2. **Point d'allumage imposé par la chaîne convexe.** `run_eg` part de `nom['xi']`, état d'allumage conçu pour le freinage convexe à $t_f$ libre. Une loi classique choisit son propre allumage (Apollo : allumage déterminé par la cible et le $t_{go}$). Il faut au moins un balayage du temps d'allumage le long de l'arc de désorbitation, sinon on compare deux lois sur un point de départ optimisé pour l'une d'elles.
3. **Gravité et termes du repère gelés sur tout $T$** (l. 146–148, $g$ évalué à l'état courant) : sur 1400–1800 s de freinage, la prédiction ZEM/ZEV est fausse au départ, donc le choix de $t_{go}$ et le test « faisable » aussi. Le recalcul toutes les 5 s corrige la trajectoire mais pas le choix de $t_{go}$ fait à l'allumage (`egrs=0` par défaut : $t_{go}$ jamais ré-optimisé). Essayer `egrs=1` et une gravité moyenne (évaluée sur l'arc prédit) pour le choix de $t_{go}$.
4. **Pas de contrainte d'altitude** : normal pour une loi classique, et c'est un vrai argument pour le convexe (cône de pente, $h_{\min}$) — mais seulement si la loi classique est par ailleurs bien employée (cibles intermédiaires « high gate » / « low gate » d'Apollo, qui servent justement à garder de la hauteur).

## 3. Ce qu'un relecteur JGCD exigerait de la comparaison

1. **Nominal d'abord** (navigation parfaite) : les deux lois posent ; table ergols nominal convexe (217,29 kg en P3, valeur L2 du nominal) contre classique, et écart en kg. Sans cela, pas de MC.
2. **Même MC, mêmes graines, appariées** sur ≥ 150 graines (ANGLE.md demande ≥ 10 pour le prototype ; le papier en demandera ≥ 150), mêmes critères (contact, $h_{\min} > 10$ m, $r_h$ carte < 100 m), mêmes statistiques (CP 90 %, McNemar exact, Wilcoxon apparié sur les ergols).
3. **Réglage symétrique et déclaré** : la chaîne convexe a été réglée pendant 5 nuits ($\beta^\star$, porte, poids). La loi classique doit avoir un petit balayage pré-déclaré (marge de saturation, $t_{go}$, allumage, cibles intermédiaires) sur des graines **d'exploration** (p. ex. 0–19), puis être figée avant les graines de comparaison. Donner le nombre d'essais de réglage de chaque côté.
4. **Variante nommée et sourcée** : « E-guidance » (Cherry 1964) ou « guidage quadratique d'Apollo P63/P64 » (Klumpp) ; ne pas mélanger. Préférer la version Apollo avec phase à poussée maximale, c'est celle que les relecteurs connaissent.
5. **Ce qu'on compare** : taux de succès et de crash, $h_{\min}$, ergols (médiane, p99, max), erreur de porte, temps de calcul par appel (la loi classique est en forme fermée : le convexe doit justifier ses ~0,7 s par replanification). Un résultat honnête possible : classique comparable en ergols mais moins robuste en $h_{\min}$ ou en saturation — c'est la thèse à tester, pas à supposer.
6. **Navigation identique déclarée** et différence de séquence de bruit (cf. §1) mentionnée.

## 4. Verdict

Aujourd'hui : **homme de paille involontaire** (crash au nominal sans bruit). L'ossature (même EKF, même porte, même phase finale, $t_{go}$ optimisé) est la bonne ; il manque le **mode poussée maximale + reprise** et le **choix de l'allumage**. Tant que le nominal parfait ne pose pas, ne lancer aucun tirage de comparaison et ne rien écrire dans le papier.
