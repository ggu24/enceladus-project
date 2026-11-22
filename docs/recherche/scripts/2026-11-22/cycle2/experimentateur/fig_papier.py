#!/usr/bin/env python3
"""Paper figures (IAC 2027) built from EXISTING data only (no simulation). Expérimentateur, 22 Nov. 2026, cycle 2.

Usage : nice -n 19 python3 -I fig_papier.py OUTDIR [--nomdir DIR] [--only F1,F3,F6]

  F3  fig_F3_confirmatory_A.png : pre-registered confirmatory MC of configuration A (17-18 Nov.),
      NRHO L2 350 draws (seeds 190-419, 440-499, 730-789) + Halo P3 230 draws (190-419). Panels and helpers taken
      from scripts/2026-11-17/fig_confirmatoire.py (imported), title fixed (true n and seeds per orbit), CP bound added.
  F6  fig_F6_H2_paired.png : H2 of the 21 Nov. confirmatory (A'' vs A, 100 paired seeds 1100-1199) :
      (a) success rate per thrust-deficit stratum, Clopper-Pearson 90 % two-sided intervals ;
      (b) every pair as a dot at its delta, outcome A'' vs A (discordant 30 vs 1, McNemar exact one-sided p).
  F1  fig_F1_nominal.png : nominal braking arcs (NRHO L2, Halo P3) from the cached nominals nominal_*.pkl
      (site frame, km ; state x = [r, v, ln m]) : altitude vs ground range, throttle and mass vs time.
      The ballistic coast from apoapsis is NOT in the pickles : only its deorbit dv and ignition point are annotated.
Criteria = stats_conf.py (contact & h_min > 10 m & < 100 m from map site). Data: docs/recherche/scripts/ (read only)."""
import argparse, csv, importlib.util, json, math, os, pickle, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy import stats

S = '/home/claude/enceladus-project/docs/recherche/scripts/'
NOMDIR = '/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/cycle2/ingenieur/instr/dry/i'
INK, MUTED, GRID = '#222222', '#6b6b6b', '#dddddd'
C1, C2, C3 = '#2a78d6', '#eb6834', '#3a9e5c'          # categorical slots (same palette as fig_confirmatoire.py)
R_E, TMAX, M0 = 252.1, 500.0, 3000.0                 # km, N, kg (simulation/descent.py, saturn_enceladus.py)

spec = importlib.util.spec_from_file_location('figconf', S + '2026-11-17/fig_confirmatoire.py')
FC = importlib.util.module_from_spec(spec); spec.loader.exec_module(FC)


def style():
    plt.rcParams.update({'font.size': 8, 'axes.edgecolor': MUTED, 'axes.labelcolor': INK, 'xtick.color': MUTED,
                         'ytick.color': MUTED, 'axes.titlesize': 8.5, 'legend.fontsize': 7, 'legend.frameon': False})


def clean(a):
    a.grid(True, color=GRID, lw=0.5); a.set_axisbelow(True)
    for s in ('top', 'right'): a.spines[s].set_visible(False)


def loadj(*fs):
    D = {}
    for f in fs:
        for l in open(S + f):
            if l.strip():
                r = json.loads(l); D[r['i']] = r
    return D


