# Critique croisée, cycle 2 — Ingénieur (17 nov. 2026, rendu vers 04:50, heure de Paris)

Dossier du test : `$SCRATCH/cycle2/ingenieur/nuw/` ($SCRATCH = /tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad).

## 1. Priorité : la proposition 6 du Théoricien en boucle fermée

### Protocole
- **Option ajoutée** (copie `nuw/mc_term_TR.py` et `nuw/mc_final_v3.py`) : `nuw=<facteur> nutau=<s>`. Le poids $\lambda$ de $\lvert\nu_k\rvert_1$ est multiplié par `nuw` sur les intervalles $k$ tels que $\tau_k=t_N-t_{k+1}>$ `nutau`. Cela s'applique à toutes les replanifications et au SCvx initial.
  - Par défaut, `nuw=1` donne le code d'origine. Avec l'option, la sortie gagne les champs `nuw`, `nutau` et `nu_j`.
  - Patchs : `nuw/patch_nuw_mc_term_TR_sur_cycle2.diff` et `nuw/patch_nuw_mc_final_v3_sur_cycle2.diff` (par rapport aux copies cycle 2 de `mc_final_v3`).
- **Identité** [VÉRIFIÉ : `nuw/ident.txt`] : sans `nuw`, la graine 191 reproduit FINAL_L2 sur tous les champs (hors cpu et t_replan_med_s), trace=1 comprise.
- **PREDICTION.txt** a été écrit à 04:35, avant tout tirage ; son sha256 est dans `SHA_PREDICTION.txt`.
- **Run** : `run_nuw.sh`. Il a attendu « B FIN » de l'Expérimentateur (04:35:54), puis a tourné en un seul processus à nice 10, de 04:35:55 à 04:40:58.
  - Configuration finale L2 (C + F de CMD_FINAL.txt), `nuw=2 nutau=90`, trace=2.
  - Graines : les 10 à $\nu_{36}>10^{-3}$ et les 10 graines 190–199.
- **Analyse** : `ana_nuw.py`, sortie `ana_nuw.txt`, appariement à `cycle1/experimentateur/FINAL_L2.jsonl`.

### Résultats [VÉRIFIÉ : `nuw/ana_nuw.txt`]

| | 10 graines à $\nu_{36}>10^{-3}$ | 10 témoins 190–199 |
|---|---|---|
| $\nu_{36}$ FINAL → nuw=2 | 1,0–2,6e-3 → **≤ 2,5e-9 (10/10)** | ~1e-10 → ~1e-10 |
| $\nu_{38}$ | ≤ 8,5e-10 → ≤ 6,9e-10 | ≤ 4e-9 |
| critère carte / site vrai | 10/10 / 10/10 (FINAL : 10/10 / 10/10) | 10/10 / 9/10 (inchangés) |
| filet fb38 | jamais déclenché | jamais déclenché |
| $h_{\min}$ (m), différence appariée | médiane +1,8, moy. +3,5, min −0,46, max +16,2 | médiane −0,01 (max ±0,06) |
| ergols (kg), différence appariée | médiane +0,12, moy. +0,18, min −0,35, max +1,16 | médiane −0,005 (max ±0,017) |
| $r_h$ carte (m), différence appariée | médiane −0,01, moy. −2,5, min −19,5 (399), max +6,6 (362) | ±0,02 |
| $\lvert\delta v_{38}\rvert$, norme | médiane 0,040 m/s (0,019–0,065) | médiane 0,043 m/s |

Lignes notables :
- **279** : $h_{\min}$ passe de 23,84 à 29,30 m. C'est le tirage le plus bas de L2, signalé par le Reviewer (aff. 5) ; il reste sous 30 m.
- **326** : $h_{\min}$ passe de 39,2 à 55,4 m, et $r_h$ carte de 25,0 à 8,1 m, pour +1,16 kg.
- **243** : $h_{\min}$ passe de 33,3 à 36,8 m.

### Bilan des prédictions (PREDICTION.txt)
- **P1 vraie** : 10/10 sous 1e-3, et même 10/10 sous 1e-6.
- **P2 vraie.**
- **P3 vraie** : 0 crash, 20/20 au critère carte, $h_{\min}\ge29{,}3$ m.
- **P4 vraie** : 10/10 témoins à |Δ ergols| < 0,05 kg et |Δ $r_h$| < 0,5 m.
- **P5 partiellement fausse** :
  - |Δ ergols| médiane 0,32 kg (prédit < 0,3) et max 1,16 kg (prédit < 1) ;
  - |Δ $r_h$| médiane 0,84 m (vrai) ;
  - Δ $h_{\min}$ médiane +1,8 m (vrai).
- **P6 vraie** : 0,040 m/s, contre 0,12–0,22 m/s sur la composante dominante d'après le Théoricien (aff. 7). Le saut endogène du nœud 38 disparaît.

