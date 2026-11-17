# Ingénieur, nuit du 17 nov. 2026, cycle 2 (exécution) — rapport

Dossier : `$SCRATCH/cycle2/ingenieur/` ($SCRATCH = /tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad). Script unique : `mc_final_v3.py` (= `mc_final_v2.py` + trace=2 + guid=eg + reprop/floorfix), qui importe `mc_term_TR.py` LOCAL (dict `LAST` en lecture seule, compteur `NSKIP`, option `floorfix`). `mc_final.py` et `mc_final_v2.py` de cycle1 n'ont pas été touchés.

## (1) Résumé en 5 lignes
1. **trace=2 livré** (READY_TRACE, 03:48) : sauts $\delta r,\delta v$ (repère du site), écart terminal de la référence $e_N^r$, $\nu$ par composante au nœud du max, et pickle par graine avec $A_k, B_k, c_k$ (dynamique vérifiée : résidu $7{,}5\cdot10^{-14}$). Défaut trace=1 identique à FINAL_L2.jsonl sur 190 et 191, revérifié après toutes les modifications.
2. **E-guidance (guid=eg)** : avec la règle de $t_{go}$ « ergols minimaux sous saturation prédite » (egtf=opt) ou avec $t_f$ fixé à 1 800 s, le nominal **s'écrase** (saturation, puis passage sous la surface) ; la variante « freinage à poussée quasi constante » (egtf=thr, $\kappa=0{,}9$) **pose sur le nominal** (v_z −1,43 m/s, v_h 0,13 m/s, h_min 39 m), mais avec 308,7 kg d'ergols contre 216,8 kg pour la chaîne convexe.
3. MC apparié sur les graines 190–199 de FINAL_L2 : E-guidance 0 crash, 8/10 posés au critère carte sans les ergols ; mais 310,3 kg d'ergols en moyenne contre 222,1 kg pour le convexe (+88,2 kg apparié), donc **0/10 au critère complet** (≤ 274 kg), contre 10/10 pour le convexe.
4. **Q53** : floorfix=1 et reprop=1 sont implémentés. Smoke test sur 2 graines : reprop=1 rend la RTI **infaisable** à presque toutes les replanifications (avec la référence re-propagée, $e_N^r$ vaut 0,8 à 3,3 km, hors de la région de confiance) ; 0/2 réussite. Le plancher n'a jamais été sauté (n_floor_skip = 0).
5. Les patchs `git diff` contre les fichiers de `docs/recherche/scripts/2026-11-17/cycle1/ingenieur/` passent `git apply --check`.

