# Critique croisée, Ingénieur (26 nov., cycle 1)

## Questions ciblées

**(a) `mc_term_TR.py` non patché dans le code de C3 : aucun effet sur les résultats C3.** [VÉRIFIÉ : lecture du diff v4 + rejeu]
- La partie `mc_term_TR` du patch v4 ajoute deux choses :
  - les options `tmax=`, `tb=` et `tlead=`, avec le suffixe de cache associé. Sans ces options, le nom de cache, `T_max` (500 N), `TB` (1 800 s) et `TLEAD` (960 s) restent ceux d'origine. Les commandes de C3 (`run_fbv_bras.sh`) ne passent aucune de ces options.
  - `_feas_ok`, qui lève une erreur seulement si `r['feas']` est faux. Le nominal NRHO L2 régénéré a `feas=True`.
- Preuve directe : la graine 5006 de C3, rejouée avec le `mc_term_TR` patché, donne 0 différence sur 14 413 feuilles avec `FBV_V_q1.jsonl`.
- À écrire dans le papier : « code C3 = pilote + partie `mc_final` du v4 ; la partie `mc_term_TR` du v4 est inerte par défaut ».

**(b) Les corrections du Théoricien portent sur le texte, pas sur le code.** [VÉRIFIÉ : grep sur le code et les scripts]
- **R2 (signe de $\delta x^{\text{eff}}$).** Le code ne calcule ni $D_k$ ni $\delta x^{\text{eff}}$ ni le certificat $m_j$ en ligne. `nurel` libère la réserve sur la seule condition $\lVert\nu\rVert_\infty>10^{-3}$ (`mc_final_vert2.py` l. 421–431). Les scripts de certificat hors ligne (`2026-11-20/cycle1/theoricien/work/cert_vert2.py`, `ana_npz.py`) n'ont pas non plus de terme de défaut. Aucun chiffre MC ne change. En revanche, ROADMAP l. 220 porte bien le « $+$ » erroné [VÉRIFIÉ].
- **R7 (seuil $a_{zc}/k_v$).** Le code fait `clip(uz − gz, −azc, azu)` avec `kv=0.3` et `azc=0.04` (`mc_final_vert2.py` l. 227 et 250). Le code est donc la référence, et R7 aligne le texte sur lui. $0{,}04/0{,}3=0{,}133$ m/s est conforme à `verif_filet_sortie.txt` (a).

**(c) Figure F2 (`2026-11-24/cycle1/experimentateur/figs/fig_F2_chain.py` l. 24–32) : la mention « 1–3 RTI iter. » est fausse pour A‴.**
- Le code fait jusqu'à `kmax=3` itérations RTI, plus `max(KM,3)` itérations après une libération `nurel` (l. 412–431), soit 6 au maximum. Une replanification en mode SCvx fait jusqu'à `it0=12` itérations.
- Mesures sur `CONF3_L2.jsonl` : `n_rti` vaut au plus 62 pour 10 replanifications ; 52 graines sur 390 dépassent 30 ; 314 sur 390 ont au moins un `n_scvx_replan` ; 148 ont au moins une libération. [VÉRIFIÉ : script]
- Proposition de libellé : « 1–3 RTI iterations (≤ 6 after release; SCvx re-solve on mode switch) ».
- « Fixed horizon » est faux : le code a un temps final fixe et un horizon décroissant `t[j:]`.
- Le critère de contact est incomplet : la figure donne $|v_z|\le1{,}5$ et $v_h\le0{,}5$, mais le code exige aussi $r_h<100$ m, $h_{\min}>0$ et des ergols ≤ 274 kg (l. 496).
- Noms de code à remplacer dans la figure : « fbv » → « vertical-stop-first cap (App. A) » ; A″/A‴ à définir dans la légende. « after SCvx » devrait être « after the RTI iterations » (l. 423).

## Jugement des 4 autres rôles

| rôle / affirmation | statut | utilité | objection principale |
|---|---|---|---|
| Expérimentateur : C2 L2 390/390, CP 99,41 % | **vérifié** (`stats_conf3.py` relancé, sortie identique octet pour octet) | 5 | — |
| Expérimentateur : « PREREG C0 ≠ hachage enregistré » | **vérifié, et plus précis** : concordance sur le préfixe (5 735/8 669 o ; 4 020 et 7 787/8 155 o) | 4 | écrire « haché, puis amendements datés ajoutés en bas », ce qui est démontrable |
| Expérimentateur : McNemar, Klumpp | plausible (non recalculé) | 4 | les nominaux `.pkl` de Klumpp (`SHA_K.txt`) sont ABSENTS |
| Théoricien : R2, R7, (H2) fausse dès $\nu\ne0$ | plausible (R2 non redérivée), R7 vérifiée ; (H2) cohérente avec le code | 5 | texte seulement, sans effet sur les chiffres ; dire « $\delta x^{\text{eff}}$ non instrumenté » |
| Théoricien : Prop. A.2 (i) restreinte à δ ≤ 8,7 % | plausible | 4 | jouet 1-D ; la chaîne n'a été testée qu'à δ ≈ 2 % |
| Reviewer : ROADMAP l. 60 « 0,6–0,75 % » | **vérifié** (ligne lue) | 3 | — |
| Reviewer : abstract 297 mots | **vérifié** (`wc -w`) | 4 | — |
| Reviewer : date limite IAC fin février | plausible [SUPPOSÉ] | 4 | à confirmer sur le site de l'IAF |
| Veille : thèse de Carson « lue » | **non conforme aux règles** | 4 | un résumé WebFetch n'est pas une lecture en entier : à taguer [SUPPOSÉ] ; pas de citation de section sans le PDF |
| Veille : 3 papiers arXiv lus | plausible (non relu) | 4 | — |

Total CPU utilisé pour cette critique : nul (grep et lecture de jsonl seulement).
