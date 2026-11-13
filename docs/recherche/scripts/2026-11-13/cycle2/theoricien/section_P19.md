# Section P19 (proposition) : « Quand l'ordonnancement relevé–engagement est-il trivial ? »

**Proposition.** Soit deux sites candidats à $\pm D_s$ du point de visée, une descente à vitesse moyenne $\bar v$, une autorité latérale $a$, un lidar de champ $\alpha$ et de portée utile $\rho_{\max}$ (taille de danger $d$, critère $k$ pixels, IFOV $\iota$ : $\rho_{\max} = d\sin\gamma/(k\iota)$).
On note $h_R(D) = 2\bar v\sqrt{D/a}$ la dernière altitude d'où un site à distance $D$ reste atteignable (repos à repos), et $\Pi = aD_s/\bar v^2$, de sorte que $h_R(D_s)/D_s = 2/\sqrt{\Pi}$.
(i) Si $\Phi = (D_s+\rho_{\text{ld}})/(\rho_{\max}\tan(\alpha/2)) \le 1$, un seul relevé au nadir au-dessus du milieu résout les deux sites : la politique à altitude d'engagement fixe (SPLICE) atteint le plafond de succès, et il ne reste qu'un réglage scalaire monotone ($h_c$, par bissection).
(ii) Si $\rho_{\max} \ge \sqrt{h_R(D_s)^2 + D_s^2}$, garder deux sites en visant depuis le milieu (DDTO + visée) atteint le plafond. Aller inspecter un site ne peut faire mieux que si $\Pi > 2$.
(iii) Avec $K$ sites de prior « dangereux » $p$ et sans fausse alarme, la $n$-ième inspection rapporte $p^n(1-p)$ : avec deux sites, une seule inspection suffit pour atteindre le plafond $1-p^2$.
(iv) À Encelade, viser ne coûte rien en translation : un relevé de $\tau$ = 2 s incliné de 30° fait dériver de $\tfrac12 g\tan\theta\,\tau^2$ = 0,13 m, bien moins que le rayon d'empreinte $r_L$. Le couplage entre commande et information se limite donc à la géométrie de couverture.

**Application.** Avec les capteurs sourcés (TSL, ELSA : $\iota$ = 0,8–1·10⁻⁴ rad), $\rho_{\max}$ ≈ 1,1–2,1 km, d'où $\Phi \approx$ 0,03–0,4 pour $D_s \le 60$ m : on est dans le cas (i).
Le banc 2-D de Monte-Carlo (carte de 125 m, densité de Konstantinidis et ÷4, contrainte de chance $\varepsilon_{\text{risk}}$ de 0,5 à 5 %, 61 plans énumérés, L4 et ENCORE) le confirme : l'optimum conjoint gagne ≤ 0,9 point (dans l'échantillon) et 0 avec une marge de navigation de 4σ.
**Ce qui fixe le succès**, ce sont la densité de dangers et $\sigma_{\text{rel}}$ (92–96 % à la densité de Konstantinidis, quelle que soit la politique, comme leurs 94,1 %), pas l'ordonnancement.
Le corollaire pour la conception : fixer $h_c$ hors ligne et investir dans $\sigma_{\text{rel}}$ et dans la connaissance de la densité.

**Figure (une seule).** Plan $(D_s/(\rho_{\max}\tan(\alpha/2)),\ \Pi)$, avec les frontières $\Phi = 1$ et $\Pi = 2$, les points des capteurs TSL, ELSA et du capteur ×4 dégradé, pour L4 et ENCORE. En encart : P(échec) par politique (`fig_p19.png`).
Antériorités à citer : AS-DDTO (arXiv:2606.22277), HALO/DDTO (ICRA 2023), Hayner 2025, SPLICE (sherif2025). La section justifie le choix de SPLICE pour Encelade ; elle ne propose pas de méthode.
