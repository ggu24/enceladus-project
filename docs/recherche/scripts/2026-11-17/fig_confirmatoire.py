#!/usr/bin/env python3
"""Figure 1 candidate (IAC 2027 paper): pre-registered confirmatory Monte Carlo of the final configuration
(V1 + beta* + 12-state EKF with map bias + fb38 safety net), seeds 190..419, NRHO L2 and Halo P3.

Usage : python fig_confirmatoire.py FINAL_L2.jsonl FINAL_P3.jsonl out.png [--dpi 150]

Panels
 (a) touchdown points in the MAP frame, map-bias-aligned and folded (see note), 100 m circle around the map site,
     true-site location of each draw drawn as a small tick on the x axis.
 (b) true-site miss distance vs horizontal map-bias magnitude |b_h| (miss ~ bias: "land where the map says").
 (c) empirical CDF of h_min (min true altitude before the terminal phase), 10 m criterion and 30 m gate.
 (d) propellant histogram with the 274 kg capacity.

NOTE on (a): the jsonl files (mc_final.py, cycle 1) only store scalar distances: rh_map_m = |P_h(x_f + b)|
(touchdown to map site), td.rh = |P_h x_f| (touchdown to true site), bmap_h_m = |P_h b| (map bias). The
touchdown point is therefore reconstructed in a frame whose +x axis is the horizontal map-bias direction,
map site at the origin and true site at (|b_h|, 0); the sign of y is not identifiable (folded to y >= 0).
Logging the two horizontal components of x_f and b would remove the folding (2-line patch to mc_final.py).

Criteria (PREREG.txt cycle 1): primary = contact & h_min > 10 m & rh_map < 100 m ; secondary = same at true site.
"""
import argparse, json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

COL = {'NRHO L2': '#2a78d6', 'Halo P3 L1': '#eb6834'}   # categorical slots 1-2 (CVD-validated palette)
MRK = {'NRHO L2': 'o', 'Halo P3 L1': '^'}               # secondary encoding (shape), print / CVD safe
INK, MUTED, GRID = '#222222', '#6b6b6b', '#dddddd'


def load(path):
    R = [json.loads(l) for l in open(path) if l.strip()]
    return sorted(R, key=lambda r: r['i'])


def contact(r):
    td = r['td']
    return bool(td['landed'] and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['fuel'] <= 274.0)


def folded_xy(r):
    """touchdown in the map frame, +x along horizontal map bias. Exact signed y if the run logged the horizontal
    components (keys xf_h_m, bmap_xy_m, patch log_xy.patch); otherwise y >= 0 from the law of cosines (folded)."""
    if 'xf_h_m' in r and 'bmap_xy_m' in r:
        b = np.array(r['bmap_xy_m'], float); p = np.array(r['xf_h_m'], float) + b; nb = np.linalg.norm(b)
        if nb < 1e-6: return p[0], p[1]
        ex = b / nb; return float(p @ ex), float(ex[0] * p[1] - ex[1] * p[0])
    a, c, B = r['rh_map_m'], r['td']['rh'], r['bmap_h_m']
    if B < 1e-6 or a < 1e-6:
        return a, 0.0
    cth = np.clip((a * a + B * B - c * c) / (2 * a * B), -1, 1)
    return a * cth, a * np.sqrt(1 - cth * cth)


