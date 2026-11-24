# Table [R.Q103] — Pre-registered campaigns under both landing criteria (paper-ready, English)

<!-- Généré par q103_deux_criteres.py (même dossier), sortie q103_sortie.txt ; définitions copiées de 2026-11-22/confirmatoire/stats_conf3.py l. 27-33. Tous les chiffres [VÉRIFIÉ : recalculés depuis les jsonl bruts le 24 nov.]. -->

| Campaign | Chain | Orbit | Seeds | $n$ | Primary: mapped site | $\underline p_{90}$ | True site | $\underline p_{90}$ | min $h_{\min}$ (m) | Propellant mean / max (kg) | Net activations |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C0 | A | NRHO-L2 | 190–419, 440–499, 730–789 | 350 | 350/350 | 99.34 % | 329/350 | 92.03 % | 23.8 | 222.0 / 230.6 | 0 |
| C0 | A | Halo-P3 | 190–419 | 230 | 230/230 | 99.00 % | 217/230 | 91.86 % | 20.8 | 222.6 / 234.8 | 0 |
| C1 | A″ | NRHO-L2 | 1100–1201 | 102 | 99/102 | 93.57 % | 93/102 | 86.43 % | 23.3 | 222.8 / 266.4 | 9 |
| C1 | A (paired arm) | NRHO-L2 | 1100–1199 | 100 | 68/100 | 61.29 % | 64/100 | 57.18 % | 14.4 | 221.5 / 263.3 | 40 |
| C1 | A″ | Halo-P3 | 1500–1729 | 230 | 224/230 | 95.47 % | 212/230 | 89.40 % | 20.0 | 223.2 / 263.1 | 14 |
| C2 | A‴ | NRHO-L2 | 3100–3489 | 390 | 390/390 | 99.41 % | 370/390 | 93.13 % | 16.0 | 221.7 / 247.7 | 2 |
| C2 | A‴ | Halo-P3 | 3500–3729 | 230 | 230/230 | 99.00 % | 218/230 | 92.37 % | 23.3 | 222.6 / 236.9 | 3 |
| C2 | A″ (paired arm) | NRHO-L2 | 3100–3299 | 200 | 193/200 | 94.18 % | 184/200 | 88.96 % | 22.1 | 222.2 / 255.2 | 15 |
| C2 | A‴ on the same 200 seeds | NRHO-L2 | 3100–3299 | 200 | 200/200 | 98.86 % | 191/200 | 92.99 % | 23.5 | 221.7 / 232.2 | 1 |
| C3 (pilot) | A″ | NRHO-L2 | 5000–5399 | 400 | 388/400 | 95.59 % | 365/400 | 89.16 % | 18.7† | 222.0 / 247.0 | 25 |
| C3 (pilot) | A″, net seeds only | NRHO-L2 | 25 seeds | 25 | 13/25 | 37.51 % | 12/25 | 33.77 % | —† | 228.6 / 247.0 | 25 |
| C3 (pilot) | A″ + fbv net, same 25 seeds | NRHO-L2 | 25 seeds | 25 | 25/25 | 91.20 % | 23/25 | 80.09 % | —† | 242.9 / 257.5 | 25 |

**Paired tests under both criteria** (exact one-sided McNemar; "X only / Y only" = discordant pairs):

| Comparison | Pairs | Primary: X only / Y only, $p$ | True site: X only / Y only, $p$ |
|---|---|---|---|
| C1: A″ vs A | 100 | 30 / 1, $1.5\times10^{-8}$ | 28 / 1, $5.6\times10^{-8}$ |
| C2: A‴ vs A″ | 200 | 7 / 0, 0.0078 | 7 / 0, 0.0078 |
| C3: A″ + fbv vs A″ (net seeds) | 25 | 12 / 0, $2.4\times10^{-4}$ | 11 / 0, $4.9\times10^{-4}$ |

*Notes.* Primary criterion (pre-registered, used for every decision): touchdown with $|v_z|\le1.5$ m/s, $v_h\le0.5$ m/s, propellant $\le$ 274 kg, $h_{\min}>10$ m, and horizontal distance to the **mapped** site < 100 m. True site: same, with the distance to the **true** site < 100 m; it is reported only and enters no decision. $\underline p_{90}$: one-sided 90 % Clopper–Pearson lower bound. Propellant and $h_{\min}$ are over all runs; for runs with a safety-net activation they are recorded when the net is triggered (node 38), so they understate the true use and (†) $h_{\min}$ is the altitude at the trigger (≥ 192 m in the C3 net seeds); the C3 row min $h_{\min}$ = 18.7 m comes from a run without net. Of the runs that meet the primary criterion but miss the true site, at most two per row followed a net activation (C1 A: 1; C1 P3: 1; C2 L2: 1; C3 A″: 1; C3 fbv: 2); all others occurred without one, i.e. they are navigation (map-bias) misses, not guidance failures. C3 is a pilot whose net parameters were chosen on seen seeds, with chain A″ only.
