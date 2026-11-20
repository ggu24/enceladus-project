"""Stats cycle 3 (PLAN.txt)."""
import json, sys, io, contextlib, csv, numpy as np
from scipy import stats
sys.path.insert(0, '/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle1/experimentateur')
with contextlib.redirect_stdout(io.StringIO()):
    from stats_e import load, prin, iscrash, cpl
D = '/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle3/experimentateur'
S4 = load('/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/experimentateur/work/S4.jsonl')
TS = load(f'{D}/ts/TSITE.jsonl'); ST = load(f'{D}/fus/STRESS.jsonl')
def ev8(r): return next((t['err_v'] for t in r.get('trace', []) if t['j'] == 8), np.nan)
def line(c, S):
    v = [S[i] for i in sorted(S)]; n = len(v); k = sum(prin(r) for r in v); hc = np.array([r['hmin_cont_m'] for r in v])
    print(f"{c} n={n} ids {min(S)}-{max(S)} principal {k}/{n} (CP90u {cpl(k,n):.3f}) crash {len([r for r in v if iscrash(r)])} {[r['i'] for r in v if iscrash(r)]} filet {len([r for r in v if r.get('fb38')])}")
    print(f"    h_min min {hc.min():.1f} med {np.median(hc):.1f} ; < 20 m : {(hc < 20).sum()}/{n} ; NEES9 med {np.median([np.median(r['nees9']) for r in v]):.1f} ; err_v j8 med {np.nanmedian([ev8(r) for r in v]):.3f} ; dh_final med {np.median([r['dh_final'] for r in v]):.4f}")
    print(f"    echecs {[(r['i'], r['why'], r['hmin_cont_m'], r['rh_map_m']) for r in v if not prin(r)]}")
def pair(A, B, lab):
    ids = sorted(set(A) & set(B))
    for key in ('fuel', 'hmin_cont_m'):
        x = np.array([A[i][key] - B[i][key] for i in ids]); m = x.mean(); s = x.std(ddof=1) / np.sqrt(len(x)); q = stats.t.ppf(0.95, len(x) - 1)
        print(f"    {lab} [{key}] n={len(ids)} {m:+.2f} IC t 90 % [{m-q*s:+.2f} ; {m+q*s:+.2f}]")
    a = sum(prin(A[i]) and not prin(B[i]) for i in ids); b = sum(prin(B[i]) and not prin(A[i]) for i in ids)
    print(f"    {lab} principal discordances {a}/{b} McNemar exact bilat p={min(1, 2*stats.binom.cdf(min(a,b), a+b, 0.5)) if a+b else 1:.3g}")
line('S4 (ref)', S4)
if TS: line('TSITE', TS); pair(TS, S4, 'TSITE - S4')
if ST:
    line('STRESS', ST)
    T = {int(r['graine']): r for r in csv.DictReader(open(f'{D}/STRESS.csv'))}
    for r in sorted(ST.values(), key=lambda r: r['i']):
        print(f"      {r['i']} delta {float(T[r['i']]['delta']):.4f} eu {float(T[r['i']]['eu_ug']):+7.1f} ug : principal {int(prin(r))} h_min {r['hmin_cont_m']:.1f} dh_f {r['dh_final']:.4f} filet {bool(r.get('fb38'))} vert.dthr {r.get('vert',{}).get('dthr')} eu_out {r.get('eu_ug')}")
