# Rapport du Théoricien, 16 nov. 2026, cycle 2 (halo P3)

Dossier : `/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle2/theoricien/`. Le repo n'a pas été modifié. J'ai lancé un seul MC, sous `nice -n 10` ; la commande est dans `CMDS.txt`.

Sigles : MC (Monte-Carlo), SCvx (programmation convexe séquentielle), NRHO (orbite de halo quasi rectiligne).

Aucun nouveau symbole.

## (1) Résumé

1. **Nominal halo P3 L1 faisable sans changer le code**, avec la copie du Reviewer et `orb="Halo P3 L1"`.
   - La borne de 9 h ne bloque pas : périapse à 21 838 s, et 21 816 s avec une borne de 40 h.
   - Δv de désorbitation : **28,7 m/s** (L2 : 6,58 m/s).
   - Ergols : désorbitation 23,6 kg, freinage 214,1 kg, soit **237,7 kg au total** (L2 ≈ 220 kg).
2. **V1 sur P3** (cas dégradé, biais de carte 40/60 m, graines 40–59 appariées à L2), sous le critère pré-enregistré (succès existant ET $h_{\min}$ > 10 m) :
   - site vrai : **19/20** [Wilson 0,764 ; 0,991] ;
   - repère de la carte : **20/20** [0,839 ; 1].
3. **L2, mêmes graines, même critère** : 17/20 au site vrai et 19/20 dans le repère de la carte. La graine 40 y passe à $h_{\min}$ = 0,9 m. McNemar : P3 seul 2, L2 seul 0, p = 0,5.
4. **Sur P3** :
   - $h_{\min}$ minimal : 17,9 m ;
   - $\nu>10^{-3}$ : 4 cas, tous au nœud 36 ;
   - ergols médian / max : **244 / 265 kg**, contre 220 / 224 kg sur L2. La marge sous la limite de 274 kg tombe à 9 kg.
5. **Le terme de défaut dans le lemme (tâche 2) n'est pas fait**, faute de temps.

## (2) Affirmations

1. [VÉRIFIÉ : exécution de `A.time_to_periapsis` avec des bornes de 9 h et de 40 h] Le périapse de P3 depuis l'apoapse est à ≈ 6,07 h. La borne de 9 h ne tronque rien. Le SCvx joint du 13 nov. donnait une durée de 22 738 s (`2026-11-13/cycle4/theoricien/joint_P3.log`, dernière ligne), ce qui est cohérent.
2. [VÉRIFIÉ : sortie de `nominal()`] Nominal P3 :
   - `feas=True` ;
   - $m_{\text{fin}}$ = 2762,3 kg ;
   - Δv de désorbitation 28,70 m/s ;
   - ergols : 23,63 kg de désorbitation et 214,10 kg de freinage.

   Avec les mêmes $t_{\text{lead}}$ = 960 s et $h_p$ = 2 km que L2 (non re-réglés), le nominal reste faisable. Le SCvx joint du 13 nov. donnait 216,5 kg au total : le découpage séquentiel, sans optimisation de $t_{\text{lead}}$ ni de $h_p$, coûte donc environ 21 kg. [Écart VÉRIFIÉ ; sa cause est SUPPOSÉE]
3. [VÉRIFIÉ : `st_P3.txt`] Résultats du MC P3, n = 20 :

   | | P3 | L2 (`cycle1/reviewer/V1map_L2.jsonl`, graines 40–59) |
   |---|---|---|
   | succès au site vrai, critère pré-enregistré | 19/20 | 17/20 |
   | succès dans le repère de la carte | 20/20 | 19/20 |
   | seul échec | graine 42, `rh` (biais de carte) | 40 ($h_{\min}$ = 0,9 m), 42 et 57 (`rh`) |
   | $r_h$ vrai, médiane / max | 56,7 / 147,2 m | 62,3 / 129,2 m |
   | $r_h$ carte, médiane / max | 21,5 / 46,7 m | 20,6 / 40,8 m |
   | $h_{\min}$ minimal | 17,9 m | 0,9 m |
   | ergols, médiane / max | 244,1 / 265,1 kg | 219,7 / 224,4 kg |
4. [VÉRIFIÉ : traces] Sur P3, $\nu>10^{-3}$ apparaît uniquement au nœud 36, dans 4 cas sur 20 : P25 est présent, mais sans perte de sûreté sur ces graines. Le nominal P3 passe à environ 30 m au nœud 39, contre 120 m pour L2. [VÉRIFIÉ : `hgt` du nominal] Le profil de fin est donc différent, et il faudrait vérifier que le plancher de 40 m y est actif. [SUPPOSÉ]

## (3) Pertinence

**P3 est une vraie deuxième orbite**, avec un Δv de désorbitation 4,4 fois plus grand. Le candidat n° 1 y tient sous le critère pré-enregistré (19/20). Pertinence **4/5**.

**Le point faible est la marge d'ergols** : 265 kg au maximum pour une limite de 274 kg. Il faut ré-optimiser $t_{\text{lead}}$ et $h_p$, puisque le SCvx joint montre environ 21 kg récupérables.

## (4) Ce qui n'a pas marché, ou n'a pas été fait

- $t_{\text{lead}}$ et $h_p$ ne sont pas re-réglés pour P3.
- La butterfly n'a pas été essayée (P3 ne bloquant pas).
- n = 20 seulement : la borne de Wilson de 0,764 est insuffisante pour le critère du papier.
- La tâche 2 (terme de défaut dans le lemme) n'est pas faite.
- Je n'ai pas vérifié explicitement que l'arc P3 passe au-dessus du pôle Sud. En revanche, `start_state` et la cible $h_p$ de `seq.target` visent le site du modèle, et tous les tirages ont posé au site de la carte (< 47 m). [VÉRIFIÉ indirectement]

## (5) Livrables

- `mc_term_TR.py`, `mc_ekf.py` : copies de celles du Reviewer, non modifiées.
- `nominal_Halo_P3_L1.pkl`.
- `V1map_P3.jsonl`, `log_P3.txt`, `st.py`, `st_P3.txt`, `CMDS.txt`.

## (6) Papiers inaccessibles

Aucun papier n'a été lu à ce cycle.

## (7) Questions pour Aug

1. Faut-il ré-optimiser $t_{\text{lead}}$ et $h_p$ par orbite ? Sur P3, le maximum de 265 kg est trop proche de la limite de 274 kg.
2. Faut-il porter P3 à 80 graines au prochain cycle, pour obtenir une borne de Wilson utilisable ?
