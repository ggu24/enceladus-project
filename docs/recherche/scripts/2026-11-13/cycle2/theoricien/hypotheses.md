# Hypothèses du banc P19 (Théoricien, cycle 2) — écrit à 03:11, mis à jour au fil de l'eau

Script : `p19_bench.py` (même dossier). Tout est [SUPPOSÉ] sauf mention ; `params_P19.md` de la Veille B absent à 03:10 → valeurs du cycle 1 (CONTEXTE2.md).

## Dynamique
- $g = 0{,}1135$ m/s². Profil vertical **imposé** identique pour toutes les politiques : descente à $v_d = 2{,}5$ m/s de $h_0$ (500 m, cas 1 km) à 20 m, puis 20 m verticaux sans divert. Donc temps de vol et coût de gravité identiques → les ergols ne diffèrent que par le $\Delta v$ latéral (ergols « comparables » par construction ; reporté en kg).
- Latéral : double intégrateur, $\lVert a_{\text{lat}}\rVert \le a_{\max}$ ; manœuvres repos-à-repos entre points de décision ; portée en temps $T$ : $d_{\max} = a_{\max}T^2/4$ ; $\Delta v$ minimal en bang–croisière–bang. Validé contre un LCvx 3-DoF CVXPY (poussée $\rho_1\le\Gamma\le\rho_2$, masse constante) sur quelques points (`lcvx_check`).
- Masse constante : au stationnaire, L4 (700 kg, 500 N, Isp 300 s [SUPPOSÉ]) brûle ~0,027 kg/s → ~6 kg sur 220 s (< 1 %) ; ENCORE (3 t, Isp 370 s) ~0,094 kg/s → ~21 kg (< 1 %). Erreur sur $a_{\max}$ < 1 %.
- L4 : $a_{\max}$ = 0,6 m/s² (balayage 0,45–0,8) ; ENCORE : 0,12 m/s².
- Capteur lié au corps : inclinaison $\theta_t$ = angle poussée/verticale ; au quasi-stationnaire $a_x = g\tan\theta_t$ (dérive de $\tfrac12 g\tan\theta_t\,\tau^2$ = 0,23 m à 45° pendant un relevé de $\tau$ = 2 s) → **négligée** (résultat structurel : à Encelade, viser coûte ~0 en translation) ; en revanche pendant un divert à pleine autorité $\theta_t = \arctan(a_{\max}/g) \approx 80°$ (L4) : pas de relevé pendant les manœuvres.

## Carte et dangers
- Carte 125 × 125 m ; obstacles tailles $s \sim U(0{,}2;10)$ m, 1000 par carte (Konstantinidis 2020 §IV, repris de `veilleB/cc_lander_scale.py`), danger = $s \ge 0{,}5$ m ; cas « ÷4 » = 250 obstacles. Poisson homogène, densité connue du lander (reconnaissance orbitale).
- Empreinte du lander rayon $r_L$ = 2 m ; danger au site si un obstacle dangereux à moins de $r_L + s/2$ du point de contact. Erreur de navigation relative $\sigma_{\text{rel}}$ = 0,5 m (gaussienne 2D) ; le lander ajoute une marge $2\sigma_{\text{rel}}$.

## Capteur (lidar)
- Champ de vue 11° → empreinte carrée de côté $w = 2\rho\tan 5{,}5°$ (≈ 96 m à 500 m), centrée sur l'intersection de l'axe et du sol ; allongée de $1/\cos\theta_t$ dans la direction d'inclinaison.
- Pixel au sol $\delta = \text{IFOV}\cdot h/\cos^2\theta_t$ (portée oblique × incidence). IFOV balayé : régime « bon capteur » 1e-4 rad (ELSA : 5 cm à 500 m) et « capteur dégradé » 4e-4 rad (0,2 m à 500 m).
- Probabilité de manquer un obstacle de taille $s$ : $p_{\text{res}} = \sigma\big((\delta\cdot 0{,}5/s - \delta_c)/(0{,}2\delta_c)\big)$ (sigmoïde), $\delta_c$ = 0,15 m (balayage 0,1–0,25). Plancher : chaque obstacle est indétectable avec probabilité $p_f$ = 1e-3 (corrélé entre relevés). Relevés indépendants sinon (produit des $p_{\text{res}}$). Pas de faux positifs.
- Un relevé ne voit que son empreinte ; hors empreinte, $q = 1$ (inconnu).
- Risque a posteriori au site $c$ : $1-\exp(-\sum_b \lambda_b \int_{\lVert x-c\rVert< r_L+s_b/2+2\sigma_{\text{rel}}} q_b(x)\,dx)$ (Poisson aminci, 3 classes de taille) ; site exclu si un obstacle détecté dans ce rayon.