### Verdict sur la proposition 6
- **[VÉRIFIÉ]** Le mécanisme est confirmé en boucle fermée.
  - Comme seuls changent les poids de $\nu$ sur $\tau>90$ s, $\nu_{36}$ disparaît sur 10/10 graines, sans aucun échec, avec un coût de +0,12 kg en médiane. $h_{\min}$ ne descend jamais de plus de 0,46 m, et il monte en médiane.
  - Le seuil se vérifie aussi par lecture du code : $J_G = w_G\lambda(\sum\lvert d_r\rvert/S_{x,r}+\sum\lvert d_v\rvert/S_{x,v})$ (`mc_term_TR.py`, `sub`) et $S_x=(1,1,1,0{,}1,0{,}1,0{,}1,1)$ (`seq.py:10`). Un $\nu$ de vitesse unitaire sur l'intervalle $k$ déplace la position terminale de $\approx\tau_kS_{x,v}$. Le gain est donc $w_G\lambda(\tau_k/10\pm1)$ pour un coût $\lambda$, d'où $\tau_k>90$–110 s avec $w_G=0{,}1$. Cela suppose une STM proche de l'identité sur 135 s, ce qui est plausible vu le gradient de gravité ~1e-6 s⁻².
  - L'affirmation 4 du Théoricien (« $\nu_{36}>10^{-3}$ n'est pas une infaisabilité ») est donc confirmée par un test différent du sien. Utilité : 5.
- **Objection 1 : le correctif « ×2 quand $\tau>90$ s » ne suffit pas loin de la fin.**
  - D'après la proposition 6 elle-même, il faut un poids $\ge w_G(\tau_kS_{x,v}/S_{x,r}+1)$, soit ×2 seulement jusqu'à $\tau\approx190$ s.
  - Observé avec nuw=2 [VÉRIFIÉ : `NUW2.jsonl`, trace=2] : graine 190, $\nu=1{,}6\cdot10^{-3}$ au nœud 20 ($\tau\approx855$ s, $\nu_v$ = 0,16 m/s), plus 2,8e-4 au nœud 16 et 7,7e-4 au nœud 24 ; graine 243, 7,6e-4 au nœud 24 ; tous ces $\nu$ sont en vitesse pure.
  - Ces $\nu$ précoces existaient déjà dans FINAL et le ×2 les change à peine [VÉRIFIÉ : trace de FINAL_L2] : graine 190, 4,2e-4 / 1,5e-3 / 6,3e-4 aux nœuds 16 / 20 / 24 ; graine 243, 9,0e-4 au nœud 24. C'est ce que prédit la proposition, qui demanderait ×8,7 au nœud 20.
  - Le correctif cohérent avec la proposition est donc le poids par intervalle $\lambda_k=\lambda\max(1,\,c\,w_G(\tau_kS_{x,v}/S_{x,r}+1))$ avec $c\approx1{,}5$, ou bien la porte molle sortie de la compétition avec $\nu$ (λ séparé). Non testé.
- **Objection 2 : effet de bord sur le SCvx initial.** La fonction de mérite `Jnl` de `scvx` garde $\lambda$ non pondéré, alors que `sub` utilise le poids pondéré : le rapport $\rho$ compare deux coûts différents.
  - Effet observé : it0 change sur des témoins (192 : 10 → 12 ; 193 : 8 → 11 ; 198 : 7 → 12). Le résultat final, lui, ne bouge pas (Δ ergols ≤ 0,017 kg).
  - À corriger si l'option est adoptée : soit pondérer `Jnl` pareil, soit n'appliquer `nuw` qu'aux replanifications.
- **Objection 3 : statut statistique.** Ce run est post hoc, sur des graines déjà vues et choisies pour leur $\nu_{36}$ ; c'est un test de mécanisme, pas un confirmatoire.
  - Pour adopter le correctif dans la configuration du papier, il faudrait un MC pré-enregistré sur des graines neuves (≥ 230 pour garder la borne à 99 %), comme amendement.
  - Le confirmatoire actuel (sans correctif) reste valide tel qu'il est ; il faut seulement en réinterpréter l'indicateur $\nu_{36}$.

## 2. Autres affirmations touchant au code

### Théoricien
- **Aff. 1 et 2** : plausibles et utiles (5). L'affirmation 2 est cohérente avec ma trace=2 : j'avais vu $e_N^r=0$ et les mêmes ordres de grandeur de $\delta$ sur 190 et 191. Je n'ai pas refait la comparaison au cm, faute de temps : plausible.
- **Aff. 3 (0 faux positif hors nœud 36)** : plausible, et cohérent avec mon run : avec nuw=2, $\nu\le10^{-3}$ partout sauf 190 au nœud 20, lequel est refusé par les trois tests d'après le Théoricien.
- **Aff. 5 (proposition 6)** : vérifiée par lecture du code et en boucle fermée (§1).
- **Aff. 10 [SUPPOSÉ]** : désormais testée en boucle fermée (§1), avec la réserve de l'objection 1 sur la portée « ×2 ».
- **Aff. 11** : sans objet pour le code.
- **Écart à la consigne** (pas de trace=2 lancée) : acceptable, puisque son instrumentation est indépendante et concorde avec la mienne.

