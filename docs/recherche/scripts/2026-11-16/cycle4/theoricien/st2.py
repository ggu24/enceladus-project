"""Cycle 4 Theoricien : complement (rh apparie, sigma biais horizontal final, nu_36, BS57 why, NEES6 moyen par noeud)."""
import json, numpy as np
from math import comb
D = '/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle4/theoricien/'
ld = lambda f: {r['i']: r for r in map(json.loads, open(f))}
BS = ld('/home/claude/enceladus-project/docs/recherche/scripts/2026-11-16/cycle2/reviewer/BS_L2.jsonl'); X = ld(D + 'EB.jsonl'); ids = list(range(40, 60))
drh = np.array([X[i]['td']['rh'] - BS[i]['td']['rh'] for i in ids]); k = int((drh < 0).sum())
p = sum(comb(20, m) for m in range(min(k, 20 - k) + 1)) / 2 ** 20 * 2
print(f'd(rh vrai) EB-BS : med {np.median(drh):+.1f} m ; {k}/20 negatifs ; signe bilateral p = {min(p,1):.3f}')
drm = np.array([X[i]['rh_map_m'] - BS[i]['rh_map_m'] for i in ids]); print(f'd(rh carte) med {np.median(drm):+.1f} m')
sbh = np.array([X[i]['btrace'][-1]['sbh'] for i in ids]); sbz = np.array([X[i]['btrace'][-1]['sbz'] for i in ids])
print(f'sigma biais final (noeud 39) : horizontal par axe med {np.median(sbh):.2f} [{sbh.min():.2f}, {sbh.max():.2f}] m (P0 40) ; vertical med {np.median(sbz):.2f} m (P0 60)')
e = np.array([X[i]['bmap_z_m'] - X[i]['bz_hat_m'] for i in ids]); print(f'(bz - bz_hat)/sbz : rms {np.sqrt(((e/sbz)**2).mean()):.2f}')
def nu36(r): return [t['nu'] for t in r['trace'] if t['j'] == 36][0]
for tag, S in (('EB', X), ('BS', BS)): print(tag, 'nu36>1e-3 :', [i for i in ids if (nu36(S[i]) or 0) > 1e-3], ' nu_max>1e-3 :', [i for i in ids if S[i]['nu_max'] > 1e-3])
print('BS 57 why', BS[57]['why'], BS[57]['td'], '| EB 57', X[57]['td']); print('42 why', BS[42]['why'], X[42]['why'], X[42]['td']['rh'])
for tag, S in (('EB', X), ('BS', BS)):
    M = np.array([S[i]['nees6'][27:39] for i in ids]).mean(0); print(tag, 'NEES6 moyen sur 20 graines, noeuds 28..39 :', np.round(M, 1).tolist(), ' moyenne', round(M.mean(), 1))
F = np.array([X[i]['fuel'] for i in ids]); print('ergols EB max', F.max(), 'marge a 274 :', round(274 - F.max(), 2))
print('109 btrace (j, bz_hat, sbz, sbh):', [(b['j'], b['bz_hat'], b['sbz'], b['sbh']) for b in X[109]['btrace'] if b['j'] in (8, 16, 24, 28, 32, 36, 39)])
