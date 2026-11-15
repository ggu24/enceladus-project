# Veille B, cycle 3 (15 nov. 2026) : précision des cartes d'Encelade pour la TRN (Q39)

## (1) Résumé (5 lignes)
- Le réseau de contrôle Cassini dense (Bland, Weller, Mayer & Archinal 2020, ISPRS Annals) donne des incertitudes au sol a posteriori de **37 m en latitude, 36 m en longitude et 57 m en rayon (RMS, 1σ)**. Le réseau de 2018 donnait 66/51/46 m (§2.2, §2.4). Le pôle Sud est bien couvert, mais sa géométrie stéréo y est la plus mauvaise (§4.2).
- Ces chiffres sont **relatifs au repère que le réseau définit lui-même**. Le rattachement au repère inertiel est un autre poste d'erreur, de l'ordre de 10² m au pôle Sud : écart de pôle d'environ 0,04° avec l'IAU, soit ≈ 170 m, et $W_0$ qui diffère de 1° selon la méthode (§3.1).
- Côté TRN (Restrepo et al. 2022, LuNaMaps) : « la position estimée ne peut pas être plus exacte que la carte » (résumé). La NASA laisse encore en **TBD** les exigences de distorsion des cartes (§III, exigence 3). Des erreurs systématiques de 100 m sont passées inaperçues dans les produits LRO jusqu'à une correction de datation (§III.C). Mars 2020 a atterri à moins de 5 m de la cible **choisie sur la carte** (§III.C).
- Recommandation : $\sigma_{\text{carte}}$ nominal = **40 m par axe horizontal** (1σ, biais constant sur un tirage), balayé sur {0 ; 40 ; 100 ; 300} m. Critère principal **dans le repère de la carte**, critère secondaire de 1 km dans le repère du corps (IAU).
- Avec 40 m par axe, le critère « 100 m du site vrai » est manqué dans ≈ 4,4 % des tirages. La porte de 50 m mesurée par rapport au site vrai l'est dans ≈ 46 %. Ce n'est donc pas un critère de guidage.

## (2) Affirmations numérotées

1. Bland et al. 2020 : 625 images Cassini ISS, 892 457 points de liaison, plus de 30 millions de mesures (§2.3). Ajustement par faisceaux sous ISIS jigsaw, qui résout le pointage des caméras mais **pas la position de la sonde** (§2.4). [VÉRIFIÉ : texte intégral via WebFetch du PDF Copernicus]
2. Incertitudes au sol a posteriori (RMS) : 37 m (lat), 36 m (lon), 57 m (rayon) ; résidu image 0,3 px (§2.4). Réseau de Bland et al. 2018 : résidus 0,45 px, soit 66 m (lat), 51 m (lon), 46 m (rayon) (§2.2). [VÉRIFIÉ : idem]
3. Modèle de forme maillé à 2 pixels par degré (**2,2 km/pixel**), couverture 92,5 %, 10,6 points par pixel en moyenne. À 6 pixels par degré (733 m), la couverture tombe à 57 % (§2.6, Fig. 4). Ce modèle sert à la géodésie, il est trop grossier pour une carte de TRN sous 5 km. [VÉRIFIÉ : idem]
4. Précision verticale attendue (EP) : 29–111 m pour les 10 % meilleurs points, < 200 m pour 70 % des données. L'EP est **la plus élevée aux pôles** : au pôle Sud, les vues ont des géométries trop semblables (§4.2, Fig. 8). Les grandes fractures des panaches (tiger stripes) sont « à peine » résolues. Un artefact de raccord entre images d'origine non expliquée existe près du terrain polaire Sud (§3.2). [VÉRIFIÉ : idem]
5. MNT stéréo antérieurs (Schenk & McKinnon 2009) : 200–950 m/pixel, précision verticale de 50–140 m, environ 50 % de la surface (§1.3 de Bland 2020). [VÉRIFIÉ : citation de seconde main dans Bland 2020]
6. Rattachement au repère : pôle de l'ajustement à (40,56° ; 83,56°) contre (40,66° ; 83,52°) pour l'IAU. $W_0$ vaut 6,088° par jigsaw et 7,063° par la méthode du cratère Salih. Les auteurs disent cet écart « inexpliqué » (§3.1). Au pôle Sud, un écart de pôle de 0,04° fait ≈ 173 m. Un écart de 1° sur $W_0$ fait ≈ 380 m à 85° S. [VÉRIFIÉ : chiffres du papier ; conversion en mètres par mon calcul ($R\,\delta\theta$ et $R\cos\varphi\,\delta\lambda$). Utiliser ces écarts comme σ est SUPPOSÉ.]
7. Restrepo et al. 2022 : les exigences de carte pour la TRN lunaire sont (i) une carte DEM + apparence sans couture, (ii) une erreur angulaire bornée de la normale, (iii) une distorsion « < TBD m (99 %) » (§III). [VÉRIFIÉ : pdftotext, texte intégral]
8. Altimètre LOLA : précision verticale ~10 cm, exactitude ~1 m. Erreurs d'orbite de LRO de 7/7/0,5 m (le long de la trace / en travers / radial). Après ajustement des traces, il reste 10–20 cm en horizontal (§II.A, §III.A). [VÉRIFIÉ : idem]
9. Décalage de datation des images LROC NAC : jusqu'à **100 m** d'erreur, ramenée au mètre par une simple compensation. Il reste aussi ~2 px de distorsion radiale non modélisée et une erreur d'attitude extrinsèque (§III.C, Fig. 5–7). [VÉRIFIÉ : idem]
10. Mars 2020 : posé à moins de 5 m de la cible choisie par le système d'atterrissage sûr sur la carte LVS. La carte avait été validée par deux cartes indépendantes et deux équipes, JPL et USGS (§III.C). [VÉRIFIÉ : idem] Le critère de vol est donc **relatif à la carte**.
11. Les études Europa Lander, Orbilander et L4 : je n'ai trouvé **aucune valeur ouverte** de l'erreur de carte supposée. La seule piste est jpl2022europalidar (NTRS, notice sans PDF). [VÉRIFIÉ : absence dans PAPIERS_A_TROUVER.md et dans ma recherche web ; ce que ces études supposent reste inconnu]
12. Les meilleures images Cassini des tiger stripes atteignent quelques dizaines de m/pixel, voire moins. Une carte locale de TRN à ~10–50 m/pixel serait donc possible sur des zones limitées. [SUPPOSÉ : non lu ici]

