# AMENDEMENT v2c au PLAN_CONFIRMATOIRE_A2P_v2.md, proposé par le Reviewer

Rédigé le 21 nov. 2026, vers 02:26 Paris, pendant le confirmatoire et **sans regard sur aucun résultat** : ni `progress.txt`, ni les jsonl, ni les logs.

Ce qui n'est pas modifié :
- le plan v2 (sha `7932ab4a…`) ;
- l'amendement v2a (sha `0a842912…`) ;
- l'amendement v2b (sha `9eea01e3…`).

Cet amendement ne fait que fermer des décisions qui restaient ouvertes. Aucun seuil, aucune graine et aucune option ne change.

**C1. Décision sur H1 et H1′ si n est incomplet** (arrêt à $H_{\text{stop}}$, ligne ERREUR ou futilité).
- La règle de décision est : $\underline p_{90}(n-k_f,\,n) \ge 0{,}990$, où n est le nombre de tirages contigus du bloc et $k_f$ son nombre d'échecs du critère principal.
- Pour L2 complet (n = 390), elle redonne exactement la règle de la v2, « $k_f \le 1$ » : 389/390 donne 99,010 % et 388/390 donne 98,64 %. Pour P3 complet (n = 230), elle redonne « $k_f$ = 0 » : 230/230 donne 99,004 %.
- Si n est incomplet, la même règle s'applique. H1 n'est alors acceptable qu'avec $k_f$ = 0 et n ≥ 230, ou avec $k_f$ = 1 et n ≥ 388. H1′ n'est acceptable qu'avec n = 230 et $k_f$ = 0.
- On rapporte toujours la borne obtenue.
- Si L2 est arrêté pour futilité, H1 est rejetée ($k_f$ ≥ 3).

**C2. Futilité.**
- Le comptage se fait **une seule fois**, quand `progress.txt` affiche « L2 1190 fin ». Il porte sur les graines 1100–1199 et utilise le critère principal de `stats_conf.py`, haché. Le comptage, l'heure et la décision sont écrits dans un fichier daté.
- Si $k_f$ ≥ 3, on tue le seul processus 1, et rien ne tourne à sa place. Le processus 2 (bras A puis P3) continue.
- Si $k_f$ ≤ 2, L2 continue jusqu'au bout. Pour $k_f$ = 2, H1 est déjà perdue, mais la suite reste nécessaire aux co-critères et aux strates.

**C3. Co-critère (a).**
- La définition qui fait foi est celle de `stats_conf.py` et de `chk_c3.py` : contact ET `td.rh` < 100 m ET $h_{\min}$ > 10 m.
- La variante de la v0, « critère principal ET `td.rh` < 100 m », est imprimée par `chk_conf.py`, à titre descriptif.

**C4. H2, partie descriptive.**
- On ajoute la différence de taux A″ − A, avec un IC à 90 % de Newcombe apparié (méthode 10), calculé par `chk_conf.py` (v0 §5).
- On ajoute aussi la corrélation de Spearman entre $|\hat\delta_{\text{final}}-\delta|$ et δ (co-critère (f)).
- Rien de tout cela n'est décisionnel.

**C5. Nominal P3.**
- À la fin, hacher `nominal_Halo_P3_L1.pkl` et relever le $\Delta V$ du nominal.
- S'il s'écarte de plus de 1e-4 m/s de 6,417 349 m/s (v2a A1), l'écart est déclaré. Il n'entraîne aucune exclusion.

**C6. Recalcul indépendant.**
- Le recalcul est fait par `cycle1/reviewer/chk_conf.py`, haché avant la fin (`SHA_chk_conf.txt`).
- En cas de désaccord avec `stats_conf.py` sur le critère principal, on rapporte les deux chiffres et on cherche la cause **avant** toute rédaction.

**C7. Lecture de v2b A6** : « $H_{\text{stop}}$ = 06:35 » (coquille dans le fichier haché).

---
**Adopté par le coordinateur le 21 nov. 2026 à 02:31:10 (Paris)**, avant le comptage de futilité (L2 au tirage 1149, aucun jsonl lu ; seul progress.txt regardé : nombre de lignes, aucune ligne ERREUR).
