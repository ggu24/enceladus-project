# Veille ciblée, nuit du 23 nov. 2026, cycle 1

Question clé : un papier contient-il déjà « libérer une marge réservée (réserve de poussée $\beta^*$) quand la replanification devient infaisable » ?

## 1. menou2022aas — Ménou, Bourgeois, Petit (MINES Paris / CNES), « Nominal and Emergency Rocket Landing Guidance Using Quadratic Programming », AAS 22-604 (2022), 20 p.
- PDF : https://cas.minesparis.psl.eu/~petit/papers/aas22/main.pdf (lu via WebFetch, curl bloqué 403 par le proxy)
- Guidage nominal en QP (programmation quadratique) autour d'une référence (éq. 4–7) ; guidage d'urgence en cascade de LP (programmation linéaire) LP_R…LP_1 (éq. 9a–9e) : minimise $\|p^{(j)}\|_1$, paramètres négociables classés par priorité, pénalités figées par (9e), puis REFINE (éq. 10). Algorithme 1.
- Négociables : $\Delta z_f$ (site) et $\Delta\alpha_{\max}$ (incidence). Débit moteur $q$ et équations du mouvement : NON négociables (contraintes « mécaniques »).
- Marges (éq. 11) : faisabilité exigée aussi pour $p+\Delta p_k$, $\Delta p_k$ sommets d'un ensemble $M$. Marge sur les paramètres négociés, pas sur la poussée ; jamais libérée.
- Remarque 8 : Algorithme 1 rend une solution tant que LP_R est faisable ; rien au-delà.
- Limites (Discussions, Conclusion) : modèle plan, pas de dynamique moteur, pas de garanties théoriques (Remarque 9 différée), way-points pas exactement faisables.
- Verdict mécanisme : PARTIELLEMENT. Le cadre « négocier $\Delta p$ seulement si infaisable » couvre structurellement le relâchement d'une borne réservée, mais la poussée y est explicitement non négociable, aucune réserve de commande n'est mise de côté en nominal, pas de faisabilité récursive, pas d'estimation de déficit de poussée.

## 2. menou2022rb — Ménou, Bourgeois, Petit, « Managing constraints for infeasible rocket landing problems » (venue non indiquée dans le PDF ; HAL hal-03934020)
- PDF : https://cas.minesparis.psl.eu/~petit/papers/rb22/main.pdf (lu via WebFetch)
- Version courte et générique : Negotiate (min $\gamma(\Delta p)$ sous $z\in\mathcal F(\xi,p_{nom}+\Delta p)$) puis Refine (Algorithme 1, E-PDG, §2.3) ; NegotiateLP / RefineQP (§3.2) ; interprétation géométrique (fig. 2–5) ; simulations plan (§4, fig. 6–7), aucune valeur chiffrée.
- Infaisabilité détectée par $P^*>0$ (valeur optimale du LP), pas par statut solveur ni slack.
- Futur (§5) : hiérarchie entre composantes de $p$ (→ AAS 22-604), 3D, dynamique moteur.
- Verdict : PARTIELLEMENT (même raison ; pas de poussée réservée).

## 3. nataf2026obpdg — O. Nataf, V. Shaferman (Technion), « Optimal Bounded Thrust Powered Descent with Analytical Ground-Collision Avoidance », arXiv:2606.17050v1 [eess.SY], 15 juin 2026
- PDF : https://arxiv.org/pdf/2606.17050 (lu en entier, pdftotext)
- LQ à bornes de poussée, masse approchée par polynôme en $t_{go}$ (éq. 7–10, §V.A) ; allocation hiérarchique : vertical non borné et prioritaire, horizontal borné par la marge restante $h_{\max}$ (éq. 9–10) ; prédiction des instants de saturation (§IV.B, éq. 25–31) ; Newton-Raphson (§V.B) ; recalcul à 1 Hz.
- Résultats (§VI, Table 1 : $T_{\max}=56$ kN, $m_0=16\,400$ kg, $g=1{,}615$ m/s², donc T/W initial ≈ 2,1) : OBPDG atterrit (erreurs $10^{-17}$ m) ; OPDG non borné percute le sol ~20 s avant $t_f$ (fig. 8–11, Table 3).
- Limites : pas de section explicite ; hypothèses : $|u_z|\le T_{\max}f$ (éq. 9), masse supposée connue, poussée nominale connue (aucun défaut), pas de contraintes de cône.
- Verdict : NON. Pas d'infaisabilité gérée, pas de réserve, pas d'estimation de déficit. Intérêt : argument « saturation non anticipée → crash » (§I, §VI) et priorité verticale de la poussée.
