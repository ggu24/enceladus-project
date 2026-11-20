"""Reviewer 20 nov. 2026 c1 : recalcul INDEPENDANT (aucun import des scripts des agents). Definitions = chk2_lib du 19 (reecrites) :
contact = pose ET |vz|<=1,5 ET vh<=0,5 ET ergols<=274 ; principal = contact ET hmin_cont_m>10 ET rh_map_m<100 ; site vrai = contact ET td.rh<100 ET h_min>10 ;
crash = exc OU non pose OU h_min<=0 OU |vz|>1,5 OU vh>0,5. CP UNILATERALE 90 %. Paires : graines communes seulement.
Usage : python3 -I chk_c1.py"""
import json, os, math, sys
import numpy as np
from scipy import stats
S = '/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle1'
Y = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-19/cycle3'
F = dict(P1=Y + '/ingenieur/work/A2P_P1.jsonl', P2=Y + '/ingenieur/work/A2P_P2.jsonl', P3=Y + '/ingenieur/work/A2P_P3.jsonl', P4=Y + '/ingenieur/work/A2P_P4.jsonl',
         R0=Y + '/experimentateur/vert/ENV_R0.jsonl', M10=Y + '/experimentateur/vert/ENV_M10.jsonl',
         Q1=S + '/ingenieur/work/Q1.jsonl', E1=S + '/experimentateur/work/E1.jsonl', E2=S + '/experimentateur/work/E2.jsonl',
         E3=S + '/experimentateur/work/E3.jsonl', E4=S + '/experimentateur/work/E4.jsonl', Q2=S + '/ingenieur/work/Q2.jsonl',
         C2_P08=S + '/ingenieur/work2/C2_P08.jsonl', A2_P08=S + '/ingenieur/work2/A2_P08.jsonl', C2_P00=S + '/ingenieur/work2/C2_P00.jsonl', A2_P00=S + '/ingenieur/work2/A2_P00.jsonl')
def load(p):
    D = {}
    if os.path.exists(p):
        for l in open(p):
            try: r = json.loads(l)
            except Exception: continue
            D[r['i']] = r
    return D
exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
def crash(r): return exc(r) or (not r['td']['landed']) or r['hmin_cont_m'] <= 0 or abs(r['td']['vz']) > 1.5 or r['td']['vh'] > 0.5
cp = lambda k, n: 0.0 if k == 0 else stats.beta.ppf(0.10, k, n - k + 1)
def tci(d):
    d = np.asarray(d, float); n = len(d)
    if n < 2: return 'n<2'
    m = d.mean(); h = stats.t.ppf(0.95, n - 1) * d.std(ddof=1) / math.sqrt(n); return '%+.2f [%+.2f ; %+.2f] (n=%d)' % (m, m - h, m + h, n)
def summ(nm, D):
    rs = [D[k] for k in sorted(D)]; n = len(rs)
    if not n: print(nm, 'vide'); return
    kp = sum(map(prim, rs)); h = [r['hmin_cont_m'] for r in rs if not exc(r)]
    print('%-4s n=%2d [%s-%s] principal %d/%d (CP90u %.1f %%) site %d crash %d filet %d h_min min %.1f med %.1f <20m %d ergols med %.2f' % (
        nm, n, rs[0]['i'], rs[-1]['i'], kp, n, 100 * cp(kp, n), sum(map(site, rs)), sum(map(crash, rs)), sum(1 for r in rs if r.get('fb38')),
        min(h), np.median(h), sum(x < 20 for x in h), np.median([r['fuel'] for r in rs if not exc(r)])))
    fl = [(r['i'], round(r.get('hmin_cont_m', -1), 1), r.get('why')) for r in rs if not prim(r)]
    if fl: print('      echecs :', fl)
    dh = [r['dh_final'] for r in rs if r.get('dh_final') is not None]
    if dh: print('      dh_final med %.4f min %.4f max %.4f ; gd n_bad>0 : %d ; tov %s' % (np.median(dh), min(dh), max(dh),
        sum(1 for r in rs if r.get('gd', {}).get('n_bad', 0) > 0), [ (r['i'], r['tov']) for r in rs if r.get('tov') and (r['tov'].get('nb', 0) or r['tov'].get('nt', 0))][:5]))
def pair(a, b, A, B):
    c = sorted(set(A) & set(B))
    if not c: return
    pa = [prim(A[k]) for k in c]; pb = [prim(B[k]) for k in c]
    n10 = sum(x and not y for x, y in zip(pa, pb)); n01 = sum(y and not x for x, y in zip(pa, pb))
    p = 1.0 if n10 + n01 == 0 else min(1, 2 * stats.binom.cdf(min(n10, n01), n10 + n01, 0.5))
    cc = [k for k in c if not exc(A[k]) and not exc(B[k])]
    print('  %s-%s : %d paires ; principal %s seul %d, %s seul %d (McNemar bil. p=%.2f) ; h_min %s ; ergols %s' % (a, b, len(c), a, n10, b, n01, p,
          tci([A[k]['hmin_cont_m'] - B[k]['hmin_cont_m'] for k in cc]), tci([A[k]['fuel'] - B[k]['fuel'] for k in cc])))
C3='/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle3'
G = {'S4': {k:v for k,v in load(C3+'/ingenieur/work/ref_S4.jsonl').items()}, 'TSITE': load(C3+'/experimentateur/ts/TSITE.jsonl'), 'STRESS': load('/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle3/experimentateur/fus/STRESS.jsonl'),
     'B4': load(C3+'/ingenieur/work/B4.jsonl'), 'B1': load(C3+'/ingenieur/work/B1.jsonl'), 'B2': load(C3+'/ingenieur/work/B2.jsonl'),
     'S1r': load(C3+'/ingenieur/work/ref_S1.jsonl'), 'S2r': load(C3+'/ingenieur/work/ref_S2.jsonl')}
for k in G: summ(k, G[k])
for a,b in [('B4','S4'),('B1','S1r'),('B2','S2r')]: pair(a,b,G[a],G[b])
S4f = load('/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/experimentateur/work/S4.jsonl'); pair('TSITE','S4',G['TSITE'],S4f)
