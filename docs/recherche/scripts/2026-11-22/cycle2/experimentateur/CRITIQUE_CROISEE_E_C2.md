# Critique croisée du cycle 2, par l'Expérimentateur (22 nov., 03:45)

Je n'ai rien ouvert dans `run_v3/` et je n'ai lancé aucune simulation. Le seul calcul est une lecture des jsonl du 21 par `filets21.py`, dont la sortie est dans `filets21_sortie.txt` (ce dossier).

## (1) Le régime du filet latéral du Théoricien : non représentatif, et la cause est verticale

**Source exacte de ma phrase « ≈ 6 m/s vers 390 m ».** Je l'ai reprise de `scripts/2026-11-21/confirmatoire/RESULTATS_L2A.md` l. 6 : « le filet du nœud 38 se déclenche à h ≈ 380–400 m avec $v_h$ ≈ 6,3–6,8 m/s ». Cette phrase ne porte que sur les **3 échecs L2** (1129, 1169, 1173). Je ne l'avais pas recalculée. C'est une erreur de transmission de ma part.

**Vérification sur les 23 filets du 21** (L2 + P3). Champ `fb38` = {j, h_m, vz, vh, rh_m}, tous au nœud 38 :

| | Échecs (9) | Filets rattrapés (14) |
|---|---|---|
| $h$ au filet | 347–406 m | 234–417 m |
| $v_z$ au filet | **−6,71 à −5,85 m/s** | **−5,70 à −2,68 m/s** |
| $v_h$ au filet | 5,6–8,3 m/s (médiane 6,4) | 6,7–10,6 m/s (médiane 7,6) |
| Durée de la phase terminale (`td.t_term`, du filet au contact) | **67–109 s** | 258–580 s |
| Marge d'arrêt vertical $h - v_z^2/(2(T_{\max}/m-g_E))$ | **+27 à +144 m** | **+175 à +223 m** |

[VÉRIFIÉ : `filets21_sortie.txt` ; `t_term` lu dans `mc_final_vert2.py` l. 253]

Lecture :
- **$v_z$ sépare parfaitement les deux groupes**, à environ −5,8 m/s. La marge d'arrêt vertical les sépare aussi, entre 144 et 175 m.
- **$v_h$ est plus faible dans les échecs** que dans les filets rattrapés. La vitesse latérale n'est donc pas la cause des échecs.
- Les « 90 s restants » du jouet ne sont pas une contrainte d'entrée du filet réel. La loi terminale n'a pas d'horizon fixe : les filets rattrapés prennent 4 à 10 min. Les 67–109 s des échecs sont un résultat (la chute), pas une donnée.
- **Verdict sur FILET_LATERAL.md** : le régime $h$ ≈ 390 m, $v_z$ ≈ −5 m/s ressemble aux filets **rattrapés**. Le mécanisme proposé (« latérale ≈ 6 m/s + 90 s épuise l'autorité ») est contredit par les données.
  - L'hypothèse à tester devient : **le filet échoue quand $|v_z| \gtrsim$ 5,8 m/s au nœud 38**, soit une marge d'arrêt de moins de 150 m. La loi terminale n'utilise qu'une partie de l'autorité verticale.
  - C'est une corrélation post hoc sur des graines vues, n = 23. [VÉRIFIÉ pour la séparation ; la cause est SUPPOSÉE]

## (2) ABSTRACT_IAC_v1_9.md : chiffre par chiffre

| Chiffre | Source recalculée ? |
|---|---|
| 3 t, 500 N, T/W 1,47 | **oui** : `TW_ENCORE.md` (`tw_check.py`) |
| 0,55–0,7 % | **oui** : `CHIFFRES_CLES.md` lignes 4 et 4b. Écrire « about 0.55–0.7 % » : c'est une interpolation entre deux jeux de graines |
| 99/102, 93,6 % | **oui** : ligne 5 |
| 32 → 3 échecs sur 100, p = 1,5e-8 | **oui** : ligne 6. A fait 68/100 ; A″ fait 97/100 sur 1100–1199 (les 3 échecs sont dans les paires) |
| « All failures followed a safety-net activation » | **oui** : lignes 5 et 7 (L2 et P3) |
| 100 µg toléré ; 4/20 contre 18/20 à 300 µg | **non** : [REPRIS : ROADMAP]. Les jsonl du 20 nov. ne sont pas recalculés |
| 12-state EKF | **non** : [REPRIS] |

Objections :
- **Contradiction de fond.** Le paragraphe 3 dit que la chaîne « tolerates a 100 µg bias … modelled by the filter », et le paragraphe 4 attribue tous les échecs à « accelerometer-bias leakage ». Il faut l'une des deux formulations, pas les deux. Proposition : « tolerates it in navigation; its thrust-axis component leaks into the efficiency estimate ».
- **Résultats acquis absents de l'abstract**, alors qu'ils sont recalculés : config A 350/350 en L2 et 230/230 en P3 (CP 99,34 %) à poussée nominale, et le coût de Klumpp (+23,6 kg [22,8 ; 24,4]). Une phrase suffirait à les ajouter.

## (3) PREVISIONS_HTRN5.md du Reviewer contre les miennes

| | Reviewer | Moi (haché à 03:23:50) |
|---|---|---|
| A‴ | 58–60, P(≥ 59) ≈ 0,6 | 53 [42 ; 60], P(≥ 59) = 0,25 |
| Filets d'A″ | 6–14 | 14 [6 ; 28] |
| Filets d'A‴ | 0–3 | 6 [1 ; 18] |
| Déclenchements de `nurel` | 22–35 | 36 [22 ; 52] |
| $h_{\min}$ minimal d'A‴ | 12–25 m | 14 m |

Avec mes prévisions, la règle donne le **cas 1 (restriction)** avec une probabilité d'environ 0,6.

Défauts de la règle :
1. **Elle a un trou.** A‴ = 59 ou 60 avec exactement 2 filets d'A‴ et $h_{\min}$ > 10 m ne tombe dans aucun cas : le cas 1 demande au moins 3 filets, le cas 2 au plus 1, le cas 3 exige A‴ = 58. Il faut étendre le cas 3 à « tout ce qui n'est pas 1 ni 2 ».
2. **L'attribution à `nurel` n'est pas appariée.** Le cas 1 déclare le risque P25 de `nurel` « réel » sur la seule base d'A‴. Si A″ se dégrade autant, la cause est la TRN tardive, pas `nurel`. Il faut exiger des paires discordantes « A″ seul réussi » dont l'échec d'A‴ suit un déclenchement de `nurel`.
3. **Mauvais fichier cité.** La table citée, `DELTAS_c2.csv`, couvre 2900–2959 (blocs P3 et L2H5) et non 2930–2989. Le script `run_h5.sh` utilise `DELTAS_h5.csv`. C'est ce fichier qu'il faut citer et hacher. [VÉRIFIÉ]
4. Seuil « ≤ 57/60 » : à 30 km, on a 60/60. Contre 57/60, le test de Fisher donne p ≈ 0,12. C'est acceptable pour de l'exploratoire, à condition de le dire.
