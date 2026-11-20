# Angle du cycle 2 — nuit du 20 nov. 2026 (écrit à 03:42 Paris, avant les agents)

Approfondissement du cycle 1 (meilleur point ouvert : le prior de biais d'accéléromètre décide si A″ tient).
**Angle** : « Fixer le modèle d'IMU et figer le confirmatoire » :
1. S1 : A″, δ = 2 %, e_u = 100 µg le long de la poussée, prior du filtre cohérent (sbf_ug=100), 2000–2029 (compléter le (iii) du cycle 1 à 30) ;
2. S2 / S3 : IMU « classe 100 µg » cohérente des deux côtés (biais vrai tiré ~N(0, (100 µg)²) ET prior du filtre 100 µg), sans e_u fixe, δ = 0, pour A″ et pour A (2060–2089) : la configuration A et son 350/350 dépendent-ils de la classe d'IMU ?
3. code unique fusionné (dtab, dumpcert, eu_ug, sbf_ug, eum, tov), défaut identique vérifié ;
4. pilote du certificat élargi (dumpcert, 2005–2029 × δ ∈ {0 ; 2 %}) ;
5. plan confirmatoire v2 tranché et haché ;
6. 2 papiers lus en entier sur la calibration en vol du biais d'accéléromètre / l'estimation conjointe biais–efficacité moteur.
**Critère** : (a) S1 ≥ 29/30 ou échec expliqué ; (b) S2/S3 tirés sur 30 graines et une décision écrite sur s_b ; (c) code fusionné identique au défaut sur 2 graines ; (d) plan v2 haché ; (e) ≥ 2 papiers lus en entier.
