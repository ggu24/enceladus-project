# Verdict du pilote nurel (Reviewer, 21 nov. 2026, 05:21 Paris)

Recalcul indépendant : `chk_pil.py` (sha 5426d6fb…, haché à 04:53:11, avant FIN) sur cycle4/pilote/code/PIL_N.jsonl (a9c25e54…) et PIL_0.jsonl (13d92080…). Sortie complète : `CHK_PILOTE.txt`.

**VERDICT : PASSE.**
- Bras N (A‴, nurel=1e-3) : principal 60/60 (borne CP90 unilatérale 96,2 %) ; filets 0, dont 0 en strate D (22 tirages en D) ; h_min min 24,2 m, 1er centile 25,8 m ; nurel déclenché dans 20 tirages ; site vrai 58/60.
- 60 paires sur 60 présentes, 0 doublon, 0 ligne ERREUR.

**Bras A″ apparié** : 59/60 ; 7 filets, dont 6 hors strate D (δ < 0,5 %) ; 1 échec (2807, δ = −0,20 %). McNemar exact unilatéral N contre A″ : 1 discordance contre 0, p = 0,5. Le pilote n'a pas la puissance pour H2′, comme prévu. Filets : 7 supprimés, 0 créé.

**Coût de N par rapport à A″, sur les 53 paires sans filet** :
- ergols +0,033 kg [−0,019 ; +0,085] ;
- h_min : différence moyenne +0,04 m, minimale −0,23 m.

Sur les 59 paires avec contact, les chiffres sont −1,73 kg et −26,5 m. C'est un artefact : quand le filet se déclenche, `hmin_cont_m` et les ergols sont mesurés au déclenchement du filet. Il faut citer les chiffres sur les paires sans filet.

**Prévisions du coordinateur** :
- N à 60/60 avec 0–1 filet : juste.
- A″ à 3–7 filets, avec 1–3 échecs : juste.
- Ergols 0 ± 0,3 kg : juste, sur les paires sans filet.
- h_min min N ≥ 18 m : juste.

**Observation [post hoc]** : 6 des 7 filets d'A″ sont à δ < 0,5 %. Cela confirme F5 : la panne d'A″ ne dépend pas du déficit. Mon critère « ≤ 1 filet en D » était donc mal ciblé (écart P2 de l'audit). Le total des filets (0/60) le satisfait de toute façon.

**Conséquence** : le plan v3 (PLAN_CONFIRMATOIRE_A3P_v3.md, haché à 04:53) peut être lancé la nuit du 22, selon sa check-list. Réserve principale : le halo P3 n'a pas été piloté sur graines neuves.
