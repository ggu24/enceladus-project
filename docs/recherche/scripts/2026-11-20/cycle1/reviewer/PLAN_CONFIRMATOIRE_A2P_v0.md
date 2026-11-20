# Plan du confirmatoire pré-enregistré de A″ — v0 (Reviewer, nuit du 20 nov. 2026, cycle 1, écrit 02:21–02:23 Paris, avant tout tirage dans 1100–1999 ; aucun n'a eu lieu)

**Statut : BROUILLON v0, NON HACHÉ comme plan de tirage.** Le sha256 de ce fichier (dans `SHA_PLAN_v0.txt`) date seulement la proposition. Le plan exécutoire sera la **v1**, hachée au cycle 2 après avoir tranché les choix χ1–χ10 du §9. Aucun tirage dans 1100–1999 n'est autorisé avant que la v1 soit hachée **et** que son sha soit recopié dans le journal.

Sigles :
- MC : Monte Carlo.
- CP : borne de Clopper-Pearson, **unilatérale à 90 %** (convention du projet, ROADMAP.md, dernière ligne du plan).
- EKF : filtre de Kalman étendu.
- RLS : moindres carrés récursifs.
- IC : intervalle de confiance.

Notations :
- celles de la table de ROADMAP.md ;
- $\delta$ : déficit relatif de poussée non modélisé, poussée réelle $(1-\delta)\times$ commandée, $\delta<0$ = sur-poussée ;
- $\hat\delta$ : son estimée ;
- $\beta_j$ : réserve au nœud $j$ ;
- $e_u$ : biais d'accéléromètre vrai le long de la poussée ;
- **nouveaux symboles (signalés)** : $z_{e}$, tirage normal centré réduit par graine qui porte $e_u=\sigma_{e}\,z_{e}$ ; $\sigma_e$, écart-type de $e_u$ ; strates D et B (§3).

---

## 1. Question et hypothèse

**Question.** La configuration A″, avec $\delta$ tiré par graine dans $[-2\ ;+2]\,\%$, atteint-elle sur NRHO L2 une fiabilité au critère principal comparable à celle de A à poussée nominale (350/350, ≥ 99,34 %) ?

**Hypothèse confirmatoire H1.** Fiabilité ≥ 99,0 % à 90 % (CP), soit 0 échec sur ≥ 230 tirages. **Visée** : 0 échec sur 350 tirages (≥ 99,34 %) ou plus.

**Hypothèse secondaire H2 (bras apparié).** Sur les mêmes graines et les mêmes $\delta$, A″ fait strictement moins d'échecs que A. Test de McNemar exact unilatéral, p < 0,05.

---

## 2. Configuration figée (à recopier à l'identique dans la v1)

**Base.** `run_mc.sh` du 19, cycle 3, variables C et F :
```
C="scen=B kappa=1.5 nav=ekf trace=1 soft=1 br=0.030 bv=0.0005 wg=0.1 htrn=30 ptrn=0.005 kp=0 smap=40 smapz=60"
F="beta=0.02995 bprof=<dossier>/bstar.json ebias=1 fb38=5"
A2="dhat=3 dhf=rls gb=1 hsub=1"
```
Bras A″ : `$C orb="NRHO L2" $F $A2 dmf=1 tov=1 dtab=<table> [eusig=<σ_e en µg>]`.
Bras A : `$C orb="NRHO L2" $F dmf=1 tov=1 dtab=<table> [eusig=…]`, c'est-à-dire sans `dhat`, `gb` ni `hsub`, comme ENV_R0 d'hier.

**Scripts de départ, sha256 vérifiés à 02:21 (`sha256sum`) :**

| Fichier | sha256 | Origine |
|---|---|---|
| `mc_final_vert2.py` | `5998f57e…02389` | dépôt `scripts/2026-11-19/cycle3/ingenieur/work/`, identique à la copie de l'Ingénieur ce soir |
| `mc_term_TR.py` | `0363b354…04007` | idem |
| `seq.py` | `e3928d65…e2389`* | idem |
| `bstar.json` | `2aaabc61…09e6` | idem ; il change si C2 est adoptée (χ4) |
| `mc_final_vert2.py` de l'Expérimentateur + `eu_tov.diff` | `8112f782…6d535` (`eu_tov.diff` : `31b372fe…b78`) | options `eu_ug` et `tov` |

