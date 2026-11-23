# Prévisions de l'Expérimentateur pour le pilote A″ / A″+fbv (graines 5000–5399) — cycle 2, 23 nov. 2026

Écrites sans avoir vu aucun résultat du pilote (le dossier ingenieur/ du cycle 2 était vide à 03:06).
Bases : CONF3_A2 (A″, 3100–3299 : 15 filets / 200, 7 échecs, tous filets) ; marge_azc_sortie.txt (43 filets, 42/43 classés) ;
rejeux fbv du cycle 1 (9/9 + 4219, ergols 241,7–261,0 kg).

P1. Filets A″ (n = 400 si complet) : 30, intervalle de prévision 80 % [20 ; 40] (taux 7,5 %).
P2. Échecs du critère principal en A″ : 14 [8 ; 21] ; ≥ 95 % d'entre eux sont des filets (au plus 1 échec hors filet).
P3. Parmi les filets A″ : fraction en échec ≈ 0,47 [0,30 ; 0,60] ; échecs majoritairement en $v_z$ (≥ 80 % avec |vz| > 1,5).
P4. Marge d'arrêt à $a_{zc}$ : classe correctement l'issue A″ de ≥ 90 % des filets (prédiction : marge < 0 ⇒ échec, > 0 ⇒ succès) ; P = 0,8.
P5. Bras fbv sur les filets : 0 ou 1 échec (P(0) = 0,6, P(≤1) = 0,85) ; s'il y en a, en $v_h$ (> 0,5 m/s) plutôt qu'en $v_z$.
P6. McNemar (fbv seul / A″ seul) : discordantes ≈ 13–14 contre 0 ; P(p unilatéral < 0,05) = 0,92 (plus haut que le Reviewer, 0,8).
P7. Ergols bras fbv sur les filets : max 266 kg [258 ; 276] ; P(≥ 1 dépassement de 274 kg) = 0,15.
P8. $h_{\min}$ > 10 m partout dans les deux bras (P = 0,97) ; le filet ne change pas $h_{\min}$ (déclenché au nœud 38, hmin = h au déclenchement).
P9. Les 10 graines de contrôle : identiques feuille à feuille hors cpu, t_replan_med_s, fbtrace, fbv (P = 0,9) ; risque : le champ `fbv` ajouté par le patch dans toutes les sorties avec fbv=1 (diff l. 43), à exclure aussi, sinon 10/10 « différents » à tort.
P10. Strates : taux de filet plus élevé en D (δ ≥ 0,5 %) qu'en B ; aucun échec fbv concentré dans une strate (n trop petit).
P11. Marge d'arrêt « physique » pour fbv ($a=T_{\max}/m-g\approx 0{,}066$, arrêt à 1 m/s avant 20 m) positive pour tous les filets (P = 0,85).
