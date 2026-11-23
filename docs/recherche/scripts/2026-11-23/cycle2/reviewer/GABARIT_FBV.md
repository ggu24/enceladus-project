# Gabarit des résultats du pilote du filet relevé (`fbv=1`) — Reviewer, 23 nov. 2026, cycle 2, écrit et haché AVANT tout résultat

Plans : `cycle1/reviewer/PLAN_FILET_FBV_24_v0.md` + `cycle2/reviewer/AMENDEMENT_FBV_v1.md` (sha b10847fb…). Les crochets ⟨…⟩ sont les seuls champs à remplir ; on ne change pas les phrases. Le texte du papier est en anglais.

## 0. Définitions (figées)
- $n$ : nombre de graines du préfixe contigu analysé (amendement §1.6) ; $F$ : nombre de graines où le bras A″ déclenche le filet (`fb38` non nul) ; paires = ces $F$ graines.
- $b$ : paires où **seul** A″+`fbv` réussit au critère principal ; $c$ : paires où **seul** A″ réussit ; $s_A$, $s_V$ : succès de chaque bras sur les $F$ paires.
- H3 acceptée ⇔ McNemar exact unilatéral $p=\sum_{k\le c}\binom{b+c}{k}2^{-(b+c)}<0{,}05$. Seuils exacts [VÉRIFIÉ : calcul python] : $c=0\Rightarrow b\ge5$ ; $c=1\Rightarrow b\ge7$ ; $c=2\Rightarrow b\ge9$ ; $c=3\Rightarrow b\ge10$.
- $E$ : nombre de tirages du bras `fbv` dont les ergols totaux dépassent 274 kg (garde-fou : $E=0$). Le simulateur ne coupe pas à réservoir vide (journal du 23, §2) : un dépassement est donc un **échec physique**, même si le champ `ok` est vrai.
- $V$ : nombre de tirages du bras `fbv` avec $\lvert v_h\rvert$ au contact > 0,5 m/s (co-critère du v0 §4) ; $V_e$ : ceux d'entre eux qui échouent au critère principal (« échecs en $v_h$ »).
- Autres co-critères : $h_{\min}$ > 10 m partout ; aucun crash après filet dans le bras `fbv` ; lecture par strate D/B/N.
- Validité : 10 contrôles identiques (hors `cpu`, `t_replan_med_s`, `fbtrace`, `fbv`) et `fb38` identique sur les $F$ paires.

