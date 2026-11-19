"""Experimentateur 19 nov. 2026 cycle 1 -- stats PLAN.txt (voie verticale, Q68). Definitions de stats_k.py du 17 (importees, inchangees).
python stats_vert.py   (lit final/VERT_*.jsonl et le controle final/CHK1000_orig.jsonl)"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stats_k import load, prim, site, crash, contact, exc, cp_lo
from scipy.stats import binomtest, t as T

F = os.path.dirname(os.path.abspath(__file__)) + '/final/'
CAS = [('iv', 'reference'), ('vii', 'delta=0.02'), ('v', 'altimetre 1.01h+5m'), ('vi', 'perte altimetre <2 km'),
       ('vii3', 'delta=0.03'), ('viii', 'aberrant +10 sigma noeud 38')]


def chk():
    a, _ = load(F + 'CHK1000_orig.jsonl'); b, _ = load(F + 'VERT_iv.jsonl')
    if 1000 not in a or 1000 not in b: print('[controle 1000] incomplet'); return
    ra, rb = dict(a[1000]), dict(b[1000])
    for k in ('cpu', 't_replan_med_s'): ra.pop(k, None); rb.pop(k, None)
    diff = [k for k in set(ra) | set(rb) if ra.get(k) != rb.get(k)]
    print('[controle 1000 mc_final.py vs mc_final_vert.py (defaut)] champs compares %d, differents : %s' % (len(set(ra) | set(rb)), diff or 'AUCUN'))


def q(x): return 'med %.2f min %.2f max %.2f' % (np.median(x), np.min(x), np.max(x)) if len(x) else 'n/a'


def summ(c, name, D):
    rs = [D[i] for i in sorted(D)]; n = len(rs)
    if not n: print('[%s] vide' % c); return
    ok = [r for r in rs if not exc(r)]
    k = sum(prim(r) for r in rs); ks = sum(site(r) for r in rs); kc = sum(crash(r) for r in rs)
    hm = [r['hmin_cont_m'] for r in ok]; vz = [r['td']['vz'] for r in ok if r['td']['landed']]
    ez = [r['gate_ez_m'] for r in ok]; evz = [r['gate_evz'] for r in ok]
    rm = [r['rh_map_m'] for r in ok]; rt = [r['td']['rh'] for r in ok if r['td']['landed']]
    fu = [r['fuel'] for r in ok]; nm = [r['nu_max'] for r in ok]
    n12 = [r['nees12'][-1] for r in ok if r.get('nees12')]; n6 = [r['nees6'][-1] for r in ok if r.get('nees6')]
    sz = [r['trace'][-1].get('sz_m') for r in ok if r.get('trace')]
    fb = [r['i'] for r in rs if r.get('fb38')]
    print('[%s %s] n=%d graines %d..%d ; principal %d/%d (CP inf 90%% %.3f) ; SITE VRAI %d/%d (CP inf 90%% %.3f) ; crash %d ; exceptions %d' %
          (c, name, n, rs[0]['i'], rs[-1]['i'], k, n, cp_lo(k, n), ks, n, cp_lo(ks, n), kc, n - len(ok)))
    print('   h_min m : %s ; vz contact m/s : %s' % (q(hm), q(vz)))
    print('   e_z porte (estime-vrai) m : %s ; e_vz m/s : %s ; sigma_z dernier noeud replanifie m : %s' % (q(ez), q(evz), q([s for s in sz if s is not None])))
    print('   NEES12 porte moy %.1f med %.1f ; NEES6 porte moy %.1f med %.1f ; rh_map %s ; rh vrai %s' % (np.mean(n12), np.median(n12), np.mean(n6), np.median(n6), q(rm), q(rt)))
    print('   ergols kg %s ; nu_max med %.2e max %.2e ; filet fb38 %d %s' % (q(fu), np.median(nm), np.max(nm), len(fb), fb))
    for r in rs:
        if not prim(r) or not site(r):
            print('   ECHEC(%s) %d : why=%s exc=%s td=%s hmin=%.2f rh_map=%.1f ez=%s fb38=%s' %
                  ('principal' if not prim(r) else 'site vrai', r['i'], r.get('why'), r.get('exc'),
                   {k_: r['td'].get(k_) for k_ in ('landed', 'vz', 'vh', 'rh')} if 'td' in r else None,
                   r.get('hmin_cont_m', np.nan), r.get('rh_map_m', np.nan), r.get('gate_ez_m'), r.get('fb38')))


def paired(c, A, K):
    ids = sorted(set(A) & set(K)); n = len(ids)
    if not n: return
    for lab, f in (('principal', prim), ('site vrai', site)):
        a = [f(A[i]) for i in ids]; k = [f(K[i]) for i in ids]
        b01 = sum(x and not y for x, y in zip(a, k)); b10 = sum(y and not x for x, y in zip(a, k))
        p = binomtest(b01, b01 + b10, 0.5).pvalue if b01 + b10 else 1.0
        print('[apparie %s - iv, %s] paires %d ; iv %d / %s %d ; discordantes iv-seul %d, %s-seul %d, McNemar exact p=%.3g' % (c, lab, n, sum(a), c, sum(k), b01, c, b10, p))
    ic = [i for i in ids if contact(A[i]) and contact(K[i])]; m = len(ic)
    if m < 2: return
    qq = T.ppf(0.95, m - 1)
    for lab, g in (('ergols kg', lambda r: r['fuel']), ('h_min m', lambda r: r['hmin_cont_m']), ('e_z porte m', lambda r: r['gate_ez_m']),
                   ('e_vz porte m/s', lambda r: r['gate_evz']), ('vz contact m/s', lambda r: r['td']['vz']), ('rh vrai m', lambda r: r['td']['rh']),
                   ('t_term s', lambda r: r['td']['t_term'])):
        x = np.array([g(K[i]) - g(A[i]) for i in ic]); se = x.std(ddof=1) / np.sqrt(m)
        print('   %s (cas - iv, m=%d) : moyenne %.3f IC90 t [%.3f, %.3f] ; mediane %.3f ; min %.3f max %.3f' % (lab, m, x.mean(), x.mean() - qq * se, x.mean() + qq * se, np.median(x), x.min(), x.max()))


if __name__ == '__main__':
    chk()
    Ds = {}
    for c, name in CAS:
        D, dup = load(F + 'VERT_%s.jsonl' % c)
        if dup: print('[%s] DOUBLONS %s' % (c, dup))
        Ds[c] = D; summ(c, name, D)
    for c, _ in CAS[1:]:
        if Ds[c]: paired(c, Ds['iv'], Ds[c])