\* sha complet de `seq.py` : `e3928d65a6b6423bcb0b8ffb0c7d5a08a538168906faef2ec092dd2231e8e61c`.

**Patch à écrire au cycle 2 (Ingénieur), option `dtab` :**
1. Lire, par graine, `delta` (et `z_eu`) dans la table CSV du §3.
2. **Recalculer par tirage** tout ce qui dépend de `DTHR` au chargement du module : `THF` (l. 41), le dict `VERT` (l. 85), `wtrue`/DCOMP (l. 82), et `tov_rec` (patch de l'Expérimentateur).
   - **Piège vérifié en lisant le code** : `THF` et `VERT` sont des globales calculées une seule fois à l'import (mc_final_vert2.py:41, 85). Un `dthr` par graine sans ce recalcul ne ferait rien.
   - Activer `VERT` pour **toutes** les graines, pour que le chemin de code soit le même quel que soit $\delta$.
3. Avec `eusig` : poser $e_u=\sigma_e z_e$ (signe + = l'accéléromètre surestime la poussée, convention `eu_tov.diff`).

**Contrôles du patch, AVANT le hachage de la v1 :**
- (i) sans `dtab`, graine 2000 : identique champ par champ et feuille par feuille à `A2P_P1.jsonl` (si `dthr=0.02`) et à `A2P_P4.jsonl` (`dthr=0`), hors `cpu` et `t_replan_med_s` ;
- (ii) avec `dtab`, sur une table d'essai constante à 0,02 : graine 2000 identique à `A2P_P1.jsonl`, hors champs ajoutés ;
- (iii) `dmf=1` à $\delta=0$ : identique à `A2P_P3`/`A2P_P4`, puisque `THF` = 1 [SUPPOSÉ : lecture de la l. 41, à vérifier par le rejeu].

Les sha finaux de tous les fichiers exécutés vont dans la v1. Le commit du dépôt (`git rev-parse HEAD`) y est aussi noté (autonomy/, sempy/ importés, non modifiés).

---

## 3. Graines et tirage de $\delta$

**Table pré-tirée** (proposition v0) : `plan/DELTAS_1100_1999_v0.csv`, produite par `plan/gen_table.py`.

| Fichier | sha256 |
|---|---|
| `gen_table.py` | `79b7e533…7113` |
| `DELTAS_1100_1999_v0.csv` | `6f9ba1b5…85244` |

- Graine de la table : `SeedSequence(20261121)`. Elle est indépendante des flux du simulateur : `1000·seed+i(+500000)`, 7e6, 9e6 et 11e6 + `1000·seed+i`. **Aucun flux du simulateur n'est donc consommé ni décalé** par le tirage de $\delta$, et l'appariement A″ / A est exact (même état initial, mêmes bruits de navigation, même biais de carte, même $\delta$, même $z_e$).
- **Strates, fixées par la parité de la graine, donc pas par le hasard** :
  - **D** (graines paires) : $\delta\sim\mathcal U[+0{,}5\ ;+2]\,\%$, la strate de déficit, celle qui fait échouer A ;
  - **B** (graines impaires) : $\delta\sim\mathcal U[-2\ ;+0{,}5]\,\%$, sur-poussée et voisinage du nominal.
  - La loi de mélange couvre $[-2\ ;+2]\,\%$, avec une densité de 1/3 par % en D et de 1/5 par % en B. **Elle n'est pas uniforme : à déclarer dans le papier.**
- **Contenu sur 1100–1449** [VÉRIFIÉ : script de comptage, 02:31] :
  - 146 tirages avec $\delta$ > 0,7 % (au-delà du seuil sans remède), dont 53 au-delà de 1,5 % ;
  - 78 tirages sous −1 % ;
  - min −2,00 %, max +1,98 %.
- **Bras A, 1100–1199** : 45 graines au-delà de 0,7 % et 5 dans $[0{,}5\ ;0{,}7]\,\%$.
- **Alternative (χ1)** : $\mathcal U[-2\ ;+2]$ pur. Elle met 37,5 % des tirages en déficit > 0,5 %, contre 50 % avec les strates, et ne permet pas de borne propre à la strate D.

| Bloc | Orbite | Graines | Bras | Processus | Priorité |
|---|---|---|---|---|---|
| L2-1 | NRHO L2 | 1100–1329 (230) | A″ | 1 | 1 (minimum pour H1) |
| A-1 | NRHO L2 | 1100–1199 (100) | A | 2 | 2 |
| L2-2 | NRHO L2 | 1330–1449 (120) | A″ | 1 | 3 (visée 350) |
| P3-1 | halo P3 | 1700–1929 (230) | A″ | 2 | 4 |
| L2-3 | NRHO L2 | 1450–1679 (230) | A″ | 1 | 5 (extension à 580 : ≥ 99,60 % si 0 échec) |

- Chaque processus tire **par ordre croissant de graine**, en blocs de 10, sous `nice -n 10`.
- Le processus 2 enchaîne A-1 puis P3-1.
- Plages inutilisées (1680–1699, 1930–1999) : réserve pour le 23 (refaire une seule fois si l'échec est systématique, ROADMAP).

---

## 4. Critères

**Critère principal (par tirage, inchangé depuis le 17)** : contact ET $h_{\min}$ > 10 m ET $r_h$ carte < 100 m.
- **Contact** : posé ET $|v_z|$ ≤ 1,5 m/s ET $v_h$ ≤ 0,5 m/s ET ergols ≤ 274 kg.
- $h_{\min}$ est le champ `hmin_cont_m`.
- Une exception compte comme échec et comme crash.

**Co-critères.** Seuils déclarés avant le tirage, rapportés quelle que soit l'issue. Ils ne conditionnent pas H1.

| | Co-critère | Seuil déclaré |
|---|---|---|
| (a) | Site vrai : critère principal avec `td.rh` < 100 m, k/n et CP | aucun : avec $\sigma_{\text{carte}}$ = 40 m, on attend ≈ 95 % (A : 28/30 sur 2060–2089). Rapporté comme **co-principal descriptif** |
| (b) | $h_{\min}$ ≥ 20 m | ≥ 99 % des tirages ; $h_{\min}$ min et 1er centile rapportés, par strate |
| (c) | Taux de filet (`fb38` déclenché) | ≤ 2 % sur A″ ; rapporté par strate |
| (d) | Crash | 0 attendu |
| (e) | Commandes exécutées à $\varsigma > 10^{-4}$ ; replis a/b/c du garde-fou | comptés |
| (f) | $\lvert\hat\delta_{\text{final}}-\delta\rvert$ | médiane et max ; contre $\delta$ |
| (g) | Ergols contre $\delta$ | pente par régression, A″ seul ; et A″ − A apparié, §5 |
| (h) | `tov` : nombre de pas où la poussée vraie dépasse $T_{\max}$ (le modèle ne la plafonne pas) | rapporté ; tout tirage avec `nb` > 0 est listé |
| (i) | Par strate (D, B) | k/n et CP du critère principal ; 175/175 donne ≥ 98,69 % |

---

## 5. Statistiques (script indépendant écrit et haché AVANT le tirage, définitions de `chk2_lib.py` du 19)

**H1.**
- k/n et CP unilatérale à 90 % : 230/230 → 99,00 % ; 350/350 → 99,34 % ; 580/580 → 99,60 %.
- Avec des échecs : 349/350 → 98,89 % ; 348/350 → 98,49 % ; 229/230 → 98,32 % [VÉRIFIÉ : `scipy.stats.beta.ppf(0.10, k, n−k+1)`].
- **Règle** : H1 est acceptée ssi k = n et n ≥ 230. Avec 1 échec ou plus, on rapporte la borne obtenue, **sans exclusion a posteriori** et avec la trace de chaque échec.

**H2.**
- McNemar exact unilatéral sur les discordances A″ / A (paires 1100–1199).
- On rapporte aussi la réduction d'échecs par strate et la différence de taux avec son IC (Newcombe apparié).

**Ergols appariés (A″ − A, 1100–1199).**
- Différence sur les paires où les deux bras ont contact : moyenne, IC t à 90 %, Wilcoxon apparié bilatéral.
- La même différence pour les paires de la strate B avec $|\delta|$ ≤ 0,5 % : c'est le coût du remède près du nominal.
- **Avec `dmf=1`**, les ergols à $\delta<0$ sont interprétables (Isp constant).
- Sans `dmf=1` (χ7), ils ne le sont pas, et on ne les rapporte qu'en strate D.

**Pas de correction de multiplicité** : un seul test confirmatoire (H1), H2 est secondaire, tout le reste est descriptif.

---

## 6. Prévisions du Reviewer (écrites avant tout tirage)

**A″ sur L2-1 + L2-2 (350).**
- 0 échec avec une probabilité subjective de 0,55 ; 1–2 échecs avec 0,35 ; ≥ 3 échecs avec 0,10.
- Les échecs, s'il y en a, en strate D au-delà de 1,7 %, par $h_{\min}$ < 10 m ou par le filet.
- $h_{\min}$ min ≈ 18 m [8 ; 30] ; filet 1–2 % ; site vrai ≈ 95 % [92 ; 97].

**A sur A-1.**
- ≈ 50 échecs sur 100 [40 ; 58], presque tous en strate D (45 graines au-delà de 0,7 %, plus une partie des 5 graines dans $[0{,}5\ ;0{,}7]$) ; 0–2 échecs en strate B.
- H2 : p < 1e-10.

**Ergols.**
- A″ − A en strate B près du nominal : 0 ± 0,2 kg.
- Pente de A″ : ≈ +1,9 kg par % de déficit (+3,8 kg à 2 % le 19).

---

## 7. Règles d'arrêt et de coupure

1. **Heure d'arrêt dure** $H_{\text{stop}}$, déclarée dans la v1. Elle est fixée à l'heure du rapport moins 25 min. À $H_{\text{stop}}$, les deux processus sont tués et le tirage en cours est perdu, quel qu'il soit.
2. **n analysé** = tirages terminés, par ordre croissant de graine dans chaque bloc. Les tirages se font sur un seul processus par bloc, donc les terminés sont contigus (contrôle de contiguïté : doublons, trous, graines hors plage).
3. **Aucun arrêt sur résultat**, ni pour succès ni pour échec. Pas de regard intermédiaire sur le critère principal : seul le nombre de lignes est suivi (`progress.txt`).
4. **Erreur systématique** (exception au 1er tirage d'un bloc, ou chemin faux) : arrêt du processus, correction, amendement daté **en bas** du plan, puis reprise **à la graine suivante**. Les tirages déjà faits restent comptés. Un échec « simulateur » n'est jamais retiré.
5. **Si la nuit tombe** (temps de calcul plus long que prévu, machine partagée), on analyse dans cet ordre :
   - L2-1 seul si n ≥ 230 ;
   - sinon L2 avec le n atteint, borne rapportée, déclaré **« sous la taille visée »** ;
   - A-1 avec le n atteint. H2 reste testable dès ≈ 30 paires, vu l'écart attendu.
   - P3-1 et L2-3 ne sont que des extensions : leur absence ne change pas la conclusion sur H1.

---

## 8. Budget de calcul

- Mesuré ce soir : `cpu` 11,8 s pour la graine 2000 de Q1, et 11 tirages en ≈ 3 min avec 2 processus, soit ≈ 16 s par tirage en temps réel [VÉRIFIÉ : `Q1.jsonl` et `progress.txt` de l'Ingénieur à 02:22].
- On dimensionne à **25 s par tirage**, avec une marge pour les tirages lents (filet, replis).
- Processus 1 : 580 tirages, soit 4,0 h à 25 s (2,6 h à 16 s).
- Processus 2 : 100 + 230 tirages, soit 2,3 h à 25 s.
- Avec ≈ 5 h de calcul par nuit sur 2 cœurs, **tout tient** à 25 s par tirage. À 30 s, L2-3 est tronqué, ce qui est sans effet sur H1.
- Le temps restant du processus 2 (≈ 2,7 h) peut servir aux points de stress, **hors confirmatoire** et sur des graines d'exploration 2300+ : $\delta$ = +2 % fixe × 60 et $\delta$ = +3 % × 30. À déclarer dans la v1 ou à laisser vide.

---

## 9. À trancher AVANT de hacher la v1 (cycle 2), selon les résultats de ce cycle

| # | Choix | Dépend de | Options | Ma recommandation v0 |
|---|---|---|---|---|
| χ1 | Loi de $\delta$ | E1 et E2 (A″ à −2 et −1 %, `dmf=1`) | (a) strates D/B sur [−2 ; +2] ; (b) $\mathcal U[-2;+2]$ ; (c) $[-1;+2]$ si −2 % casse | **(a)** : E1 a fait 30/30 sans crash à −2 % avec `dmf=1` (02:48) ; E2 : 30/30 à −1 % |
| χ2 | Ablation de la borne | Q1 (`dhat=1 dhf=rls gb=1 hsub=1`) contre P1 | garder `dhat=3` ; ou `dhat=1`+RLS si Q1 = P1 | **garder `dhat=3`, SCvx déclenché compris (`dhs`=0,005)**. Résultat de 02:43 : la borne seule (Q2 − Q1) donne $h_{\min}$ +9,6 m [+7,4 ; +11,7] ; le SCvx (P1 − Q2) donne −0,1 m [−0,5 ; +0,3] et −0,46 kg |
| χ3 | $e_u$ | E3 (300 µg) et E4 (100 µg) à 2 % | $\sigma_e$ = 0 ; 100 µg ; 300 µg ; ou borne de classe d'IMU (Q76) | **révisé à 02:33, après E3 = 0/10** (divergence de l'EKF, NEES ≈ 1e4 ; $s_b$ de l'EKF = 3e-4 m/s² ≈ 31 µg, `mc_final_vert2.py:31`) : $e_u$ doit être **cohérent avec le $s_b$ du filtre**. Soit $\sigma_e = s_b$ (le biais vrai est déjà tiré $\sim\mathcal N(0,s_b^2)$, `ebias=1`, donc $\sigma_e$ = 0 suffit et il n'y a rien à ajouter) ; soit on règle $s_b$ sur la classe d'IMU (Q76) et on tire $e_u$ avec le même σ. Ne jamais tirer $e_u \gg s_b$ dans le confirmatoire |
| χ4 | C2 (réserve « actionneur » $\delta_{\text{prior}}$) | MC de C2 (Ingénieur, s'il est fait) | adopter (nouveau `bstar.json`) ; ne pas adopter | **ne pas adopter** (tendance) : partiel à 02:49, C2 − A″ = +2,1 kg [+1,0 ; +3,3] à 0,8 % sur 10 paires, sans gain de $h_{\min}$ démontré |
| χ5 | `hsub` corrigé (référence sous la surface) | correctif testé et défaut identique | nouveau script ; ancien | nouveau seulement si le défaut est identique ET qu'au moins un test avant/après existe ; sinon l'ancien, défaut déclaré |
| χ6 | Seuil du repli (b) | rejeu de 1021 à 2e-3 | 1e-3 ; 2e-3 | **1e-3** : à 2e-3, la graine 1021 repasse au crash (−59 m, test de l'Ingénieur, 02:32) |
| χ7 | `dmf=1` (débit ∝ poussée réelle) | — | oui / non | **oui** dans les deux bras (modèle honnête, sans effet à $\delta$ = 0) |
| χ8 | Halo P3 | budget | inclus (P3-1) ; retiré | inclus, en priorité 4 |
| χ9 | Taille visée | dimensionnement du Théoricien | 230 / 350 / 580 | 350 visés, 580 en extension |
| χ10 | Plafond de la poussée vraie à $T_{\max}$ | `tov` d'E1 et E2 | plafonner dans la vérité ; ou rapporter seulement | si `nb` > 0 sur E1/E2 : plafonner (patch + défaut identique) ; sinon rapporter |

**Également à figer dans la v1 :**
- les sha de tous les fichiers exécutés et de la table ;
- le script de statistiques (haché) ;
- $H_{\text{stop}}$ ;
- les lanceurs `run_L2.sh` et `run_A_P3.sh` ;
- la commande exacte de chaque bloc ;
- un **contrôle de défaut** de chaque script modifié.

Le dimensionnement du Théoricien, s'il diffère, remplace le §8 et χ9. L'écart est noté.

---
*Amendements : en bas seulement, datés.*
