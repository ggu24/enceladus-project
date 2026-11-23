# Critique croisée, cycle 2 (Reviewer, 23 nov. 2026, ≈ 03:20) — aucun résultat du pilote lu

**(a) Lemme du Théoricien (`theoricien/LEMME_FILET.md`).**
- Lemma 1 : vérifié (refait : $\mathrm d(w^2)/\mathrm dh=2a$). Identité $(\ast)$ : vérifiée (refaite à la main : $\dot N=-2wa$, $\dot D=-w$ donnent bien $\tfrac{w}{D}(a_{req}-a)$).
- Prop. 3 (ii), le « ssi » : plausible. Juste en 1-D, avec état parfait, $\delta$ constant et hors couche limite (0,13 m/s). L'accord à 0,01 m/s est montré sur un jouet 1-D, pas en 3-DoF. La loi agit sur l'état estimé ($\hat x$, l. 232 et 248), ce que la preuve néglige.
- Prop. 4 : à rejeter en l'état. Une borne basse dépassée par la mesure (+1,6 kg sur 3214) est réfutée tant qu'on ne l'explique pas. Pistes [SUPPOSÉ] : signe de $\delta$ (débit honnête), $g$ effectif du CR3BP au site plutôt que 0,1135, définition de `fuel_brk`. Le `gz_est` de `fbtrace` permet de trancher le point sur $g$.
- Utilité 4. Objection : « attains the bound for every law » est vrai pour le seul canal vertical. La Remarque (a) dit le prix : autorité horizontale nulle dès $a_{req}\ge$ 0,044 m/s². Elle doit être dans la même phrase du papier.
- Publiable :
  - Lemma 1 en §9, oui (condition nécessaire, triviale, utile) ;
  - Prop. 3, en §9 seulement, étiquetée « 1-D vertical channel, perfect state », et seulement si le gabarit tombe en ligne 7 ou 6 ;
  - rien en §3, qui reste factuel ;
  - Prop. 4, non.

**(b) Prévision « la moitié des échecs d'A″ seront en `rh` sans filet ».** Faux en l'état : le Théoricien compare deux critères différents. Recompté sur `CONF3_A2.jsonl` avec la définition du script d'analyse : échecs au critère principal ($r_{h,\text{map}}<100$) = 7, dont **0 sur les 185 tirages sans filet**. Ses « 9 échecs `rh` » sont des échecs au site vrai (`td.rh`, champ `ok` brut), donc un co-critère [VÉRIFIÉ : python].
- Le gabarit n'a pas à changer :
  - les graines sans filet sont concordantes par construction et n'entrent pas dans H3 ;
  - « échecs A″ » s'y entend au critère principal.
- À déclarer au moment de la lecture : le site vrai est rapporté à part. Ma prévision « tous par le filet » porte sur le critère principal.
- Utilité 2. Objection : sa prévision T3 (33 échecs, fourchette 22–46) mélange les deux critères ; il faut la noter contre le site vrai, pas contre le principal.

**(c) li2026samds (arXiv:2608.16000) comme antériorité du filet corrigé.** Plausible, mais c'est une antériorité faible. Allumer quand la hauteur d'arrêt prédite à poussée nominale atteint 0 est la logique classique de distance d'arrêt (allumage). Ce n'est pas une borne de décélération qui suit $a_{req}$ pendant un mode de secours.
- Conséquence : **`fbv` ne doit jamais être présenté comme une contribution** ; c'est un correctif d'ingénierie de notre propre filet. On peut citer li2026 en une phrase de §9 (« stopping-distance logic, as in ignition criteria »).
- Utilité 2. La fiche est honnête (mécanisme `nurel` ABSENT), mais son verdict « PARTIEL » surestime l'enjeu.

**(d) Script de l'Expérimentateur (`experimentateur/ana_fbv_pilote.py`).** Vérifié par lecture, utilité 5. L'amendement v1 est bien appliqué :
- contrôles (l. 22) ;
- exclusions (l. 23, et `cmp_id.py` exclut d'office `cpu` et `t_replan_med_s`) ;
- préfixe (l. 108–112) ;
- invalidation sur contrôle différent, sur `fb38` différent ou sur déclenchement différent (l. 146) ;
- $p$ = `binom.sf(b-1, b+c, .5)` = $P(X\ge b)$, McNemar exact unilatéral, correct (l. 154).

« McNemar seul » contre « ≥ 5 contre 0 » : la décision du script sur $p<0{,}05$ seul est la bonne. Le « ≥ 5 contre 0 » de mon plan v0 (l. 21) décrit la configuration minimale. Le gabarit haché à 03:04 fixe ce point (c=1 → b ≥ 7, etc.). Aucun défaut ne change une décision, donc **pas de correctif**.

Points mineurs, sans effet sur les décisions :
- l. 140 : une graine « HORS PLAN » différente invalide aussi le run. C'est plus strict que l'amendement ; je l'accepte.
- l. 181 : le co-critère $h_{\min}$ > 10 m est testé sur les deux bras. C'est conforme au mot « partout » du v0 §4, mais la ligne [4] de la synthèse ne dit pas quel bras le viole : à préciser à la lecture.
