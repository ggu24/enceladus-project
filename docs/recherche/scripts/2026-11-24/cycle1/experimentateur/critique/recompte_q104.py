"""Recompte independant Q104 (critique croisee, Experimentateur). Definitions stats_conf3.py l. 27-33."""
import json
R0 = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-23/cycle2/ingenieur/code/'
I = '/tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur/code/'
def L(*fs):
    D = {}
    for f in fs:
        for l in open(f): r = json.loads(l); D.setdefault(r['i'], r)
    return D
exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
A = L(R0 + 'FBV_A2_p1.jsonl', R0 + 'FBV_A2_p2.jsonl'); F = L(R0 + 'FBV_V_q1.jsonl', R0 + 'FBV_V_q2.jsonl')
W = L(I + 'Q104_W.jsonl'); FW = L(I + 'Q104_FW.jsonl'); WN = L(I + 'Q104_WN.jsonl')
net = sorted(k for k in A if A[k].get('fb38'))
pos = [k for k in net if (A[k].get('dh_final') or 0) > 0]
print('filets A2 : %d ; dh_final>0 : %d %s' % (len(net), len(pos), pos))
print('graines W : %s ; identiques a pos : %s' % (sorted(W), sorted(W) == pos))
ks = sorted(W)
for nm, D in (('A2', A), ('A2+wvp', W), ('fbv', F), ('fbv+wvp', FW)):
    print('%-8s principal %d/%d  site vrai %d/%d  echecs %s' % (nm, sum(prim(D[k]) for k in ks), len(ks), sum(site(D[k]) for k in ks), len(ks), [k for k in ks if not prim(D[k])]))
print('changements A2 -> A2+wvp (principal) :', [(k, prim(A[k]), prim(W[k]), round(abs(W[k]['td']['vz']), 3)) for k in ks if prim(A[k]) != prim(W[k])])
import statistics as st
print('cout ergols wvp - A2 mediane %.2f kg ; fbv+wvp - fbv mediane %.2f kg' % (st.median(W[k]['fuel'] - A[k]['fuel'] for k in ks), st.median(FW[k]['fuel'] - F[k]['fuel'] for k in ks)))
print('WN (delta_hat<=0) :', {k: (prim(WN[k]), prim(A[k]), WN[k]['td']['vz'] == A[k]['td']['vz'], WN[k]['fuel'] == A[k]['fuel'], A[k].get('dh_final')) for k in WN})
