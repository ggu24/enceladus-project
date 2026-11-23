"""Controle de validite du pilote fbv (amendement v1 par. 3) : (a) graines de controle SANS filet : identite feuille a feuille entre bras
(exclus cpu, t_replan_med_s, fbtrace, fbv) ; (b) toute graine de L1 : dict fb38 identique entre bras. Lecture seule ; ne calcule PAS H3.
Usage : python3 -I cmp_bras.py <dossier code>   ; code retour 0 = valide, 1 = invalide, 2 = incomplet."""
import json, sys, glob
W = sys.argv[1]; EX = {'cpu', 't_replan_med_s', 'fbtrace', 'fbv'}
CTRL = [5007, 5049, 5091, 5133, 5175, 5217, 5259, 5301, 5343, 5385]
def load(pat):
    d = {}
    for f in sorted(glob.glob(W + '/' + pat)):
        for l in open(f): r = json.loads(l); assert r['i'] not in d, 'doublon %d' % r['i']; d[r['i']] = r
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
A, V = load('FBV_A2_p*.jsonl'), load('FBV_V_q*.jsonl')
L1 = sorted(i for i, r in A.items() if r.get('fb38') is not None)
print('bras A2 : %d tirages, %d filets ; bras fbv : %d rejeux' % (len(A), len(L1), len(V)))
bad = 0; miss = [g for g in sorted(set(L1) | set(CTRL)) if g not in V]
for g in CTRL:
    if g not in V or g not in A: continue
    if g in L1: print('controle %d : filet -> compte dans L1' % g); continue
    a, b = flat(A[g]), flat(V[g]); d = [k for k in sorted(set(a) | set(b)) if a.get(k, '<absent>') != b.get(k, '<absent>')]
    print('controle %d : %d feuilles, %d differences%s' % (g, len(a), len(d), '' if not d else ' ex. ' + str(d[:5]))); bad += bool(d)
for g in L1:
    if g not in V: continue
    same = A[g]['fb38'] == V[g].get('fb38'); bad += not same
    print('L1 %d : fb38 identique %s | A2 ok %s fuel %.3f | fbv ok %s fuel %.3f' % (g, same, A[g]['ok'], A[g]['fuel'], V[g]['ok'], V[g]['fuel']))
print('manquants', miss); print('VERDICT', 'INVALIDE' if bad else ('INCOMPLET' if miss else 'VALIDE (controles)'))
sys.exit(1 if bad else (2 if miss else 0))
