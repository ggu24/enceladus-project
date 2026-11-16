"""Tableau apparie V1 (cycle1 V1map_L2 / cycle3 V13_L2) vs V1+regle (FB_V1 fb38=1, FB3_V1 fb38=3). python table.py > stats_fb.txt"""
import json, os
R = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-16'
def load(*fs):
    d = {}
    for f in fs:
        if os.path.exists(f):
            for l in open(f): r = json.loads(l); d[r['i']] = r
    return d
V1 = load(R + '/cycle1/reviewer/V1map_L2.jsonl', R + '/cycle3/reviewer/V13_L2.jsonl')
F1 = load('FB_V1.jsonl'); F3 = load('FB3_V1.jsonl'); F4 = load('FB4_V1.jsonl'); F5 = load('FB5_V1.jsonl'); BS = load(R + '/cycle3/reviewer/BS3_L2.jsonl'); FBS = load('FB_BS.jsonl')
def crash(r): return bool(r['hmin_cont_m'] <= 0 or not r['td']['landed'] or abs(r['td']['vz']) > 1.5 or r['td']['vh'] > 0.5)
def row(r):
    if r is None: return '—'
    td = r['td']; fb = r.get('fb38')
    return '%s%s h=%.1f vz=%s vh=%s rh=%s rhc=%.1f m=%.1f%s' % ('ok' if r['ok'] else 'KO' + str(r['why']), ' CRASH' if crash(r) else '', r['hmin_cont_m'], td['vz'], td['vh'], td['rh'], r['rh_map_m'], r['fuel'],
                                                     (' [FB j=%d h=%.0f vz=%.2f vh=%.2f hdesc=%s thov=%s]' % (fb['j'], fb['h_m'], fb['vz'], fb['vh'], td.get('h_desc'), td.get('t_hover'))) if fb else '')
def ident(a, b):
    a, b = dict(a), dict(b)
    for d in (a, b):
        for k in ('cpu', 't_replan_med_s', 'fb38'): d.pop(k, None)
    ks = [k for k in a if k in b]   # cycle 1 : champs ajoutes depuis (gate_ez_m, ez_m...) ignores ; comparaison sur les champs communs
    if 'trace' in a and 'trace' in b:
        a['trace'] = [{k: t[k] for k in t if k in u} for t, u in zip(a['trace'], b['trace'])]; b['trace'] = [{k: u[k] for k in u if k in t} for t, u in zip(A0(a), b['trace'])]
    return json.dumps({k: a[k] for k in ks}, sort_keys=True) == json.dumps({k: b[k] for k in ks}, sort_keys=True)
def A0(a): return a['trace']
print('graine | V1 | V1+fb38=1 | V1+fb38=3 | V1+fb38=4 | V1+fb38=5')
for i in sorted(F1):
    print(i, '|', row(V1.get(i)), '|', row(F1[i]), ('(IDENTIQUE a V1)' if i in V1 and not F1[i].get('fb38') and ident(V1[i], F1[i]) else ''), '|', row(F3.get(i)), '|', row(F4.get(i)), '|', row(F5.get(i)))
for nm, D_ in (('fb38=1', F1), ('fb38=3', F3), ('fb38=4', F4), ('fb38=5', F5)):
    ks = [i for i in D_ if i in V1]
    print(nm, 'n=%d declench=%d crashs V1=%d regle=%d ; ok V1=%d regle=%d ; ok V1 -> KO regle : %s' % (len(ks), sum(bool(D_[i].get('fb38')) for i in ks), sum(crash(V1[i]) for i in ks), sum(crash(D_[i]) for i in ks),
          sum(V1[i]['ok'] for i in ks), sum(D_[i]['ok'] for i in ks), [i for i in ks if V1[i]['ok'] and not D_[i]['ok']]))
for i in sorted(FBS): print('BS+fb38=1', i, '|', row(BS.get(i)), '|', row(FBS[i]), '(IDENTIQUE a BS3)' if i in BS and ident(BS[i], FBS[i]) else '')
F5F = load('FB5F_V1.jsonl')
if F5F:
    print('--- fb38=5 FORCE au noeud 38 (fbth=-1), graines V13 ---')
    for i in sorted(F5F): print(i, '|', row(V1.get(i)), '|', row(F5F[i]))
    ks = list(F5F)
    print('force n=%d crashs=%d ok=%d (V1 ok=%d) ; rh max %.1f ; ergols max %.1f ; h_desc min %s' % (len(ks), sum(crash(F5F[i]) for i in ks), sum(F5F[i]['ok'] for i in ks), sum(V1[i]['ok'] for i in ks),
          max(F5F[i]['td']['rh'] for i in ks if F5F[i]['td']['landed']), max(F5F[i]['fuel'] for i in ks), min(F5F[i]['td'].get('h_desc') or 1e9 for i in ks)))
