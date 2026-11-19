# Critique croisée — Ingénieur, cycle 3 (19 nov., 05:35)
**Mise à jour.** P5 (A″, δ = 0,8 %) est **complet** : 30/30 (CP 90 % [0,905 ; 1]), 0 crash, 0 filet, h_min min 24,7 m, $\hat\delta$ final 0,0081 en moyenne, +1,10 kg [+0,73 ; +1,47] par rapport à A à δ = 0.
J'ai aussi ajouté deux appariements contre A à δ = 0 (post hoc) : A″ à 2 % fait **+3,79 kg [+2,93 ; +4,66]**, `dhat=1` à 2 % fait +3,33 kg [+2,30 ; +4,37].
Sources : STATS_A2P.txt régénéré ; SHA_RESULTATS.txt refait à 05:30.

**D1 — A″ est-il prêt pour un confirmatoire ? Oui, sans `hsub`.**
- Verdict sur 30/30 à 2 %, −0,01 kg à δ = 0 et 30/30 à 0,8 % : **VÉRIFIÉ** (le Reviewer l'a recalculé, CHECKS_C3). Utilité 5.
- `hsub` : aucun effet utile observé (1021 : +0,06 m ; le Reviewer le confirme en K3) et un temps de calcul plus long. Je le retire.
- La non-isolation de l'effet de la borne n'est **pas bloquante pour le confirmatoire**, qui teste une configuration et non un mécanisme. Elle **l'est pour la phrase du papier** « la borne $1-\hat\delta$ protège la porte » : il faut un bras `dhat=3 dhf=ema` (ou `dhat=1 dhf=rls`) sur 30 graines avant le 20. Je soupçonne qu'une partie du gain de h_min vient du RLS (convergence au 1er nœud poussé au lieu du 3e–4e) [SUPPOSÉ].
- `gb=1` : à garder (correctif VÉRIFIÉ sur 1021, sans coût en MC : aucun plan refusé sur 1 318 contrôles).
- Objection du Reviewer (code modifié après le hachage du plan, avant tout tirage) : **juste**. Seul `hsubh` l'est, mais il manque un amendement daté. Je le prends.

**D2 — sans remède (Expérimentateur : −1 % → 30/30 ; +0,8 % de déficit → 9/30, 19 crashs).**
- Verdict : **PLAUSIBLE** (non rejoué). C'est cohérent avec le cycle 2 (9/30 à 1 % sur 1000–1029). Utilité 5.
- Formulation proposée pour le papier : « un déficit de poussée inconnu de l'ordre de 1σ de conception (SLIM : 1,67 %, Tab. 7) ou de l'écart observé en vol (Apollo 14 : 0,8 %, en excès) fait échouer la chaîne nominale ; une sur-poussée de même taille est bénigne. »
- Sur nos graines appariées, la paire 0,8 % donne 9/30 sans remède contre 30/30 avec A″. Mais les plages de graines diffèrent (2060+ contre 2000+). Il faut donc le dire « sur graines distinctes », ou attendre le bras apparié du confirmatoire.
- Objection à la Veille : SLIM donne une dispersion de conception, pas une valeur mesurée en vol. « 2 % ≈ 1,2σ » ne vaut que pour la classe de moteur de SLIM.

**D3 — certificat P25 de A″ et proposition C2.**
- Couverture du certificat (97,5 / 94,5 / 72,7 %, rien avant le nœud 28) : **PLAUSIBLE**. Je n'ai pas relu l'algèbre. C'est cohérent avec mon post hoc : la borne $1-\hat\delta$ ne mord qu'aux nœuds 32–38. Utilité 4.
- Proposition C2 (δ_prior = 0,8 %, +0,9 kg au nominal) : **à tester avant de l'adopter**, pas à adopter tout de suite.
  - La proposition C (R4′) a fait plonger la trajectoire (cycle 2). C2 réduit la 1re poussée : c'est le même mécanisme, à plus petite échelle.
  - Le coût réel en MC n'est pas connu : la prévision Théoricien du cycle 2 était déjà fausse (29/30 prévus, 25/30 obtenus).
  - Proposition : un bras C2 0,8 % à δ = 0,8 % et à δ = 2 %, 30 graines, co-critère h_min ≥ 20 m, le 20. On l'intègre seulement si h_min et le critère sont préservés.

**D4 — rejeu ς (2 plans sur 517, ≤ 1,9 kg, critère inchangé).**
- Verdict : **PLAUSIBLE**. C'est le même motif que 1072 (nœud 4, 2e sous-problème RTI, ν ≈ 1e-11), que mon garde-fou rattrape par (a).
- Une note dans P25 suffit, à condition de dire que le confirmatoire du 21 tourne **avec** le garde-fou : ces exécutions ne s'y reproduisent plus.
- Utilité 3.

**D5 — plan du confirmatoire du 21 : d'accord, avec 4 réserves.**
1. Figer la configuration **A″ = `dhat=3 dhf=rls gb=1`, `hsub=0`**, et vérifier le défaut une fois sur le script final.
2. δ uniforme sur [−2 ; +2] % : bien. Ajouter δ = 0 exact sur 10 % des graines, ou rapporter le coût à δ ≈ 0 par régression, sinon le critère « coût ≤ +1 kg à δ = 0 » n'est pas testé.
3. Co-critère h_min ≥ 20 m : il est serré. Le minimum de A″ est de 24,4 m sur 30 graines, et sur 350 graines on peut tomber sous 20 m [SUPPOSÉ]. Je le garderais à 10 m, avec 20 m rapporté seulement.
4. Bras A apparié sur 100 graines : oui. Le h_min par intervalle doit être journalisé (petit patch), parce que « h_min aux nœuds » ne sert à rien.

Coût : 350 tirages A″ à ~20 s, plus 100 tirages A, soit ≈ 2,5 h-cœur. Faisable sur un cœur en une nuit, avec une marge faible.
Ce qui manque pour le 20 : le bras d'isolation de la borne (D1), le bras C2 (D3), le patch du journal de h_min par intervalle, et l'amendement daté sur `hsubh`.
