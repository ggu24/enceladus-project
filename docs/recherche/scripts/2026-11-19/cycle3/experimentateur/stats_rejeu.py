"""[19 nov. c3, Experimentateur] Q73 : rejeu guard=0 des graines confirmatoires 730..789 (PLAN.txt partie 2). Fige avant lecture.
python -I stats_rejeu.py > STATS_REJEU.txt"""
import sys, os, json, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from stats_k import prim, site, crash
ORIG = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-18/cycle1/experimentateur/final/FINAL_L2_730_789.jsonl'
O = {json.loads(l)['i']: json.loads(l) for l in open(ORIG)}
R = {}
for l in open(D + '/rejeu/REJEU_730_789.jsonl'):
    r = json.loads(l); R[r['i']] = r
ids = sorted(R); n = 0
while 730 + n in R: n += 1
print('rejeu guard=0 : %d lignes, graines contigues depuis 730 : n = %d (%s)' % (len(R), n, '730..%d' % (729 + n) if n else '-'))
ids = list(range(730, 730 + n)); THR = 1e-4
same = 0; rows = []; W = []
SKIP = {'cpu', 't_replan', 't_replan_med_s'}
for i in ids:
    r, o = R[i], O[i]
    nd = [k for k in o if k not in SKIP and o[k] != r.get(k)]
    same += (prim(r) == prim(o)); gsub = max(g[2] for g in r['gtr']); nsub = sum(g[2] > THR for g in r['gtr'])
    it1 = [g[2] for g in r['gtr'] if g[1] == 0]
    gpl = [p['g'] for p in r['gplan']]; nplan_bad = sum(g > THR for g in gpl)
    ex = r['exe']; m = [e[2] for e in ex] + [None]
    # ergols brules sans poussee (1er ordre) : (m_j - m_{j+1}) * vs_j / (thr_j + vs_j), commandes convexes executees, derniere exclue (m_{j+1} inconnu hors filet/terminal)
    w = sum((ex[k][2] - ex[k + 1][2]) * ex[k][1] / (ex[k][0] + ex[k][1]) for k in range(len(ex) - 1) if ex[k][0] + ex[k][1] > 0)
    W.append(w)
    rows.append((i, prim(o), prim(r), len(nd), gsub, nsub, len(r['gtr']), max(it1) if it1 else None, max(gpl), nplan_bad, len(gpl), r['gap_exe_max'], r['n_exe_gap'], w, r['fuel'], o['fuel']))
    print('%d prim orig %d rejeu %d | champs diff %d %s | vs max sous-pb %.3g (%d/%d > 1e-4 ; 1er itere max %.3g) | plans exec : max vs %.3g, %d/%d > 1e-4 | cmd exec : max vs %.3g, n>1e-4 %d | brule sans poussee %.3f kg | ergols %.3f / orig %.3f'
          % (i, prim(o), prim(r), len(nd), nd[:4], gsub, nsub, len(r['gtr']), max(it1) if it1 else float('nan'), max(gpl), nplan_bad, len(gpl), r['gap_exe_max'], r['n_exe_gap'], w, r['fuel'], o['fuel']))
if n:
    a = np.array([x[4] for x in rows]); W = np.array(W)
    print('\nRESUME n = %d' % n)
    print(' critere principal identique a l\'original : %d/%d ; succes rejeu %d/%d ; graines avec champ different (hors cpu/temps) : %d' % (same, n, sum(x[2] for x in rows), n, sum(x[3] > 0 for x in rows)))
    print(' graines avec >=1 sous-probleme vs > 1e-4 : %d/%d ; sous-problemes > 1e-4 : %d/%d' % (sum(x[5] > 0 for x in rows), n, sum(x[5] for x in rows), sum(x[6] for x in rows)))
    print(' PLANS EXECUTES avec max vs > 1e-4 (fenetre executee, gplan.g) : %d plans sur %d, dans %d/%d graines : %s' % (sum(x[9] for x in rows), sum(x[10] for x in rows), sum(x[9] > 0 for x in rows), n, [x[0] for x in rows if x[9] > 0]))
    print(' commandes executees avec vs > 1e-4 : %d (graines %s) ; max vs execute %.3g' % (sum(x[12] for x in rows), [x[0] for x in rows if x[12] > 0], max(x[11] for x in rows)))
    print(' ergols brules sans poussee (kg) : med %.4f moy %.4f max %.3f (graine %d) somme %.3f ; > 0,1 kg : %d/%d' % (np.median(W), W.mean(), W.max(), rows[int(W.argmax())][0], W.sum(), int((W > 0.1).sum()), n))
    print(' ecart ergols rejeu - original : max |d| %.2e kg' % max(abs(x[14] - x[15]) for x in rows))
