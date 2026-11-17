"""python stats.py A.jsonl [B.jsonl ...] : stats du MC confirmatoire pre-enregistre (PREREG.txt, cycle 1 du 17 nov.).
Critere principal : contact existant ET h_min > 10 m ET rh_map < 100 m. Clopper-Pearson unilaterale 90 %, Hanson & Beard."""
import json, sys, numpy as np
from scipy.stats import beta as B

C = 0.90


def load(p):
    D = {}
    for l in open(p):
        l = l.strip()
        if l: r = json.loads(l); D[r['i']] = r
    return D


def contact(r):
    td = r['td']; return bool(td['landed'] and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['fuel'] <= 274.0)


def crash(r):
    td = r['td']; return bool((not td['landed']) or r['hmin_cont_m'] <= 0 or abs(td['vz']) > 1.5 or td['vh'] > 0.5)


def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['hmin_cont_m'] > 10 and r['td']['rh'] < 100


def cp_lo(k, n): return 0.0 if k == 0 else B.ppf(1 - C, k, n - k + 1)      # borne inf unilaterale 90 %
def cp_hi(k, n): return 1.0 if k == n else B.ppf(C, k + 1, n - k)          # borne sup unilaterale 90 %
def hb(n): return (1 - C) ** (1 / n)                                       # Hanson & Beard, zero echec


def nu(r, j):
    for t in r.get('trace', []):
        if t['j'] == j: return t['nu'] if t['nu'] is not None else 1.0
    return None


def summary(p):
    D = load(p); ids = sorted(D); n = len(ids)
    if n == 0: return f'== {p} : vide'
    R = [D[i] for i in ids]; o = []
    k = sum(prim(r) for r in R); ks = sum(site(r) for r in R); kc = sum(crash(r) for r in R)
    kh = sum(r['hmin_cont_m'] < 10 for r in R)
    o.append(f'== {p} (orb {R[0].get("orb")}) graines {ids[0]}..{ids[-1]} n={n} ebias={R[0].get("ebias",0)} fb38 cle={"fb38" in R[0]}')
    o.append(f'  PRINCIPAL (contact & h_min>10 & rh_map<100) : {k}/{n} = {100*k/n:.2f} % | CP inf 90 % {100*cp_lo(k,n):.2f} %'
             + (f' | Hanson&Beard R >= {100*hb(n):.2f} % (C=90 %)' if k == n else f' | echecs {[r["i"] for r in R if not prim(r)]}'))
    o.append(f'  site vrai (rh<100) : {ks}/{n} = {100*ks/n:.2f} % | CP inf 90 % {100*cp_lo(ks,n):.2f} % | hors site {[r["i"] for r in R if not site(r)]}')
    o.append(f'  crashs : {kc}/{n} | CP sup 90 % {100*cp_hi(kc,n):.2f} % {[r["i"] for r in R if crash(r)]}')
    h = np.array([r['hmin_cont_m'] for r in R])
    o.append(f'  h_min < 10 m : {kh}/{n} | CP sup 90 % {100*cp_hi(kh,n):.2f} % | h_min min {h.min():.2f} m, q1 % {np.percentile(h,1):.2f} m, med {np.median(h):.1f} m')
    n36 = [r['i'] for r in R if (nu(r, 36) or 0) > 1e-3]; n38 = [r['i'] for r in R if (nu(r, 38) or 0) > 1e-3]
    o.append(f'  nu_36>1e-3 : {len(n36)} {n36} | nu_38>1e-3 : {len(n38)} {n38}')
    fb = [r['i'] for r in R if r.get('fb38')]
    o.append(f'  filet fb38 declenche : {len(fb)} {fb} -> issues principal {[prim(D[i]) for i in fb]}')
    f = np.array([r['fuel'] for r in R])
    o.append(f'  ergols med {np.median(f):.2f} / p99 {np.percentile(f,99):.2f} / max {f.max():.2f} kg | marge (274 - max) {274-f.max():.2f} kg')
    rm = np.array([r['rh_map_m'] for r in R]); rv = np.array([r['td']['rh'] for r in R])
    o.append(f'  rh_map med/p99/max {np.median(rm):.1f}/{np.percentile(rm,99):.1f}/{rm.max():.1f} m | rh vrai {np.median(rv):.1f}/{np.percentile(rv,99):.1f}/{rv.max():.1f} m')
    for key, dim in (('nees12', 12), ('nees9', 9), ('nees6', 6)):
        A = [r[key] for r in R if r.get(key)]
        if A:
            L = min(len(a) for a in A); M = np.array([a[:L] for a in A])
            o.append(f'  {key} (dim {dim}) moyen : debut {M[:,0].mean():.2f}, milieu {M[:,L//2].mean():.2f}, porte (dernier) {M[:,-1].mean():.2f} ; max moyen par noeud {M.mean(0).max():.2f}')
    cpu = [r.get('cpu', np.nan) for r in R]
    o.append(f'  cpu/tirage med {np.nanmedian(cpu):.1f} s')
    return '\n'.join(o)


if __name__ == '__main__':
    for p in sys.argv[1:]: print(summary(p))
