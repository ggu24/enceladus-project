"""Courbe seuil d'allumage eta -> (succes, ergols), 930..959, exploratoire. K fige (0.88) = champ K de ORACLE ; A = ingenieur/A/A_930_959.jsonl."""
import json, os, sys, numpy as np
from scipy.stats import t as T
D = '/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle2/ingenieur/'
X = '/tmp/claude-0/-home-claude-enceladus-project/90a4cb0a-a1e1-5616-98f1-1a7d43c4a263/scratchpad/cycle2/experimentateur/'
def contact(r): td = r['td']; return bool(td['landed'] and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['fuel'] <= 274.0)
def prim(r): return 'exc' not in r and contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def ld(p): return {json.loads(l)['i']: json.loads(l) for l in open(p) if l.strip()}
A = ld(D + 'A/A_930_959.jsonl')
K = {}
for l in open(D + 'ORACLE_930_959.jsonl'):
    r = json.loads(l); k = dict(r['K']); k['td'] = dict(landed=bool(k['P']) or abs(k['vz']) <= 1.5, vz=k['vz'], vh=k['vh'], rh=float('nan')); k['cfg'] = dict(t_ign_s=k['t_ign_s']); K[r['i']] = k   # format resume de l'Ingenieur (P = critere principal) [SUPPOSE : landed reconstruit]
S = {0.88: K}
for th in (0.86, 0.87, 0.89, 0.90):
    p = D + 'KT_%.2f_930_959.jsonl' % th
    if os.path.exists(p): S[th] = ld(p)
def ic(d):
    d = np.array(d); m = len(d)
    if m < 2: return 'n=%d' % m
    h = T.ppf(0.95, m - 1) * d.std(ddof=1) / np.sqrt(m); return '%.2f [%.2f ; %.2f] (n=%d)' % (d.mean(), d.mean() - h, d.mean() + h, m)
print('A : n=%d principal %d ; ergols moy %.2f max %.2f' % (len(A), sum(prim(r) for r in A.values()), np.mean([r['fuel'] for r in A.values()]), max(r['fuel'] for r in A.values())))
rows = []
for th in sorted(S):
    R = S[th]; n = len(R); k = sum(prim(r) for r in R.values()); fu = [R[i]['fuel'] for i in R if 'exc' not in R[i]]
    fs = [R[i]['fuel'] for i in R if prim(R[i])]
    ids = [i for i in R if i in K and contact(R[i]) and contact(K[i])]; idA = [i for i in R if i in A and contact(R[i]) and contact(A[i])]
    fails = [(i, R[i]['td']['vz'], R[i]['td']['vh'], R[i]['hmin_cont_m'], R[i]['rh_map_m']) for i in sorted(R) if not prim(R[i])]
    print('eta=%.2f : n=%d principal %d/%d ; ergols (succes) moy %.2f max %.2f marge %.1f kg ; K-Kfige %s ; K-A %s ; t_ign moy %.1f s ; echecs %s' %
          (th, n, k, n, np.mean(fs) if fs else float('nan'), max(fu) if fu else float('nan'), 274 - max(fu) if fu else float('nan'),
           ic([R[i]['fuel'] - K[i]['fuel'] for i in ids]) if th != 0.88 else '-', ic([R[i]['fuel'] - A[i]['fuel'] for i in idA]),
           np.mean([R[i]['cfg']['t_ign_s'] for i in R]), fails))
    rows.append((th, k / n, np.mean(fs) if fs else np.nan, n))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
f, ax = plt.subplots(figsize=(6, 3.6), dpi=110); ax2 = ax.twinx()
th = [r[0] for r in rows]; ax.plot(th, [100 * r[1] for r in rows], 'o-', color='#2a6fdb', label='succes (%)'); ax2.plot(th, [r[2] for r in rows], 's--', color='#d9534f', label='ergols moyens (succes)')
ax2.axhline(np.mean([r['fuel'] for r in A.values()]), color='gray', lw=0.8, ls=':'); ax2.text(th[0], np.mean([r['fuel'] for r in A.values()]) + 0.4, 'A (convexe)', fontsize=7, color='gray')
ax.set_xlabel("seuil d'allumage $\\eta$"); ax.set_ylabel('succes critere principal (%)', color='#2a6fdb'); ax2.set_ylabel('ergols (kg)', color='#d9534f')
ax.set_title('K, graines 930-959 (exploratoire), n=%s' % ','.join(str(r[3]) for r in rows), fontsize=9); f.tight_layout(); f.savefig(X + 'courbe_seuil.png'); print('PNG', os.path.getsize(X + 'courbe_seuil.png'), 'octets')
