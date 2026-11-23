# Recalcul independant (Reviewer, cycle 3) - definitions de stats_conf3.py recopiees, pas ana_fbv_pilote.py
import json, csv, sys, math
from scipy import stats
C = sys.argv[1]
def ld(fs):
    D = {}; dup = []
    for f in fs:
        for l in open(C + '/' + f):
            r = json.loads(l)
            if r['i'] in D: dup.append(r['i'])
            D[r['i']] = r
    return D, dup
A, dA = ld(['FBV_A2_p1.jsonl', 'FBV_A2_p2.jsonl']); V, dV = ld(['FBV_V_q1.jsonl', 'FBV_V_q2.jsonl'])
DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(C + '/DELTAS_fbv.csv'))}
print('A n', len(A), 'dup', dA, 'contigu', sorted(A) == list(range(5000, 5400)), '; V n', len(V), 'dup', dV)
exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
def crash(r): return exc(r) or (not r['td']['landed']) or r['hmin_cont_m'] <= 0 or abs(r['td']['vz']) > 1.5 or r['td']['vh'] > 0.5
def cause(r):
    if exc(r): return ['exc']
    w = []
    if not r['td']['landed']: w.append('pas_pose')
    if abs(r['td']['vz']) > 1.5: w.append('vz')
    if r['td']['vh'] > 0.5: w.append('vh')
    if r['fuel'] > 274: w.append('ergols')
    if r['hmin_cont_m'] <= 10: w.append('hmin')
    if r['rh_map_m'] >= 100: w.append('rh_map')
    return w
cp = lambda k, n: 0.0 if k == 0 else float(stats.beta.ppf(0.10, k, n - k + 1))
STR = {'D': lambda d: d >= 0.005, 'B': lambda d: d < 0.005, 'N': lambda d: abs(d) <= 0.005}
filet = lambda r: bool(r.get('fb38'))
F = sorted(i for i in A if filet(A[i]))
print('filets A2', len(F), F)
L2 = [5007, 5049, 5091, 5133, 5175, 5217, 5259, 5301, 5343, 5385]
print('V = F u L2 ?', sorted(V) == sorted(set(F) | set(L2)), 'ctrl a filet', [i for i in L2 if i in F])
# champ ok vs principal
for nm, R in (('A', A), ('V', V)):
    dis = [(i, R[i].get('ok'), prim(R[i]), R[i].get('why')) for i in sorted(R) if bool(R[i].get('ok')) != prim(R[i])]
    print('ok != principal', nm, dis)
for nm, R in (('A2 bloc', A), ('A2 paires', {i: A[i] for i in F}), ('fbv paires', {i: V[i] for i in F})):
    n = len(R); p = sum(map(prim, R.values())); s = sum(map(site, R.values())); cr = sum(map(crash, R.values()))
    fu = [r['fuel'] for r in R.values()]; hm = [r['hmin_cont_m'] for r in R.values()]
    ca = {}
    for r in R.values():
        if not prim(r):
            for w in cause(r): ca[w] = ca.get(w, 0) + 1
    print('%s n=%d principal %d (CP90u %.2f%%) site vrai %d crash %d pas_pose %d ergols max %.2f >274 %d hmin min %.1f causes %s vh max %.3f' % (
        nm, n, p, 100 * cp(p, n), s, cr, sum(not r['td']['landed'] for r in R.values()), max(fu), sum(f > 274 for f in fu), min(hm), ca, max(r['td']['vh'] for r in R.values())))
b = [i for i in F if prim(V[i]) and not prim(A[i])]; c = [i for i in F if prim(A[i]) and not prim(V[i])]
p = sum(math.comb(len(b) + len(c), k) for k in range(len(c) + 1)) / 2 ** (len(b) + len(c))
print('b', len(b), b, 'c', len(c), c, 'p McNemar', p)
print('sA', sum(prim(A[i]) for i in F), 'sV', sum(prim(V[i]) for i in F))
print('site vrai paires A', sum(site(A[i]) for i in F), 'V', sum(site(V[i]) for i in F), 'V echec site', [(i, V[i]['td']['rh']) for i in F if not site(V[i])])
print('fb38 egaux', all(A[i]['fb38'] == V[i]['fb38'] for i in F))
def flat(x, p=''):
    if isinstance(x, dict):
        o = {}
        for k, v in x.items(): o.update(flat(v, p + '/' + k))
        return o
    if isinstance(x, list):
        o = {}
        for k, v in enumerate(x): o.update(flat(v, p + '/' + str(k)))
        return o
    return {p: x}
EX = ('cpu', 't_replan_med_s', 'fbtrace', 'fbv')
for i in L2:
    a = {k: v for k, v in flat(A[i]).items() if k.split('/')[1] not in EX}; v = {k: v for k, v in flat(V[i]).items() if k.split('/')[1] not in EX}
    d = [k for k in set(a) | set(v) if a.get(k, 'ABS') != v.get(k, 'ABS')]
    print('ctrl', i, len(a), 'feuilles', len(d), 'diff', d[:3], 'fbv', V[i].get('fbv'))
print('strates sur paires (N chevauche B) :')
for s_, f in STR.items():
    cs = [i for i in F if f(DT[i])]
    print(' ', s_, len(cs), 'echecs A', sum(not prim(A[i]) for i in cs), 'echecs V', sum(not prim(V[i]) for i in cs))
print('N inclus dans B ?', all(STR['B'](DT[i]) or DT[i] == 0.005 for i in DT if STR['N'](DT[i])), 'bloc D/B/N', [sum(f(DT[i]) for i in A) for f in STR.values()], 'D&B', sum(STR['D'](DT[i]) and STR['B'](DT[i]) for i in A), 'D&N', sum(STR['D'](DT[i]) and STR['N'](DT[i]) for i in A))
print('ok A2 sur paires vs prim :', [(i, A[i].get('ok'), prim(A[i])) for i in F if bool(A[i].get('ok')) != prim(A[i])])
for i in F:
    print(i, 'A', prim(A[i]), cause(A[i]), A[i]['td']['vz'], A[i]['td']['vh'], round(A[i]['fuel'], 2), '| V', prim(V[i]), cause(V[i]), V[i]['td']['vz'], V[i]['td']['vh'], round(V[i]['fuel'], 2), V[i]['rh_map_m'], V[i]['td']['rh'], 'ok', V[i].get('ok'), V[i].get('why'))