def label(R):
    o = R[0].get('orb', '?')
    return 'Halo P3 L1' if 'P3' in o else 'NRHO L2'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('l2'); ap.add_argument('p3'); ap.add_argument('out')
    ap.add_argument('--dpi', type=int, default=150)
    A = ap.parse_args()
    sets = [load(A.l2), load(A.p3)]

    plt.rcParams.update({'font.size': 8, 'axes.edgecolor': MUTED, 'axes.labelcolor': INK, 'xtick.color': MUTED,
                         'ytick.color': MUTED, 'axes.titlesize': 8.5, 'legend.fontsize': 7, 'legend.frameon': False})
    fig, ax = plt.subplots(2, 2, figsize=(7.2, 6.0), constrained_layout=True)
    a_, b_, c_, d_ = ax[0, 0], ax[0, 1], ax[1, 0], ax[1, 1]
    for a in ax.flat:
        a.grid(True, color=GRID, lw=0.5); a.set_axisbelow(True)
        for s in ('top', 'right'): a.spines[s].set_visible(False)

    bmax = 0; rmax = 0
    for R in sets:
        lab = label(R); col = COL[lab]; n = len(R)
        kp = sum(contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100 for r in R)
        ks = sum(contact(r) and r['hmin_cont_m'] > 10 and r['td']['rh'] < 100 for r in R)
        xy = np.array([folded_xy(r) for r in R]); B = np.array([r['bmap_h_m'] for r in R])
        rv = np.array([r['td']['rh'] for r in R]); h = np.sort([r['hmin_cont_m'] for r in R])
        f = np.array([r['fuel'] for r in R])
        bmax = max(bmax, B.max()); rmax = max(rmax, rv.max())
        # (a)
        a_.scatter(xy[:, 0], xy[:, 1], s=10, marker=MRK[lab], facecolor=col, edgecolor='white', lw=0.4, alpha=0.85,
                   label=f'{lab}: {kp}/{n} map, {ks}/{n} true site')
        a_.plot(B, np.full_like(B, -6 if 'L2' in lab else -12), '|', color=col, ms=4, alpha=0.5)
        # (b)
        b_.scatter(B, rv, s=10, marker=MRK[lab], facecolor=col, edgecolor='white', lw=0.4, alpha=0.85, label=lab)
        # (c)
        c_.step(h, np.arange(1, n + 1) / n, where='post', color=col, lw=1.5,
                label=f'{lab}: min {h.min():.1f} m')
        # (d)
        bins = np.arange(np.floor(min(f.min(), 210)), np.ceil(f.max()) + 1, 1.0)
        d_.hist(f, bins=bins, histtype='step', color=col, lw=1.5,
                label=f'{lab}: median {np.median(f):.1f} kg, max {f.max():.1f} kg')

    t = np.linspace(0, np.pi, 200)
    a_.plot(100 * np.cos(t), 100 * np.sin(t), color=INK, lw=1, ls='--')
    a_.plot([0], [0], marker='+', color=INK, ms=9, mew=1.5)
    a_.annotate('map site', (0, 0), (-60, -22), color=INK, fontsize=7, arrowprops=dict(arrowstyle='-', color=MUTED, lw=0.6))
    a_.text(-72, 74, '100 m', color=INK, fontsize=7, ha='right')
    a_.text(bmax, -30, 'ticks: true site\nof each draw', ha='right', va='top', color=MUTED, fontsize=6.5)
    L = max(120, bmax + 15)
    a_.set_xlim(-L, L); a_.set_ylim(-52, 125); a_.set_aspect('equal')
    a_.set_xlabel('along horizontal map bias $x$ [m]'); a_.set_ylabel('cross-bias $|y|$ [m] (folded)')
    a_.set_title('(a) Touchdown points, map frame')
    a_.legend(loc='upper left')

    m = max(bmax, rmax) * 1.05
    b_.plot([0, m], [0, m], color=MUTED, lw=0.8, ls=':', label='miss = bias')
    b_.axhline(100, color=INK, lw=1, ls='--'); b_.text(m * 0.02, 103, 'true-site criterion 100 m', fontsize=6.5, color=INK)
    b_.set_xlim(0, m); b_.set_ylim(0, m)
    b_.set_xlabel('horizontal map bias $|b_h|$ [m]'); b_.set_ylabel('true-site miss distance [m]')
    b_.set_title('(b) True-site error is the map bias'); b_.legend(loc='upper left')

    c_.axvline(10, color=INK, lw=1, ls='--'); c_.text(11, 0.55, 'criterion\n10 m', fontsize=6.5, color=INK)
    c_.axvline(30, color=MUTED, lw=0.8, ls=':'); c_.text(31, 0.55, 'gate\n30 m', fontsize=6.5, color=MUTED)
    c_.set_xlim(0, 65); c_.set_ylim(0, 1.02)
    c_.set_xlabel('$h_{\\min}$, min. true altitude before terminal phase [m]'); c_.set_ylabel('empirical CDF')
    c_.set_title('(c) Terrain clearance'); c_.legend(loc='upper left')

    d_.set_ylim(0, d_.get_ylim()[1] * 1.3)
    d_.axvline(274, color=INK, lw=1, ls='--'); d_.text(273, 2, 'capacity 274 kg', rotation=90,
                                                       ha='right', va='bottom', fontsize=6.5, color=INK)
    d_.set_xlabel('propellant used [kg]'); d_.set_ylabel('draws per 1 kg bin')
    d_.set_title('(d) Propellant'); d_.legend(loc='upper right', bbox_to_anchor=(0.93, 1.0))

    n = len(sets[0])
    fig.suptitle(f'Pre-registered confirmatory Monte Carlo, {n} draws per orbit (seeds 190-419), EKF in the loop',
                 fontsize=9, color=INK)
    fig.savefig(A.out, dpi=A.dpi)


if __name__ == '__main__':
    main()