## (3) Résultats et recommandation

### Fiches papiers

**A. bland2020shape** : M. T. Bland, L. A. Weller, D. P. Mayer, B. A. Archinal (USGS), « A Global Shape Model for Saturn's Moon Enceladus from a Dense Photogrammetric Control Network », *ISPRS Annals* V-3-2020, 579–586.
- Éditeur : Copernicus (CC BY 4.0). DOI : 10.5194/isprs-annals-V-3-2020-579-2020.
- PDF : https://isprs-annals.copernicus.org/articles/V-3-2020/579/2020/isprs-annals-V-3-2020-579-2020.pdf
- Lu en entier via WebFetch. Le curl est refusé par le proxy (403), donc la lecture passe par un résumé exhaustif section par section, sans pdftotext.
- Problème : premier modèle de forme global dense d'Encelade.
- Chiffres : voir affirmations 1–6.
- Limites (selon les auteurs) : trous dans l'hémisphère arrière (§3.1) ; écart sur $W_0$ à valider (§3.1) ; artefact au terrain polaire Sud (§3.2) ; appariement par caractéristiques à étudier (§2.3) ; EP comme borne haute avec ρ = 1 (§4.2).
- Incohérences internes : 586, 621 ou 625 images selon le passage ; NMAD « < 100 m » dans le résumé contre « < 250 m » au §4.1.
- Pertinence Encelade : 5. Ce papier remplace bland2018, inaccessible, et en cite les chiffres.
- Catégorie : `05 Petits corps et lunes - dynamique, 3 corps, NRHO`.

**B. restrepo2022lunamaps** : C. I. Restrepo, N. E. Petro, M. K. Barker, E. Mazarico, A. Liounis, C. Gnam, S. Scheidt, J. Richardson (NASA GSFC), A. I. Ansar, Y. Cheng, Z. Morgan, Y. Iwashita (JPL), R. A. Beyer (SETI/Ames), « Building Lunar Maps for Terrain Relative Navigation and Hazard Detection Applications », AIAA SciTech 2022 (NTRS 20210024816).
- Éditeur : AIAA (version NTRS ouverte). DOI : 10.2514/6.2022-1248 [SUPPOSÉ : DOI non vérifié].
- PDF : https://ntrs.nasa.gov/api/citations/20210024816/downloads/LuNaMaps_Scitech2022_Nov19.pdf
- Lu en entier (pdftotext).
- Problème : construire et valider des cartes de référence pour la TRN et la détection de dangers au pôle Sud lunaire.
- Chiffres : voir affirmations 7–10.
- Limites (selon les auteurs) : métriques de distorsion encore TBD (§III) ; validation et MC de performance de la TRN seulement planifiés (§V–VI) ; ombres polaires sans topographie (§II.B).
- Pertinence Encelade : 4. Elle montre que même la Lune, bien mieux cartographiée, n'a pas encore de spécification de carte chiffrée, et que les erreurs d'une carte se mesurent par rapport à ses propres données.
- Catégorie : `07 GNC systeme - hardware, autonomie, missions`.

