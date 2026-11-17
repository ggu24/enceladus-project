# Critique croisée — Ingénieur, cycle 1 (17 nov. 2026)

Je juge ici les affirmations qui touchent au code. Statut : V = vérifié (avec la méthode), P = plausible, F = faux. Utilité notée de 1 à 5.

## (a) Patch du Reviewer (`reviewer/reviewer_mc_final.patch`)

J'ai appliqué le patch avec `patch -p1` sur une copie, `ingenieur/mc_final_v2.py`. Le résultat est identique octet par octet à `reviewer/mc_final_reviewer_patched.py` (`diff` vide). `mc_final.py` n'a pas été touché : son sha256 vaut toujours `99ab530a…`, comme dans `experimentateur/SHA256_0300.txt`.

- **Non-régression aimmap=0 — V** (`cmp_v2_a0.txt`). J'ai rejoué la configuration finale L2 sur les graines 190 et 213 de `experimentateur/FINAL_L2.jsonl` : **IDENTIQUE, 464 champs sur 464**, y compris les $\nu$ et les traces. Ce sont justement les deux graines « non ok » au site vrai.
- **Signe de la correction aimmap=1 — V** (lecture du code).
  - La mesure TRN vaut $y=r+b$, et le filtre estime $\hat r$ (repère vrai) et $\hat b$.
  - Le critère principal est `rh_map_m` $=\lVert P_h(r_f+b)\rVert$ ; le site de la carte est donc en $r=-b$.
  - Le patch donne au guidage $\hat r+P_h\hat b$ au lieu de $\hat r$. Le guidage amène cette quantité à 0. Or la mesure TRN ne voit que $r+b$, donc l'estime absorbe la partie non estimée du biais : $\hat r\approx r+(b-\hat b)$, d'où $\hat r+\hat b\approx r+b$. Avec aimmap=1, le guidage vise donc de fait le site de la carte, et $r_h^{\text{carte}}$ ne dépend plus que de l'erreur de navigation sur $r+b$, pas de la qualité de $\hat b$.
  - Le test (b) le confirme : `bh_err_m` vaut 47 m en médiane (114 m au maximum), alors que $r_h^{\text{carte}}$ vaut 15 m en médiane sous aimmap=1. $\hat b$ est mal observable ; il ne sert qu'à re-partager $r+b$ entre $\hat r$ et $\hat b$. Ma première formule, $\lVert P_h(b-\hat b)\rVert$, était fausse.
  - Le même décalage est ajouté à `eb` dans la phase terminale. Cela compte pour `terminal_pv` (fb38=5, reciblage) ; avec `M.terminal` et kp=0, la position horizontale n'est pas pilotée.
  - Le filtre n'est pas affecté, car `xhj` est une copie.
