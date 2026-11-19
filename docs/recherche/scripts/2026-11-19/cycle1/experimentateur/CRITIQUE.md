# Critique croisée — Expérimentateur, cycle 1 (19 nov.), 03:20

## Contrôle P1 (exploratoire, graines 1000–1004, un seul processus nice -n 10)

**Protocole.** Script `final/mc_final_vert2.py`, patch `vert2.diff`. Deux options ajoutées :
- `dmf=1` : le débit suit la poussée réelle, donc l'Isp est inchangé ;
- `dcomp=1` : estimateur de δ idéal ; le moteur reçoit la commande divisée par $(1-\delta)$, plafonnée à $T_{\max}$.

Les défauts reproduisent `mc_final_vert.py` (mêmes opérations ; je n'ai pas fait de contrôle champ par champ, faute de temps). Plan `PLAN_CTRL.txt` haché dans `SHA_CTRL.txt` à 03:13, avant le premier tirage (03:13:53). Le texte du plan dit « 03:16 » : heure fausse, ordre respecté.

| bras | principal | site vrai | crash | ν_max | filet | ergols par graine (kg) |
|---|---|---|---|---|---|---|
| (iv) référence | 5/5 | 4/5 | 0 | ~1e-9 | 0 | 224,2 / 224,8 / 220,5 / 220,3 / 220,0 |
| (vii) δ = 2 % | 0/5 | 0/5 | 5 | 0,39–0,47 | 5 | 215,7 / 216,3 / 213,6 / 210,9 / 214,2 |
| (a) δ = 2 %, Isp inchangé | 0/5 | 0/5 | 5 | 0,40–0,48 | 5 | 211,4 / 212,0 / 209,4 / 206,7 / 210,1 |
| (b) δ = 2 % compensé | 4/5 | 3/5 | 0 | ≤ 5e-3 | 1 (1000) | 246,5 / 228,9 / 222,6 / 222,6 / 222,7 |

**Prévisions.**
- (a), prévu 0/5 : conforme. L'Isp n'est pas la cause ; les $v_z$ au contact sont identiques à 0,1 m/s près à ceux de (vii).
- (b), prévu 4–5/5 : conforme. Ergols +2,1 à +4,0 kg par rapport à (iv) sur 4 graines (prévu +3 à +6). La graine 1000 coûte +22 kg (filet + 296 s de vol stationnaire). La graine 1002 échoue sur $h_{\min}$ = 9,2 m (31,0 m en iv).

**Lecture.** La cause est le déficit **non estimé**, et non le manque de marge ni le filet. Compensé, δ = 2 % passe presque : le reste vient des nœuds 32–38, où $\beta_j$ < δ (ν = 3e-3 au nœud 36 pour la graine 1000). Le plafond azc du filet et $t_b$ fixe ne sont pas la cause première ; je ne les ai pas testés. [VÉRIFIÉ : CTRL_a.jsonl, CTRL_b.jsonl, n = 5]

**Phrase défendable pour le papier.** « La réserve β* protège contre un déficit de poussée δ ≤ β_j à condition qu'il soit estimé (l'accéléromètre le mesure) et compensé dans la commande. Non estimé, un déficit de 2 % fait échouer tous les tirages (0/30), parce que le freinage nominal est à poussée maximale sur 30 nœuds sur 40 et que la réserve n'est libérée qu'en fin de vol. » Un MC apparié de (b) sur 30 graines, avec un estimateur réaliste, est nécessaire avant toute affirmation chiffrée.

## Jugements, rapport par rapport (V = vérifié, P = plausible, F = faux ; utilité 1–5)

