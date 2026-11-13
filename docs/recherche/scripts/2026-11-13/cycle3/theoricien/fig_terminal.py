"""Figure : (gauche) enveloppe verticale LCvx + profil recommande ; (droite) P20, succes moyen sur 4 pannes vs h_check.
Usage : python fig_terminal.py -> fig_terminal.png"""
import json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
C = ['#2a78d6', '#eb6834', '#1baf7a', '#eda100']; INK = '#52514e'
plt.rcParams.update({'font.size': 9, 'axes.edgecolor': INK, 'axes.labelcolor': '#0b0b0b', 'xtick.color': INK, 'ytick.color': INK,
                     'axes.spines.top': False, 'axes.spines.right': False})
G = 0.1135; HC = 5; VC = 0.3
fig, ax = plt.subplots(1, 2, figsize=(10, 4), facecolor='#fcfcfb')
recs = [json.loads(l) for f in ('env_ENCORE.log', 'env_L4.log') for l in open(f) if l.startswith('{')]
h = np.linspace(5, 2000, 300)
for i, (nm, m) in enumerate([('ENCORE', 2780.4), ('L4', 700.)]):
    an = 500 / m - G
    pts = [(r['h0'], r['vz_max']) for r in recs if r.get('lander') == nm and 'h0' in r and r['vx0'] == 0]
    ax[0].plot(h, np.sqrt(VC**2 + 2 * an * (h - HC)), color=C[i], lw=2, label=f'{nm} : limite (poussée max)')
    ax[0].plot(*zip(*pts), 'o', color=C[i], ms=7, mec='#fcfcfb', mew=2)
    ax[0].plot(h, np.sqrt(VC**2 + an * (h - HC)), color=C[i], lw=2, ls='--', label=f'{nm} : profil recommandé (k = 0,5)')
ax[0].set_xlabel('altitude h (m)'); ax[0].set_ylabel('vitesse verticale |v_z| (m/s)'); ax[0].set_ylim(0, 52)
ax[0].set_title('Vitesse verticale max. admissible (points : LCvx)', fontsize=10, loc='left'); ax[0].legend(frameon=False, fontsize=8)
ax[0].grid(alpha=0.25)
P = [json.loads(l) for l in open('p20.log')]; S = json.load(open('p20_sched.json'))
F = ('IM1', 'IM2', 'IM2n', 'M1')
for i, d in enumerate((5., 20., 150.)):
    xs = (150., 400., 1000.)
    ys = [np.mean([r['res'][s]['success'] for s in F]) for x in xs for r in P if r['lander'] == 'ENCORE' and r['logic'] == 'CC' and r['vdesc'] == 3.0 and r['delta'] == d and r['hcheck'] == x]
    ax[1].plot(xs, ys, '-o', color=C[i], lw=2, ms=7, mec='#fcfcfb', mew=2, label=f'seuil fixe δ = {d:g} m')
ysch = [np.mean([r['res'][s]['success'] for s in F]) for r in S if r['lander'] == 'ENCORE' and r['vdesc'] == 3.0 and r['ksig'] == 3.0]
ax[1].plot([1000.], ysch, 'D', color=C[3], ms=9, mec='#fcfcfb', mew=2, label='seuil programmé δ = 3σ_diff(h)')
best = max(np.mean([r['res'][s]['success'] for s in F]) for r in P if r['lander'] == 'ENCORE' and r['logic'] == 'BASE' and r['vdesc'] == 3.0)
ax[1].axhline(best, color=INK, lw=1, ls=':'); ax[1].text(160, best + 0.02, 'capteur unique, meilleure porte τ', color=INK, fontsize=8)
ax[1].set_xscale('log'); ax[1].set_xticks([150, 400, 1000]); ax[1].set_xticklabels(['150', '400', '1000']); ax[1].minorticks_off()
ax[1].set_xlabel('altitude où le contrôle croisé s’active h_check (m)'); ax[1].set_ylabel('succès moyen (4 pannes)'); ax[1].set_ylim(0, 1.05)
ax[1].set_title('P20, ENCORE, descente à 3 m/s depuis 1 km', fontsize=10, loc='left'); ax[1].legend(frameon=False, fontsize=8, loc=(0.45, 0.35)); ax[1].grid(alpha=0.25)
fig.tight_layout(); fig.savefig('fig_terminal.png', dpi=110, facecolor='#fcfcfb')