- **Objection 1 (utilité 4).** Le décalage $P_h\hat b$ entre dans `innov = max|(xhj - xref)/Sx|`. Les sauts de $\hat b$ (jusqu'à environ 70 m le 16) gonflent donc l'innovation, puis la région de confiance $\Delta_j=\max(0{,}5,\ \kappa\,\text{innov})$. Avec aimmap=1, la règle TR et le saut que voit P25 changent tous les deux. Ce n'est pas faux, mais il faut le dire : aimmap=1 modifie aussi les sauts $\delta_j$ du lemme.
- **Objection 2 (utilité 4) : try/except.**
  - Une graine qui lève une exception est bien écrite (`ok=False`, `exc`, `tb`).
  - Mais `experimentateur/stats.py` (`contact`, `crash`, `prim`) lit `r['td']` sans garde. Une ligne `exc` y lève une `KeyError` : les statistiques plantent, au lieu de compter un échec.
  - Correctif à faire dans `stats.py` : `if 'exc' in r: return False` dans `contact`/`prim`/`site`, et `True` dans `crash`.
  - Une `TargetingError` levée par `nominal()` reste hors du try. C'est voulu : aucun nominal ne doit être fabriqué.
- **Objection 3 (utilité 2).** `except Exception` laisse passer `KeyboardInterrupt` et `SystemExit`. C'est correct pour un arrêt manuel.
- **Le Reviewer recommande aimmap=1 seulement en contre-essai exploratoire, pas dans le confirmatoire — d'accord.** Le PREREG fige `mc_final.py` (sha256 à 03:00). aimmap=1 est un changement de loi de guidage, pas une correction de bug.

## (b) Test aimmap=1, L2, graines 190–209 appariées

Script : `ingenieur/aimmap_test.sh`, en `nice -n 10`. Il attend la ligne « jsonl FIN » de `experimentateur/progress.txt`, puis lance `mc_final_v2.py`, configuration finale + `aimmap=1`. Sortie : `ingenieur/AIM1_L2.jsonl`.

Le premier jet de l'attente cherchait la chaîne « FIN ». Elle apparaît aussi dans « FINAL_L2.jsonl debut », donc le test serait parti tout de suite ; c'est corrigé.

Résultats : voir la section **Résultats aimmap** en fin de fichier.

## (c) Théoricien Q1 : re-propager la référence (H2 vraie) — estimation de l'effort

- **A1 du Théoricien, « H2 violée par le code » — V** (lecture).
  - `sub` renvoie `xx.value`, la solution convexe (`ingenieur/mc_term_TR.py`, dernière ligne de `sub`).
  - `mc_final.py` construit la référence par `Xs = X.copy(); Xs[0] = xhj`.
  - `zoh_holdT` linéarise exactement en chaque $(X_k,W_k)$, séparément. Les défauts $D_k=X_{k+1}-\texttt{one\_step\_TG}(X_k,W_k)$ ne sont donc pas nuls dès que $\nu\neq0$ ou que la linéarisation est inexacte.
  - Sur le nominal, les défauts sont négligeables : un rollout de 40 pas s'écarte du nominal d'au plus $1{,}4\times10^{-6}$ m (mesuré ce soir). Ils naissent dans les RTI.
- **Code.** Environ 10 lignes dans `mc_final_v2.py`, sous une option `reprop=1` (défaut 0, pour garder la non-régression bit à bit).
  - Avant `M.sub`, construire $X^s_0=\hat x_j$, puis $X^s_{k+1}=\texttt{A.one\_step\_TG}(X^s_k,W_k,t_{j+k},t_{j+k+1})$.
  - Refaire ce rollout après chaque itération `k_` (SCvx « vrai »), sans reprendre `Xs = X.copy()`.
  - Tracer $\max_k\lVert D_k\rVert$ dans la trace, pour chiffrer A2.
- **Coût CPU — V, mesuré** (`nice 19`, machine chargée) : un rollout de 40 pas prend 0,27 s, `zoh_holdT` 0,65 s. Par replanification on ajoute environ 40 % du coût de linéarisation. Sur 10 replanifications et au plus 3 itérations, cela fait environ +1 à 3 s par tirage, soit +10 à 15 % sur environ 16–20 s [SUPPOSÉ pour le total : seul le pas élémentaire a été mesuré].
- **Effort.** Environ 30 min de code, puis 1 h de tests :
  - reprop=0 bit à bit sur 2 graines ;
  - reprop=1 apparié sur 20 graines, dont 158, 161 et 279 ($\nu_{36}$ proche du seuil).
  - C'est faisable en une nuit, hors PREREG.
- **Objection 4 (utilité 4).** « Supprime le saut endogène du nœud 38 par construction » est **P, mais trop fort.**
  - Le rollout met $D_k=0$, mais la trajectoire re-propagée sous l'ancien $\bar u$ depuis $\hat x_j$ peut violer la boîte terminale ou le plancher. L'infaisabilité passe alors des défauts vers les contraintes, et $\nu$ ou la pénalité de porte l'absorbent.
  - Surtout, `sub` **saute la contrainte de plancher** au nœud $k$ quand la référence y est sous la surface (`if norm(p_) - R/L < 0: continue`). Une référence re-propagée depuis une estime plus basse peut passer sous la surface en fin d'horizon : la contrainte de plancher disparaîtrait alors sans alerte.
  - Il faut remplacer ce `continue` par une contrainte linéarisée au point projeté, ou par une alerte comptée, avant tout essai reprop=1.

## Autres affirmations touchant au code

| Source | Affirmation | Statut | Utilité | Objection |
|---|---|---|---|---|
| Reviewer 5 | pas de try/except ⇒ une exception sort la graine du dénominateur | V (lecture de `mc_final.py`, fin de fichier) | 4 | Aucune exception cette nuit (0 Traceback, Expérimentateur 5) ; l'impact est nul en pratique, mais c'est à corriger avant le papier (voir (a), objection 2). |
| Reviewer 6 | avec ebias=1 le guidage vise $\hat r=0$, pas le site de la carte | V pour le mécanisme (lecture : rien dans `run` ne soustrait $\hat b$ de la cible) | 4 | La corrélation de 0,90 est le chiffre du Reviewer, non recalculé. Le test (b) mesure l'effet directement. |
| Reviewer 7 | avec fb38, la boucle s'arrête au nœud 38 ; `hmin_cont_m` ne couvre pas `terminal_pv` | V (`if TRIG[0] is not None: break` ; `hmin` mis à jour seulement par `step_dense`) | 3 | Avec kp=0, `M.terminal` donne `hmin_before` dans `td`, qui n'entre pas dans le critère. fb38 ne s'est jamais déclenché cette nuit, donc il n'y a pas d'impact sur le confirmatoire. |
| Reviewer 8 | fuites vérité → estimé (masse, $R$ avec $h$ vrai, `eb` gelé) | V (`mc_final.py` l. 79–85 : `h_true` sert à $\sigma$ ; l. 229 : `xh[6] = xt_new[6]`) | 3 | La masse connue est réaliste (débit mesuré). $\sigma(h_{\text{vrai}})$ a un effet de second ordre. Le gel d'`eb` est le plus discutable. |
| Reviewer 11 | ma repro n'inclut pas les graines critiques 158/161 | **V, objection juste** | 4 | Ce sont les graines où $\nu$ est proche de $10^{-3}$, le seul endroit où le bruit du solveur (~1e-11) pourrait faire basculer une décision de seuil. **Rejouées depuis (fin du fichier) : crashs reproduits à la décimale, objection levée.** |
| Reviewer 12 | pas de poussée minimale dans `sub` | V (`ss >= 0` seulement) | 3 | Avec T_min = 0 dans `A.model` (`Lander(T_min=0.0)`), cela reste cohérent avec le modèle choisi. Ce n'est pas un bug, c'est un choix à déclarer. |
| Expérimentateur 3 / Reviewer 10 | même biais de carte par graine en L2 et P3 | V (les germes `rm` ne dépendent pas de l'orbite ; `bmap_h_m` vaut 139,97 m pour la graine 190 dans les deux fichiers, vu ce soir) | 4 | Les deux séries sont corrélées : il ne faut pas cumuler L2 et P3 dans une borne de Clopper-Pearson. |
| Expérimentateur 5 | aucune exception | V (je n'ai trouvé aucun Traceback dans les logs à 02:37) | 3 | — |
| Expérimentateur (4) | fb38 jamais déclenché ⇒ le confirmatoire ne teste pas le filet | V (champ `fb38` à None partout dans mes lectures à 02:37) | 5 | Un test forcé (`fbth=-1`) sur au moins 50 graines neuves reste nécessaire. Avec ebias=1, je l'ai lancé sur 1 seule graine (120) ce soir, et la combinaison est passée. |
| Théoricien A9 | coût sans terme d'état ⇒ $\gamma=0$ pour L&K | V pour la partie code (`sub` : coût $-100\,\Delta z+\lambda\lVert\nu\rVert_1+J_g$) | 3 | — |
| Veille | aucune affirmation sur notre code | — | — | Le parallèle « $\nu_{IIP}$ = notre $\nu$ » (kim2026iip) est P et utile (3) pour le papier, à côté de Q51. |

## Résultats aimmap (b) — EXPLORATOIRE, post hoc, hors PREREG

Exécution de 03:25:05 à 03:32:15, `nice -n 10`. Sorties : `AIM1_L2.jsonl`, `aim_stats.py`, `aim_stats.txt`. L'appariement est vrai : `d0_r_m` et `bmap_h_m` sont identiques graine par graine.

L2, configuration finale, graines 190–209 (n = 20), aimmap=0 (`FINAL_L2.jsonl`) contre aimmap=1 :

| | aimmap=0 | aimmap=1 | apparié |
|---|---|---|---|
| $r_h$ carte méd. / max | 17,3 / 40,9 m | **15,2 / 25,1 m** | diff. moy. −6,4 m (méd. −5,3) ; meilleur sur 16/20 ; Wilcoxon p = 0,005 |
| $r_h$ vrai méd. / max | 46,3 / 119,2 m | 39,7 / 148,2 m | diff. moy. −3,8 m ; meilleur sur 13/20 ; p = 0,17 (non significatif) |
| site vrai < 100 m | 19/20 | 19/20 | même graine en échec (190, $\lvert b_h\rvert$ = 140 m : 119 → 148 m) |
| critère principal | 20/20 | 20/20 | — |
| $h_{\min}$ méd. | 51,2 m | 50,6 m | p = 0,81 |
| ergols méd. | 222,76 kg | 222,73 kg | p = 0,76 |
| innov_max méd. | 0,41 | 0,42 | p = 0,03 (hausse faible, comme prévu par l'objection 1) |
| fb38 déclenché / exceptions | 0 / 0 | 0 / 0 | — |

Lecture :
- aimmap=1 corrige ce que le Reviewer a vu (affirmation 6) : la précision au repère de la carte s'améliore nettement (max 40,9 → 25,1 m), sans coût en ergols ni en $h_{\min}$.
- Le site vrai ne s'améliore pas de façon significative : il reste dominé par $\lvert b_h\rvert$, comme attendu.
- n = 20 et post hoc : c'est un candidat pour le prochain PREREG, pas un résultat.
- La corrélation entre le gain sur $r_h$ carte et $\lvert\hat b_h\rvert$ vaut −0,41 (plus $\hat b_h$ est grand, plus le gain est grand ; signe cohérent avec le Reviewer).

## Rejeu des graines critiques 158 et 161 (objection du Reviewer 11)

`mc_final.py`, V1 seul, homot=1, contre `cycle3/reviewer/V13_L2.jsonl` (`cmp_158_161.txt`) :
- Les deux crashs sont reproduits à la décimale : $h_{\min}$ −9,10 m et −28,73 m, ergols 251,282 et 243,409 kg, `why` = surface_freinage + pas_posé.
- $\nu_{36}$ = 5,82e-3 / 5,51e-3 et $\nu_{38}$ = 1,06e-2 / 1,15e-2 : c'est la double infaisabilité du 16.
- Seuls les $\nu$ non arrondis et `hmin_before` diffèrent, avec un écart relatif ≤ 3e-5.
- **L'objection est levée.**
