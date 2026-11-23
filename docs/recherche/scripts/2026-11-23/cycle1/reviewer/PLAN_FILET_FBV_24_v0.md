# Plan court, pilote pré-enregistré du filet relevé (`fbv=1`) pour le run du 24 — v0, à hacher AVANT tout tirage (Reviewer, 23 nov., cycle 1)

Statut : **pilote confirmatoire** d'un mécanisme trouvé post hoc (Q99 : plafond $a_{zc}$ = 0,04 m/s² dans `terminal_pv(desc=True)`, `mc_final_vert2.py` l. 223 et 240). Le confirmatoire v3 est clos et **n'est pas rejoué** : la chaîne publiée reste A‴ avec $a_{zc}$ = 0,04.

## 1. Ce qui est figé
- Code : code figé du v3 + `patch_q99_instrum_fbv.diff` (Expérimentateur, cycle 1), seule option nouvelle `fbv=1` avec `fbvk=1.5 fbv0=1.0 fbvh=20`. La loi est $a_{\text{up}}=\max(a_{zc},\,1{,}5\,a_{req})$, $a_{req}=(v_{desc}^2-1{,}0^2)/(2\max(h-20,1))$. **Aucun réglage après ce hash.**
- Rejeu d'identité **avant** : 1129 (sans filet → identique feuille à feuille), plus 3214 sans `fbv` (identique au v3). Avec `fbv`, les tirages sans filet doivent être identiques à ceux sans `fbv` (vérifié sur tout le bloc : le patch n'agit qu'après le déclenchement).
- Table δ neuve : `SeedSequence(20261130)`, même loi stratifiée [−2 ; +2] %, hachée. Graines **5000–5399** (balayage des jsonl le jour J ; 4000–4029 réservées NL, 4200–4229 vues).

## 2. Pourquoi sur A″ et pas sur A‴
A‴ déclenche le filet dans 0,5 % des tirages (2/390, `RESULTATS_v3.md` l. 83) : 400 tirages donneraient ≈ 2 filets, rien à tester. A″ le déclenche dans 7,5 % (15/200) : c'est le seul banc où le filet travaille. Ce qu'on teste est **la loi du filet**, pas une chaîne à publier comme « 99 % ».

## 3. Blocs (2 cœurs, ≈ 29 s par tirage et par cœur → ≈ 3,3 h)
| Proc. | Bloc | Graines | n |
|---|---|---|---|
| 1 | A″ (filet d'origine) | 5000–5399 | 400 |
| 2 | A″ + `fbv=1` | 5000–5399 | 400 |
Option si la fenêtre ≥ 4 h : bloc exploratoire A‴ + `fbv=1` à 1000 N, graines 5400–5439 (40), étiqueté exploratoire.

## 4. Hypothèses et règles
- **H3 (principale)** : sur les paires où le filet se déclenche (identique dans les deux bras par construction), A″+fbv réussit plus souvent que A″ : McNemar exact unilatéral < 0,05. Il faut ≥ 5 paires « fbv seul » contre 0.
- **Garde-fou ergols** (co-critère, seuil) : 0 dépassement de 274 kg dans le bras fbv. Un seul dépassement est rapporté en tête (fbv consomme 241,7–261,0 kg sur les rejeux, 3277 à 13 kg du budget).
- **Co-critères** : $h_{\min}$ > 10 m partout ; filets sans crash ; $v_h$ au contact ≤ 0,5 m/s (le relèvement réduit l'autorité horizontale de ≈ 0,094 à ≈ 0,05 m/s², Théoricien) ; résultat par strate D/B/N.
- **Non-régression** : tirages sans filet identiques entre bras (sinon le run est invalide).
- Futilité : aucune (pilote). $H_{\text{stop}}$ = heure du rapport − 25 min ; n = tirages contigus ; rien d'exclu ni de refait.
- Rejeu indépendant par un agent autre que l'auteur du patch (l'Expérimentateur).

## 5. Prévisions (Reviewer, avant tout tirage)
- Filets A″ : 24–36 sur 400 (6–9 %). Échecs A″ : 10–20, tous par le filet.
- A″+fbv : 0–3 échecs ; P(H3 : p < 0,05) ≈ 0,8.
- Ergols du bras fbv : max 255–272 kg ; P(au moins un dépassement de 274 kg) ≈ 0,2 : c'est le risque principal.
- Si ≥ 1 dépassement ou ≥ 2 échecs en $v_h$ dans le bras fbv : le remède n'est pas « simple », on l'écrit en perspective seulement.

## 6. Ce qui pourra s'écrire
H3 acceptée : « A safety-net law whose vertical deceleration limit follows the required stopping deceleration recovered k of n triggered nets on fresh seeds (pre-registered pilot) ». Le mot « reliability » et toute borne à 99 % restent attachés à A‴ avec $a_{zc}$ = 0,04. Pour l'IAC : une phrase en §9 ou §10 ; pour JGCD : une sous-section.
