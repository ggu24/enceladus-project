
### 0bis. Critique croisée (03:00) : TRN tardive et connaissance RF à l'allumage

R6 supposait une TRN qui converge en ~3 min **dès l'allumage à 38,7 km**. C'est optimiste : Orbilander donne une TRN dès ~30 km et < 25 m à 5 km (App. C.2.1, Exhibit C-13, via `cycle5/terrain/nav_scenarios.md`). Le cas défendable est une TRN qui n'atteint le niveau A qu'à 5 km. Je l'ai refait (`mc_sep9.py`, option `jon` : connaissance d'allumage gardée jusqu'au nœud `jon`, puis convergence exponentielle vers 5 m / 0,02 m/s par axe en ~2 nœuds ; nœud 22 = 4,9 km, nœud 14 = 10,3 km d'altitude nominale [VÉRIFIÉ : `probe2.py`] ; mêmes graines ; 20 tirages) :

| Variante (connaissance à l'allumage par axe → niveau A à partir de) | Succès | Sans critère de surface | Réf. B, mêmes graines | Conn. A, mêmes graines |
|---|---|---|---|---|
| R10 : B (300 m, 0,3 m/s) → TRN à **10 km** | 18/20 = 90 % [70–97] | 20/20 | 4/20 | 16/20 |
| R9 : B (300 m, 0,3 m/s) → TRN à **5 km** | 15/20 = 75 % [53–89] | 18/20 | 4/20 | 16/20 |
| R11 : A (50 m, 0,05 m/s) → TRN à **5 km** | 18/20 = 90 % [70–97] | 20/20 | 4/20 | 16/20 |
| R12 : « RF coupé 1 h avant, orbiteur co-localisé » (1150 m, 0,4 m/s ; Terrain, pire $\tau$) → TRN à **5 km** | **3/20 = 15 %** [5–36] | 3/20 | 4/20 | 16/20 |
| R13 : R12 avec trust region $\Delta$ = 5 et jusqu'à 6 résolutions par replanification | __R13__ | | | |

Lecture :
1. **Avec une TRN à 5 km, la connaissance à l'allumage compte, et par effet de seuil** : 90 % (50 m) → 75 % (300 m) → 15 % (1150 m par axe). Entre 300 m et 1150 m, la chaîne casse (raté médian 4,6 km, $\nu$ médian 2,5 : le plan construit sur l'estimé faux n'est plus rattrapable quand la TRN corrige à 5 km). Cela **corrige ma conclusion de 02:49**, qui ne valait que pour une TRN précoce.
2. Pour 50–300 m par axe à l'allumage et une TRN à ≥ 5 km, la chaîne tient (75–90 %) : la connaissance à l'allumage est un **seuil**, pas un continuum à optimiser.
3. Les niveaux RF du Terrain et de la Veille A vont de 150 à 1150 m selon le déphasage orbiteur–lander et la coupure du lien. Ils **traversent ce seuil**. Le déphasage $\tau$ peut donc faire passer le succès de ~15 % à ~75–90 % si la TRN est tardive. C'est la première dépendance « trajectoire → succès » mesurée de la nuit qui dépasse le bruit.
4. Mais c'est une dépendance par **un scalaire discret de conception de mission** ($\tau$, l'instant de DOI par rapport à la phase de l'orbiteur, ou le choix de l'orbite : Halo P3 551 m contre Butterfly 2,6 km en RF, Théoricien `synth.txt`), à fixer avant la descente. Ce n'est pas une variable de guidage en boucle fermée. Le Théoricien montre en plus que la seule variable de guidage continue ($t_{\text{lead}}$) agit de façon monotone : « allumer le plus tard possible avant la falaise ».
5. Limites [SUPPOSÉ] : modèle Gauss–Markov prescrit (pas de filtre), convergence de la TRN idéalisée (2 nœuds), Fisher RF sans biais de distance ni bruit de processus (Terrain, Veille A), 20 tirages par variante.
