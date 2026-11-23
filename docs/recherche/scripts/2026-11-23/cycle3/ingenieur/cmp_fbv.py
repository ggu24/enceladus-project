"""Compare TW_T400 (sans fbv) et FBV_T400 (fbv=1) graine par graine. Usage : python3 -I cmp_fbv.py <base.jsonl> <fbv.jsonl>"""
import json, sys, statistics as st
L = lambda p: {r['i']: r for r in map(json.loads, open(p))}
a, b = L(sys.argv[1]), L(sys.argv[2]); dd = []
print('graine | base: ok why fuel t_hover vz vh | fbv: ok why fuel t_hover h_desc vz vh rh | dfuel')
for g in sorted(b):
    x, y = a[g], b[g]; d = y['fuel'] - x['fuel']; dd.append(d)
    print(g, '|', x['ok'], x['why'], x['fuel'], x['td'].get('t_hover'), x['td']['vz'], x['td']['vh'], '|', y['ok'], y['why'], y['fuel'], y['td'].get('t_hover'), y['td'].get('h_desc'), y['td']['vz'], y['td']['vh'], y['td']['rh'], y['td']['landed'], '| %+.3f' % d)
print('n=%d ; ok fbv %d ; dfuel median %+.3f min %+.3f max %+.3f ; nb dfuel>=-1 : %d' % (len(dd), sum(b[g]['ok'] for g in b), st.median(dd), min(dd), max(dd), sum(d >= -1 for d in dd)))