exc = lambda r: 'exc' in r or not isinstance(r.get('td'), dict)
contact = lambda r: (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
prim = lambda r: contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
cpu90 = lambda k, n: 0.0 if k == 0 else float(stats.beta.ppf(0.10, k, n - k + 1))


def cp2(k, n):
    lo = 0.0 if k == 0 else stats.beta.ppf(0.05, k, n - k + 1); hi = 1.0 if k == n else stats.beta.ppf(0.95, k + 1, n - k)
    return lo, hi


# ------------------------------------------------------------------------------------------------ F3
def fig3(out):
    L2 = sorted(loadj('2026-11-17/cycle1/experimentateur/FINAL_L2.jsonl', '2026-11-17/cycle3/experimentateur/C_L2.jsonl',
                      '2026-11-18/cycle1/experimentateur/final/FINAL_L2_730_789.jsonl').values(), key=lambda r: r['i'])
    P3 = sorted(loadj('2026-11-17/cycle1/experimentateur/FINAL_P3.jsonl').values(), key=lambda r: r['i'])
    sets = [(L2, 'NRHO L2'), (P3, 'Halo P3 L1')]
    fig, ax = plt.subplots(2, 2, figsize=(7.2, 6.0), constrained_layout=True)
    a_, b_, c_, d_ = ax[0, 0], ax[0, 1], ax[1, 0], ax[1, 1]
    for a in ax.flat: clean(a)
    bmax = rmax = 0
    for R, lab in sets:
        col, mk, n = FC.COL[lab], FC.MRK[lab], len(R)
        kp = sum(map(prim, R)); ks = sum(contact(r) and r['hmin_cont_m'] > 10 and r['td']['rh'] < 100 for r in R)
        xy = np.array([FC.folded_xy(r) for r in R]); B = np.array([r['bmap_h_m'] for r in R])
        rv = np.array([r['td']['rh'] for r in R]); h = np.sort([r['hmin_cont_m'] for r in R]); f = np.array([r['fuel'] for r in R])
        bmax = max(bmax, B.max()); rmax = max(rmax, rv.max())
        a_.scatter(xy[:, 0], xy[:, 1], s=9, marker=mk, facecolor=col, edgecolor='white', lw=0.4, alpha=0.85,
                   label=f'{lab}: {kp}/{n} (CP90 $\\geq$ {100 * cpu90(kp, n):.2f} %), true site {ks}/{n}')
        a_.plot(B, np.full_like(B, -6 if 'L2' in lab else -12), '|', color=col, ms=4, alpha=0.5)
        b_.scatter(B, rv, s=9, marker=mk, facecolor=col, edgecolor='white', lw=0.4, alpha=0.85, label=lab)
        c_.step(h, np.arange(1, n + 1) / n, where='post', color=col, lw=1.5, label=f'{lab}: min {h.min():.1f} m')
        bins = np.arange(210, np.ceil(f.max()) + 1, 1.0)
        d_.hist(f, bins=bins, histtype='step', color=col, lw=1.5, label=f'{lab}: median {np.median(f):.1f}, max {f.max():.1f} kg')
    t = np.linspace(0, np.pi, 200)
    a_.plot(100 * np.cos(t), 100 * np.sin(t), color=INK, lw=1, ls='--'); a_.plot([0], [0], marker='+', color=INK, ms=9, mew=1.5)
    a_.annotate('map site', (0, 0), (-60, -22), color=INK, fontsize=7, arrowprops=dict(arrowstyle='-', color=MUTED, lw=0.6))
    a_.text(-72, 74, '100 m', color=INK, fontsize=7, ha='right')
    a_.text(bmax, -30, 'ticks: true site\nof each draw', ha='right', va='top', color=MUTED, fontsize=6.5)
    Lm = max(120, bmax + 15); a_.set_xlim(-Lm, Lm); a_.set_ylim(-52, 135); a_.set_aspect('equal')
    a_.set_xlabel('along horizontal map bias $x$ [m]'); a_.set_ylabel('cross-bias $|y|$ [m] (folded)')
    a_.set_title('(a) Touchdown points, map frame'); a_.legend(loc='upper left', fontsize=6.3)
    m = max(bmax, rmax) * 1.05
    b_.plot([0, m], [0, m], color=MUTED, lw=0.8, ls=':', label='miss = bias')
    b_.axhline(100, color=INK, lw=1, ls='--'); b_.text(m * 0.02, 103, 'true-site criterion 100 m', fontsize=6.5, color=INK)
    b_.set_xlim(0, m); b_.set_ylim(0, m); b_.set_xlabel('horizontal map bias $|b_h|$ [m]'); b_.set_ylabel('true-site miss distance [m]')
    b_.set_title('(b) True-site error is the map bias'); b_.legend(loc='upper left')
    c_.axvline(10, color=INK, lw=1, ls='--'); c_.text(11, 0.55, 'criterion\n10 m', fontsize=6.5, color=INK)
    c_.axvline(30, color=MUTED, lw=0.8, ls=':'); c_.text(31, 0.55, 'gate\n30 m', fontsize=6.5, color=MUTED)
    c_.set_xlim(0, 65); c_.set_ylim(0, 1.02); c_.set_xlabel('$h_{\\min}$, min. true altitude before terminal phase [m]')
    c_.set_ylabel('empirical CDF'); c_.set_title('(c) Terrain clearance'); c_.legend(loc='upper left')
    d_.set_ylim(0, d_.get_ylim()[1] * 1.3); d_.axvline(274, color=INK, lw=1, ls='--')
    d_.text(273, 2, 'capacity 274 kg', rotation=90, ha='right', va='bottom', fontsize=6.5, color=INK)
    d_.set_xlabel('propellant used [kg]'); d_.set_ylabel('draws per 1 kg bin'); d_.set_title('(d) Propellant')
    d_.legend(loc='upper right', bbox_to_anchor=(0.97, 1.0), fontsize=6.3)
    fig.suptitle('Pre-registered confirmatory Monte Carlo, configuration A, nominal thrust, EKF in the loop\n'
                 'NRHO L2: 350 draws (seeds 190-419, 440-499, 730-789); Halo P3 L1: 230 draws (seeds 190-419)', fontsize=8.5, color=INK)
    fig.savefig(out, dpi=150)
    return dict(L2=(sum(map(prim, L2)), len(L2)), P3=(sum(map(prim, P3)), len(P3)))


# ------------------------------------------------------------------------------------------------ F6
def fig6(out):
    DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(S + '2026-11-21/confirmatoire/DELTAS_v2.csv'))}
    L2 = loadj('2026-11-21/confirmatoire/res_L2A/CONF_L2.jsonl'); A = loadj('2026-11-21/confirmatoire/res_L2A/CONF_A.jsonl')
    c = sorted(set(L2) & set(A))
    assert len(c) == 100, len(c)
    strata = [('$\\delta<-0.5$ %\n(over-thrust)', lambda d: d < -0.005), ('$|\\delta|\\leq 0.5$ %', lambda d: abs(d) <= 0.005),
              ('$0.5<\\delta\\leq 1.25$ %', lambda d: 0.005 < d <= 0.0125), ('$\\delta>1.25$ %', lambda d: d > 0.0125)]
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.0), constrained_layout=True, gridspec_kw=dict(width_ratios=[1.05, 1]))
    clean(a); clean(b)
    rows = []
    for j, (nm, f) in enumerate(strata):
        ks = [k for k in c if f(DT[k])]; n = len(ks)
        for off, R, col, lab in ((-0.17, A, C2, 'A (no deficit handling)'), (0.17, L2, C1, "A'' (deficit-aware bound)")):
            k = sum(prim(R[i]) for i in ks); lo, hi = cp2(k, n); p = k / n
            a.bar(j + off, 100 * p, width=0.32, color=col, alpha=0.85, label=lab if j == 0 else None)
            a.errorbar(j + off, 100 * p, yerr=[[100 * (p - lo)], [100 * (hi - p)]], color=INK, lw=0.8, capsize=2)
            a.text(j + off, 3, f'{k}/{n}', ha='center', va='bottom', fontsize=6.3, color='white', rotation=90)
            rows.append((nm.replace('\n', ' '), lab, k, n))
    a.set_xticks(range(len(strata))); a.set_xticklabels([s for s, _ in strata], fontsize=6.5)
    a.set_ylim(0, 112); a.set_ylabel('success rate [%] (CP 90 % two-sided)')
    a.set_title('(a) Success per thrust-deficit stratum'); a.legend(loc='upper right', fontsize=6.3, ncol=1, bbox_to_anchor=(1.0, 1.04))
    n10 = sum(prim(L2[k]) and not prim(A[k]) for k in c); n01 = sum(prim(A[k]) and not prim(L2[k]) for k in c)
    p = float(stats.binom.sf(n10 - 1, n10 + n01, 0.5))
    cat = {(1, 1): (0, MUTED, 'both succeed'), (1, 0): (1, C1, "A'' only"), (0, 1): (2, C2, 'A only'), (0, 0): (3, INK, 'both fail')}
    rng = np.random.default_rng(0)
    cnt = {}
    for k in c:
        key = (int(prim(L2[k])), int(prim(A[k]))); y, col, _ = cat[key]; cnt[key] = cnt.get(key, 0) + 1
        b.scatter(100 * DT[k], y + rng.uniform(-0.18, 0.18), s=12, color=col, edgecolor='white', lw=0.3)
    b.set_yticks([0, 1, 2, 3]); b.set_yticklabels([f'{cat[q][2]} ({cnt.get(q, 0)})' for q in ((1, 1), (1, 0), (0, 1), (0, 0))], fontsize=6.8)
    b.set_ylim(3.6, -0.6); b.axvline(0, color=MUTED, lw=0.6, ls=':')
    b.set_xlabel('unmodelled thrust deficit $\\delta$ [%]')
    b.set_title(f"(b) 100 paired seeds: {n10} vs {n01} discordant\n(McNemar exact one-sided p = {p:.1e})")
    fig.suptitle("Pre-registered confirmatory test of H2 (NRHO L2, seeds 1100-1199, same dispersions for both laws)", fontsize=8.5, color=INK)
    fig.savefig(out, dpi=170)
    return dict(n10=n10, n01=n01, p=p, rows=rows)


