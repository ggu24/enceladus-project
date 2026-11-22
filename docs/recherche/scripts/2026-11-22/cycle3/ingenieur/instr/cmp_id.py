"""Rejeu d'identite : compare feuille a feuille un enregistrement jsonl a une reference (egalite exacte), en excluant les champs de temps
(cpu, t_replan_med_s) et, si demande, des champs ajoutes. Code retour 0 si identique, 1 sinon.
Usage : python3 -I cmp_id.py <ref.jsonl> <new.jsonl> <graine> [exclure1,exclure2]"""
import json, sys
ref, new, g = sys.argv[1], sys.argv[2], int(sys.argv[3]); EX = {'cpu', 't_replan_med_s'} | set(sys.argv[4].split(',') if len(sys.argv) > 4 else [])
def get(p):
    for l in open(p):
        r = json.loads(l)
        if r['i'] == g: return r
    sys.exit('graine %d absente de %s' % (g, p))
def flat(x, pre=''):
    if isinstance(x, dict):
        o = {}
        for k, v in x.items():
            if k in EX: continue
            o.update(flat(v, pre + '/' + k))
        return o
    if isinstance(x, list):
        o = {pre + '#len': len(x)}
        for k, v in enumerate(x): o.update(flat(v, '%s[%d]' % (pre, k)))
        return o
    return {pre: x}
a, b = flat(get(ref)), flat(get(new)); ks = sorted(set(a) | set(b)); d = [k for k in ks if a.get(k, '<absent>') != b.get(k, '<absent>')]
print('graine %d : %d feuilles, %d differences (exclus %s)%s' % (g, len(ks), len(d), sorted(EX), '' if not d else ' ex. ' + str([(k, a.get(k), b.get(k)) for k in d[:5]])))
sys.exit(1 if d else 0)
