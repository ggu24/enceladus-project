"""Reviewer c3 : complements a chk2.py pour A'' (independant de stats_a2p.py). Usage : python -I chk3.py F.jsonl [...]
Par fichier : h_min < 20 m (nombre), hmin_cont - hmin_nodes, replis du garde-fou (a, a2, b, b_ref, c), dh_final - dthr, nu>1e-4 apres j>=28."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chk2_lib import load, q, prim
for p in sys.argv[1:]:
    D = load(p); rs = list(D.values())
    if not rs: print(os.path.basename(p), 'vide'); continue
    dthr = (rs[0].get('vert') or {}).get('dthr', 0.0)
    h = [r['hmin_cont_m'] for r in rs]; dn = [r['hmin_nodes_m'] - r['hmin_cont_m'] for r in rs if r.get('hmin_nodes_m') is not None]
    acts = {}
    for r in rs:
        for g in r.get('gplan', []):
            if g.get('act'): acts[g['act']] = acts.get(g['act'], 0) + 1
        if r.get('gd', {}).get('b_ref'): acts['b_ref'] = acts.get('b_ref', 0) + r['gd']['b_ref']
    dh = [r['dh_final'] - dthr for r in rs if r.get('dh_final') is not None]
    late = sum(1 for r in rs if any(t.get('nu') and t['nu'] > 1e-4 and t['j'] >= 28 for t in r.get('trace', [])))
    print('%-14s n=%d dthr=%s graines %d-%d ; h_min<20 m : %d %s ; hmin_nodes - hmin_cont %s ; replis %s ; dh_final - dthr %s ; tirages nu>1e-4 a j>=28 : %d ; echecs %s' % (
        os.path.basename(p), len(rs), dthr, min(D), max(D), sum(x < 20 for x in h), sorted([(r['i'], r['hmin_cont_m']) for r in rs if r['hmin_cont_m'] < 20]),
        q(dn), acts, q(dh), late, [r['i'] for r in rs if not prim(r)]))