# ------------------------------------------------------------------------------------------------ F1
def fig1(out, nomdir):
    fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.6), constrained_layout=True)
    for a in ax: clean(a)
    info = []
    for orb, col, mk in (('NRHO_L2', C1, 'o'), ('Halo_P3_L1', C2, '^')):
        d = pickle.load(open(os.path.join(nomdir, 'nominal_%s.pkl' % orb), 'rb'))
        X, W, t = d['X'], d['W'], d['t']
        h = np.linalg.norm(X[:, :3] + np.array([0.0, 0.0, R_E]), axis=1) - R_E          # km above the sphere (site frame, e3 up)
        g = R_E * np.arctan2(np.linalg.norm(X[:, :2], axis=1), R_E + X[:, 2])            # km ground range to site (arc on the sphere)
        m = np.exp(X[:, 6]); umax = TMAX / 1e3 / m[:-1]                                  # thrust acc. limit [km/s^2] (L = 1 km)
        thr = np.linalg.norm(W[:, :3], axis=1) / umax
        tb = t - t[0]; lab = orb.replace('_', ' ').replace('Halo P3 L1', 'Halo P3')
        ax[0].plot(g, h, '-', color=col, lw=1.4, label=lab); ax[0].plot(g[0], h[0], mk, color=col, ms=5)
        ax[1].step(tb[:-1] / 60, 100 * thr, where='post', color=col, lw=1.4, label=lab)
        ax[2].plot(tb / 60, M0 - m, '-', color=col, lw=1.4, label=f"{lab}: braking {d['r']['fuel_brake']:.1f} kg")
        info.append((lab, h[0], g[0], np.linalg.norm(X[0, 3:6]) * 1e3, tb[-1], d['r']['fuel_brake'], d['dv_deorb']))
    ax[0].set_xlabel('ground range to site (arc) [km]'); ax[0].set_ylabel('altitude above sphere [km]')
    ax[0].set_title('(a) Braking arc (site frame)'); ax[0].legend(loc='upper left')
    lab0 = info[0]
    ax[0].annotate(f'ignition: h = {lab0[1]:.0f} km,\n|v| = {lab0[3]:.0f} m/s', (lab0[2], lab0[1]), (lab0[2] * 0.25, lab0[1] * 0.55),
                   fontsize=6.3, color=INK, arrowprops=dict(arrowstyle='-', color=MUTED, lw=0.6))
    ax[1].set_xlabel('time since ignition [min]'); ax[1].set_ylabel('throttle $\\|T\\|/T_{\\max}$ [%]')
    ax[1].set_ylim(0, 105); ax[1].set_title('(b) Thrust profile'); ax[1].legend(loc='center right')
    ax[2].axhline(274, color=INK, lw=1, ls='--'); ax[2].text(1, 262, 'tank capacity 274 kg', fontsize=6.3, color=INK)
    ax[2].set_xlabel('time since ignition [min]'); ax[2].set_ylabel('propellant used incl. deorbit [kg]'); ax[2].set_ylim(0, 290)
    ax[2].set_title('(c) Propellant'); ax[2].legend(loc='center right')
    fig.suptitle(f"Nominal braking (after the ballistic coast from apoapsis; deorbit $\\Delta v$ {info[0][6]:.2f} / {info[1][6]:.2f} m/s, coast not shown)\n"
                 f"ENCORE-like lander: 3 t, 500 N, Isp 370 s, T/W = 1.47 at Enceladus surface gravity", fontsize=7.5, color=INK)
    fig.savefig(out, dpi=170)
    return info


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('outdir'); ap.add_argument('--nomdir', default=NOMDIR)
    ap.add_argument('--only', default='F1,F3,F6'); A = ap.parse_args()
    os.makedirs(A.outdir, exist_ok=True); style(); only = A.only.split(',')
    if 'F3' in only: print('F3', fig3(os.path.join(A.outdir, 'fig_F3_confirmatory_A.png')))
    if 'F6' in only: print('F6', fig6(os.path.join(A.outdir, 'fig_F6_H2_paired.png')))
    if 'F1' in only: print('F1', fig1(os.path.join(A.outdir, 'fig_F1_nominal.png'), A.nomdir))
