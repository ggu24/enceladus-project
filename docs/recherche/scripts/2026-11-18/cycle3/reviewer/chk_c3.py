"""Reviewer c3 : recalcul independant (sans importer stats_k) des resultats NAV_* et TMIN*. python -I chk_c3.py"""
import json, sys, math
import numpy as np
S = '/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle3/'
def load(p):
    D = {}
    try:
        for l in open(p):
            l = l.strip()
            if l.startswith('{'): r = json.loads(l); D[r['i']] = r
    except FileNotFoundError: pass
    return D
def contact(r): td = r.get('td'); return bool(td and td['landed'] and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['fuel'] <= 274)
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
def cplo(k, n):
    from scipy.stats import beta
    return 0.0 if k == 0 else beta.ppf(0.10, k, n - k + 1)
def pr(name, D, ref=None):
    rs = [D[i] for i in sorted(D)]; n = len(rs)
    if not n: print(name, 'vide'); return
    k = sum(map(prim, rs)); ks = sum(map(site, rs))
    hm = min(r['hmin_cont_m'] for r in rs); fu = [r['fuel'] for r in rs]
    n12 = [r['nees12'][-1] for r in rs if r.get('nees12')]; n6 = [r['nees6'][-1] for r in rs if r.get('nees6')]
    rt = [r['td']['rh'] for r in rs]; rm = [r['rh_map_m'] for r in rs]
    vz = [r['td']['vz'] for r in rs]
    fb = [r['i'] for r in rs if r.get('fb38')]
    print('%s n=%d (%d..%d) prim %d CP90 %.3f site %d hmin_min %.2f fuel med %.2f max %.2f rh_map med %.1f max %.1f rh_vrai med %.1f max %.1f vz min %.3f NEES12 moy %.2f NEES6 moy %.2f filet %s' %
          (name, n, rs[0]['i'], rs[-1]['i'], k, cplo(k, n), ks, hm, np.median(fu), max(fu), np.median(rm), max(rm), np.median(rt), max(rt), min(vz), np.mean(n12) if n12 else np.nan, np.mean(n6) if n6 else np.nan, fb))
    for r in rs:
        if not prim(r): print('   ECHEC', r['i'], r.get('why'), 'rh_map', r['rh_map_m'], 'rh', r['td']['rh'], 'hmin', r['hmin_cont_m'], 'fb', r.get('fb38'))
    if 'tmin' in rs[0]:
        print('   tmin %.2f gap_plan_max %.2e gap_exec_max %.2e thr_exec_min %.4f n_exec_gap tot %d' % (rs[0]['tmin'], max(r['gap_plan_max'] for r in rs), max(r['gap_exec_max'] for r in rs), min(r['thr_exec_min'] for r in rs), sum(r['n_exec_gap'] for r in rs)))
    if ref:
        ids = sorted(set(D) & set(ref)); d = np.array([D[i]['fuel'] - ref[i]['fuel'] for i in ids if contact(D[i]) and contact(ref[i])])
        dh = np.array([D[i]['hmin_cont_m'] - ref[i]['hmin_cont_m'] for i in ids]); drt = np.array([D[i]['td']['rh'] - ref[i]['td']['rh'] for i in ids])
        disc = [(i, prim(ref[i]), prim(D[i])) for i in ids if prim(ref[i]) != prim(D[i])]
        if len(d) > 1:
            from scipy.stats import t as T
            q = T.ppf(0.95, len(d) - 1); se = d.std(ddof=1) / math.sqrt(len(d))
            print('   apparie vs ref (n=%d) dfuel moy %.3f IC90 [%.3f ; %.3f] ; dhmin moy %.2f min %.2f ; drh_vrai moy %.2f ; discordances %s' % (len(d), d.mean(), d.mean() - q * se, d.mean() + q * se, dh.mean(), dh.min(), drt.mean(), disc))
E = S + 'experimentateur/final/'; I = S + 'ingenieur/'
ref = load(E + 'NAV_iv.jsonl')
pr('iv ', ref)
for c in ('i', 'iii', 'ii'): pr(c.ljust(3), load(E + 'NAV_%s.jsonl' % c), ref)
for tm in ('0.2', '0.4', '0.6', '0.7'): pr('tmin' + tm, load(I + 'TMIN%s_L2_960_989.jsonl' % tm), ref)
