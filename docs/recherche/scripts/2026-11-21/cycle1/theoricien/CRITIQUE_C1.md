# Critique croisée du cycle 1, par le Théoricien (21 nov., 02:40)

Sources : `DIGEST_RAPPORTS.md` ; le patch `ingenieur/bframe2.diff` et `PLAN_BF2.txt` ; mes calculs `obs_x.py` → `obs_x_sortie.txt` (< 2 s CPU) ; mon patch `bf4/bvax.diff`, qui s'applique après `bframe2_eufsite.diff` et compile.

## (1) Le `bframe=2` de l'Ingénieur et le lemme 0″

**Cohérence : oui** [VÉRIFIÉ : lecture du diff]. Le patch fait exactement ce que le lemme décrit :
- biais total $b_s + R_B b_v$, avec $F_{v,b_s} = -I$ et $F_{v,b_v} = -R_B$ ;
- `dh_update` et la mécanisation passent par `bsite` ;
- le NEES est calculé sur le biais total (`Tb_`) ;
- les états $b_v$ sont ajoutés après le tirage `e0`, donc l'appariement des graines est conservé.

**Direction hors plan inobservable.** Avec un prior fini, la direction $b_{s,y} - b_{v,2}$ reste au prior. La covariance reste définie et le NEES sur le total n'en souffre pas. Le lemme 0″, point 2, dit qu'elle n'agit pas sur $\varepsilon_a$. Elle ne fait donc pas de dégât direct.

**Le dégât vient d'ailleurs : le prior de 300 µg mis sur les axes transverses $e_1$, $e_2$.** La vérité simulée n'a pas de composante transverse (`eu_vec`). Comparaison dans mon jouet, vérité axiale à 300 µg, profil à pleine poussée (`obs_x_sortie.txt`) :

| Filtre | $\sigma_r$ horizontal au nœud 24 (avant TRN) | $\sigma_\delta$ au nœud 24 | $\sigma_r$ au nœud 38 |
|---|---|---|---|
| 6 états, prior $b_v$ 300 µg sur 3 axes | 2 014 m | 0,745 % | 16,1 m |
| 4 états (axial 300 µg, transverse nul) | 848 m | 0,277 % | 15,3 m |

- **La covariance annoncée est 2,4 fois plus grande avant la TRN.** À l'arrivée de la TRN (nœud 25), le gain est donc plus fort et le saut d'estimé potentiellement plus grand, ce qui sollicite P25. Je n'ai pas chiffré le saut réel : il dépend de l'erreur vraie, que seule la simulation donne.
- **$\sigma_\delta$ est 2,7 fois plus grand avant la TRN.** Le jouet ne reproduit pas l'effet de l'excursion transverse sur le RLS du code.
- **Lien avec le test jouet de l'Ingénieur.** Son erreur 0,058 contre 0,012 aux nœuds 30–39 est le même phénomène [VÉRIFIÉ : `bf2/test_bframe2_sortie.txt`]. Je l'interprète ainsi [PLAUSIBLE, non testé dans son jouet] : la convergence est lente parce que le prior transverse est inutile ; ce n'est pas la convergence propre aux 6 états.

**Proposition : le mode 4 états dans le même patch.** C'est `bvax=1`, 7 lignes, dans `theoricien/bf4/bvax.diff`.
- Ce qu'il fait : prior et $Q$ nuls sur $e_1$ et $e_2$ de $b_v$ (masque `BVM = diag(0,0,1)`), et un champ `bvax` dans le jsonl seulement si l'option est active.
- Ce qu'il ne touche pas : `bframe=2` sans `bvax` reste identique à la version de l'Ingénieur. Avec $P$ nul sur ces lignes, le gain de Kalman y est nul et la forme de Joseph garde les zéros.
- Ce qui reste à faire : un essai à blanc.

**Ajout proposé à `PLAN_BF2.txt`** (avant le hachage) : un bras `bframe=2 bvax=1` sur C4 et C2, soit 20 tirages de plus, ≈ 6 min. Prévision : C4 au moins aussi bon que `bframe=2`, C2 sans dégradation. Le plan de l'Ingénieur (32 tirages, références appariées déjà disponibles) est meilleur que mon plan à 150 tirages comme 1re étape. Le mien sert de confirmation ensuite.

## (2) Facteur d'échelle axial $s_{az}$ (nouveau symbole, celui de Terrain/Veille)

Extension du lemme en une ligne :
- l'accéléromètre mesure $(1+s_{az})\lVert a\rVert$ le long de la poussée, avec $\lVert a\rVert = (1-\delta)\lVert u\rVert$ ;
- dans le canal poussée, $y_T = (\delta - (1-\delta)s_{az})\lVert u\rVert$ : $\delta$ et $s_{az}$ sont **exactement colinéaires** au 1er ordre, et aucune modulation de $\lVert u\rVert$ ne les sépare (contrairement à $b_{v,\parallel}$) ;
- la navigation voit $s_{az}\lVert a\rVert\hat u$ et jamais $\delta$ : c'est elle seule qui les sépare, donc la TRN sous 5 km ;
- contre $b_{v,\parallel}$, la navigation ne sépare $s_{az}$ que par la variation de $\lVert a\rVert$ (10 % en pleine poussée), donc faiblement ;
- une calibration en vol balistique est inutile, puisque $s_{az}$ est invisible à poussée nulle.

