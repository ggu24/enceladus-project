"""Sensibilite fbv (cycle 4 Experimentateur, EXPLORATOIRE, graines vues). Criteres = ana_fbv_pilote.py l. 56-58 (copies).
(a) rejeu 5273 contre FBV_V_q*.jsonl, feuille a feuille, exclus cpu, t_replan_med_s ; fbtrace compare a part.
(b) table par configuration : pilote (FBV_V), K10, K20, H40 sur les 25 graines a filet.
h_stat_min = altitude vraie min. sur les lignes fbtrace ou la phase stationnaire est active (colonne 'h_desc is None' vraie)."""
import json, sys, glob
W = sys.argv[1]; EX = {'cpu', 't_replan_med_s'}
G = [5006,5053,5056,5072,5078,5080,5081,5089,5103,5110,5131,5159,5167,5204,5221,5226,5229,5248,5273,5332,5347,5352,5387,5390,5394]
def load(pat):
    d = {}
    for f in sorted(glob.glob(W + '/' + pat)):
        for l in open(f): r = json.loads(l); assert r['i'] not in d, 'doublon %d %s' % (r['i'], pat); d[r['i']] = r
    return d
def flat(x, pre=''):
    if isinstance(x, dict):
        o = {}
        for k, v in x.items():
            if k not in EX: o.update(flat(v, pre + '/' + k))
        return o
    if isinstance(x, list):
        o = {pre + '#len': len(x)}
        for k, v in enumerate(x): o.update(flat(v, '%s[%d]' % (pre, k)))
        return o
    return {pre: x}
exc = lambda r: 'exc' in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
def ft(r):
    t = r.get('fbtrace') or {}; rows = t.get('rows') if isinstance(t, dict) else None
    return rows or []
def hstat(r):
    R = ft(r); hs = [x[1] for x in R if len(x) >= 17 and x[16]]; return min(hs) if hs else float('nan')
def vhmax(r):
    R = ft(r); return max(x[3] for x in R) if R else float('nan')
P = load('FBV_V_q*.jsonl'); REP = load('S_REP.jsonl')
print('== (a) rejeu 5273')
for g, r in REP.items():
    a, b = flat(P[g]), flat(r); d = [k for k in sorted(set(a) | set(b)) if a.get(k, '<absent>') != b.get(k, '<absent>')]
    print('  %d : %d feuilles (hors cpu, t_replan_med_s), %d differences %s' % (g, len(a), len(d), d[:8]))
    print('  colonnes fbtrace :', P[g]['fbtrace'].get('cols'))
C = [('pilote k1.5 h20', P), ('k1.0 h20', load('S_K10.jsonl')), ('k2.0 h20', load('S_K20.jsonl')), ('k1.5 h40', load('S_H40.jsonl'))]
print('== (b) resume par configuration (25 graines a filet)')
for nm, D in C:
    rs = [D[g] for g in G if g in D]; ok = [r for r in rs if not exc(r)]
    if not ok: print('  %s : 0 resultat' % nm); continue
    fu = [r['fuel'] for r in ok]; vz = [abs(r['td']['vz']) for r in ok if r['td']['landed']]; vh = [r['td']['vh'] for r in ok if r['td']['landed']]
    tt = sorted(r['td']['t_term'] for r in ok); hs = [hstat(r) for r in ok]; hs = [h for h in hs if h == h]
    print('  %-16s n=%2d principal %2d/%d site %2d/%d | ergols max %.1f (%d) med %.1f >274 %d | vh_td max %.3f | vh_max(trace) %.2f | |vz|td min %.3f max %.3f | t_term med %.0f max %.0f | h_stat_min min %.2f'
          % (nm, len(rs), sum(map(prim, rs)), len(rs), sum(map(site, rs)), len(rs), max(fu), ok[fu.index(max(fu))]['i'], sorted(fu)[len(fu)//2], sum(f > 274 for f in fu),
             max(vh), max(vhmax(r) for r in ok), min(vz), max(vz), tt[len(tt)//2], tt[-1], min(hs) if hs else float('nan')))
    bad = [(r['i'], 'P' if not prim(r) else '', 'S' if not site(r) else '', round(r['td']['rh'], 1), round(r['rh_map_m'], 1)) for r in rs if not (prim(r) and site(r))]
    print('     echecs (P=principal, S=site vrai ; rh vrai, rh_map) :', bad)
print('== (c) par graine : fuel / |vz|td / vh_td / t_term / h_stat_min / rh vrai')
print('  %5s | ' % 'i' + ' | '.join('%-38s' % nm for nm, _ in C))
for g in G:
    s = []
    for nm, D in C:
        r = D.get(g)
        if r is None: s.append('%-38s' % '-'); continue
        if exc(r): s.append('%-38s' % 'EXC'); continue
        s.append('%-38s' % ('%s%s %5.1f %5.3f %4.2f %5.0f %6.2f %5.1f' % ('P' if prim(r) else 'p', 'S' if site(r) else 's', r['fuel'], abs(r['td']['vz']), r['td']['vh'], r['td']['t_term'], hstat(r), r['td']['rh'])))
    print('  %5d | ' % g + ' | '.join(s))
for nm, D in C[1:]:
    same = [g for g in G if g in D and flat(D[g]).get('/fuel') == flat(P[g]).get('/fuel') and D[g]['td'] == P[g]['td']]
    print('  %s : td et ergols identiques au pilote sur %d graines %s' % (nm, len(same), same))