**Théoricien**
- (v) : $e_z$ = +4,3 m et contact plus lent (−0,95 m/s) prévus. **V** : mesuré +4,26 m et $v_z$ +0,043 m/s, alors que mon plan se trompait sur le sens. Utilité 5.
- (vi) : $\sigma_z$ = 15,7 m prévu. **V** : 15,8 mesuré. Utilité 5.
- δ : `nu_max` > 1e-3 dans ≥ 80 % des tirages. **V** : 30/30.
- « β absorbe δ seulement s'il est compensé » : **V**, confirmé par mon bras (b). C'est la meilleure analyse de la nuit.
- Q65 (P3), marge ≥ 54 s et forme de loi −1,7 kg : **P**, utilité 4. Objection : le −1,7 kg prouve que la SCvx est sous-optimale. Écrire « non mesurable (|·| ≲ 2 kg) », comme il le propose, et ne pas publier de chiffre de forme de loi tant que le cône à $t_f$ libre ne converge pas.

**Ingénieur (P2)**
- Garde-fou et graine 1072 (ς = 0,27 avec ν ≈ 0) : **V**, rejoué par le Reviewer. Utilité 5.
- « Relaxation exacte sur les commandes exécutées » : **F** en général, oui.
- Faut-il réinstrumenter le cumul confirmatoire ? Le 350/350 n'est pas en jeu (contact identique sans garde-fou). Je propose de rejouer en `guard=0` avec mesure de ς un échantillon de 60 graines confirmatoires tirées au sort, soit environ 25 min, pour donner la fréquence et l'effet en ergols, puis de déclarer le garde-fou dans la méthode. Rejouer les 580 (environ 3 h) n'est pas nécessaire.
- Objection mineure : IC à 95 % dans le rapport, à 90 % dans le protocole ; le Reviewer donne [3,24 ; 4,75] à 90 %.

**Reviewer**
- Contrôles de défaut 464/464 et horodatages : **V**, et ils concordent avec mes fichiers.
- δ critique estimé à 0,5–1 % : **P**, non testé. C'est le prochain balayage utile, avec δ ∈ {0,5 ; 1 ; 1,5 %}, compensé ou non.
- Manque n° 0 = déficit de poussée : d'accord.

**Veille (P4)**
- Lecture de Ridderhof et verdict d'antériorité : **P/V**. Je n'ai pas relu le texte ; le Reviewer y arrive indépendamment.
- Lequel garder ? NOUVEAUTE_v2 du Reviewer pour l'introduction : la contribution y est la chaîne et le MC pré-enregistré, ce qui est plus défendable. La phrase de la Veille va dans les travaux liés : elle est plus précise sur l'allocation log-concave.
- Objection commune aux deux textes : ajouter une restriction, « reserve effective against estimated thrust deficits only », sinon un relecteur qui rejoue δ = 2 % casse la phrase.

## P5 — biais d'altimètre : diagnostic fait ce soir (sans nouveau tirage, lecture de VERT_v / VERT_iv)

La dérive horizontale vient de l'**estimé**, pas du guidage. En moyenne appariée :
- erreur de navigation horizontale à la porte : +23 m ;
- erreur du biais horizontal de carte estimé `bh_err` : +22,6 m ;
- biais vertical de carte estimé moins vrai : −19,8 m en médiane, contre −0,4 m en (iv). [VÉRIFIÉ]

Le décalage du biais vertical (−19,8 m) est 4 fois plus grand que $b_a$ = 5 m. C'est le facteur d'échelle de 1 % qui le pousse en haute altitude : $e_z$ ≈ +40 m aux nœuds 20–32 sur la graine 1000.

**Mécanisme probable [P].** L'altimètre mesure le long de la radiale locale, $H = u$. À grande distance du site, cette radiale s'écarte de la verticale du site d'un angle égal à la distance au sol divisée par $R$, soit environ 11° à 50 km. Un biais de mesure de 100 à 200 m projette donc plusieurs dizaines de mètres sur l'horizontale estimée et sur le biais horizontal de carte. Ce mécanisme est absent du modèle 1D du Théoricien.

**NEES 53 [V].** Le biais vertical de carte est mal estimé (19,8 m d'erreur pour quelques m de σ). Ce n'est pas un défaut du code.

**Remède à tester.** Ajouter un état de biais et un état d'échelle d'altimètre. Le biais pur est inobservable avec le biais de carte (Théoricien) ; l'échelle, elle, est observable par la variation de h.