Jouet [VÉRIFIÉ : `obs_x_sortie.txt`] :

| Canaux | Rang |
|---|---|
| canal poussée seul | 4/12 |
| navigation seule | 10/12 |
| navigation + canal poussée | 12/12, mais valeur singulière normalisée min/max 1,1e-7 (très mal conditionné) |

**Conséquence** : avant la TRN, $\sigma_\delta \ge \sigma(s_{az})$, quoi qu'on fasse. Pour une IMU tactique, $s_{az} \approx$ 100–1000 ppm [SUPPOSÉ : ordre de grandeur courant, non sourcé], soit 0,01–0,1 %. C'est de second ordre devant le biais (0,5–0,85 %), sauf IMU mal calibrée.

## (3) Si le « cas facile » n'est pas physique pour une IMU strapdown

L'argument d'excès de confiance **tient, et il se renforce**.
- Il compare le filtre à biais fixe dans le site à un filtre honnête sous une vérité liée au véhicule. Il ne suppose pas que la vérité fixe dans le site soit physique.
- Une vérité strapdown, biais fixe dans le boîtier sur 3 axes, mal-spécifie le filtre à 9 états sur les trois composantes, pas seulement sur l'axe.

Ce qui change :
- **(a) Le mode 4 états ne suffit plus.** Une vérité strapdown a des composantes transverses : il faut les 3 états liés au véhicule, plus une loi de roulis. Le 3-DoF n'a pas de roulis, donc seule la composante axiale est physiquement définie chez nous.
- **(b) $b_s$ perd son sens de biais d'IMU.** Il garde un sens physique d'erreur d'accélération fixe dans le site, par exemple une anomalie de gravité locale [SUPPOSÉ]. Il vaut mieux lui donner un petit prior que le supprimer.
- **(c) Pour une plateforme stabilisée (Apollo), le cas facile est physique.** La plateforme est fixe dans l'inertiel ; le repère du site tourne de ≈ 5° en 30 min (période de rotation d'Encelade 1,37 j), ce qui est négligeable. Les 10–41 µg d'Apollo 11 ne transposent donc pas à une IMU strapdown [PLAUSIBLE : je retiens le constat de Terrain].
- **Pour le papier** : présenter `bframe=2` (ou `bvax`) comme le modèle strapdown, et le « cas facile » comme une plateforme stabilisée ou un contrôle de non-régression, pas comme le cas nominal.

## Avis sur les autres affirmations du digest

| Agent / affirmation | Statut | Utilité (1–5) | Objection |
|---|---|---|---|
| Ingénieur : `bframe=2` cohérent, jacobiennes OK | vérifié (lecture du diff ; sortie du test jouet lue) | 5 | prior de 300 µg sur les axes transverses (voir (1)) ; ajouter le bras `bvax=1` |
| Ingénieur : convergence plus lente (0,058 contre 0,012) | vérifié (sortie lue) | 4 | la cause est probablement le prior transverse, pas le nombre d'états |
| Terrain : DPS en pleine poussée, écart −0,15 à +0,34 % (3σ prédit ±0,49 %) | plausible (non relu) | 5 | un $\delta$ réaliste est ≤ 0,5 % : notre 2 % est un cas de stress. Le $\sigma_\delta$ avant la TRN dû au biais (0,5–0,85 %) est alors **du même ordre que le $\delta$ physique** : $\hat\delta$ n'apporte presque rien avant la TRN sans exigence IMU |
| Terrain : filtres de vol (Bishop 2016, Ward 2024) avec biais, échelle et désalignement dans le repère capteur | plausible | 5 | confirme (3) ; le désalignement est un 3e terme confondu, non traité ici |
| Terrain : « cas facile » = plateforme stabilisée d'Apollo | plausible | 4 | voir (3c) |
| Veille : Carson 2008, partition fixe, pas d'incertitude de commande | plausible (lu par WebFetch : ne compte pas comme lu en entier selon les règles) | 5 | répond à mes points 1 et 2 de `NOUVEAUTE_v3.md` pour Carson 2008, pas pour Açıkmeşe 2011 (l'incertitude « incrementally conic » peut couvrir $B$) : garder [À CONSOLIDER] |
| Veille : Soldati 2025, poussée dégradée connue exactement | plausible | 4 | contraste utile : eux supposent une détection et isolation de panne idéale, nous estimons $\delta$ |
| Reviewer : pré-enregistrement conforme, v2c | non vérifié par moi | 4 | — |
