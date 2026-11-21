"""Scan des jsonl : n, filets fb38, echecs, options visibles (dhat, dhf, dmf, eu_ug, sbf_ug, delta, graines)."""
import sys, json, glob, collections
for fn in sys.argv[1:]:
    try: R = [json.loads(l) for l in open(fn) if l.strip()]
    except Exception as e: print(fn, 'ERR', e); continue
    if not R or 'i' not in R[0]: continue
    nf = sum(1 for d in R if d.get('fb38')); has = 'fb38' in R[0]
    ok = sum(d.get('ok', False) for d in R)
    opt = collections.Counter((d.get('dhat'), d.get('dhf'), d.get('dmf'), d.get('eu_ug'), d.get('sbf_ug'), round(d['vert']['dthr'], 4) if d.get('vert') and len({round(x['vert']['dthr'],4) for x in R if x.get('vert')})==1 else ('var' if d.get('vert') else None), d.get('orb')) for d in R)
    ii = [d['i'] for d in R]
    print(f"{fn} n={len(R)} ok={ok} filet={nf if has else 'na'} i={min(ii)}-{max(ii)} opts={dict(opt)} F={[d['i'] for d in R if d.get('fb38')][:12]}")
