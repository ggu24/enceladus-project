# Critique croisée Terrain, cycle 1 (21 nov., 02:45)

Voir la remise au coordinateur pour le texte complet. Points clés :
1. Biais « axial, nul moteur éteint » : peu physique. Facteur d'échelle × 0,017 g → quelques µg ; seule la rectification de vibration ou le transitoire thermique à l'allumage donnent un saut lié au boîtier, mais pas purement axial. Le cas réaliste dominant est un biais constant du boîtier sur 3 axes, présent en vol balistique et calibré avant l'allumage (Apollo 11, Orion), dont le résidu tourne avec le véhicule. Il faut donc 6 états (bframe=2), pas 4. Le terme fixe dans le site ≈ erreur de modèle de gravité ou accélérations non modélisées.
2. δ ±2 % : conservateur (≈ 12σ, 4× le 3σ Apollo) pour un moteur régulé et caractérisé en régime établi ; pas conservateur pour un moteur blow-down/pulsé (SLIM : 1,67 % à 1σ) ni pour une perte de moteur.
Source VRE : Pham & DeSimone, Analog Devices, 1 mars 2017.
