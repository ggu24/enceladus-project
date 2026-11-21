# Confirmatoire de A″, blocs L2 et A (21 nov. 2026) — résultats pré-enregistrés

Calculés par `stats_conf.py` (haché 02:17:57) et recalculés par `chk_conf.py` (Reviewer, haché 02:24:37) : **identiques** (`res_L2A/STATS_L2A.txt`, `res_L2A/CHK_L2A.txt`). Le bloc P3 tourne encore, en aveugle.

- **Futilité déclenchée** (v2c C2, comptage unique à « L2 1190 fin », 02:46:25) : $k_f$ = 3 échecs sur 1100–1199 ⇒ L2 arrêté à 02:46:42 (`FUTILITE.txt`). n analysé = 102 tirages contigus (1100–1201).
- **H1 (L2) : REJETÉE.** 99/102, $\underline p_{90}$ = 93,6 %. Échecs : 1129 ($\delta$ = +1,47 %), 1169 (+1,41 %), 1173 (**−1,12 %**). Les trois par le même mécanisme : **le filet du nœud 38 se déclenche** à $h$ ≈ 380–400 m avec $v_h$ ≈ 6,3–6,8 m/s, et l'atterrissage se fait à $\lvert v_z\rvert$ = 1,6–3,2 m/s, $v_h$ = 0,9–2,4 m/s. Ce n'est pas un problème de $h_{\min}$ (≥ 380 m au filet).
- **Co-critères L2** : (a) site vrai 91,2 % [85,1 ; 95,3] ; (b) $h_{\min}\ge$ 20 m 102/102 (min 23,3 m) **tenu**, contrairement à la prévision ; (c) **filet 9/102 = 8,8 % [4,7 ; 14,9], seuil 2 % non tenu** ; (d) 3 crashs ; (e) 5 replis (a) ; (f) $\lvert\hat\delta_{\text{final}}-\delta\rvert$ médiane 0,03 %, max 0,09 % ; (g) ergols sans pente avec $\delta$ ; (h) 11 tirages avec dépassement de $T_{\max}$ (≤ 1,8 %).
- ~~Les 9 filets ont tous une erreur vraie à la porte de 8,1–9,4 m/s~~ **Corrigé le 21 nov. à 03:20 (Ingénieur, Expérimentateur, Reviewer)** : quand le filet se déclenche, la boucle s'arrête au nœud 38 et `gate_err_*`, `nav_gate`, `fuel_brk` sont calculés **au nœud 38**, 90 s avant la porte (code l. 376, 386, 418–420) : ce n'est pas un raté de porte mesuré. Les filets sont bien hors trajectoire : 360–408 m au nœud 38 contre 242 m (médiane des autres). *[post hoc]*
- **Bras A** : 68/100 ; strate D (δ ≥ 0,5 %) 7/39, strate B 61/61.
- **H2 : confirmée.** 100 paires, A″ seul 30, A seul 1, McNemar exact unilatéral p = 1,5e-8 (prévision du plan : p < 1e-8). Ergols A″ − A : −1,93 kg [−3,52 ; −0,33] (paires avec contact des deux) ; strate N : −0,41 [−1,95 ; +1,12].
- **Prévisions** : Reviewer P(≤ 1 échec en L2) ≈ 0,6 — fausse ; échec attendu du co-critère $h_{\min}$ — faux (tenu) ; A ≈ 35 échecs — 32 (juste).
- *[post hoc, exploratoire — ce n'est pas une cause établie]* Diagnostic du cycle 2 dans `journal/2026-11-21.md` (biais d'accéléromètre qui contamine $\hat\delta$ avant la TRN) ; tests de vérification hachés avant tirage dans `scripts/2026-11-21/cycle2/`.

## Bloc P3 (terminé à 03:48:02, 230/230 tirages, aucune ligne ERREUR)

- **H1′ (P3) : REJETÉE.** 224/230, $\underline p_{90}$ = 95,5 %. 6 échecs (1509, 1513, 1534, 1592, 1643, 1701 ; δ de −0,82 % à +1,85 %, dont 2 en sur-poussée), **tous par le filet du nœud 38** puis un contact hors des limites de vitesse. Les deux scripts concordent (`res_all/STATS_ALL.txt`, `res_all/CHK_ALL.txt`).
- Co-critères P3 : (a) site vrai 92,2 % [88,6 ; 94,9] ; (b) $h_{\min}\ge$ 20 m 229/230 (min 19,96 m) **tenu** ; (c) filet 14/230 = 6,1 % [3,7 ; 9,4], seuil 2 % non tenu ; (e) 9 replis (a) ; (f) $\lvert\hat\delta_{\text{final}}-\delta\rvert$ médiane 0,03 %, max 0,13 %.
- **Nominal P3 recalculé (v2c C5)** : $\Delta V$ = 6,417 349 m/s, erreur au périapse 4,5e-6 m, identique au 20 nov. (écart < 1e-6 m/s) ; sha `11dcaaa3…` (`res_all/SHA_ALL.txt`).
- Prévision du Reviewer (écrite à 03:12 avant de voir P3) : 3–8 échecs, filet 5–12 % : **juste**.
- **P3 est un test hors échantillon du diagnostic du cycle 2** (hypothèse hachée à 02:58, avant que P3 soit lu) : voir le cycle 3 du journal.
