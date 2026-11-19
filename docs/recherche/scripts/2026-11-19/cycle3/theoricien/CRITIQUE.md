# Critique croisée — Théoricien, cycle 3 (19 nov., 05:40)
Sources : ingenieur/STATS_A2P.txt, experimentateur/STATS_C3.txt et STATS_REJEU.txt, RAPPORT.md des 4 agents, mes fichiers cert_a2p.out, cert_c.out, propc.out.

**Prévisions hachées (SHA 8f62c51e…) comparées aux résultats** : 21 chiffres sur 25 dans la fourchette.
- **A″ à 2 %** :
  - réussite : prévu 30/30 [28–30], obtenu 30/30 ✓ ;
  - ergols : prévu +4,0 kg [2,5 ; 5,5], obtenu +3,79 ✓ ;
  - h_min médian : prévu 40 m [32–48], obtenu 44,6 ✓ ; h_min minimal : prévu 14 m [8–25], obtenu 24,4 ✓ ;
  - filets 1 ✓, crashs 0 ✓.
- **dhat=1 à 2 %** :
  - réussite : prévu 30/30 [28–30], obtenu 28/30 (au bord) ;
  - h_min minimal : prévu 12 m [8–25], obtenu **7,9 ✗** ;
  - ergols : prévu +4,0 kg, obtenu +3,33 ✓.
- **A″ − dhat=1** : prévu +0,1 kg [−0,8 ; 1,0], obtenu +0,46 ✓.
- **A″ à δ = 0** : prévu +0,02 kg, obtenu −0,01 ✓.
- **A″ à 0,8 %** : prévu +1,6 kg [0,8 ; 2,6], obtenu +1,10 ✓ ; 30/30 ✓.
- **Sans remède** :
  - −1 % : 30/30 ✓ ; −1,4 kg (médianes) ✓ ;
  - +0,8 % : réussite prévue 15/30 [8–22], obtenue 9/30 (au bord) ; filets 24 [16–30] → 30 (au bord) ; crashs 12 [5–20] → 19 ✓ ; ν_max 4e-2 → 4,19e-2 ✓.
- **Biais récurrent** (2e cycle de suite) : je sous-estime la gravité sans remède. Les ν_max sont bien prévus, mais la conversion ν → filet → crash est plus raide que je ne le modélise.

**(D1) A″ 30/30, −0,01 kg, 30/30 à 0,8 %** (c'est 30/30 dans STATS_A2P, non 28/28) : VÉRIFIÉ ; utilité 5.
- **Prêt pour un confirmatoire de la configuration en bloc** : oui.
- **Objection principale** : A″ contre dhat=1 fait 30 contre 28, mais les deux écarts sont des h_min de 7,9 et 8,9 m, juste sous le seuil.
  - Non significatif : test de McNemar exact, 2 discordants, p = 0,5.
  - Confondu : RLS, gb et hsub changent en même temps.
- **Bloquant pour la phrase causale du papier** (« la borne honnête supprime les h_min < 10 m »), **pas pour le confirmatoire**.
- Pour le 20 : rejouer dhat=1 + rls + gb + hsub sur 2000–2029. Coût : 10 min.
- Garder hsub : il est quasi gratuit et ferme le trou du plancher entre les nœuds (défaut du cycle 2). Le confirmatoire doit tester la configuration qui sera publiée.
- Cohérence avec CERT_A2P : la borne est active aux nœuds 32/36/38 à 2 % et 36/38 à 0,8 % (STATS_A2P, post hoc). C'est exactement les nœuds où je prévois $\tilde r_j\to0$, avec le nœud 36 actif environ une fois sur deux à 0,8 % parce que $\hat\delta\approx\beta_{36}$ = 0,81 %.

**(D2)** VÉRIFIÉ ; utilité 5. Formulation proposée : « l'erreur de poussée est asymétrique. Une sur-poussée de 1 % est bénigne (30/30, −1,4 kg) ; un déficit non compensé fait échouer la descente dès 0,5 % (26/30), et à 0,8 % (9/30), soit l'ordre de l'écart mesuré en vol sur Apollo 14 en valeur absolue et la moitié du 1σ de conception de SLIM (1,67 %, Ueda 2025, tab. 7). La compensation est donc obligatoire. »
- **Objection** : le σ(ΔA) de SLIM est un écart d'accélération en conception, pas un déficit constant mesuré. Il faut l'écrire comme ordre de grandeur, pas comme une loi.

**(D3)** Les chiffres de couverture sont VÉRIFIÉS, sous l'hypothèse SUPPOSÉE que les $m_j$ du 17 représentent A″ ; utilité 5.
- **Adopter C2 dans la configuration finale ? Pas le 21.** C2 n'a aucun tirage MC, et il réduit la 1re poussée : c'est le mécanisme d'A′, même si $\hat\delta^{\text{pl}}$ y décroît. De plus, +0,9 kg est un majorant déterministe.
- Le papier peut publier A″ avec une couverture mesurée en fonction de δ. C2 y figure comme option certifiée et chiffrée, à tester le 20 : 30 graines à δ = 0 / 0,8 / 2 %.
- **Faiblesse principale, à écrire en clair** : aucune replanification n'est certifiée avant le nœud 28, et ce n'est pas dû à δ.

**(D4)** VÉRIFIÉ ; utilité 4. La note dans P25 suffit, puisque le garde-fou (seuil ς 1e-4) est actif dans la configuration finale et aurait intercepté ces deux plans. Le confirmatoire du 21 doit enregistrer ς par plan exécuté (co-critère du Reviewer) ; aucun rejeu des 580 graines n'est nécessaire.

**(D5)** D'accord, avec deux réserves :
- **Filet ≤ 2 %** : A″ en a eu 1/30 à 2 % (3,3 %). Sur une loi uniforme [−2 ; +2], environ 25 % des tirages auront δ > 1 %, donc le risque d'échec du co-critère sur un événement bénin est réel. Proposition : filet ≤ 5 %, ou stratifié par |δ|, fixé AVANT le tirage.
- **h_min ≥ 20 m** : la marge est faible (minimum observé 24,4 m).
- **À faire le 20 :**
  - l'isolement de la borne (D1) ;
  - erreur de masse ±1 % (Q de la Veille du cycle 2 : elle entre dans $\hat\delta$ sans s'annuler) ;
  - `cert_run.py` sur A″, 10 graines à 2 %, pour mesurer les $m_j$ réels ;
  - le MC de C2 si on veut l'adopter ;
  - la vérification de h entre les nœuds en continu : écart nœuds–continu de 0,0 m dans STATS_A2P, déjà satisfait.
