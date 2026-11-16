"""Cycle 4 Theoricien, Q50 : stats NR / Z0 / EB contre BS_L2 (cycle2/reviewer)."""
import json, sys, numpy as np
D = '/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle4/theoricien/'
R = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-16/cycle2/reviewer/BS_L2.jsonl'
ld = lambda f: {r['i']: r for r in map(json.loads, open(f))}
BS = ld(R)
def strip(r): return {k: v for k, v in r.items() if k not in ('cpu', 't_replan_med_s')}
print('== Non-regression (ebias absent) vs BS_L2')
for i, r in ld(D + 'NR.jsonl').items():
    a, b = strip(r), strip(BS[i]); diff = [k for k in set(a) | set(b) if a.get(k) != b.get(k)]
    print(f'  graine {i}: champs differents (hors cpu, t_replan) : {diff}')
def sc(r): return r['ok'] and r['hmin_cont_m'] > 10
def n28(r, key='nees6'): return np.mean(r[key][27:39])
def line(tag, r):
    return (f"  {tag:5s} {r['i']:4d} ok={int(r['ok'])} crit={int(sc(r))} hmin={r['hmin_cont_m']:6.2f} ez={r['gate_ez_m']:6.2f} evz={r['gate_evz']:+.3f} "
            f"rh={r['td']['rh']:6.1f} rh_map={r['rh_map_m']:5.1f} |bh|={r['bmap_h_m']:6.1f} bz={r['bmap_z_m']:6.1f} fuel={r['fuel']:.2f} nu={r['nu_max']:.1e} NEES6(28-39)={n28(r):.1f}"
            + (f" bz_hat={r['bz_hat_m']:.1f} |bh_hat|={r['bh_hat_m']:.1f} |bh-bh_hat|={r['bh_err_m']:.1f} NEES12(28-39)={n28(r,'nees12'):.1f}" if 'nees12' in r else ''))
for f in ('Z0', 'EB'):
    try: X = ld(D + f + '.jsonl')
    except FileNotFoundError: continue
    print(f'== {f} (apparie a BS_L2)')
    for i, r in sorted(X.items()):
        print(line(f, r)); print(line('BS', BS[i]))
X = ld(D + 'EB.jsonl'); ids = sorted(i for i in X if 40 <= i <= 59)
if ids:
    print(f'== EB vs BS_L2, graines {ids[0]}-{ids[-1]} (n={len(ids)})')
    for tag, S in (('EB', X), ('BS', BS)):
        h = np.array([S[i]['hmin_cont_m'] for i in ids]); fu = np.array([S[i]['fuel'] for i in ids])
        ne = np.array([n28(S[i]) for i in ids]); ez = np.array([S[i]['gate_ez_m'] for i in ids]); ev = np.array([S[i]['gate_evz'] for i in ids])
        rh = np.array([S[i]['td']['rh'] for i in ids]); rm = np.array([S[i]['rh_map_m'] for i in ids])
        print(f"  {tag}: ok {sum(S[i]['ok'] for i in ids)}/{len(ids)} ; crit(ok & hmin>10) {sum(sc(S[i]) for i in ids)}/{len(ids)} ; hmin min/med {h.min():.2f}/{np.median(h):.2f} ; "
              f"fuel med/max {np.median(fu):.2f}/{fu.max():.2f} ; NEES6(28-39) med/max {np.median(ne):.1f}/{ne.max():.1f} (moyenne des graines {ne.mean():.1f}) ; "
              f"|ez| rms {np.sqrt((ez**2).mean()):.2f} max {abs(ez).max():.2f} ; |evz| rms {np.sqrt((ev**2).mean()):.3f} max {abs(ev).max():.3f} ; rh med/max {np.median(rh):.1f}/{rh.max():.1f} ; rh_map med/max {np.median(rm):.1f}/{rm.max():.1f}")
    d = np.array([X[i]['hmin_cont_m'] - BS[i]['hmin_cont_m'] for i in ids]); df = np.array([X[i]['fuel'] - BS[i]['fuel'] for i in ids])
    print(f'  apparie : d(hmin) med {np.median(d):+.2f} m, min {d.min():+.2f}, max {d.max():+.2f} ; d(fuel) moy {df.mean():+.3f} kg (sd {df.std(ddof=1):.3f})')
    if 'nees12' in X[ids[0]]:
        n12 = np.array([n28(X[i], 'nees12') for i in ids]); print(f'  EB NEES12(28-39) med/max {np.median(n12):.1f}/{n12.max():.1f} (attendu 12)')
        bh = np.array([X[i]['bmap_h_m'] for i in ids]); be = np.array([X[i]['bh_err_m'] for i in ids]); rh = np.array([X[i]['td']['rh'] for i in ids])
        print(f'  biais horizontal : |b_h| med {np.median(bh):.1f} ; |b_h - b_hat_h| med {np.median(be):.1f} ; corr(rh, |b_h|) = {np.corrcoef(rh, bh)[0,1]:.2f}')
        bz = np.array([X[i]['bmap_z_m'] for i in ids]); bzh = np.array([X[i]['bz_hat_m'] for i in ids])
        print(f'  biais vertical : rms(bz - bz_hat) a la fin = {np.sqrt(((bz-bzh)**2).mean()):.2f} m (rms bz {np.sqrt((bz**2).mean()):.1f})')