## 1. Table de lecture (on applique la première ligne qui s'applique)
| # | Condition | Issue | Ce qu'on écrit |
|---|---|---|---|
| 0 | Un contrôle diffère, ou `fb38` diffère sur une paire | **run invalide** | rien dans le papier ; journal : P0 |
| 1 | $F<5$ | **non concluant** (puissance nulle : H3 ne peut pas être acceptée) | P1 |
| 2 | H3 rejetée et $c\ge b$ | **négatif** : `fbv` ne fait pas mieux | P2 |
| 3 | H3 rejetée, $c<b$ | **non concluant** | P3 |
| 4 | H3 acceptée, $E\ge1$ | **remède non simple** (garde-fou ergols violé) | P4 |
| 5 | H3 acceptée, $E=0$, $V_e\ge2$ (ou $V\ge2$) | **remède non simple** (le relèvement transfère l'échec sur $v_h$) | P5 |
| 6 | H3 acceptée, $E=0$, $V\le1$, mais un autre co-critère non tenu ($h_{\min}\le10$ m, crash) | **accepté avec réserve** | P6 |
| 7 | H3 acceptée, $E=0$, $V\le1$, co-critères tenus | **accepté** | P7 |

Règles communes : (i) « reliability », « 99 % » et toute borne CP de fiabilité restent attachés à A‴ avec $a_{zc}$ = 0,04 m/s² ; aucune phrase ne dit que la chaîne publiée « utilise » `fbv`. (ii) On écrit toujours que les paramètres ($k$ = 1,5, $v_0$ = 1,0 m/s, $h$ = 20 m) ont été choisis sur des graines vues. (iii) Rien sur T/W (pas de bras 1000 N). (iv) Le max des ergols du bras `fbv` et sa marge au budget sont donnés dans tous les cas 2–7. (v) Mots interdits : first, guarantee, proves, certif.

## 2. Phrases (papier : §9 pour l'IAC, sous-section pour JGCD)
**Phrase commune (toujours, cas 1–7), en tête :**
> In a pre-registered pilot on ⟨n⟩ fresh seeds (⟨5000–N⟩) of chain A″, which triggers the safety net more often than A‴, we replayed every run that triggered the net (⟨F⟩ runs) with a modified net law whose upward limit on net vertical deceleration is $\max(a_{zc},\,1.5\,a_{\text{req}})$, where $a_{\text{req}}$ is the deceleration needed to stop 20 m above the ground; its three parameters were chosen on seeds already seen.

- **P0 (journal seulement)** : « Pilote `fbv` invalide : la graine de contrôle ⟨i⟩ (ou la paire ⟨i⟩) diffère sur ⟨champ⟩ ; aucune conclusion sur `fbv` ; le défaut d'inactivité du patch avant déclenchement est à corriger avant tout autre run. »
- **P1** : « The net triggered in only ⟨F⟩ runs, too few for the pre-registered paired test; the modified law recovered ⟨s_V⟩ of ⟨F⟩ against ⟨s_A⟩ of ⟨F⟩ for the original law. This is descriptive. »
- **P2** : « The modified law did not improve on the original one: ⟨b⟩ runs succeeded with the modified law only and ⟨c⟩ with the original law only (exact one-sided McNemar p = ⟨p⟩). The stopping condition of Section [9] is therefore a diagnosis, not a remedy. »
- **P3** : « The modified law recovered ⟨s_V⟩ of ⟨F⟩ triggered nets against ⟨s_A⟩ of ⟨F⟩ (⟨b⟩ vs ⟨c⟩ discordant pairs, exact one-sided McNemar p = ⟨p⟩): the pre-registered test was not passed, and the improvement is not demonstrated. »
- **P4** : « The modified law recovered ⟨s_V⟩ of ⟨F⟩ triggered nets against ⟨s_A⟩ of ⟨F⟩ (⟨b⟩ vs ⟨c⟩, exact one-sided McNemar p = ⟨p⟩), but ⟨E⟩ of these runs exceeded the 274 kg propellant budget (maximum ⟨m_max⟩ kg); the simulator does not cut the engine at depletion, so these are failures. Raising the limit trades a velocity failure for a propellant failure; a propellant-aware net is left to future work. »
- **P5** : « The modified law recovered ⟨s_V⟩ of ⟨F⟩ triggered nets against ⟨s_A⟩ of ⟨F⟩ (⟨b⟩ vs ⟨c⟩, exact one-sided McNemar p = ⟨p⟩), with propellant at most ⟨m_max⟩ kg; however ⟨V⟩ runs touched down with a horizontal velocity above 0.5 m/s (⟨V_e⟩ failures), consistent with the reduced horizontal authority left by the higher vertical limit. The net law needs a joint vertical–horizontal allocation; this is left to future work. »
- **P6** : « The modified law recovered ⟨s_V⟩ of ⟨F⟩ triggered nets against ⟨s_A⟩ of ⟨F⟩ (⟨b⟩ vs ⟨c⟩, exact one-sided McNemar p = ⟨p⟩), within the propellant budget (maximum ⟨m_max⟩ kg), but ⟨co-critère non tenu, valeur⟩. »
- **P7** : « The modified law recovered ⟨s_V⟩ of ⟨F⟩ triggered nets against ⟨s_A⟩ of ⟨F⟩ for the original law (⟨b⟩ vs ⟨c⟩ discordant pairs, exact one-sided McNemar p = ⟨p⟩), within the propellant budget (maximum ⟨m_max⟩ kg, margin ⟨274 − m_max⟩ kg) and with horizontal touchdown velocity at most ⟨v_h,max⟩ m/s. Because A‴ triggers the net in 0.5 % of runs, this changes its measured reliability by at most a few runs in a thousand; the reliability figures of Section 8.5 refer to the original law. »

**Phrase de queue (toujours, cas 1–7)** : « The pilot is a test of one frozen law on fresh seeds, not of how it was tuned. »

## 3. Prévisions rappelées (hachées dans le v0 et l'amendement v1, non modifiées ici)
$F$ = 24–36 ; échecs A″ 10–20 ; échecs `fbv` 0–3 ; P(H3) ≈ 0,8 ; P($E\ge1$) ≈ 0,2. Ma ligne la plus probable : **7** (≈ 0,55), puis **4** (≈ 0,2), **5** (≈ 0,1), 0–3 et 6 (≈ 0,15 à elles toutes) [SUPPOSÉ : jugement, pas de calcul]. Point d'attention pour P5 : à 400 N, 4221 a touché le sol avec $v_h$ = 7,04 m/s après un filet (`cycle1/ingenieur/mc_tw/STATS_TW.txt` l. 5) : un échec en $v_h$ après filet existe déjà, même s'il est hors du réglage testé ici.
