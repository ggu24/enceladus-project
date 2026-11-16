"""python prereg.py BS.jsonl[,BS2...] V1.jsonl[,V12...] : critere pre-enregistre cycle 3 (PREREG.txt).
(i) ok ET hmin>10 (site vrai) / okmap ET hmin>10 (repere carte) : Wilson 95 % + Hanson&Beard (borne inf. CP unilaterale, confiance 90 %)
(ii) CP unilateral 90 % borne sup sur P(hmin<10) ; (iii) nu_36>1e-3 apparie McNemar exact ; ergols ; crashs. Reviewer cycle 3."""
import json, sys, numpy as np
from scipy.stats import binomtest, beta as B_
def load(ps):
    D = {}
    for p in ps.split(','):
        for l in open(p):
            r = json.loads(l); D[r['i']] = r
    return D
def wilson(k, n, z=1.96):
    p = k/n; d = 1+z*z/n; c = (p+z*z/(2*n))/d; h = z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return f'[{100*(c-h):.1f} ; {100*(c+h):.1f}]'
def hb(k, n, conf=.90): return 0.0 if k == 0 else B_.ppf(1-conf, k, n-k+1)       # fiabilite demontree (borne inf.)
def cpup(k, n, conf=.90): return 1.0 if k == n else B_.ppf(conf, k+1, n-k)        # borne sup unilaterale
def okmap(r):
    td = r['td']; return bool(td['landed'] and r['hmin_cont_m'] > 0 and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['rh_map_m'] < 100 and r['fuel'] <= 274.0)
okT = lambda r: r['ok'] and r['hmin_cont_m'] > 10
okM = lambda r: okmap(r) and r['hmin_cont_m'] > 10
def nu36(r):
    for t in r.get('trace', []):
        if t['j'] == 36: return (t['nu'] if t['nu'] is not None else 1) > 1e-3
    return False
crash = lambda r: (not r['td']['landed']) or r['hmin_cont_m'] <= 0
def mc(b, c): return binomtest(min(b, c), b+c, .5).pvalue if b+c else 1.0
S, V = load(sys.argv[1]), load(sys.argv[2])
ids = sorted(set(S) & set(V)); print(f'ids apparies : {len(ids)} ({ids[0] if ids else None}..{ids[-1] if ids else None}) ; BS seul {len(S)} ; V1 seul {len(V)}')
for nm, D in (('V1+beta*', S), ('V1', V)):
    n = len(ids); R = [D[i] for i in ids]
    kT = sum(map(okT, R)); kM = sum(map(okM, R)); kl = sum(r['hmin_cont_m'] < 10 for r in R); h = [r['hmin_cont_m'] for r in R]; f = [r['fuel'] for r in R]
    print(f'== {nm} n={n}')
    print(f'  (i) vrai  : {kT}/{n} Wilson {wilson(kT,n)} | H&B R90 >= {100*hb(kT,n):.1f} %')
    print(f'  (i) carte : {kM}/{n} Wilson {wilson(kM,n)} | H&B R90 >= {100*hb(kM,n):.1f} %')
    print(f'  (ii) hmin<10 : {kl}/{n} -> CP90 sup {100*cpup(kl,n):.2f} % ; ids {[i for i in ids if D[i]["hmin_cont_m"]<10]}')
    print(f'  hmin min {min(h):.2f} p5 {np.percentile(h,5):.2f} med {np.median(h):.1f} | nu36>1e-3 : {sum(map(nu36,R))} | crashs {sum(map(crash,R))} | ok vrai {sum(r["ok"] for r in R)} carte {sum(map(okmap,R))}')
    print(f'  ergols med/p95/max {np.median(f):.1f} / {np.percentile(f,95):.1f} / {max(f):.1f} kg | echecs {[(i, D[i]["why"], D[i]["hmin_cont_m"]) for i in ids if not okT(D[i])]}')
for nm, g in (('(i) vrai', okT), ('(i) carte', okM), ('hmin>=10', lambda r: r['hmin_cont_m'] >= 10)):
    c = sum(g(S[i]) and not g(V[i]) for i in ids); b = sum(g(V[i]) and not g(S[i]) for i in ids)
    print(f'apparie {nm} : BS gagne {c}, perd {b}, McNemar p = {mc(b,c):.4f}')
c = sum(nu36(V[i]) and not nu36(S[i]) for i in ids); b = sum(nu36(S[i]) and not nu36(V[i]) for i in ids)
print(f'(iii) nu36>1e-3 discordants : V1 seul {c}, BS seul {b}, McNemar p = {mc(b,c):.4g}')
d = np.array([S[i]['fuel']-V[i]['fuel'] for i in ids]); se = d.std(ddof=1)/np.sqrt(len(d)) if len(d) > 1 else np.nan
print(f'd(ergols) BS-V1 moy {d.mean():+.2f} kg IC95 [{d.mean()-1.96*se:+.2f} ; {d.mean()+1.96*se:+.2f}] med {np.median(d):+.2f}')
dh = np.array([S[i]['hmin_cont_m']-V[i]['hmin_cont_m'] for i in ids]); print(f'd(hmin) BS-V1 med {np.median(dh):+.2f} m (secondaire, non pre-enregistre)')