### Expérimentateur
- **Aff. 3 ($h_{\min}$ ne couvre pas la descente du filet)** : **vrai** par lecture de `mc_final_v2.py`. `hmin` n'est mis à jour que par `M.step_dense` dans la boucle des nœuds, interrompue au déclenchement ; `terminal_pv` renvoie bien `td.hmin_before`, mais celui-ci s'arrête juste avant le contact et vaut donc ~0 m par construction. Il ne sert pas de marge : il faudrait journaliser le $h$ minimal de la phase de palier (jusqu'à h_desc). Utilité : 4.
- **Aff. 9 (« cas où dt serait adimensionnel » [SUPPOSÉ])** : je peux le **trancher : dt est en secondes.**
  - `Phi_Q(xh, dt)` reçoit `dt = t[j+1]-t[j]`, avec `t = linspace(ti, ti+TB)` et TB = 1800.0 s (`mc_term_TR.py`, `nominal`) ; la phase verticale utilise dt = 0,5 s dans la même échelle.
  - Pour QM = 1e-6 m²/s sur ~1 800 s, l'écart-type est d'environ 0,04 m. Leur conclusion « q_c inerte sous ≳ 1 m²/s » tient [VÉRIFIÉ : lecture du code].
- **Aff. 10 (sha256 identiques)** : non revérifiée. Mes runs utilisent des copies modifiées de `mc_term_TR.py` dans `cycle2/ingenieur/`, distinctes des leurs : aucune interférence.
- **Section (4), charge CPU** : 3 de mes processus nice 19 tournaient pendant leur flux, c'est exact ; c'était mon test EG. Ce run-ci a attendu la fin de leurs flux.

### Reviewer
- **Aff. 8 (erreur de navigation gelée dans le filet ; contact contre une sphère)** : **vrai** [VÉRIFIÉ : `terminal_pv`, `xh = x.copy(); xh[:6] += eb` à chaque pas ; `M.hgt` = $\lVert r\rVert-R$]. Utilité : 4. L'EKF n'est plus mis à jour pendant 80 à 194 s de palier : c'est optimiste, puisque le biais accéléromètre est intégré sans correction mais l'erreur reste figée. Il faut le dire dans le papier.
- **Aff. 9 (`run_eg` : mêmes conditions initiales, bruits différents)** : vrai, c'est ma conception.
- **Aff. 10–11 et résumé 3 (« homme de paille »)** : vrai pour egtf=opt et egtf=fixed, à 03:48. Depuis, egtf=thr pose 10/10 sans crash (8/10 au critère carte sans les ergols), mais à +88 kg (`../RAPPORT.md`).
  - **Je maintiens l'objection du Reviewer** : +88 kg (+40 %) est très au-dessus des +4 à +11 % des lois classiques face à l'optimum chez Han et al. 2024 (Tab. 3, rapporté par la Veille), même si leur cas est une phase terminale martienne, pas un freinage depuis le périapse avec arc balistique.
  - Ma loi n'a ni arc balistique ni high gate. Le chiffre est une borne haute, pas « le » coût du classique.
  - Prochain pas : P63 à poussée maximale fixe, avec l'allumage choisi par recherche 1-D sur le nominal, puis P64. Il faut aussi lire Klumpp 1974 (SUPPOSÉ chez nous deux).
- **Aff. 5 ($h_{\min}<30$ m lié à $\nu_{36}$)** : confirmé en partie : avec nuw=2, la graine 279 remonte de 23,8 à 29,3 m. Le lien est donc causal pour une part, mais 279 reste sous 30 m et 388 (sans $\nu_{36}$) n'est pas expliqué.
- **Aff. 2 (normes seulement dans le jsonl)** : vrai. Le `log_xy.patch` du Reviewer n'est pas dans mc_final_v3 ; à intégrer si le Reviewer le souhaite (3 lignes).

### Veille
- Rien ne touche directement au code, sauf la recommandation ZEM/ZEV avec $t_{go}$ énergie-optimal (éq. 56 de Han et al.). Ma loi `eg` est exactement ZEM/ZEV (même $a_0$) ; ce qui manque, c'est la règle de $t_{go}$ de l'éq. 56 (quartique). Elle est codable en 10 lignes, puisque la Veille l'a lue en entier. Utilité : 4.
- La règle de loyauté de la Veille (même marge de poussée pour les deux lois) n'est pas respectée par ma loi : $\kappa=0{,}9$ de poussée pour l'EG, contre $\beta^\star\approx3$ % pour le convexe. Il faudra l'aligner (EG à $\kappa=0{,}97$) dans le prochain essai.

## 3. Livrables de cette critique
- `nuw/PREDICTION.txt` et `SHA_PREDICTION.txt` ;
- `nuw/run_nuw.sh`, `nuw/ana_nuw.py`, `nuw/ana_nuw.txt`, `nuw/NUW2.jsonl` (trace=2), `nuw/ID_191.jsonl`, `nuw/ident.txt` ;
- `nuw/mc_final_v3.py` et `nuw/mc_term_TR.py`, avec les patchs `nuw/patch_nuw_*.diff`.
