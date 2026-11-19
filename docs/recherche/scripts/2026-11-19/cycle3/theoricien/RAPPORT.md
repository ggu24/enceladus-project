# RAPPORT — Théoricien, cycle 3 (19 nov. 2026, rendu vers 04:52 Paris)

## (1) Résumé
1. Les prévisions chiffrées (Ingénieur 2000–2029, Expérimentateur 2060–2089, mes propres calculs) ont été écrites et hachées à **04:37**, avant 04:55. SHA256 `8f62c51e…a9a6`.
2. **Certificat P25 pour A″** ($\beta^{\text{eff}}=\max(\beta_j,\hat\delta)$) évalué avec le $m_j$ exact du 17 sur 200 replanifications réelles. Couverture des sauts aux nœuds 28–38 : **97,5 % / 94,5 % / 72,7 %** à δ = 0 / 0,8 / 2 %. Aucun saut n'est certifié aux nœuds 4–24, quel que soit δ.
3. Le déficit consomme la réserve une pour une : tout nœud tel que $\beta_{j'}\le\delta$ perd sa libération, soit les nœuds 36 et 38 à 2 %. Le gel de $\hat\delta$ au nœud 38 vaut 10 points de couverture à 2 %.
4. **Proposition C** : la version additive (C2) restaure 97,5 % de couverture pour tout δ ≤ δ_prior. Elle coûte au nominal +0,9 kg (δ_prior = 0,8 %) et +5,2 kg (2 %), presque tout payé pendant la 1re poussée. La réallocation de β* à budget accru sous A″ (C1) ne règle pas le nœud 38.
5. La sous-section P25 du papier est rédigée dans son état honnête. Recommandation : A″ + C2 avec δ_prior = 0,8 %.

## (2) Affirmations
1. [VÉRIFIÉ : `sha256sum`, SHA_PREVISIONS_C3.txt, horodaté 04:37:56 CET] PREVISIONS_C3.md est haché avant 04:55 et avant tout résultat du cycle 3 des autres agents (leurs dossiers ne contenaient alors aucune statistique).
2. [VÉRIFIÉ : cert_a2p.out] À δ = 0, l'évaluation reproduit exactement la colonne L de `ana_L2.txt` du 17 : 19/20/19/20 aux nœuds 28/32/36/38, et 0 aux nœuds 4–24.
3. [VÉRIFIÉ : cert_a2p.out, variante écrêtée + bruit de $\hat\delta$ + gel] Sauts certifiés sur 20 par nœud (28/32/36/38) :
   - à 0,8 % : 19 / 20 / 19 / 17,6 ;
   - à 2 % : 19 / 17,3 / 4,9 / 17,0.
   Libérations médianes $\tilde r_j$ à 2 % : 0,685 / 0,311 / 0,001 / 0 %.
4. [VÉRIFIÉ : algèbre] $\tilde\rho_j=\max(\rho_j-(\beta^{\text{eff}}_j-\beta_j),\tilde r_j)$ si la référence A″ est la référence A écrêtée [SUPPOSÉ : écrêtage]. Sans cette hypothèse, les chiffres changent de ≤ 1 point (mode `rig`).
5. [VÉRIFIÉ : CERT_L2.jsonl] Au nœud 38, $m_{38}=0$ pour 18 graines sur 20 : la boîte terminale absorbe le saut. C'est pourquoi le nœud 38 reste « certifié » à $\tilde r=0$ ; ce certificat ne doit rien à une réserve.
6. [SUPPOSÉ] Les $m_j$ de la configuration du 17 (L2) représentent les sauts de navigation sous A″. Le lemme 0 le justifie à état égal, mais à 2 % la trajectoire diffère.
7. [VÉRIFIÉ : `cmp` IDENTIQUE] `l4_alloc.py` du 16, relancé à $B_0$ = 3 %, reproduit bstar_B0.03_j28.json. À 3,8 % et 5 % : $\beta_{36}$ = 1,05 / 1,47 %, et $\prod F_j$ passe de 0,0034 à 0,024 et 0,137 (borne fermée $g_j$).
8. [VÉRIFIÉ : propc.out] Coût nominal déterministe, référence 216,432 kg :
   - borne réduite statique : +0,16 / +1,03 / +6,72 kg à 0,24 / 0,8 / 2 % ;
   - C2 libéré au nœud 4 jusqu'au résidu de 0,24 % : +0,92 / +5,16 kg.
   [SUPPOSÉ : SCvx au plafond de 30 itérations, donc ce sont des majorants]
9. [VÉRIFIÉ : cert_c.out] Couverture aux nœuds 28–38 :
   - C2 : 97,5–97,6 % pour tout δ ≤ δ_prior ;
   - C1 : 83,4 % ($B_0$ = 3,8 %) et 95,8 % (5 %) à 2 %, avec $\tilde r_{38}=0$ dans les deux cas.
10. [SUPPOSÉ] Le coût de C2 tomberait vers le cas « libéré » si δ_prior ne s'appliquait qu'à l'arc saturé, la 1re poussée restant pleine. Non testé.

## (3) Résultats et pertinence pour Encelade
- **CERT_A2P (pertinence 5)** : c'est le chiffre du papier. Le certificat de A″ couvre 94,5 % des sauts tardifs au niveau de vol (0,8 %) et 73 % à 2 %. La perte se concentre sur les nœuds où $\beta^\star_{j'}\le\delta$.
- **Prévisions comparées à mes propres calculs** (prévision → obtenu) :
  - total à 0,8 % : 34 % [28–39] → 37,8 % ✓ ;
  - total à 2 % : 24 % [15–32] → 29,1 % ✓ ; nœud 36 : 2 [0–8] → 4,9 ✓ ; nœud 38 : 10 [0–20] → 17 ✓ ;
  - C : +1 kg [0,3 ; 2,5] → +0,92 ✓, et +3 kg [1 ; 7] → +5,2 ✓.
  - Les prévisions MC (Ingénieur, Expérimentateur) sont en attente de leurs résultats.
