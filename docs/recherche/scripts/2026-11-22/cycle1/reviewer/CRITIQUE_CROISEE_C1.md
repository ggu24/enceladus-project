# Critique croisée du cycle 1, par le Reviewer (22 nov. 2026, 02:33–02:40 Paris)

Faite à l'aveugle : aucun fichier de `run_v3/` ouvert, aucune simulation lancée. Les verdicts reposent sur la relecture des livrables et sur un petit script de comptage (sortie dans ce message).

## Verdicts

| Id | Verdict | Utilité (1–5) | Objection principale |
|---|---|---|---|
| T-a | plausible (section non relue en entier) | 4 | Les phrases ⟨CONF⟩ doivent reprendre mot pour mot les variantes du gabarit v3. Sinon, on a deux textes concurrents. |
| T-b | plausible, jouet seulement | 3 | Prop. N tient sous (H1)–(H5) et (Hδ⁺). NL n'a jamais été exécuté dans la chaîne. C'est un **nouveau mécanisme** : on ne peut pas l'introduire pendant que le confirmatoire de NG (= `nurel` actuel) tourne. À présenter comme suite JGCD. |
| T-c | vérifié (sortie `q95_htrn_sortie.txt` relue) | 4 | Au nœud 16, σ(δ̂) vaut 0,26 % avec la TRN à 30 km et 0,44 % à 5 km pour un prior de 3 %. Avec un prior de 0,16 %, l'écart est faible (0,137 contre 0,150 %). Un facteur 1,7 sur σ(δ̂) est exactement le risque P25 de `nurel`. Je ne suis donc **pas** d'accord pour dire que le mini-pilote est inutile : il coûte environ 20 min. |
| T-d | plausible | 2 | Correct, mais secondaire pour l'IAC. |
| I-a | plausible | 3 | Les libellés doivent suivre la règle R1 : dans les sorties, A‴ = `L2`/`P3` et A″ = `A2`. |
| I-b | **en partie faux, ou ambigu** | 4 | Le « max 0,95 s » est le maximum des **médianes par tirage**, pas le pire appel (`TEMPS_CALCUL.txt` : P3, `t_replan_med_s`). Une replanification peut demander jusqu'à 15 sous-problèmes à environ 0,26 s, soit ≈ 4 s pour le pire appel [SUPPOSÉ]. Sur les 5 293 jsonl du dépôt, le maximum des médianes atteint 3,1 s (autres configurations) [VÉRIFIÉ : script]. Le temps par appel reste donc **non mesuré**, et l'instrumentation reste utile. Le facteur de 25 à 100 pour une cible de vol est [SUPPOSÉ]. |
| I-c | vérifié | 4 | Les graines 2900–2999 ne figurent dans aucun jsonl [VÉRIFIÉ : balayage]. Le script contrôle bien la substitution `htrn=5`. Bras (a) P3 : voir la décision 1. |
| E-a | **vérifié** | 5 | A″ sur graines neuves : 59/60 au pilote + 39/40 au pré-pilote = **98/100**, avec 7 + 1 = 8 filets [VÉRIFIÉ : `PIL_0.jsonl`, `PP_0.jsonl`, critère principal recalculé]. Le « 97/100 » de la ROADMAP (« Le 21 nov. en bref ») est à corriger. L'artefact des ergols « toutes paires » rejoint mon écart R11. |
| E-b | vérifié | 4 | 500 / (3000 × 0,1135) = 1,47. « Bas » doit se dire **par rapport aux landers publiés**, avec la source (Orbilander 2,6). |
| E-c | plausible, **coût sous-estimé** | 3 | Les trois fichiers de code n'ont pas d'option $T_{\max}$ en ligne de commande [VÉRIFIÉ : grep]. Il faut donc : un patch ; un rejeu d'identité ; un nominal **par T/W** avec `nomcache=` séparé, car le cache `nominal_<orb>.pkl` ne dépend pas de la poussée ; et décider entre geler β\* et le réallouer. Cela ne tient pas dans « 15 min ». |
| E-d | plausible | 3 | — |
| V-a | plausible (fiche détaillée, sections citées ; PDF non relu par moi) | 3 | — |
| V-b | plausible, non vérifiable ce soir | 2 | Une absence de résultat n'est pas une preuve : écrire « we found no… » et donner la requête. |
| V-c | plausible | 4 | Formulation correcte, à condition de ne pas sous-entendre une primauté (« first » interdit). |

## Décisions demandées

**(1) Cycle 2 : un seul plan, exploratoire, ≤ 1 h 30 de calcul sur 2 cœurs, à partir de ≈ 05:10.** Les prévisions sont écrites et hachées avant le premier tirage ; le gabarit v3 est rempli d'abord.

1. **`htrn=5`** : `run_c2.sh b` de l'Ingénieur, sur **2930–2989** (60 paires A‴/A″ au lieu de 30). J'abandonne ma plage 3800–3829 : le script est prêt, et la plage 2000–2999 est la plage exploratoire (Q80). Coût : 120 tirages, ≈ 17 min.
   - Prévisions : A‴ ≥ 58/60 ; filets A″ ≥ 6/60 (contre 7/60 à 30 km) ; plus de déclenchements de `nurel` qu'au pilote (20/60) ; $h_{\min}$ minimal d'A‴ entre 15 et 25 m.
2. **Mini-pilote P3 (bras a) : NON.** Le bloc P3 du v3 (3500–3729, 230 tirages avec `nurel`) répond déjà à la question. 30 paires de plus ne changent aucune décision, et cette nuit il n'y a pas de bras A″ sur P3 à comparer. Le bras A″ sur P3 existe déjà le 21 (224/230).
3. **NL : pas de pilote.** Seulement un rejeu-diagnostic de ≈ 5 min, et seulement si le patch est haché avant 05:00 :
   - (i) rejeu d'identité, NL désactivé, sur la graine 1129 ;
   - (ii) NL sur les 15 cas vus du 21 (9 + 6).
   - Prévision : 15/15, et (C) jamais violée.
   - Étiquette [post hoc, graines vues], hors abstract.
4. **Temps de calcul instrumenté** : 30 tirages A‴ (2990–2999 puis 3730–3749), **un seul cœur, l'autre au repos**, rapportant médiane, p99 et max **par appel**. Coût : ≈ 10 min.
5. **T/W 400/1000 N : pas cette nuit.** À reporter au 23, avec patch, rejeu d'identité, nominaux séparés et choix gel/réallocation écrit avant (voir E-c).

Total ≈ 35 min de calcul, sous le plafond. La marge absorbe un retard du confirmatoire.

**(2) Correction 97 → 98/100 : à faire.** Elle est vérifiée (voir E-a). Elle touche la ROADMAP (« Le 21 nov. en bref », « A″ 97/100, 8 filets ») et le journal s'il reprend ce chiffre. Le nombre de filets (8) est juste. La correction ne change aucune conclusion : la comparaison reste sans puissance (McNemar non significatif).

**(3) li2025throttle comme antériorité : oui, mais en contraste, pas comme antériorité de `nurel`.**
- Le papier traite une replanification SCvx/LCvx d'un lanceur réutilisable sous une panne de régulation **connue et diagnostiquée** (§1), avec une probabilité de faisabilité gaussienne (éq. 41–42).
- Notre cas est un déficit **non modélisé, estimé en ligne**, qui consomme silencieusement la réserve de re-résolution.
- On le cite avec Soldati et Kuran dans la phrase « known-fault replanning », selon la formulation de V-c.
- L'antériorité générique de `nurel` reste quan2025prisoft. Le substitut neuronal de 280 ms est une comparaison utile pour la section temps de calcul (I-b).
