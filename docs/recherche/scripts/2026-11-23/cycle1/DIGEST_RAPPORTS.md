# Digest des 5 rapports, cycle 1 (23 nov.) — pour la critique croisée

Les livrables complets sont dans /tmp/claude-0/-home-claude-enceladus-project/5ce9621c-5781-5a2f-b8a1-fa31ea61210d/scratchpad/cycle1/<rôle>/ (ingenieur, experimentateur, theoricien, reviewer, veille). Lis les fichiers que tu veux vérifier.

## Ingénieur (Q96, T/W)
- Patch `tmax=` reconstruit ; rejeu d'identité graine 1129 : 0 différence (642 feuilles) ; nominal `tmax=500` identique (pickle hash différent, champ cpu supposé).
- Nominaux NRHO L2 (ergols totaux, budget 274 kg) : 500 N 216,8 kg ; 1000 N (tb 1800) 213,8 kg ; 400 N infaisable à tb 1800 et 1950 ; faisable à tb 2400 / tlead 1260 : 247,9 kg (marge 26 kg).
- `nominal()` met en cache un nominal même infaisable (pas de test feas) : défaut du patch.
- MC A‴ exploratoire, β* gelé (même fraction de $T_{\max}$ par nœud), prévisions hachées 02:20 (`mc_tw/PREVISIONS_TW.md`), table SeedSequence(20261129) :
  - 1000 N, graines 4200–4219 : principal 19/20 (CP90 81,9 %), 1 crash (4219, δ = +1,9 %, filet à 596 m avec 25 m/s horizontal), $h_{\min}$ min 22,7 m, ergols moy. 218,3 kg ; 4212 site vrai à 133 m.
  - 400 N (tb 2400), 4220–4229 : 4/10 ; 5 dépassements d'ergols (297–314 kg), 1 crash, 6 filets.
- Nominal 1000 N : poussée nœuds 7–15, balistique 16–31, pleine poussée 32–40 ; vitesse au nœud 38 / vitesse initiale 0,127 (contre 0,049 à 500 N).

## Expérimentateur (Q99, filet)
- Filet `fb38=5` = `terminal_pv(..., desc=True)` ; accélération verticale nette plafonnée à $a_{zc}$ = 0,04 m/s² (`mc_final_vert2.py` l. 223, 242), alors que $T_{\max}/m-g\approx0{,}066$ : 60 % de l'autorité verticale.
- Rejeux instrumentés (5 graines, issues identiques au confirmatoire) : $\lVert T\rVert/T_{\max}$ = 1,000, net vertical = 0,0400 sur 100 % des pas tant que $v_z<-1{,}5$.
- Marge $h-(v_z^2-1{,}5^2)/(2a_{zc})$ : négative 15/15 échecs en $v_z$, positive 27/27 rattrapés ; 3187 (+31 m) échoue en $v_h$ (supposé conséquence de azc). 42/43 filets (21 et 22).
- Filet post hoc `fbv=1` (plafond $\max(a_{zc},1{,}5a_{req})$) : 9/9 rejeux A″ du v3 OK (dont les 7 échecs), ergols 241,7–261,0 kg (3277 : 13 kg sous 274). Graines vues.
- Note du 19 nov. « azc ne cause pas l'échec » valait pour un autre régime (δ = 2 %, à 1,3 km).

## Théoricien (prévisions hachées 02:23:17, puis Q99)
- Même mécanisme Q99 trouvé indépendamment : condition $v_{z,0}^2\le v_{td}^2+2a_{net}h_0$, $a_{net}=\min(a_{zc},T_{\max}/m-g)$ ; prédit 20/20 issues verticales sur `q99_sortie.txt` ; −5,8 m/s = $v^\star(390$ m$)$.
- Loi d'échelle : part navigation de la réserve $\beta_{nav}\propto1/N_0$ ; part déficit $\beta_\delta=\delta$ indépendante de $N_0$.
- Prévisions : 400 N infaisable à 1800 s (borne 198,4 kg brûlables), freinage ≈ 2100–2600 s, 230–282 kg ; 1000 N : ergols ≤ 211 kg (brake), β* gelé ≈ 2× trop conservateur côté navigation, **tout filet au nœud 38 à 1000 N devrait échouer en $v_z$** (≈ 21,6 m/s à ≈ 1070 m nominal).
- Remède : $a_{zc}\ge0{,}055$ m/s² à 500 N (à pré-enregistrer), ou à l'échelle de $a_p$.

## Reviewer
- `REGLES_T_W.md` hachée 02:18:39 : CP90 n = 20 : 20/20 → 89,1 %, 19/20 → 81,9 % ; pas de bras 500 N sur les graines neuves ⇒ aucune comparaison appariée.
- Amendement de clôture v3 : E1 levé, E2/E3 clos, E4 fenêtre 04:54:31–04:57:43 (L2 3480–3489, P3 3690–3699). **Co-critère (c) « ≤ 2 % toutes strates » NON tenu en P3-D (3/86 = 3,5 %)** ; aucune décision ne change ; défaut du plan à déclarer.
- Papier v0.1 en anglais (§7 méthodologie, §8.1–8.6 résultats, début §2), chiffres sourcés.
- Manques v1.6 (12 points) : nouveauté (Açıkmeşe 2011) bloquante ; incohérence abstract v2.0 / NOUVEAUTE_v4 (« reliability rests on ») ; lander sans source publique ; l'écart d'ergols −0,73 kg d'A‴ est un artefact.

## Veille ciblée
- menou2022aas (AAS 22-604, MINES Paris/CNES, lu via WebFetch, curl 403) et menou2022rb (HAL hal-03934020) : guidage par QP avec mode d'urgence : cascade de LP qui négocie des paramètres ($\Delta z_f$, $\Delta\alpha_{\max}$) seulement si infaisable ; poussée NON négociable ; marge éq. 11 sur les paramètres, jamais libérée ; pas de faisabilité récursive. Verdict : PARTIELLEMENT notre mécanisme.
- nataf2026obpdg (arXiv:2606.17050, lu en entier) : LQ à poussée bornée, priorité verticale ; NON.
- Trou : Blackmore, Açıkmeşe & Scharf 2010 (JGCD, minimum-landing-error) non lu, à citer ; thèse Ménou 2023 (tel-04097551) inaccessible.
