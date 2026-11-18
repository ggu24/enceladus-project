# Flux de `simulation/descent.py`

Le fichier ne résout aucun problème d'optimisation. Il fournit le modèle dynamique du lander sous trois formes :
- non linéaire (`f`), pour simuler ;
- linéarisée (`A, B, c`), pour le LCvx (*Lossless Convexification*) ;
- convertie depuis/vers le CR3BP (*Circular Restricted Three-Body Problem*), pour se raccorder à SEMpy.

```
état NRHO (SEMpy, CR3BP adimensionné)
        │ from_cr3bp
        ▼
x0 = [r, v, ln m] dans le repère du site
        │
        ├── linearize(x_lin) ──► A, B, c ──► LCvx (autonomy/) ──► commandes W
        │                                                             │
        └── propagate(x0, t, W) ◄─────────────────────────────────────┘
                    │  (dynamique vraie, non linéaire)
                    ▼
            trajectoire réelle ──to_cr3bp──► comparer / tracer avec SEMpy
```

## Étapes

- **`from_cr3bp`** : état sur la NRHO (*Near-Rectilinear Halo Orbit*), en CR3BP adimensionné (origine au barycentre, unités $a$ et $1/n$) → état dans le repère du site. Translation vers Encelade ($\xi = x - (1-\mu)$), passage en SI (positions × $a$, vitesses × $a\,n$), puis changement d'axes par $C^\top$.
- **`linearize(x_lin)`** : modèle affine $\dot x = Ax + Bw + c$, avec $c = f(x_{\text{lin}}, 0) - A\,x_{\text{lin}}$, exact en $x_{\text{lin}}$ (par défaut le site au repos).
- **LCvx (`autonomy/`)** : résout le problème convexe sur le modèle linéarisé → commandes $W = [u, \sigma]$ par intervalle.
- **`propagate`** : intègre la dynamique non linéaire complète (gravité + J2 + marée + Coriolis + centrifuge) avec ces commandes → vérifie ce que la solution donne vraiment.
- **`to_cr3bp`** : retour en CR3BP adimensionné pour comparer ou tracer avec SEMpy.

Dans l'état $x = [r, v, \ln m]$, `r` est la position **par rapport au site**, pas au centre d'Encelade.