## (2) Affirmations
1. [VÉRIFIÉ : `cmp_ident.py FINAL_190_191.jsonl T1_v3.jsonl` et `T2_v3.jsonl`, puis `T1_final_v3.jsonl` après les dernières modifications] Avec trace=1, et aussi avec trace=2, toutes les sorties de `mc_final_v3.py` (champs hors cpu et t_replan_med_s, plus les champs trace=1 des 10 replanifications) sont identiques à FINAL_L2.jsonl pour les graines 190 et 191 (NRHO L2).
2. [VÉRIFIÉ : `trace_pkl/NRHO_L2_190.pkl`, j=4, k=3] Avec les matrices du pickle, $x_{k+1} = A_k x_k + B_k[u_k,\sigma_k] + c_k + S_x\odot\nu_k$ (unités du modèle, $x$ non normalisé) se vérifie au résidu $7{,}5\cdot10^{-14}$.
3. [VÉRIFIÉ : T2_v3.jsonl] Dans la configuration finale (soft=1), l'écart terminal de la référence vaut $e_N^r = 0$ à l'arrondi près (1 mm, 10 µm/s) à toutes les replanifications des graines 190–191 : la référence est la solution convexe précédente, qui atteint exactement $x_G$ grâce à $\nu$ (ce qui confirme que H2 est fausse dans le code, cf. lemme v2). Le saut à j=4 vaut $\delta r = (-99, 437, -1604)$ m, $\delta v = (-0{,}07, -0{,}10, -0{,}14)$ m/s (graine 190).
4. [VÉRIFIÉ : EG_nom.jsonl, EG_nom2.jsonl, sorties ci-dessous] Sans bruit, en navigation parfaite : E-guidance avec $t_{go}$ minimisant $\int|u|$ sous la contrainte prédite $\max|u|\le0{,}95\,T_{max}/m$ : aucun $T\in[60, 3000]$ s n'est admissible à l'allumage, d'où saturation et passage à −7 m (avec Coriolis gelé) ou −22 m (sans) ; $t_f$ fixé à 1 800 s : 60 pas saturés, h_min −18,8 m. Les deux s'écrasent.
5. [VÉRIFIÉ : EG_nom2.jsonl, variante thr] egtf=thr, $\kappa=0{,}9$, bascule à 60 s, nominal : posé, v_z −1,433 m/s, v_h 0,134 m/s, r_h 27 m, h_min 39,1 m, écart à la porte 16,5 m / 2,21 m/s, freinage de 2 395 s, **308,7 kg** (convexe : 216,77 kg, CMD_FINAL.txt). Avec $\kappa=1{,}0$ (EGv_egtfthregkap1.0.jsonl) : posé, 305,1 kg, 428 pas saturés.
6. [VÉRIFIÉ : EG_ign{300,500,700}.jsonl] Retarder l'allumage du freinage de 300, 500 ou 700 s (vol balistique) augmente les ergols (330, 386, 423 kg) et dégrade le contact (v_z −2,5 à −2,7 m/s pour 500 et 700 s).
7. [VÉRIFIÉ : EGv_egtfthrmin*.jsonl] La variante « plus petit $t_{go}$ admissible » (thrmin) s'écrase vers 900 s (h_min −50 m et −86 m) : sans contrainte d'altitude, le profil d'accélération linéaire en temps plonge sous la surface.
8. [VÉRIFIÉ : Q53_smoke.jsonl] Avec reprop=1 floorfix=1 sur les graines 190 et 191 : 7/9 et 10/10 sous-problèmes infaisables, $e_N^r$ de la référence re-propagée entre 0,85 et 3,3 km en position et 0,3 à 2,6 m/s en vitesse ; 190 se pose à r_h 106 m (échec rh) et 191 ne se pose pas (le filet fb38 s'est déclenché, palier de 700 s épuisé) ; n_floor_skip = 0.
9. [SUPPOSÉ] La loi linéaire en temps est l'« E-guidance » de Cherry (1964, AIAA paper 64-638), et Apollo (P63/P64) utilisait un polynôme quadratique en accélération reciblé, avec poussée maximale tenue en freinage (Klumpp 1974, Automatica 10). **Je n'ai lu ni l'un ni l'autre cette nuit** : ces références restent à vérifier avant d'entrer dans le papier. La formule utilisée est dérivée ici (éq. EG) et validée seulement par l'atterrissage nominal.
10. [SUPPOSÉ] La règle de D'Souza (1997, $t_{go}$ racine d'une quartique) n'a pas été implémentée, faute de pouvoir vérifier la formule.

## (3) Résultats

### Loi E-guidance implémentée (guid=eg) — nouveaux symboles signalés
Dans le repère du modèle, avec la position et la vitesse relatives au site $(r, v)$, la porte $x_G = (r_G, v_G)$ (la même que pour la chaîne convexe : `M.XG`, 50 m au-dessus du site, −1 m/s ; boîte molle 30 m / 0,5 m/s), et $g$ l'accélération naturelle du modèle complet évaluée à l'estime **à vitesse nulle** (gravité + termes centrifuges et de marée, sans Coriolis ; egcor=0), supposée constante sur le temps restant $T$ (**nouveau symbole $T$ = t_go**) :
$$ZEM = r_G - r - vT - \tfrac12 gT^2,\qquad ZEV = v_G - v - gT,$$
$$u(\tau) = a_0 + a_1\tau,\quad a_0 = \frac{6\,ZEM}{T^2} - \frac{2\,ZEV}{T},\quad a_1 = -\frac{12\,ZEM}{T^3} + \frac{6\,ZEV}{T^2}\qquad\text{(EG)}$$
(on intègre deux fois $\ddot r = g + a_0 + a_1\tau$ et on impose $r(T)=r_G$, $v(T)=v_G$). Commande : $u = a_0$, recalculée toutes les 5 s (egdt) depuis l'estime EKF et saturée à $T_{max}/m$ ; coefficients gelés sous 10 s (egfrz). La navigation est la même (EKF à 12 états, ebias=1, mesures aux nœuds de 45 s, estime propagée par sous-pas de 5 s). Les mêmes tirages sont utilisés (état vrai, erreur d'allumage, biais de carte et biais accéléromètre tirés avec les mêmes flux que `run`) ; le bruit de propagation, lui, diffère (sous-pas). Après $t_f$, même phase verticale `M.terminal` (V1, kp=0), et mêmes critères.

