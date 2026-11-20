"""Stats cycle 2 (PLAN.txt). Definitions = cycle1/experimentateur/stats_e.py."""
import json, sys, io, contextlib, numpy as np
from scipy import stats
sys.path.insert(0, '/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle1/experimentateur')
with contextlib.redirect_stdout(io.StringIO()):
    from stats_e import load, prin, iscrash, cpl, REF, E as E1
D = '/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/experimentateur/work'
S1 = load(f'{D}/S1.jsonl'); S1.update(load(f'{E1}/Tiii.jsonl'))
SER = dict(S1=S1, S2=load(f'{D}/S2.jsonl'), S3=load(f'{D}/S3.jsonl'), S4=load(f'{D}/S4.jsonl'))
R = dict(REF, E4=load(f'{E1}/E4.jsonl'))
def ev8(r): return next((t['err_v'] for t in r.get('trace', []) if t['j'] == 8), np.nan)
def line(c, S):
    v = [S[i] for i in sorted(S)]; n = len(v); k = sum(prin(r) for r in v); hc = [r['hmin_cont_m'] for r in v]
    dh = [r['dh_final'] for r in v if 'dh_final' in r]
    print(f"{c} n={n} ids {min(S)}-{max(S)} principal {k}/{n} (CP90u {cpl(k,n):.3f}) crash {[r['i'] for r in v if iscrash(r)]} filet {[r['i'] for r in v if r.get('fb38')]}")
    print(f"    h_min min {min(hc):.1f} med {np.median(hc):.1f} | NEES9 med {np.median([np.median(r['nees9']) for r in v]):.1f} | err_v j8 med {np.nanmedian([ev8(r) for r in v]):.3f} m/s | dh_final " + (f"med {np.median(dh):.4f} [{min(dh):.4f} ; {max(dh):.4f}]" if dh else 'n/a') + f" | ergols moy {np.mean([r['fuel'] for r in v]):.2f} | echecs {[(r['i'], r['why'], r['hmin_cont_m'], r['rh_map_m']) for r in v if not prin(r)]}")
def pair(A, B, lab):
    ids = sorted(set(A) & set(B))
    if len(ids) < 2: return
    for key in ('fuel', 'hmin_cont_m'):
        x = np.array([A[i][key] - B[i][key] for i in ids]); m = x.mean(); s = x.std(ddof=1) / np.sqrt(len(x)); q = stats.t.ppf(0.95, len(x) - 1)
        print(f"    {lab} [{key}] n={len(ids)} {m:+.2f} IC t 90 % [{m-q*s:+.2f} ; {m+q*s:+.2f}]")
    a = sum(prin(A[i]) and not prin(B[i]) for i in ids); b = sum(prin(B[i]) and not prin(A[i]) for i in ids)
    print(f"    {lab} principal discordances {a}/{b} McNemar exact p={min(1, 2*stats.binom.cdf(min(a,b), a+b, 0.5)) if a+b else 1:.3g}")
for c, S in SER.items():
    if not S: print(c, 'aucun tirage'); continue
    line(c, S)
for c, refs in dict(S1=('P1', 'E4'), S2=('R0',), S3=('R0',), S4=('P1',)).items():
    for rf in refs: pair(SER[c], R[rf], f'{c} - {rf}')
pair(SER['S2'], SER['S3'], 'S2 - S3')
print('ref R0 :'); line('R0', R['R0']); print('ref P1 :'); line('P1', R['P1'])