### Recommandation chiffrée pour le MC

**$\sigma_{\text{carte}}$ nominal = 40 m par axe horizontal à 1σ**, tiré une fois par tirage (biais constant), plus 60 m en vertical.
- Source : 37 et 36 m a posteriori (Bland 2020, §2.4), arrondis vers le haut parce que l'EP est la pire au pôle Sud (§4.2).
- Balayage : {0 ; 40 ; 100 ; 300} m. 100 m correspond au réseau de 2018 dégradé ; 300 m couvre l'erreur de rattachement (affirmation 6) et l'artefact polaire.
- Conséquence : la spécification « σ ≲ 30 m pour 100 m du site vrai » n'est **pas tenue d'office**. Avec 40 m, $P(r>100) = e^{-100^2/(2\cdot 40^2)} \approx 4{,}4\,\%$ pour un biais gaussien isotrope [VÉRIFIÉ : calcul python].

**Repère du critère de succès** :
1. **Critère principal dans le repère de la carte de référence.** Le site est défini comme un point de la carte, comme pour Mars 2020 (Restrepo 2022, §III.C). Écrire « porte de 50 m et 100 m du site, mesurés par rapport au terrain vu (carte) ». Le guidage en est seul responsable, et le biais de carte ne s'y moyenne pas, donc ne pénalise pas le guidage.
2. **Critère secondaire dans le repère fixé au corps (IAU)** : 1 km (ESA, TBC), qui inclut $\sigma_{\text{carte}}$ et le rattachement (~10² m).

Sur ce dernier critère, le MC du cycle 2 donne déjà 14/15 avec 300 m (journal du 15, §3). Le papier doit dire explicitement que le critère « site vrai à 100 m » dépend de la cartographie et non du guidage.

## (4) Ce qui n'a pas marché
- bland2018 (Wiley/AGU), USGS pubs, crossref, la version PDF d'ISPRS et elib.dlr.de : curl refusé par le proxy (403). ISPRS a été lu via WebFetch, qui fournit une extraction résumée et non le texte brut : une erreur fine sur un chiffre reste possible.
- Pas de source ouverte sur l'erreur de carte supposée par Europa Lander, Orbilander ou L4.
- Pas eu le temps de trouver un MNT local des tiger stripes (Schenk) ni park2024 (Caltech 403).

## (5) Livrables
- `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle3/veilleB/RAPPORT.md`
- `/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle3/veilleB/dl/luna.pdf` et `luna.txt`

## (6) Papiers inaccessibles
- **bland2018** : Bland et al., Earth Space Sci. 5(10):604–621, 2018, doi:10.1029/2018EA000399. Wiley et USGS bloqués par le proxy (403). Chiffres principaux repris de seconde main dans Bland 2020 §2.2.
- **jpl2022europalidar** : NTRS 20220003783, notice sans PDF. C'est la seule source probable de l'erreur de carte supposée pour Europa Lander.
- **park2024** : doi:10.1029/2023JE008054, Caltech 403.
- **Cheng, Ansar & Johnson 2021**, « Making an onboard reference map from MRO/CTX imagery for Mars 2020 LVS », Earth Space Sci. 8(8). Non tenté, à chercher : il donne le budget d'erreur d'une carte de vol réelle.

## (7) Questions pour Aug
- L'ESA suppose-t-elle pour L4 une carte locale produite par l'orbiteur avant la descente (comme LRO pour la Lune) ou la seule carte Cassini ? Dans le premier cas, $\sigma_{\text{carte}}$ tomberait à quelques mètres et Q39 disparaîtrait.
- Acceptes-tu un critère principal dans le repère de la carte ? C'est la pratique de Mars 2020.

## (8) Actus
Aucune cherchée (hors périmètre du cycle).
