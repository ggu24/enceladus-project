"""Reviewer c2 : comparaison recursive feuille par feuille de la graine commune (hors cpu, t_replan_med_s). Usage : cmp.py A.jsonl B.jsonl seed"""
import json, sys
def load(p, s):
    for l in open(p):
        r = json.loads(l)
        if r['i'] == int(s): return r
def leaves(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items(): yield from leaves(v, p + '/' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from leaves(v, p + '[%d]' % i)
    else: yield p, o
a = dict(leaves(load(sys.argv[1], sys.argv[3]))); b = dict(leaves(load(sys.argv[2], sys.argv[3])))
skip = lambda k: k.startswith('/cpu') or k.startswith('/t_replan')
com = [k for k in b if k in a and not skip(k)]; d = [(k, a[k], b[k]) for k in com if a[k] != b[k]]
print('graine', sys.argv[3], ': feuilles communes', len(com), ', differentes', len(d), d[:10], '; ajoutees dans A', len(set(a) - set(b)), '; manquantes dans A', sorted(set(b) - set(a))[:5])
