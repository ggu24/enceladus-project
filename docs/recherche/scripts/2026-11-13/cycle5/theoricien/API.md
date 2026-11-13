# API — chaîne séquentielle à $t_f$ libre (Théoricien, cycle 5)

Fichier : `scratchpad/cycle5/theoricien/seq_tf_libre.py` (importe `autonomy.apoapsis_scvx`, repo intact).

```python
import sys; sys.path.insert(0, 'scratchpad/theoricien')
import seq_tf_libre as S
ch = S.Chain('NRHO L2')                 # apoapse de Boone + périapse naturel
x1, info = ch.deorbit(2.0)              # impulsion ciblée (h_p = 2 km au-dessus du pôle), info['T_peri'], dv, fuel_deorb
ti = info['T_peri'] - 990.0             # allumage nominal (t_lead = 990 s)
xi = ch.state_at(x1, ti)                # état balistique à l'allumage -> AJOUTER ICI la dispersion de navigation (km, km/s)
r, X, W, t = S.brake_tf(xi, ti, tb0=1800.0, free=True)   # free=False : tb fixé (comportement cycle 4)
fuel_total = S.A.ld.m0 - r['m_end']     # r : feas, tb, fuel_brake, miss_r_m, miss_v_ms, hmin_km, iters, cpu, nu
row = ch.run(hp_km=2.0, t_lead=990.0, dt=-60.0, free=True)  # tout-en-un, erreur d'horaire dt
```

- `free=True` : SCvx à $t_b$ fixé jusqu'à convergence, puis SCvx avec dilatation du temps ($t_b$ variable, $\partial x_{k+1}/\partial t_b = \Delta s_k\, f(x_{k+1}, w_k)$, exact car `model.f` est autonome), garde-fou : on rend la solution $t_b$ fixé si le $t_b$ libre est pire ou infaisable (`fallback_fixed=True`).
- Coût : ~20–60 s par appel (2 CPU partagés). Pour un MC rapide : `free=False, iters=40`.
- Unités internes : km, km/s, $z=\ln m$ (L = 1e3).
- Si vous remplacez `A.model` (ex. $J_2$ Cassini), `S` le lit dynamiquement.

## MISE À JOUR 05:05 — important pour le MC
- Mesuré (L2, h_p = 2 km) : le coût ne dépend que de l'**instant d'arrivée** $t_f = t_{ign} + t_b$, pas de l'allumage.
  Allumage −60 s avec $t_b$ = 1860 s (même arrivée) : 215,367 kg ; +60 s avec $t_b$ = 1740 s : 215,364 kg ; nominal 215,366 kg.
  Arrivée −60 s : 234,7 kg (la falaise est en $t_f$). La dilatation du temps (free=True) reste piégée localement (−60 s : $t_b$ 1800 → 1808 s, 235,6 kg).
- **Recommandation MC** : garder l'arrivée nominale fixe, `tb = (info['T_peri'] - 990 + 1800) - t_ign_reel`, `free=False`.
  `t_f0(L2) = 20057.7 - 990 + 1800 = 20867.7 s` ; `t_f0(L1) = 20025.6 - 990 + 1800 = 20835.6 s`.
