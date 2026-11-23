# Amendement v1 au plan `PLAN_FILET_FBV_24_v0.md` (pilote du filet relevé `fbv=1`) — Reviewer, 23 nov. 2026, cycle 2, écrit AVANT tout tirage

Base : `docs/recherche/scripts/2026-11-23/cycle1/reviewer/PLAN_FILET_FBV_24_v0.md` (haché dans `SHA_PLAN_FILET_24.txt`). Tout ce qui n'est pas modifié ici reste en vigueur (code figé du v3 + `patch_q99_instrum_fbv.diff`, rejeux d'identité 1129 et 3214 avant lancement, loi stratifiée δ ∈ [−2 ; +2] %, H3, garde-fou ergols, co-critères, rien d'exclu ni de refait).

## 1. Ce qui change
1. **Bras 1** : A″ (filet d'origine, $a_{zc}$ = 0,04 m/s²) sur les graines **5000–5399** (400 tirages), table δ `SeedSequence(20261130)` hachée avant lancement.
2. **Bras 2** : A″ + `fbv=1`, **rejoué seulement** sur
   - (L1) les graines où le bras 1 déclenche le filet, c.-à-d. `fb38` non nul dans le jsonl (champ vérifié : `fb38 = {j, h_m, vz, vh, rh_m, hmin_m}` si déclenché, `None` sinon ; 15/200 non nuls dans `2026-11-22/confirmatoire/res/CONF3_A2.jsonl` [VÉRIFIÉ : comptage python]) ;
   - (L2) 10 graines de **contrôle** fixées ici, avant tout tirage : **5007, 5049, 5091, 5133, 5175, 5217, 5259, 5301, 5343, 5385** (pas de 42 à partir de 5007). Une graine de contrôle qui déclenche le filet compte **dans L1 et dans L2**.
3. **Règle d'invalidation** : sur toute graine de L2 *sans* filet, les deux bras doivent être identiques feuille à feuille, en excluant seulement `cpu`, `t_replan_med_s`, `fbtrace` (et la clé `fbv` ajoutée par le patch, l. 43 du diff, qui n'existe que dans le bras 2). **Une seule différence invalide le run** (pas de repli, pas de rejeu). Ajout : sur toute graine de L1, le dict `fb38` (état au déclenchement) doit être identique dans les deux bras ; sinon le run est invalide aussi (le patch aurait agi avant le déclenchement).
4. **Paramètres** `fbvk=1.5 fbv0=1.0 fbvh=20` **figés**, et **déclarés comme choisis sur graines vues** (rejeux de 3214, 3182, 3187, 3219, 3166, 3277, 4219 ; cycle 1). Le pilote teste la loi figée sur graines neuves ; il ne valide pas la façon de la régler.
5. **Pas d'option 1000 N** (le bloc exploratoire 5400–5439 du v0 §3 est supprimé).
6. **$H_{\text{stop}}$ = 06:45** (heure de Paris). À $H_{\text{stop}}$ on arrête ; l'ensemble analysé est le plus long préfixe contigu 5000…N du bras 1 tel que **toutes** les graines de L1 et de L2 ≤ N ont aussi leur rejeu `fbv`. Rien après N n'est lu pour H3.
7. Ordre conseillé (non contraignant) : bras 1 par graines croissantes sur les 2 cœurs, rejeux `fbv` mis en file dès qu'un `fb38` non nul apparaît, contrôles en fin de file.

## 2. Pourquoi c'est équivalent pour H3
- H3 est un McNemar sur les **paires où le filet se déclenche**. Le patch n'agit qu'après le déclenchement (`fbv` ne change que le plafond de `terminal_pv(desc=True)` appelé par le filet) ; c'est le seul appel avec `desc=True` du code figé (`mc_final_vert2.py` l. 477, sous `TRIG[0] is not None and FB38 == 5` ; les branches l. 476 et 478 n'ont pas `desc`) et le patch ne touche que la ligne d'écrêtage `if desc:` (diff l. 18–23) [VÉRIFIÉ : grep des appels de `terminal_pv` et lecture du diff]. Avant, les deux bras partagent graine, δ, bruits de navigation et plans. Donc l'ensemble des paires déclenchées est le même dans les deux bras, et toute paire non déclenchée est concordante par construction : elle n'entre pas dans la statistique de McNemar (seules les paires discordantes comptent).
- Le v0 rejouait ces 390 paires concordantes uniquement pour **vérifier** cette hypothèse. L'amendement garde la vérification, mais par échantillon (L2) et par l'égalité de `fb38` sur L1 (point 3), qui teste directement « rien n'a changé avant le déclenchement » là où ça compte.
- La statistique, le seuil (unilatéral exact < 0,05, ≥ 5 paires « fbv seul » contre 0) et le garde-fou ergols ne changent pas : le garde-fou ne peut être violé que sur L1 (sans filet, les ergols sont ceux du bras 1).

## 3. Ce qu'on perd
- **Non-régression exhaustive → échantillonnée.** Si le patch altérait par erreur une fraction $f$ des tirages sans filet, 10 contrôles la détectent avec probabilité $1-(1-f)^{10}$ : 0,40 pour $f$ = 5 %, 0,65 pour 10 %, 0,89 pour 20 % [VÉRIFIÉ : calcul]. Un défaut rare (un tirage sur 50) passerait le plus souvent. Mitigation partielle : identité vérifiée sur 1129 (642 feuilles, `ingenieur/xcrit/q99/`) et égalité de `fb38` sur L1.
- **Un filet que seul le bras `fbv` déclencherait** serait invisible (on ne rejoue pas ces graines). Par construction c'est impossible si le patch est inactif avant le déclenchement ; c'est justement ce que L2 échantillonne.
- **Plus de comparaison de temps de calcul** entre bras sur 400 tirages (de toute façon hors critère).
- **Plus de point T/W** pour `fbv` hors 4219 (post hoc, graine vue) : on ne pourra écrire aucune phrase sur `fbv` à 1000 N.
- Gain : ≈ 400 + 34–46 tirages au lieu de 800, soit ≈ 1,8 h au lieu de ≈ 3,3 h sur 2 cœurs à ≈ 29 s par tirage [SUPPOSÉ : durée par tirage du v0 §3] ; fin prévue ≈ 05:15 pour un départ ≈ 03:25, bien avant $H_{\text{stop}}$.

## 4. Prévisions (révisées seulement où l'amendement change quelque chose)
- Inchangées : filets A″ 24–36/400 (6–9 %) ; échecs A″ 10–20, tous par le filet ; A″+`fbv` 0–3 échecs ; P(H3 : p < 0,05) ≈ 0,8 ; ergols du bras `fbv` max 255–272 kg ; P(≥ 1 dépassement de 274 kg) ≈ 0,2.
- Nouvelles : taille de L1 ∪ L2 = 34–46 rejeux ; nombre de contrôles avec filet : 0–2 (≈ 0,75 attendu à 7,5 %) ; P(invalidation par un contrôle) ≤ 0,05 (identité `fbv=0` déjà vérifiée sur 1129 ; l'inactivité de `fbv=1` avant déclenchement découle du code, ci-dessus, mais n'a pas encore été vérifiée sur un tirage sans filet [SUPPOSÉ]).
- Seuil de lecture inchangé : ≥ 1 dépassement d'ergols ou ≥ 2 échecs en $v_h$ dans le bras `fbv` → remède écrit en perspective seulement.