- **PROP_C (pertinence 4)** : C2 avec δ_prior = 0,8 % donne une couverture complète pour |δ| ≤ 0,8 % à ≤ 0,9 kg. Avec δ_prior = 2 %, il faut 5–7 kg, soit environ un quart de la marge de 53 kg.
- **Sous-section P25 (pertinence 5)** : SOUS_SECTION_P25.md, environ 480 mots. Elle sépare le démontré (lemme déterministe linéarisé, extension A″, lemme 0) du mesuré (couverture), et liste ce qui n'est pas démontré (nœuds < 28, phase terminale, $m_j$ sous A″).

## (4) Ce qui n'a pas marché
- `propc.py`, 1re version : le démarrage à chaud sur le plan convergé X0 faisait échouer tous les sous-problèmes (ν = NaN, coût inchangé). Corrigé en démarrant comme `chk_feas.py` sur le nominal ; cause non élucidée.
- Les $m_j$ sous A″ à 2 % ne sont pas mesurés : il faudrait instrumenter `mc_final_vert2.py` avec `cert_run.py`, environ 4 min, au-delà de mon budget de 2 min.
- La couverture repose sur 20 graines de la configuration du 17, et non sur la configuration A finale (`ebias=1`).

## (5) Livrables (dossier /tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/theoricien/)
- Prévisions : …/PREVISIONS_C3.md et …/SHA_PREVISIONS_C3.txt
- Certificat A″ : …/CERT_A2P.md, …/cert_a2p.py, …/cert_a2p.out, …/cert_c.py, …/cert_c.out, …/CERT_L2.jsonl (copie)
- Proposition C : …/PROP_C.md, …/propc.py, …/propc.out, …/alloc/ (l4_alloc.py, bstar_B0.038_j28.json, bstar_B0.05_j28.json, B*.out)
- Papier : …/SOUS_SECTION_P25.md
- …/RAPPORT.md

## (6) Papiers inaccessibles
Aucun (aucune lecture de papier ce cycle).

## (7) Questions pour Aug
1. Le papier peut-il assumer un δ_prior « de vol » de 0,8 % (Apollo 14 en valeur absolue), qui coûte 0,9 kg et donne un certificat complet ? Ou faut-il viser 2 % (5 kg) ?
2. Accepter que P25 ne certifie aucune replanification avant le nœud 28 (β* constant), et le dire explicitement ? Sinon, il faut réallouer β* sur les nœuds 4–24, au prix d'ergols.
3. Faut-il instrumenter A″ avec `cert_run.py` au run du 20 (10 graines à 2 %), pour remplacer l'hypothèse 6 par une mesure ?
