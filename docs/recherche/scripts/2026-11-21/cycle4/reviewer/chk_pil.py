"""chk_pil.py -- Reviewer, 21 nov. 2026, cycle 4. Recalcul independant du pilote nurel (definitions de chk_conf.py, reecrites ici).
Critere du pilote (Reviewer, REGLES_SUITE_ET_PREVISIONS.md par. 2.4) : bras N >= 59/60 au critere principal ET <= 1 filet en strate D (delta >= 0,5 %).
Usage : python3 -I chk_pil.py <dossier jsonl> <DELTAS_PIL.csv>"""
import json, sys, csv, math
import numpy as np
from scipy import stats
W, T = sys.argv[1], sys.argv[2]
DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(T))}
def load(f):
    D, dup = {}, 0
    try:
        for l in open(f):
            try: r = json.loads(l)
            except ValueError: continue
            if r['i'] in D: dup += 1; continue
            D[r['i']] = r
    except FileNotFoundError: pass
    return D, dup
def exc(r): return 'exc' in r or r.get('td') is None
def hmin(r): return float('-inf') if r.get('hmin_cont_m') is None else r['hmin_cont_m']
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and hmin(r) > 10 and r.get('rh_map_m', 1e9) < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and hmin(r) > 10
def net(r): return bool(r.get('fb38'))
def cp(s, n): return 0.0 if s == 0 else float(stats.beta.ppf(0.10, s, n - s + 1))
N, dn = load(W + '/PIL_N.jsonl'); Z, dz = load(W + '/PIL_0.jsonl')
exp = set(range(2800, 2860))
for nm, D, dup in (('N (nurel=1e-3)', N, dn), ("0 (A'')", Z, dz)):
    ks = sorted(D); rs = [D[k] for k in ks]; n = len(rs)
    print('== bras %s : n=%d, doublons %d, manquantes %s, hors plage %s' % (nm, n, dup, sorted(exp - set(ks))[:10], sorted(set(ks) - exp)[:5]))
    if not n: continue
    kp = sum(map(prim, rs)); h = np.array([hmin(r) for r in rs])
    nD = sum(1 for r in rs if net(r) and DT[r['i']] >= 0.005)
    print('  principal %d/%d (CP90u %.1f %%) ; site %d ; filets %d (dont strate D %d, D compte %d) ; hmin min %.2f, 1er centile %.2f ; nurel declenche %d' % (
        kp, n, 100 * cp(kp, n), sum(map(site, rs)), sum(map(net, rs)), nD, sum(DT[r['i']] >= 0.005 for r in rs), h.min(), np.percentile(h[np.isfinite(h)], 1),
        sum(1 for r in rs if (r.get('nurel') or {}).get('rel'))))
    for r in rs:
        if not prim(r) or net(r): print('   %d delta %+.4f prim %s filet %s hmin %.1f td %s' % (r['i'], DT[r['i']], prim(r), net(r), hmin(r), r.get('td')))
    if nm.startswith('N'):
        ok = kp >= 59 and nD <= 1 and n == 60
        print('  VERDICT PILOTE (>=59/60 ET <=1 filet en D, n=60) : %s' % ('PASSE' if ok else ('ECHOUE' if n == 60 else 'n incomplet')))
c = sorted(set(N) & set(Z))
if c:
    b = sum(prim(N[k]) and not prim(Z[k]) for k in c); cc_ = sum(prim(Z[k]) and not prim(N[k]) for k in c)
    p = 1.0 if b + cc_ == 0 else sum(math.comb(b + cc_, j) for j in range(b, b + cc_ + 1)) / 2 ** (b + cc_)
    fs = sum(net(Z[k]) and not net(N[k]) for k in c); fc = sum(net(N[k]) and not net(Z[k]) for k in c)
    print('== paires %d : N seul %d, A\'\' seul %d, McNemar exact unil. p = %.3g ; filets supprimes %d, crees %d' % (len(c), b, cc_, p, fs, fc))
    k2 = [k for k in c if contact(N[k]) and contact(Z[k])]
    d = np.array([N[k]['fuel'] - Z[k]['fuel'] for k in k2]); dh = np.array([hmin(N[k]) - hmin(Z[k]) for k in k2])
    if len(d) > 1:
        hw = stats.t.ppf(0.95, len(d) - 1) * d.std(ddof=1) / math.sqrt(len(d))
        print('  ergols N - 0 (contact des deux, n=%d) : %+.3f [%+.3f ; %+.3f] kg ; hmin N - 0 moy %+.2f m, min %+.2f m' % (len(d), d.mean(), d.mean() - hw, d.mean() + hw, dh.mean(), dh.min()))
