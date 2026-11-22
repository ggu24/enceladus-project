# Ce que « H1 acceptée » ne démontre pas (Théoricien, 22 nov., cycle 3) — une demi-page

H1 et H1′ acceptées veulent dire ceci : 390/390 en L2 (borne CP unilatérale à 90 % : 99,41 %) et 230/230 en P3 (99,00 %), **dans la configuration testée et dans elle seule**. Voici ce que ce résultat ne montre pas (détails et coûts dans `cycle2/theoricien/PORTEE_HYPOTHESES.md`).

1. **Pas un taux de 99 % pour un vrai lander.**
   - Le biais d'accéléromètre est **fixe dans le repère de navigation** (plateforme stabilisée, R.7).
   - Avec un biais lié au boîtier (strapdown, le cas d'ENCORE), le seul chiffre disponible est 4/20 contre 18/20 (exploratoire, 300 µg axial).
2. **Pas une TRN réaliste.**
   - La TRN est active dès 30 km. Avec un début à 5 km, l'incertitude de $\hat\delta$ au nœud 16 est 1,6 fois plus grande (jouet), et le premier gros saut tombe au nœud 28, où $\mu_{28}$ ≈ 0,69 % de $\bar a$ a été dimensionné pour une TRN précoce.
   - Non testé (bras exploratoire `htrn=5` à venir).
3. **Pas la robustesse de $\beta^\star$.**
   - $\beta^\star$ est alloué sur le nominal L2 et réutilisé pour P3 ; P3 passe, mais avec ce seul profil.
   - Le profil n'est validé ni pour un autre T/W (1,47 ici) ni pour une autre TRN.
4. **Pas un calcul embarqué.**
   - La replanification est instantanée. Temps sol médian 0,28–1,0 s ; à 23 s de latence, le test de P25 se dégrade d'un facteur 1,8 au nœud 38.
5. **Pas une dynamique complète.**
   - Modèle 3-DoF sans attitude : la poussée tourne instantanément, alors que les filets naissent d'une vitesse latérale de 8–12 m/s en fin de freinage.
   - Terrain sphérique ; $g$ = 0,1135 m/s² sans la correction polaire de 1,3 % [SUPPOSÉ : $J_2$ dans la dynamique à vérifier].
6. **Pas un déficit réaliste.**
   - Le déficit est constant par tirage et uniforme sur ±2 %. Un déficit qui dérive (blow-down) ou des tirs pulsés de type SLIM ne sont pas couverts.
7. **Pas une validation indépendante de `nurel`.**
   - `nurel` a été conçu **après** la campagne antérieure, sur ses graines en échec (règle 6).
   - Ce confirmatoire est le seul test pré-enregistré de la règle, sur des graines neuves. Il valide la règle **figée**, pas le processus qui l'a produite : un deuxième remède conçu de la même façon demanderait sa propre campagne.
   - H2′ (7 contre 0) compare A‴ à A″, pas à la meilleure règle possible.
8. **Pas une propriété de faisabilité.**
   - (C) n'est pas tenue structurellement par la règle testée : 32/148 et 18/72 graines se redéclenchent, et les 5 filets sont tous chez ces graines.
   - Le succès mesuré repose aussi sur le filet du nœud 38 (5 activations, aucun échec).
   - La prop. N (variante locale) n'a pas été testée en MC, et (Hλ′) n'est pas vérifiée pour $\lambda=10^3$.
9. **Pas une borne sur la queue.**
   - Avec 0 échec sur 390, la borne de 99,41 % dit seulement que le taux d'échec est probablement inférieur à 0,6 %. Elle ne dit rien d'un taux de 10⁻³ ou 10⁻⁴, qu'exigerait une mission.
