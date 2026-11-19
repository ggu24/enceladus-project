"""Experimentateur nuit 18 nov. 2026 cycle 1 -- stats pre-enregistrees (PREREG.txt). Definitions = stats3.py du 17.
python stats_k.py A.jsonl [K.jsonl]
 A = configuration finale 730..789 ; K = loi Klumpp (optionnel, appariee par graine).
Cumul confirmatoire L2 : FINAL_L2 (190..419) + C_L2 (440..499) du 17 (repo) + A."""
import json, sys, os, numpy as np
from scipy.stats import beta as B, binomtest, t as T

C = 0.90
R = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-17'
CUM = [R + '/cycle1/experimentateur/FINAL_L2.jsonl', R + '/cycle3/experimentateur/C_L2.jsonl']


def load(*ps):
    D, dup = {}, []
    for p in ps:
        if not os.path.exists(p): continue
        for l in open(p):
            l = l.strip()
            if not l: continue
            try: r = json.loads(l)
            except Exception: continue
            if r['i'] in D: dup.append(r['i'])
            D[r['i']] = r
    return D, dup


def exc(r): return 'exc' in r
def contact(r):
    if exc(r): return False
    td = r['td']; return bool(td['landed'] and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['fuel'] <= 274.0)
def crash(r):
    if exc(r): return True
    td = r['td']; return bool((not td['landed']) or r['hmin_cont_m'] <= 0 or abs(td['vz']) > 1.5 or td['vh'] > 0.5)
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
def cp_lo(k, n): return 0.0 if k == 0 else B.ppf(1 - C, k, n - k + 1)
def hb(n): return (1 - C) ** (1 / n) if n else float('nan')
def nu(r, j):
    for t in r.get('trace', []) or []:
        if not isinstance(t, dict) or 'j' not in t: continue   # [03:03, correctif d'execution] trace K (P63) sans noeuds j : nu non defini, ignore
        if t['j'] == j: return t['nu'] if t['nu'] is not None else 1.0
    return None


def contig(D, dup, a):
    ids = sorted(D)
    if not ids: return 'vide'
    b = ids[-1]; miss = sorted(set(range(a, b + 1)) - set(ids))
    return 'graines %d..%d n=%d, manquantes=%s, doublons=%s, hors plage=%s' % (ids[0], b, len(ids), miss, dup, [i for i in ids if i < a])


def summ(name, D):
    rs = [D[i] for i in sorted(D)]; n = len(rs)
    if n == 0: print('[%s] vide' % name); return 0, 0
    k = sum(prim(r) for r in rs); ks = sum(site(r) for r in rs); kc = sum(crash(r) for r in rs); ke = sum(exc(r) for r in rs)
    fu = np.array([r['fuel'] for r in rs if not exc(r)]); hm = np.array([r['hmin_cont_m'] for r in rs if not exc(r)])
    print('[%s] n=%d  critere principal %d/%d (CP inf 90%% = %.4f ; H&B = %.4f)  site vrai %d/%d  crash %d  exceptions %d' %
          (name, n, k, n, cp_lo(k, n), hb(n), ks, n, kc, ke))
    if len(fu):
        print('   ergols mediane %.3f moyenne %.3f p99 %.3f max %.3f kg (marge vs 274 : %.1f kg) ; h_min min %.2f q1%% %.2f m ; rh_map max %.1f m' %
              (np.median(fu), fu.mean(), np.percentile(fu, 99), fu.max(), 274 - fu.max(), hm.min(), np.percentile(hm, 1),
               max(r['rh_map_m'] for r in rs if not exc(r))))
        n36 = sum(1 for r in rs if (nu(r, 36) or 0) > 1e-3); n38 = sum(1 for r in rs if (nu(r, 38) or 0) > 1e-3)
        nfb = [r['i'] for r in rs if r.get('fb38')]
        print('   nu36>1e-3 : %d ; nu38>1e-3 : %d ; filet declenche %d %s ; echecs : %s' % (n36, n38, len(nfb), nfb if len(nfb) < 15 else '', [(r['i'], r.get('why'), r.get('exc')) for r in rs if not prim(r)]))
    return k, n


def paired(A, K):
    ids = sorted(set(A) & set(K)); n = len(ids)
    print('[apparie] paires terminees : %d %s' % (n, '(< 30 : PAS de conclusion, PREREG)' if n < 30 else ''))
    if n == 0: return
    a = [prim(A[i]) for i in ids]; k = [prim(K[i]) for i in ids]
    b01 = sum(1 for x, y in zip(a, k) if x and not y); b10 = sum(1 for x, y in zip(a, k) if y and not x)
    p = binomtest(b01, b01 + b10, 0.5).pvalue if b01 + b10 else 1.0
    print('   succes A %d/%d, K %d/%d ; discordantes A-seul %d, K-seul %d ; McNemar exact bilateral p = %.4g' % (sum(a), n, sum(k), n, b01, b10, p))
    print('   site vrai A %d/%d, K %d/%d' % (sum(site(A[i]) for i in ids), n, sum(site(K[i]) for i in ids), n))
    ic = [i for i in ids if contact(A[i]) and contact(K[i])]
    d = np.array([K[i]['fuel'] - A[i]['fuel'] for i in ic]); m = len(d)
    if m >= 2:
        se = d.std(ddof=1) / np.sqrt(m); q = T.ppf(0.95, m - 1)
        rng = np.random.default_rng(0); bs = np.array([rng.choice(d, m).mean() for _ in range(10000)])
        print('   ergols K-A (m=%d paires a contact) : moyenne %.3f kg, IC90 t [%.3f, %.3f], IC90 bootstrap [%.3f, %.3f], mediane %.3f, min %.3f, max %.3f' %
              (m, d.mean(), d.mean() - q * se, d.mean() + q * se, *np.percentile(bs, [5, 95]), np.median(d), d.min(), d.max()))


if __name__ == '__main__':
    A, dupA = load(sys.argv[1]); print('[contig A]', contig(A, dupA, 730))
    summ('A config finale 730..', A)
    Cm, dupC = load(*CUM); Cm.update(A); print('[contig cumul L2]', len(Cm), 'graines', 'doublons', dupC)
    summ('cumul confirmatoire L2 (190..419, 440..499, 730..)', Cm)
    if len(sys.argv) > 2:
        K, dupK = load(sys.argv[2]); print('[contig K]', contig(K, dupK, 730)); summ('K Klumpp', K); paired(A, K)
