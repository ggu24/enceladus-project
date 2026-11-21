"""[Experimentateur cycle 2, 21 nov.] Caracteristiques filet / non-filet d'un jsonl MC (A'' ou A), + biais vrai d'accelerometre
REJOUE depuis le flux rn (mc_final_vert2.py l. 263, 279, 283-284 : rn = default_rng(7000000 + 1000*seed + i), e0 = sqrt(diag P0) * N(0,1)^9, b = e0[6:9]).
Aucun tirage MC. Usage : python feat_filet.py <jsonl> <sb m/s^2> [seed=1] [label]
Sortie : tableau Mann-Whitney (AUC, p) trie, sur stdout ; CSV des caracteristiques dans le dossier courant (feat_<label>.csv)."""
import sys, json, csv, numpy as np
from scipy.stats import mannwhitneyu
fn = sys.argv[1]; SB = float(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1; lab = sys.argv[4] if len(sys.argv) > 4 else 'x'
SER0, SEV0 = 491.1, 0.2291
UH = np.array([0.0, 0.0, -1.0])   # [SUPPOSE] site au pole Sud exact : e3 = (0,0,-1) (descent.site_frame) ; b est exprime dans le repere synodique (Ci @ b / L)
G = 9.80665e-6
rows = []
for l in open(fn):
    d = json.loads(l); i = d['i']; f = {}
    f['i'] = i; f['filet'] = int(d.get('fb38') is not None); f['ok'] = int(d['ok'])
    f['delta'] = d['vert']['dthr'] if d.get('vert') else 0.0; f['absdelta'] = abs(f['delta'])
    rn = np.random.default_rng(7000000 + 1000 * seed + i); z = rn.standard_normal(9)
    e0 = np.r_[SER0 * z[:3], SEV0 * z[3:6], SB * z[6:9]]; b = e0[6:9]
    f['b_ug'] = np.linalg.norm(b) / G; f['bz_ug'] = float(UH @ b) / G; f['babsz_ug'] = abs(f['bz_ug'])
    f['bh_ug'] = np.linalg.norm(b - UH * (UH @ b)) / G
    f['e0z_m'] = float(UH @ e0[:3]); f['e0vz'] = float(UH @ e0[3:6])
    for k in ('gate_err_m', 'gate_err_v', 'fuel', 'fuel_brk', 'hmin_cont_m', 'd0_r_m', 'd0_v_ms', 'e_ign_r_m', 'e_ign_v', 'it0', 'fuel_plan0', 'n_rti_fail', 'n_rti',
              'nu_max', 'innov_max', 'n_fallback', 'bmap_h_m', 'bmap_z_m', 'bz_hat_m', 'bh_hat_m', 'bh_err_m', 'n_scvx_replan', 'thr_exe_min', 'thr_exe_max',
              'gap_sub_max', 'gap_it1_max', 'gap_exe_max', 'dh_final'):
        if k in d and d[k] is not None: f[k] = float(d[k])
    if 'dh_final' in f: f['dh_err_final'] = f['dh_final'] - f['delta']
    if d.get('dh_all'):
        da = np.array(d['dh_all']); f['dh_err_max'] = float(np.max(np.abs(da - f['delta']))); f['dh_err_mid'] = float(da[len(da) // 2] - f['delta'])
        f['dh0_first'] = float(da[0]); f['dh_first_err'] = float(da[0] - f['delta'])
    if d.get('dh_plan'):
        for p in d['dh_plan']:
            f[f'dhp_err_{p[0]}'] = p[1] - f['delta']
        f['dhp_bound38'] = d['dh_plan'][-1][2]
    if d.get('nees6'): f['nees6_max'] = max(d['nees6']); f['nees6_med'] = float(np.median(d['nees6']))
    if d.get('nees9'): f['nees9_max'] = max(d['nees9'])
    if d.get('nav_gate'):
        for k, v in d['nav_gate'].items(): f['navg_' + k] = v
    if d.get('tov'): f['tov_rb'] = d['tov']['rb']; f['tov_rt'] = d['tov']['rt']; f['tov_nb'] = d['tov']['nb']
    if d.get('gd'): f['gd_bad'] = d['gd']['n_bad']
    if d.get('gplan'): f['gplan_max'] = max(g['g'] for g in d['gplan'])
    if d.get('thr_term'): f['thr_term_max'] = d['thr_term']['max']
    for t in d.get('trace', []):
        j = t['j']
        f[f'h_{j}'] = t['h_m']; f[f'nu_{j}'] = t['nu'] if t['nu'] is not None else np.nan; f[f'inn_{j}'] = t['innov']
        f[f'er_{j}'] = t['err_r_m']; f[f'ev_{j}'] = t['err_v']; f[f'ez_{j}'] = t['ez_m']; f[f'evz_{j}'] = t['evz']
    if d.get('btrace'):
        bt = {x['j']: x for x in d['btrace']}
        f['bmz_hat38'] = bt[max(bt)]['bz_hat']; f['bmz_err'] = f['bmz_hat38'] - d['bmap_z_m']
    rows.append(f)
keys = sorted(set().union(*[r.keys() for r in rows]) - {'i', 'filet', 'ok'})
with open(f'feat_{lab}.csv', 'w') as fo:
    w = csv.DictWriter(fo, ['i', 'filet', 'ok'] + keys); w.writeheader(); [w.writerow(r) for r in rows]
y = np.array([r['filet'] for r in rows]); print(f'{fn}: n={len(rows)} filets={y.sum()} : {[r["i"] for r in rows if r["filet"]]}')
res = []
for k in keys:
    v = np.array([r.get(k, np.nan) for r in rows], float); m = ~np.isnan(v)
    a, c = v[m & (y == 1)], v[m & (y == 0)]
    if len(a) < 3 or len(c) < 3 or np.ptp(v[m]) == 0: continue
    U, p = mannwhitneyu(a, c, alternative='two-sided'); res.append((p, U / (len(a) * len(c)), k, np.median(a), np.min(a), np.max(a), np.median(c), np.percentile(c, 5), np.percentile(c, 95)))
res.sort()
print(f'{"var":>16} {"AUC":>5} {"p":>8} | {"med F":>9} {"min F":>9} {"max F":>9} | {"med N":>9} {"p5 N":>9} {"p95 N":>9}')
for p, auc, k, *q in res[:int(sys.argv[5]) if len(sys.argv) > 5 else 45]:
    print(f'{k:>16} {auc:5.2f} {p:8.1e} | ' + ' '.join(f'{x:9.4g}' for x in q))
