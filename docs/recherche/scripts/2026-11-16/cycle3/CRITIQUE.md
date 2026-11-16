# Critique croisée, cycle 3 (16 nov. 2026, ~05:10 CET)

Relecture sur les fichiers bruts. Script indépendant : `cycle3/critique/chk.py` (je n'ai pas réutilisé `prereg.py`). Aucun MC lancé, repo non modifié.

## 0. Antériorité du pré-enregistrement
- `PREREG.txt` : mtime 03:28:41 UTC, soit 04:28:41 CET. Le premier MC (`progress.txt`, « BS 120 ») démarre à 04:28:56, 15 s plus tard. Le critère précède donc les résultats [VÉRIFIÉ : `ls --full-time` + `progress.txt`].
- Le script d'analyse `prereg.py` date de 04:30:25 CET, après le début du MC. Il code exactement le critère de `PREREG.txt` : succès ET $h_{\min}>10$ ; borne CP unilatérale ; McNemar exact. Écart mineur, sans conséquence [VÉRIFIÉ : lecture].
- Deux déviations documentées :
  - blocs de 20 réduits à 10 (`CMDS2.txt`, 04:32) ;
  - arrêt à 189, à une frontière de bloc, pour l'heure limite (`CMDS3.txt`).
  Aucune ne dépend des résultats [SUPPOSÉ : rien n'indique un arrêt au vu des données].

## 1. Recalcul, Reviewer (graines 120–189, n = 70 appariées)
Tous les chiffres sont reproduits à la décimale près [VÉRIFIÉ : `chk.py`] :
- Site vrai : 67/70 [88,1 ; 98,5] pour β\* et 65/70 [84,3 ; 96,9] pour V1.
- Repère carte : 70/70 [94,8 ; 100] pour β\* et 68/70 pour V1.
- H&B 90 % : 96,8 / 90,7 / 92,6 / 87,2 %.
- $P(h_{\min}<10)$ : 0/70, CP90 unilatérale sup 3,24 % pour β\* ; 2/70, 7,42 % pour V1.
- Crashs V1 : graines 158 et 161 ($h_{\min}$ −9,1 et −28,7 m). Aucun crash β\* ; $h_{\min}$ min β\* = 30,75 m.
- $\nu_{36}>10^{-3}$ : 14 → 2, discordants 12/0, p = 4,88·10⁻⁴.
- Ergols : Δ = +0,37 ± 0,45 kg (écart-type de la moyenne).
- Cumul 40–189 (cycle 2 BS + cycle 1 V1map) : rejoué avec `prereg.py`, chiffres identiques (139/150, 149/150, 5/0 p = 0,0625, 24/0 p = 1,2·10⁻⁷).

## 2. Appariement
**V1/β\* L2.** Les deux variantes utilisent le même `mc_ekf.py` (identique à celui du cycle 2 et à la copie du Théoricien, vérifié par `diff`), le même `mc_term_TR.py` et le même `bstar.json`. Les graines sont les mêmes : 120–189, sans doublon ni graine orpheline. Les tirages exogènes sont égaux au bit près ($d_{0,r}$, $d_{0,v}$, `bmap_h`, `bmap_z` : écart max = 0). Le nominal pkl a un md5 différent de celui du cycle 2, mais ses tableaux sont identiques ; seul le champ `cpu` change [VÉRIFIÉ].

**Nuance.** V1 n'a pas « seulement bprof en moins ». Sans `bprof`, le code prend `beta` par défaut (0,03) avec le profil linéaire $0{,}03(1-j/N)$, alors que β\* tient 0,02995 constant jusqu'au nœud 24. C'est bien la définition de V1 (identique à `V1map` du cycle 1), donc l'appariement est exact. Il faut seulement le dire.

**P3 (Théoricien).** Mêmes graines (40–79), mêmes tirages exogènes, même nominal (`nominal_Halo_P3_L1.pkl` : 6,417 m/s ; 5,301 + 211,991 kg ; `feas`) [VÉRIFIÉ].

## 3. Jugement des affirmations
| Affirmation | Verdict | Utilité | Objection principale |
|---|---|---|---|
| R : V1 s'écrase 2 fois sur 70, β\* jamais | vérifié | 5 | Comparaison V1/β\* : 2/0, p = 0,5. Seul, cela ne prouve pas que β\* est meilleur. |
| R : « V1 est disqualifié » | plausible (voir ci-dessous) | 4 | Sur les seules graines confirmatoires : crash V1 2/70, borne CP90 inf 0,76 % < 1 %. Cela ne disqualifie donc pas V1 par rapport à une exigence de 99 %. En revanche, $h_{\min}<10$ en cumul (6/150) donne une borne CP90 inf de **2,1 % > 1 %** : V1 est disqualifié sur le critère (ii), mais avec 40–119 non pré-enregistrées. L'argument fort est mécaniste (ci-dessous), pas le comptage. |
| R : mécanisme « $\nu_{36}$ ET $\nu_{38}$ » | vérifié (n = 2) | 4 | Sur les 14 V1 à $\nu_{36}>10^{-3}$, $\nu_{38}>10^{-3}$ apparaît **uniquement** sur 158 et 161, qui ont aussi les deux plus grands $\nu_{36}$ (5,8 et 5,5·10⁻³ ; les autres sont ≤ 3,5·10⁻³). Les 12 autres ont $\nu_{38}\le 2\cdot10^{-9}$ et se posent. Un seuil vers $\nu_{36}\approx 5\cdot10^{-3}$ est suggéré, pas établi. Contre-indice : $e_z(36)$ vaut 11,8 et 15,5 m, mais la graine 170 a 12,1 m sans crash. |
| R : $\nu_{36}$ 14 → 2, p = 4,9·10⁻⁴ | vérifié | 5 | Critère (iii) pré-enregistré, et réplique du cycle 2 : c'est le résultat solide. β\* garde 2/70 (149, 161), CP90 sup 7,4 %. |
| R : ergols +0,37 kg | vérifié | 2 | La moyenne est biaisée par les crashs V1 (251 kg « non posé ») : rapporter la médiane +0,71 kg. |
| T : Newton P3 non convergé (59 it., 1,64 km) | vérifié | 5 | `diag_target.txt`. `seq.target` échoue en silence : défaut du package à corriger (Q3). |
| T : homotopie 6,417 m/s / 217,29 kg | vérifié | 5 | Identique au 13 nov. (`mk_nom.txt`, pkl). |
| T : P3 37/40 (vrai), 40/40 (carte), marge 43,2 kg | vérifié | 4 | V1 fait **exactement pareil** (37/40, 40/40, marge 44,4 kg) : P3 ne départage rien sur le critère binaire. Seul $\nu_{36}$ 9 → 2 (p = 0,0156) discrimine. β\* coûte +1,31 kg [0,86 ; 1,75]. |
| T : « CP90 ≤ 0,072 » et « 299 pour 1 % » | **faux (convention)** | 3 | 0,072 = $1-0{,}05^{1/40}$, c'est la borne unilatérale **95 %**. En unilatéral 90 % (convention de `PREREG.txt` et `cycle2/CRITIQUE.md`), c'est **0,056**. De même, H&B à 90 % donne 230, pas 299 (299 correspond à 95 %). Harmoniser. |
| T : graine 109 = erreur $e_{v_z}$ +0,21 m/s due au biais TRN non modélisé | plausible | 4 | Signes vérifiés ($e = \hat x - x$ ; $e_z$ de −45,7 à −3,6 m ; $e_{v_z}>0$ ⇒ le vrai descend plus vite). La bascule TRN → altimètre vers 1,9 km est vérifiée par l'algèbre ($1+0{,}01h=20$). Mais **n = 1 graine**, et il n'existe aucun contrefactuel : ni 109 sans biais vertical de carte (absente de `Z_nomap`/`V1nomap`), ni EKF avec états de biais. La causalité reste [SUPPOSÉ]. |
| T : borne 1-D réfutée | vérifié (sur 109) | 3 | Correct, mais elle était déjà présentée comme condition nécessaire 1-D uniquement. |

## 4. Statut
- **[PUBLIABLE]**
  - (iii) β\* réduit $\nu_{36}>10^{-3}$ en apparié, de façon répliquée : 24/0 sur 150, dont 12/0 confirmatoires (p = 4,9·10⁻⁴), et 7/0 sur P3.
  - Diagnostic du nominal P3 (Newton non convergé) et nominal homotopique.
  - Mécanisme de crash V1 = double infaisabilité 36 et 38, comme observation descriptive.
- **[À CONSOLIDER]**
  - Fiabilité β\* : crash 0/150, CP90 sup 1,5 % ; $h_{\min}<10$ 1/150, CP90 sup 2,6 % ; carte 149/150, H&B 97,4 %. On est loin de 99 %.
  - Supériorité binaire β\* > V1 : 5/0, p = 0,0625, non significatif.
  - P3 avec n = 40 seulement.
  - Cause de la graine 109.
  - Précision au **site vrai** : elle est bornée par le biais de carte (3/40 à 11/150 en `rh`), ce qui rend 99 % inatteignable sans estimer ce biais.

## 5. Run du 17 (plan)
1. **β\* seul**, graines neuves 190+. Critère figé avant le run : repère carte ET $h_{\min}>10$, plus aucun crash. Objectif : **n ≥ 230 sans échec** par orbite (L2 puis P3), ce qui démontre 99 % à 90 % de confiance (Hanson & Beard, $0{,}1^{1/230}=0{,}990$). Avec 1 échec, il faut **n = 388** : prévoir la règle d'arrêt à l'avance. Coût : ~15–40 s par graine, soit 1–2,5 h par orbite et par processus.
2. **V1 apparié sur un sous-ensemble** (≥ 150) pour (iii) et les crashs. Le McNemar binaire est sans puissance tant que les discordants restent < 6 : ne pas en faire le critère principal.
3. **Contrefactuels graine 109** (2 MC d'une graine) :
   - `smapz=0`, pour tester si le biais vertical de carte est la cause ;
   - un EKF avec états de biais TRN, s'il est prêt.
   Rejouer aussi 158 et 161 avec `no38=1` et avec un rejet/abort si $\nu_{38}>10^{-3}$.
4. Harmoniser les conventions entre agents : CP **unilatérale 90 %** partout. Rapporter la médiane des ergols et exclure les « non posés » de Δ ergols.
