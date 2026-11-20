# AMENDEMENT v2a au PLAN_CONFIRMATOIRE_A2P_v2.md

Daté du 20 nov. 2026, 04:45 Paris. Rédigé par l'Ingénieur. Le plan haché n'est pas modifié.

Source : essai à blanc de `run_confirmatoire.sh` sur 3 graines hors de la plage 1100–1999.
- Dossier : `/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/ingenieur/dry/`.
- Script : `dry/run_dry.sh`. C'est `run_confirmatoire.sh` modifié par `sed` : boucles réduites à 1 graine, n=1, processus en série. Le `diff` est affiché ci-dessous.
- CSV : `dry/DELTAS_dry.csv`, où les graines 2240, 2241 et 2242 reprennent les δ des lignes 1100, 1101 et 1500 de `DELTAS_v2.csv`.

## A. Corrections obligatoires (sans elles, le confirmatoire ne se lance pas tel quel)

**A1. Nom d'orbite du bloc P3.** Il faut remplacer `orb="halo P3"` par **`orb="Halo P3 L1"`**.
- [VÉRIFIÉ : `dry/log_p2.txt`] Avec le nom du plan, le script s'arrête sur `KeyError: 'halo P3'` (`simulation/boone.py` l. 21, table `BOONE_TABLE5` : la clé est `'Halo P3 L1'`, l. 12).
- [VÉRIFIÉ : `dry/CONF_P3_nomcorrige.jsonl`] Avec le nom corrigé :
  - le nominal est recalculé par homotopie (6,417 349 m/s, erreur au périapse de 4,5e-6 m, identique aux 6,417 m/s du 17 nov.) ;
  - la graine 2242 tourne à δ = −1,0099 %, comme le CSV ; 23,9 s CPU ;
  - critère principal atteint (h_min 52,9 m, rh_map 23,6 m).
- Le 17 nov., P3 utilisait le même `bprof`, `bstar.json` et les mêmes options C et F que L2 :
  - [VÉRIFIÉ : `docs/recherche/scripts/2026-11-17/cycle2/ingenieur/CMD_FINAL.txt` l. 13–18 : même `$C` et même `$F`, `bprof=$I/bstar.json`, sur les deux lignes] ;
  - [VÉRIFIÉ : `cmp` : le `bstar.json` du 17 nov. est identique octet pour octet à celui de `CODE_CONFIRMATOIRE/`].
  - Réserve : β* a été alloué sur le nominal L2 et il est réutilisé pour P3. Ce choix est celui du 17 nov. (P3 230/230). Il est à déclarer, pas à changer.

**A2. Un échec ne doit pas être silencieux.** Quand python échoue, le script écrit quand même « P3 b fin » [VÉRIFIÉ : `dry/progress.txt`, où « P3 2242 fin 04:36:27 » apparaît après le KeyError].
- Il faut ajouter `|| { echo "ERREUR $b $?" >> $W/progress.txt; exit 1; }` après chaque appel python.
- Il faut aussi vérifier, à la fin de chaque bloc, que le jsonl a gagné 10 lignes.

**A3. Dossier de travail.** Par défaut, `W` = `CODE_CONFIRMATOIRE`, et le code écrit ses jsonl et ses nominaux dans le dossier du script. Il faut donc :
- lancer depuis une **copie** (`W=<dossier>/run_conf`) ;
- vérifier `sha256sum -c SHA_CODE.txt` avant le premier tirage ;
- copier `nominal_NRHO_L2.pkl` et `nominal_Halo_P3_L1.pkl` (ce dernier est maintenant dans `dry/`), et hacher les deux.

## B. Corrections recommandées (traçabilité)

**B1. `sb` absent du jsonl.** `sb=9.80665e-4` est bien lu : `SB` l. 31 de `mc_final_vert2.py`, utilisé dans P0 l. 279, donc à la fois dans le tirage du biais vrai et dans l'a priori du filtre (cohérent). Mais il n'est écrit dans aucune ligne de sortie [VÉRIFIÉ : aucune clé contenant `sb` dans `dry/CONF_L2.jsonl`]. Il faut écrire la ligne de commande complète (`$C $F $A2`) en tête de `progress.txt` et la hacher avec les résultats.

**B2. δ par graine : contrôlé.**
- [VÉRIFIÉ] `vert.dthr` vaut 0,001235 pour la graine 2240 (L2), −0,013412 pour 2241 (bras A) et −0,010099 pour 2242 (P3), conformément au CSV.
- La colonne `bloc` du CSV est ignorée par le code. Le bras A reçoit le δ de la même graine L2, ce qui est voulu (appariement).
- Une graine absente du CSV lève une `KeyError` : c'est voulu, et le correctif A2 rendra cet échec visible.

**B3. Temps.** 11,3 s CPU (L2 A″), 13,3 s (A) et 23,9 s (P3) pour un tirage, sur une machine presque libre. Il faut compter environ 30 s de plus au premier tirage P3 si le nominal n'est pas copié. Le budget du §5 (25 s par tirage) tient.

## C. Réserves de portée à déclarer au §7 (pas de changement de protocole)

**C1. Le modèle d'IMU du confirmatoire est le cas facile.** Le biais est tiré ~N(0, s_b²), constant, dans le repère où l'EKF le modélise. Le filtre y est cohérent : NEES9 médian de 8,0 en S2 et 7,7 en S3 [VÉRIFIÉ : `cycle2/experimentateur/STATS_S.txt`]. Ce modèle ne couvre **pas** un biais fixe le long de la poussée :
- S1 (e_u = 100 µg, a priori 100 µg) : 29/30, h_min médian 31,5 m contre 44,6 m pour P1, NEES9 médian 52,6 ;
- S4 (300 µg, a priori 300 µg) : 4/19, NEES9 médian 319.
H1 doit donc être énoncée « sous un biais d'accéléromètre constant dans le repère de navigation, de classe 100 µg ».

**C2. Le filet compte comme succès.** Sur l'essai à blanc, la graine 2240 (L2, δ = 0,12 %) a déclenché le filet au nœud 38, à h = 316 m et v_h = 8,9 m/s. Elle passe pourtant le critère principal (rh_map 37,5 m), avec 242,1 kg d'ergols [VÉRIFIÉ : `dry/CONF_L2.jsonl`]. Le taux de filet doit être un co-critère rapporté, avec un IC, pour L2, A et P3.
