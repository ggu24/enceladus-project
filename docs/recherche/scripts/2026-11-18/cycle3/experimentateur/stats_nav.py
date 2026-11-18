"""Experimentateur 18 nov. 2026 cycle 3 -- stats PLAN.txt (sensibilite navigation). Definitions de stats_k.py (importees).
python stats_nav.py   (lit final/NAV_{iv,i,iii,ii}.jsonl et le controle CHK960_orig.jsonl)"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stats_k import load, prim, site, crash, contact, exc, cp_lo, nu
from scipy.stats import binomtest, t as T

F = os.path.dirname(os.path.abspath(__file__)) + '/final/'
CAS = [('iv', 'reference 40/60'), ('i', 'optimiste verite 80/120'), ('iii', 'pessimiste EKF 80/120'), ('ii', 'TRN vrais x2')]


def chk():
    a, _ = load(F + 'CHK960_orig.jsonl'); b, _ = load(F + 'NAV_iv.jsonl')
    if 960 not in a or 960 not in b: print('[controle 960] incomplet'); return
    ra, rb = dict(a[960]), dict(b[960])
    for k in ('cpu', 't_replan_med_s'): ra.pop(k, None); rb.pop(k, None)
    diff = [k for k in set(ra) | set(rb) if ra.get(k) != rb.get(k)]
    print('[controle 960 mc_final.py vs mc_final_trnx.py trnx=1] champs compares %d, differents : %s' % (len(set(ra) | set(rb)), diff or 'AUCUN'))


def summ(c, name, D):
    rs = [D[i] for i in sorted(D)]; n = len(rs)
    if not n: print('[%s] vide' % c); return
    ok = [r for r in rs if not exc(r)]
    k = sum(prim(r) for r in rs); ks = sum(site(r) for r in rs); kc = sum(crash(r) for r in rs)
    hm = [r['hmin_cont_m'] for r in ok]; rm = [r['rh_map_m'] for r in ok]; rt = [r['td']['rh'] for r in ok]
    fu = [r['fuel'] for r in ok]
    n12 = [r['nees12'][-1] for r in ok if r.get('nees12')]; n6 = [r['nees6'][-1] for r in ok if r.get('nees6')]
    bhe = [r['bh_err_m'] for r in ok if 'bh_err_m' in r]; ge = [r['gate_err_m'] for r in ok]; ngr = [r['nav_gate']['r_m'] for r in ok if r.get('nav_gate')]
    fb = [r['i'] for r in rs if r.get('fb38')]
    print('[%s %s] n=%d graines %d..%d ; principal %d/%d (CP inf 90%% %.3f) ; site vrai %d/%d ; crash %d ; exceptions %d' %
          (c, name, n, rs[0]['i'], rs[-1]['i'], k, n, cp_lo(k, n), ks, n, kc, n - len(ok)))
    print('   h_min min %.2f m ; rh_map med %.1f max %.1f m ; rh vrai med %.1f max %.1f m ; NEES12 porte moy %.1f (med %.1f) ; NEES6 porte moy %.1f (med %.1f)' %
          (min(hm), np.median(rm), max(rm), np.median(rt), max(rt), np.mean(n12), np.median(n12), np.mean(n6), np.median(n6)))
    print('   err. nav porte med %.1f max %.1f m ; err. biais horiz. estime med %.1f m ; ergols med %.3f max %.3f kg ; filet %d %s' %
          (np.median(ngr), max(ngr), np.median(bhe), np.median(fu), max(fu), len(fb), fb))
    for r in rs:
        if not prim(r):
            tr = [(t['j'], round(t['nu'], 4) if t.get('nu') is not None else None) for t in r.get('trace', []) if isinstance(t, dict) and t.get('j', 0) >= 32]
            print('   ECHEC %d : why=%s exc=%s td=%s hmin=%.2f rh_map=%.1f bmap_h=%.1f bmap_z=%.1f nav_gate=%s fb38=%s nu(j>=32)=%s' %
                  (r['i'], r.get('why'), r.get('exc'), {k_: r['td'].get(k_) for k_ in ('landed', 'vz', 'vh', 'rh', 'h_desc')} if 'td' in r else None,
                   r.get('hmin_cont_m', np.nan), r.get('rh_map_m', np.nan), r.get('bmap_h_m', np.nan), r.get('bmap_z_m', np.nan), r.get('nav_gate'), r.get('fb38'), tr))


def paired(c, A, K):
    ids = sorted(set(A) & set(K)); n = len(ids)
    a = [prim(A[i]) for i in ids]; k = [prim(K[i]) for i in ids]
    b01 = sum(x and not y for x, y in zip(a, k)); b10 = sum(y and not x for x, y in zip(a, k))
    p = binomtest(b01, b01 + b10, 0.5).pvalue if b01 + b10 else 1.0
    sa = sum(site(A[i]) for i in ids); sk = sum(site(K[i]) for i in ids)
    ic = [i for i in ids if contact(A[i]) and contact(K[i])]
    d = np.array([K[i]['fuel'] - A[i]['fuel'] for i in ic]); m = len(d)
    dr = np.array([K[i]['rh_map_m'] - A[i]['rh_map_m'] for i in ic]); dh = np.array([K[i]['hmin_cont_m'] - A[i]['hmin_cont_m'] for i in ic])
    s = '[apparie %s - iv] paires %d ; principal iv %d / %s %d ; discordantes iv-seul %d, %s-seul %d, McNemar exact p=%.3g ; site vrai iv %d / %s %d' % (c, n, sum(a), c, sum(k), b01, c, b10, p, sa, c, sk)
    print(s)
    if m >= 2:
        q = T.ppf(0.95, m - 1)
        for lab, x in (('ergols kg', d), ('rh_map m', dr), ('h_min m', dh)):
            se = x.std(ddof=1) / np.sqrt(m)
            print('   %s (cas - iv, m=%d) : moyenne %.3f IC90 t [%.3f, %.3f] ; mediane %.3f ; min %.3f max %.3f' % (lab, m, x.mean(), x.mean() - q * se, x.mean() + q * se, np.median(x), x.min(), x.max()))


if __name__ == '__main__':
    chk()
    Ds = {}
    for c, name in CAS:
        D, dup = load(F + 'NAV_%s.jsonl' % c)
        if dup: print('[%s] DOUBLONS %s' % (c, dup))
        Ds[c] = D; summ(c, name, D)
    for c, _ in CAS[1:]:
        if Ds[c]: paired(c, Ds['iv'], Ds[c])