## Décision
- Contrainte de chance : site admissible si risque a posteriori ≤ $\varepsilon_{\text{risk}}$ et atteignable ; parmi eux, le plus proche (ergols min). Sinon : site atteignable de risque minimal.
- Succès MC = contact sans danger réel (avec erreur de nav tirée) et site atteignable.
- Politiques : (R-a) SPLICE à l'échelle : relevés au nadir à $x=0$ à $h_0\times\{1, .85, .7, .55, .35\}$, engagement unique à $0{,}35h_0$ ; (R-c) relevés au nadir à $x=0$, altitude d'engagement $h_c$ optimisée sur grille (bissection) ; (R-b) DDTO : après le relevé initial, deux meilleurs sites A, B ; se placer au milieu, relever au nadir à $h_2$, garder les deux atteignables, choisir à $h_c$ ; (Opt) énumération : mode du 2e relevé ∈ {nadir en place, nadir au milieu, incliné vers A depuis le milieu, translation au-dessus de A} × $h_2$ × $\theta_t$ × $h_c$, meilleur plan par MC (conception hors ligne, le plan est adaptatif à A/B).

## Mises à jour (03:17)
- Exclusion par obstacle détecté : disque exact de rayon $r_L + s/2 + 2\sigma_{\text{rel}}$ (la version par classes de taille excluait toute la carte à pleine densité).
- Règle de choix supplémentaire « $\varepsilon$ = 0 » : site atteignable de **risque a posteriori minimal** (au lieu du plus proche admissible). Justification : `lcvx_check.py` montre qu'un divert de 20 m coûte 0,002–0,07 m/s de $\Delta v$ en plus (LCvx 3-DoF, L4) : à Encelade, les ergols ne départagent pas les sites, donc la règle « au plus proche sous $\varepsilon$ » gaspille de la sécurité gratuite.
- `lcvx_check.py` : la formule de portée $a T^2/4$ est exacte à 1–7 % pour L4 ; pour ENCORE ($T/W_{\text{Encelade}}$ = 1,47), le freinage vertical mange l'autorité latérale : portée LCvx = 54 % de la formule à 175 m, et le profil 2,5 m/s jusqu'à ~100 m est **infaisable** verticalement. Variante `ENCOREeff` ($a_{\max}$ = 0,065 m/s²) pour encadrer.
- Formule de $\Delta v$ du banc : majorant (×7–100 par rapport au LCvx) ; les kg rapportés sont donc des majorants.
- Sélection du meilleur plan de chaque famille sur la graine 1 (50 cartes), évaluation sur la graine 2 (50 autres cartes) : pas de biais de sélection dans les gains rapportés.

## Mises à jour (03:32) et reproduction
- `params_P19.md` (Veille B) lu à 03:18 : IFOV TSL 8,3e-5 rad, critère $k$ = 3,3 px ⇒ pixel critique 0,15 m pour 0,5 m = mon $\delta_c$ ; mon cas IFOV 1e-4 = ELSA (sourcé), IFOV 4e-4 = capteur ×4–5 dégradé (sensibilité). Ombrage ($H/\tan\gamma$) et super-résolution **non modélisés**.
- Marge de navigation : `kmar` (défaut 2σ, cas 4σ). À 2σ, 13,5 % des contacts sortent de la marge : une partie des « gains » de Opt venait de là (artefact) ; à 4σ, le gain disparaît.
- Repli quand aucun site n'est certifiable : site atteignable de risque minimal ; si tout est exclu ($R$ = 1 partout), choix arbitraire (artefact à pleine densité et marge 4σ : 37–40 % de succès pour toutes les politiques).
- Reproduction (dans ce dossier) :
  `cat alljobs.txt | xargs -P2 -L1 python p19_bench.py` (20 tâches, ~15 min sur 2 cœurs) ; `cat jobs2.txt | xargs -P2 -L1 python p19_bench.py` (10 tâches marge 4σ, ~8 min) ;
  `python analyse.py > table.txt` ; `python fig_p19.py` ; `python lcvx_check.py` ; `python structure.py > structure.txt`.
  NB : les graines 1 des 4 premiers régimes de `alljobs.txt` ont tourné avant l'ajout de la règle $\varepsilon$ = 0 (le reste du code identique) : pas de ligne $\varepsilon$ = 0 pour ces régimes.
