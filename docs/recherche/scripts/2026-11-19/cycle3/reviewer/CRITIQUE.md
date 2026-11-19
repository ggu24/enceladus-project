# Critique croisée, cycle 3 (Reviewer, 05:33–05:45 CET)

Mes recalculs sont dans `CHECKS_C3.txt` (chk2.py, chk3.py, chk_rejeu.py). Je n'ai pas recalculé P5 : j'ai lu `STATS_A2P_P5_partiel_0527.txt`.

## Résultats

| Résultat | Statut | Util. | Objection principale | Verdict |
|---|---|---|---|---|
| A″ à 2 % : 30/30, h_min ≥ 24,4 m, +3,78 kg [+2,88 ; +4,68] (Ingénieur) | VÉRIFIÉ (recalcul) | 5 | n = 30 (CP90 ≥ 92,6 %), un seul biais d'IMU testé (3e-4 m/s²) | [À CONSOLIDER] |
| A″ à 0,8 % (P5) : 28/28, +1,06 kg [+0,67 ; +1,45], h_min min 24,7 m | PLAUSIBLE (lu, non recalculé ; partiel) | 5 | Les graines 2028–2029 manquent | [À CONSOLIDER] |
| A″ à δ = 0 : −0,01 kg [−0,10 ; +0,07] | VÉRIFIÉ | 4 | — | [PUBLIABLE] (corps) |
| dhat=1 : 28/30 sur des graines neuves (h_min 7,9 et 8,85 m) | VÉRIFIÉ | 4 | Le 30/30 du cycle 2 venait de graines vues au développement | [NON PUBLIABLE] comme remède |
| Enveloppe sans remède : −1 % → 30/30 ; +0,8 % → 9/30, filet 30/30 (Expérimentateur) | VÉRIFIÉ | 5 | Ergols à −1 % biaisés : le modèle donne un Isp gratuit | [PUBLIABLE] pour le mécanisme ; [À CONSOLIDER] pour les chiffres |
| Certificat de A″ : 97,5 / 94,5 / 72,7 % aux nœuds 28–38, 0 % avant le nœud 28 (Théoricien) | PLAUSIBLE (non refait) | 5 | Les $m_j$ viennent des plans de A du 17, pas de A″ (son SUPPOSÉ 6). Le nœud 38 est « certifié » par la boîte terminale ($m_{38}=0$), pas par la réserve | [À CONSOLIDER] |
| C2 : +0,92 kg pour δ_prior = 0,8 % ; +5,2 kg pour 2 % | PLAUSIBLE | 4 | Coûts déterministes au nominal, SCvx au plafond de 30 itérations : ce sont des majorants, non mesurés en MC | [À CONSOLIDER] |
| SLIM σ(ΔA) = 1,67 % (Veille, Ueda 2025, Tab. 7) | PLAUSIBLE (non relu) | 4 | « 1,67 % » est une lecture du rapport adimensionné (SUPPOSÉ 4 de la Veille) | [PUBLIABLE] avec la mention « design dispersion » |
| Rejeu ς : 2 plans sur 517, dans 2 graines sur 47, ≤ 1,9 kg, critère inchangé | VÉRIFIÉ (35 graines par moi, 47 par l'Expérimentateur) | 4 | Les deux cas sont au nœud 4 (1re RTI) | [PUBLIABLE] comme limite |
| Correctifs : gb (1021 : crash → 55 m) ; hsub | gb VÉRIFIÉ ; hsub sans effet mesurable | 3 | 0 déclenchement du garde-fou sur 150 tirages MC. hsub est sauté sous la surface ; code modifié après le hachage sans amendement | gb [À CONSOLIDER] ; hsub [NON PUBLIABLE] comme correctif |

## Points chauds

**(D1) A″ est-il prêt pour un confirmatoire ? Oui, à une condition.**
- La condition : un balayage du biais d'accéléromètre ($e_u$ de 100 et 300 µg, 20 graines à 2 %), le 20.
- **L'effet propre de la borne n'est pas isolé, mais ce n'est pas bloquant.** Le confirmatoire porte sur la configuration, pas sur l'attribution.
- C'est en revanche bloquant pour toute phrase du papier qui dirait « la borne min » plutôt que « A″ + RLS » améliore h_min. Un bras P2′ (dhat=1 + RLS + gb + hsub, 10 graines) suffirait le 20.
- Indice : le RLS converge au rang médian 1 contre 3,5 pour l'ancien filtre (STATS_A2P). L'écart de +10 m de h_min peut venir du filtre autant que de la borne.
- **Avec hsub**, gardé pour la prudence, à condition de :
  - corriger le saut sous la surface ;
  - remplacer `hmin_nodes_m`, égal à h_min partout, par le minimum de h en dense sur les nœuds 4–30 ;
  - déclarer `hsubh` = 1,5 km dans le plan.

**(D2) Formulation proposée pour le papier :** « the planned braking tolerates ≈ 0.6–0.7 % of unmodelled thrust deficit (9/30 at 0.8 %), whereas an over-thrust of 1 % is benign; flight (Apollo 14, +0.8 %) and design dispersions (SLIM, 1σ ≈ 1.7 %) are of that size. »
- Écrire « deviation » ou « dispersion », jamais « deficit » pour Apollo 14.
- 2 % n'est plus un « stress » : c'est ≈ 1,2σ d'une conception réelle.

**(D3) C2 dans la configuration finale : oui, avec δ_prior = 0,8 %, si le MC du 20 le confirme.**
- Le coût est ≤ 0,9 kg et la couverture passe à 97,5 % jusqu'à 0,8 %.
- À 2 %, la couverture reste à 72,7 % ; il faut l'écrire tel quel.
- C2 à 2 % (+5,2 kg) n'est pas justifié : A″ réussit déjà 30/30 à 2 %, et le certificat n'est pas le critère.
- **Phrase obligatoire** : « no replan before node 28 is certified ».

**(D4) Une note dans P25 suffit**, avec les chiffres 2/517 plans, 2/47 graines, ≤ 1,9 kg, critère inchangé, et la phrase « the guard was not active in the 350-run campaign ».
- Rejouer les 580 tirages ne changerait aucune conclusion. À ne pas faire.

**(D5) Plan du 21 : je le maintiens**, avec quatre ajouts :
- (i) $e_u$ tiré selon la classe d'IMU retenue (sinon le chiffre de fiabilité ne vaut qu'à 30 µg) ;
- (ii) C2 à δ_prior = 0,8 % si le 20 le valide ;
- (iii) les bornes du RLS, [−5 ; +10] %, couvrent [−2 ; +2] % : c'est bon, à déclarer ;
- (iv) les ergols du bras à δ < 0 sont rapportés, mais avec le débit qui suit la poussée réelle (`dmf=1`), sinon ils ne sont pas interprétables.
- **À faire le 20** :
  - P2′ ;
  - balayage de $e_u$ ;
  - C2 contre A″ en MC à 0,8 % et 2 % (30 graines) ;
  - hsub corrigé et testé ;
  - fin du rejeu ς ;
  - plan du 21 haché avec une règle de go/no-go.

## Abstract v1.5

Ajusté à 05:40 (300 mots) :
- ajout de « 28 of 28 at 0.8 % » ;
- le « +3,8 kg » passe dans le corps ;
- SLIM et le certificat vont dans le corps, faute de place.
