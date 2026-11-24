# Prevision Q104 (wvp=1) -- ecrite AVANT tout lancement de wvp ; 2026-11-24 02:18:06 CET
EXPLORATOIRE, graines VUES (pilote fbv du 23, tirages 5000-5399, table DELTAS_fbv.csv = SeedSequence(20261130)). Aucun test d'hypothese.
Base : PREV_calc_sortie.txt (deficit vertical uz_cmd-uz_reel sous saturation dans les fbtrace du bras A'', modele balistique |vz|^2 = vz_A2^2 - 2 d D).
Mecanisme attendu : wvp n'agit que si delta_hat>0 ET saturation ; delta_hat<=0 -> wc = w/(1-dh) n'excede pas umax -> aucun effet.
P1. 0. wvp=0 (defaut) : 0 difference sur 1129 (table v2) et sur 5006 (table fbv) contre references. P = 0,95.
P2. 5006 A''+wvp : |vz| contact = 1,49 (fourchette 1,40-1,58) ; issue LIMITE : ok avec P = 0,5 ; vh 0,3-0,45 ; ergols 218,6 +/- 0,5 kg.
P3. 5089 A''+wvp : |vz| = 2,14 (2,00-2,35) ; ECHEC vz (P ok = 0,05) ; vh < 0,1 ; ergols 216,8 +/- 0,5 kg.
P4. fbv+wvp sur 5006 et 5089 : 2/2 ok (P = 0,85), |vz| ~ 1,0, ergols a +/- 2 kg des 243,7 / 243,4 kg du bras fbv (le filet fbv sature en vertical pur au debut : wvp identique tant que la commande est verticale).
P5. Autres graines filet a delta_hat>0 (5053 5056 5072 5110 5204 5229 5347 5352 5387 5394) A''+wvp : 5072 et 5110 restent en echec vz (|vz| pred 3,68 et 2,06) ; 5352 reste en echec rh ; les 7 succes restent des succes (P = 0,85 pour les 7). Bilan sur les 12 graines delta_hat>0 : succes A'' 7 -> A''+wvp 7 ou 8.
P6. Marge d'arret a l'entree du filet (h0 - (vz0^2 - 1,5^2)/(2 a_net), a_net = moyenne uz_reel - g sous saturation) : passe de -50 m (5006, A'') a ~ 0 m (A''+wvp) ; 5089 reste < -60 m.
Verdict attendu : wvp corrige le biais delta^+ (Q104) mais ne sauve au mieux qu'une graine (5006) ; le levier dominant reste fbv (a_zc). Recommandation attendue : documenter (A3), wvp en option, pas de pre-enregistrement avant le 26.

## Addendum (ecrit 2026-11-24 02:24:13 CET, APRES les resultats de la 1re vague, AVANT la 2e)
P7. 5078 et 5159 (delta_hat < 0) A''+wvp : identiques a A'' hors champ 'wvp' (0 difference ; wvp inactif car |w/(1-dh)| <= |w| <= umax). P = 0,95.
P8. fbv+wvp sur 5053 5056 5072 5110 5204 5229 5347 5352 5387 5394 : memes issues que fbv (2 criteres) sur les 10 ; ergols +0 a +3 kg. P = 0,8.
