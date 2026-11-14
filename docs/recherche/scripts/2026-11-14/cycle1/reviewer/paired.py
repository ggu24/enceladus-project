"""Succes apparie (memes graines i) de chaque variante contre la reference B du 13 nov. et contre dispB_navA."""
import json, sys
REF = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-13/cycle5/reviewer/'
L = lambda f: {r['i']: r for r in map(json.loads, open(f))}
B, NA = L(REF + 'mcB_beta3.jsonl'), L(REF + 'mcB_dispAknow_beta3.jsonl')
for f in sys.argv[1:]:
    d = L(f); ids = sorted(set(d) & set(B)); idn = sorted(set(d) & set(NA))
    print(f"{f:24s} n={len(ids):2d}  variante {sum(d[i]['ok'] for i in ids):2d}/{len(ids)}  vs B_ref {sum(B[i]['ok'] for i in ids):2d}/{len(ids)}"
          f"   | n={len(idn):2d} variante {sum(d[i]['ok'] for i in idn):2d}/{len(idn)} vs navA {sum(NA[i]['ok'] for i in idn):2d}/{len(idn)}")