Règle de $t_{go}$ retenue (egtf=thr, **nouveau symbole $\kappa$** = egkap) : à chaque pas, $T$ est le plus grand $T\in[5, 4000]$ s tel que $|a_0(T)| \ge \kappa\,T_{max}/m$, soit un freinage à poussée quasi constante, $\kappa=0{,}9$. Dès que $T<60$ s (egsw), on fige $t_f$ et l'E-guidance devient classique, en décompte. Autres options : egtf=opt (minimisation 1-D de $\int_0^T|u|\,d\tau$ sous saturation prédite ; s'écrase, aff. 4), egtf=fixed ($t_f$ = 1 800 s ; s'écrase), egtf=thrmin (s'écrase, aff. 7), egign (retard d'allumage), egnav=perfect (test sans bruit).

### MC, graines 190–199 de FINAL_L2 (NRHO L2, même configuration C + F qu'en confirmatoire, + guid=eg egtf=thr egkap=0.9 egsw=60)
[VÉRIFIÉ : `cmp_eg.py FINAL_190_199.jsonl EG_L2.jsonl` -> `cmp_eg.txt`]
| | convexe (FINAL_L2) | E-guidance (eg, thr) |
|---|---|---|
| critère carte complet (avec ergols ≤ 274 kg) | 10/10 | **0/10** (ergols dans tous les tirages) |
| critère carte sans le critère ergols | 10/10 | 8/10 (194 : v_z −1,512 m/s ; 197 : v_z −1,895 m/s, v_h 0,48 m/s) |
| site vrai (champ ok) | 9/10 | 0/10 |
| crash (h < 0 en freinage) | 0 | 0 (h_min 37,1–48,8 m ; convexe 42,5–56,8 m) |
| ergols moyens | 222,13 kg | 310,29 kg |
| écart apparié (eg − cvx) | | +88,2 kg en moyenne (min +86,4, max +91,0) |
| écart à la porte en fin de freinage | (boîte 30 m / 0,5 m/s) | 15,9–146,7 m, 0,98–2,76 m/s (porte manquée dans 10/10) |
| durée de freinage | 1 800 s | 2 390–2 415 s |
| pas saturés (5 s) | | 10–31 |
| CPU par tirage | ≈ 17–21 s | ≈ 57–70 s (nice 19, machine chargée) |
r_h carte EG : 8,1–58,4 m (convexe : 11,3–31,6 m).

Pertinence Encelade : 4/5. C'est le manque n° 1 du Reviewer : la loi classique pose (aucun crash une fois $t_{go}$ choisi en mode poussée), mais elle consomme environ 40 % d'ergols en plus et dépasse le budget de 274 kg ; le gain de la chaîne convexe, d'environ 90 kg, devient un résultat du papier. Réserve : la loi classique n'est pas optimisée (pas de phase d'approche séparée, pas de cible intermédiaire de type « high gate »), donc l'écart est une borne haute du gain.

### trace=2 (pertinence 4/5, sert au certificat $m_j$ du Théoricien)
Champs et pickle : voir READY_TRACE. Taille ≈ 285 Ko par graine (16 sous-problèmes sur 10 replanifications).

### Q53 (pertinence 3/5)
`floorfix=1` garde la contrainte de plancher linéarisée quand la référence passe sous la surface, au lieu de la sauter en silence ; `n_floor_skip` compte les sauts (champ écrit seulement si l'option reprop ou floorfix est passée). `reprop=1` re-propage la référence de façon non linéaire depuis $\hat x_j$ avec la commande du plan précédent. Implémentée naïvement, l'option rend la RTI infaisable : une référence re-propagée se termine à 1–3 km de la porte, et la boîte molle de 30 m reste une contrainte dure, inatteignable dans la région de confiance $\Delta_j$. Pour que reprop=1 soit testable, il faudrait au minimum $\Delta_j \ge \kappa_\Delta\,\|S_x^{-1} e_N^r\|_\infty$, ou plusieurs itérations SCvx avec élargissement de $\Delta$ (à trancher par le Théoricien).

## (4) Ce qui n'a pas marché
- E-guidance avec $t_{go}$ « ergols minimaux » ou $t_f$ fixé à 1 800 s : écrasement (aff. 4). Cause : l'allumage a lieu à 38,7 km avec environ 210 m/s, et le profil optimal (convexe) est poussée max – vol balistique – poussée max (nominal : poussée à 100 % de 540 à 1 800 s). Un profil linéaire en temps dont le pic reste sous $T_{max}$ ne délivre pas assez de $\Delta v$ à $t_f$ égal, et quand il sature il descend sous la surface (aucune contrainte d'altitude).
- La première version gelait $g$ avec Coriolis : $|a_0(T)|$ n'était pas monotone et $t_{go}$ sautait de 905 à 2 335 s. D'où egcor=0 par défaut.
- reprop=1 : voir §3.
- Durée : un tirage EG dure 57 à 70 s sous la charge actuelle (pas de guidage de 5 s, freinage de 2 400 s), contre ~20 s pour le convexe. La porte 30 m / 0,5 m/s est manquée dans les 10 tirages (aucune contrainte de porte dans la loi, la saturation persiste en fin de freinage) ; c'est la phase verticale V1 qui rattrape (2 dépassements de v_z).

## (5) Livrables (dans $SCRATCH/cycle2/ingenieur/)
- `mc_final_v3.py`, `mc_term_TR.py` (copies modifiées), `seq.py`, `bstar.json`, nominaux `*.pkl` (copiés depuis cycle1).
- `READY_TRACE` (commande d'exemple trace=2) ; `T2_v3.jsonl`, `trace_pkl/NRHO_L2_19{0,1}.pkl`.
- `cmp_ident.py` (contrôle d'identité), `T1_v3.jsonl`, `T1_final_v3.jsonl`, `FINAL_190_191.jsonl`.
- `CMD_EG.txt`, `EG_L2.jsonl` (= EG_L2_a + EG_L2_b), `cmp_eg.py`, `cmp_eg.txt`, `FINAL_190_199.jsonl` ; essais nominaux `EG_nom*.jsonl`, `EG_ign*.jsonl`, `EGv_*.jsonl`.
- `Q53_smoke.jsonl`.
- Patchs : `patch_mc_term_TR.diff` (modifie `docs/recherche/scripts/2026-11-17/cycle1/ingenieur/mc_term_TR.py`) et `patch_mc_final_v3.diff` (crée `docs/recherche/scripts/2026-11-17/cycle2/ingenieur/mc_final_v3.py` à partir de `cycle1/ingenieur/mc_final_v2.py`) ; `git apply --check` OK pour les deux depuis la racine du repo. NB : la copie du repo de `mc_term_TR.py` importe `autonomy/targeting.py`, contrairement à la copie de travail de cycle1 ; le patch est construit sur la copie du repo.

## (6) Papiers inaccessibles / non lus
- Cherry, G. W. (1964), « A general, explicit, optimizing guidance law for rocket-propelled spaceflight », AIAA paper 64-638 : non cherché faute de temps. Il compte comme source de la loi E-guidance.
- Klumpp, A. R. (1974), « Apollo lunar descent guidance », Automatica 10 (un rapport MIT/NTRS existe peut-être) : non cherché. Il compte pour la phase de freinage à poussée maximale et le polynôme quadratique.
- D'Souza, C. (1997), AIAA GNC, « An optimal guidance law for planetary landing » : non cherché. Il compte pour la règle de $t_{go}$ optimal.

## (7) Questions pour Aug
1. Le papier peut-il présenter la loi classique sous la forme « E-guidance + règle de $t_{go}$ à poussée quasi constante » (choix de l'Ingénieur, pas un algorithme publié tel quel), ou faut-il une reproduction fidèle de P63/P64 (quadratique, high gate) ? La seconde demande de lire Klumpp 1974 en entier.
2. Le budget de 274 kg est-il une capacité de réservoirs ferme ? Si oui, la loi classique échoue partout et c'est l'argument principal du papier ; sinon, faut-il rapporter « posé, mais +90 kg » ?
