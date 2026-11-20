"""Stats du test court (PLAN_T.txt) ; definitions de stats_e.py."""
import json, numpy as np, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from stats_e import load, prin, iscrash, cpl, E, REF
E4 = {i: r for i, r in load(f'{E}/E4.jsonl').items() if i < 2010}
SER = dict(E4ref=E4, Ti=load(f'{E}/Ti.jsonl'), Tii=load(f'{E}/Tii.jsonl'), Tiii=load(f'{E}/Tiii.jsonl'), Tiv=load(f'{E}/Tiv.jsonl'), P1=({i: r for i, r in REF['P1'].items() if i < 2010}))
for c, S in SER.items():
    if not S: print(c, 'aucun tirage'); continue
    v = [S[i] for i in sorted(S)]; n = len(v); k = sum(prin(r) for r in v)
    nb8 = [next((t['err_v'] for t in r['trace'] if t['j'] == 8), None) for r in v]
    nu16 = [next((t['nu'] or 0 for t in r['trace'] if t['j'] == 16), 0) for r in v]
    dh8 = [r['dh_plan'][1][1] if len(r.get('dh_plan', [])) > 1 else None for r in v]
    print(f"{c:6s} n={n} principal {k}/{n} (CP90u {cpl(k,n):.3f}) crash {sum(iscrash(r) for r in v)} filet {sum(bool(r.get('fb38')) for r in v)} | h_min min {min(r['hmin_cont_m'] for r in v):.1f} med {np.median([r['hmin_cont_m'] for r in v]):.1f} | dh au plan j=8 med {np.median([d for d in dh8 if d is not None]):.4f} dh_final med {np.median([r['dh_final'] for r in v]):.4f} | err_v j=8 med {np.median(nb8):.3f} m/s | nu j=16 med {np.median(nu16):.1e} | NEES9 med {np.median([np.median(r['nees9']) for r in v]):.1f}")
    print('        par graine (ok principal):', ''.join('1' if prin(r) else '0' for r in v), [r['i'] for r in v][0], '...')
