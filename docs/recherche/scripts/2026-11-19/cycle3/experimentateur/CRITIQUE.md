# Critique croisée cycle 3 — Expérimentateur (05:3x, aucun nouveau MC)
Mise à jour : le rejeu est terminé, **n = 60 (730–789)**, critère identique 60/60, **2/660 plans exécutés avec ς > 1e-4** (752 : 0,313 ; 764 : 0,137 ; nœud 4, RTI, ν ≈ 1e-11), 1,94 + 0,85 kg brûlés sans poussée, médiane 0,0006 kg [VÉRIFIÉ : STATS_REJEU.txt].

| # | Résultat (agent) | Verdict | Util. | Objection principale |
|---|---|---|---|---|
| 1 | A″ 30/30 à 2 %, h_min min 24,4 m, +3,8 kg vs A ; −0,015 kg à δ = 0 (Ing., Rev.) | VÉRIFIÉ (Rev. chk2/chk3) | 5 | **A″ n'a jamais tourné à δ < 0.** Le confirmatoire proposé tire δ ∈ [−2 ; +2] %. La commande $u/(1-\hat\delta)$ avec $\hat\delta<0$ la réduit, et la borne vaut alors $1-\beta_j$ : c'est probablement bénin (M10 l'est sans remède), mais ce n'est pas testé. |
| 2 | A″ 30/30 à 0,8 %, 0 filet, +1,10 kg [0,73 ; 1,47] (Ing. P5, STATS_A2P.txt) | VÉRIFIÉ (fichier) | 5 | Sur les mêmes graines exploratoires, sans remède : 9/30. Le gain est spectaculaire mais vient des graines 2000–2029 ; ma référence est sur 2060–2089. Il manque une paire A/A″ sur des graines communes à 0,8 %. |
| 3 | `dhat=1` 28/30 sur graines neuves (h_min 7,9 / 8,9 m) | VÉRIFIÉ | 4 | La comparaison A″ − dhat=1 (+10,4 m) confond borne, RLS et hsub (Rev.). Ce n'est pas bloquant pour le confirmatoire, qui certifie une configuration et non un composant. C'est en revanche bloquant pour la phrase du papier « la borne min(·) apporte X m » : il faut l'ablation `dhat=1 dhf=rls gb=1 hsub=1` sur 2000–2029 le 20. |
| 4 | gb=1 sauve 1021 (−53,6 → 55,4 m) | VÉRIFIÉ (n = 1) | 4 | Le seuil 1e-3 est franchi de justesse (1,28e-3). Il faut le tester sur 1021 avec un seuil de 2e-3 pour vérifier que la règle n'est pas ajustée au cas. |
| 5 | hsub : sans effet mesurable ; sauté si la référence est sous la surface (Rev. 10) | VÉRIFIÉ | 2 | `hmin_nodes_m = hmin_cont_m` partout : aucune violation entre les nœuds n'a été observée ce soir. On peut garder hsub (coût nul) en corrigeant le cas `hh >= 0`, et déclarer qu'il est inactif dans les données. |
| 6 | Sans remède : −1 % → 30/30, −1,34 kg ; +0,8 % → 9/30, 19 crashs (moi) | VÉRIFIÉ (Rev. 15) | 5 | Ma vérité ne plafonne pas la poussée à T_max (jusqu'à 1,01 T_max). Les trois prévisions étaient optimistes à 0,8 %. |
| 7 | Certificat P25 de A″ : 97,5 / 94,5 / 72,7 % aux nœuds 28–38, 0 % aux nœuds 4–24 (Th.) | PLAUSIBLE (calcul relu en sortie, non refait) | 4 | Au nœud 38, la couverture vient de $m_{38}=0$ (boîte terminale) et ne doit rien à la réserve. Les $m_j$ sont ceux du 17, pas ceux de A″ à 2 %. |
| 8 | C2 : +0,9 kg pour δ_prior = 0,8 % (Th.) | PLAUSIBLE, majorant (SCvx au plafond d'itérations) | 3 | Le gain est un point de certificat (94,5 → 97,5 %), pas des échecs observés : A″ fait déjà 30/30 et 0 filet à 0,8 %. |
| 9 | SLIM σ(ΔA) = 1,67 % (Veille, Tab. 7) | PLAUSIBLE (lecture « rapport » = %, SUPPOSÉ) | 4 | C'est un σ de conception, pas une mesure de vol. Le seul écart de vol chiffré reste Apollo 14, à +0,8 %. |
| 10 | Rejeu ς : 2/660 plans (moi ; Rev. 17 à n = 35) | VÉRIFIÉ, n = 60 complet | 4 | Les deux cas tombent au même endroit (1re RTI, j = 4), comme 1072. C'est un défaut structurel du point de départ de la RTI, pas du bruit. |

**D1 — A″ prêt pour un confirmatoire ?** Oui sous conditions, à remplir le 20 :
- (i) A″ à δ = −1 % et −2 % sur 30 graines, avec le critère « 30/30 et pas de perte d'ergols > 0,5 kg contre A » ;
- (ii) l'ablation de la borne (point 3) ;
- (iii) l'amendement manquant au plan de l'Ingénieur (code modifié après le hachage, Rev. 2).

hsub peut rester, une fois le cas `hh >= 0` corrigé. Le confondant borne/RLS ne bloque pas le confirmatoire ; il bloque seulement la phrase causale du papier.

**D2 — formulation proposée :** « Sans compensation, l'enveloppe est asymétrique. Une sur-poussée de 1 % est bénigne (30/30, −1,3 kg). Un déficit de 0,8 %, c'est-à-dire l'écart de vol d'Apollo 14 en valeur absolue et la moitié du σ de conception de SLIM, fait tomber la réussite à 9/30 (IC CP 90 % [0,17 ; 0,47]). Le seuil à 50 % se situe entre 0,6 et 0,8 % (n = 30 par point). » Il faut citer le signe (+) d'Apollo 14 honnêtement.

**D3 — C2 dans la configuration finale ?** Pas sans MC. Je propose de l'ajouter au plan du 20 : C2 + A″ contre A″, à δ = 0 et 0,8 %, 30 graines appariées. Critère d'adoption : coût ≤ 1 kg à δ = 0 et h_min non dégradé. À défaut, C2 reste une remarque du papier (« certifiable à 97,5 % pour +0,9 kg »).

**D4 — note dans P25 suffisante ?** Oui, avec les chiffres complets : 2/660 plans, 2/60 graines, IC [0,6 ; 10,3 %], ≤ 1,94 kg, critère 60/60 identique. Il faut ajouter que les deux cas sont à j = 4 avec ν ≈ 0, et que le garde-fou les aurait rattrapés par le repli (a), comme pour 1072. Inutile de rejouer les 580 graines.

**D5 — plan du 21 :** d'accord sur 350 graines (1100–1449), δ ~ U[−2 ; +2] %, bras A apparié sur 100 graines, et les co-critères. Trois réserves :
- (a) Le co-critère « ς exécuté ≤ 1e-4 » est vrai par construction avec le garde-fou, sauf en repli (c). Il faut rapporter aussi le **nombre de refus et le nombre de (c)**, sinon ce co-critère est vide.
- (b) La moitié de U[−2 ; +2] est négative, et A″ n'y a jamais tourné (D1-i).
- (c) À ~25 s par tirage et 2 cœurs partagés, 350 + 100 tirages font environ 1,6 h-cœur. C'est faisable, mais l'arrêt dur et le n minimum de 230 doivent être hachés.

Manque pour le 20 : D1-i, D1-ii, D1-iii, D3, le seuil gb (point 4), et une paire A/A″ à 0,8 % sur graines communes.
