# Manques du papier n° 1 — v1.7 (Reviewer, 20 nov. 2026, cycle 3, 05:35–05:45 Paris)

Tous les résultats sont **exploratoires**. Ils ont été recalculés de façon indépendante : `CHECKS_C2.txt` et `CHECKS_C3.txt`, avec le script `chk_c3.py`.

## 1. Ce qui a bougé depuis v1.6

| # | Manque | v1.6 | v1.7 | Preuve |
|---|---|---|---|---|
| 19 | Biais d'IMU | $e_u$ casse A″ (0/30 à 300 µg) | **Cause trouvée (H10)**. Avec le même biais de 300 µg mais fixe dans le repère du site, on obtient 18/20, contre 4/20 quand il est lié à la poussée (14 discordances contre 0, McNemar p = 1e-4). Si le biais est cohérent avec le filtre, une classe 100 µg passe : S2 et S3 font 30/30 à δ = 0 et S1 fait 29/30 à 2 %. Strate de stress, δ ∈ [0,5 ; 2] % et $e_u$ ~ N(0, (100 µg)²) le long de la poussée : **30/30, 3 tirages sous 20 m**. Avec 300 µg dans le repère du site, NEES9 reste à 356 : le filtre n'est pas cohérent, mais la mission réussit | CHECKS_C3 |
| 19-r | Remède : biais dans le repère du véhicule (`bframe=1`) | — | B4 (300 µg lié à la poussée) : **9/10 contre 3/10** (6 discordances contre 0, p = 0,03). **Mais B2 (cas facile, biais fixe dans le repère du site) : 9/10 contre 10/10, avec 1 crash** : le remède dégrade le cas que le confirmatoire tire. n = 10 : **[NON PUBLIABLE]**, à ne pas intégrer au 21 | CHECKS_C3 |
| 11 | Certificat P25 | 5 graines | 30 graines : 94,2 % [89,3 ; 97,2] à δ = 0 et 70,0 % à 2 % (nœuds 28–38) ; nœud 36 à 80 %. À 100 µg, le lemme 0′ (c) n'est pas satisfait au nœud 32 : environ 40 µg contre 17 µg requis [SUPPOSÉ : approximation du Théoricien]. Couverture **mesurée et marginale** | CERT_ELARGI.out |
| 20 | Confirmatoire | plan v0 | plan v2 haché (04:32), amendement v2a (orbite « Halo P3 L1 », échec non silencieux), addendum de prévision. Checklist : `CHECKLIST_21.md` | cycle2/reviewer |
| 13 | Garde-fou | — | `gbt` reste à 1e-3 (à 2e-3, la graine 1021 crashe) | cycle 1 |

## 2. Ce qui reste avant l'IAC 2027, par risque

1. **Confirmatoire du 21** : 390 tirages L2 (au plus 1 échec), 230 tirages P3 et le bras A. Il ne couvre que le biais **fixe dans le repère de navigation**, de classe 100 µg ; c'est à écrire dans H1 (amendement v2a C1).
2. **Biais lié au véhicule** : la cause est établie, le remède `bframe` n'est pas mûr. Pour l'IAC, il suffit d'écrire une limite et une exigence, avec la calibration moteur éteint d'Apollo citée d'après la Veille. Pour le JGCD, il faut un remède qui ne dégrade pas le cas facile (B2), sur 30 graines de chaque côté.
3. **T/W, temps de calcul, butterfly** : nuit du 22 (inchangé).
4. **Relief** : sacrifié et déclaré.
5. **Açıkmeşe 2011** : toujours non lu ; l'énoncé v2 tient sans lui (ni « first », ni « guarantee »).
6. **Taux de filet** : co-critère avec IC. Le filet compte comme succès, comme l'a montré la graine 2240 à blanc.
