"""Verification independante de la Prop. 1 (Theoricien, S6_P25_v4.md l. 48-55) contre bstar.json (code fige et copie de l'Ingenieur)."""
import json, numpy as np
for p in ('/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21/cycle4/pilote/code/bstar.json',
          '/tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1/ingenieur/code/bstar.json'):
    B = {int(k): v for k, v in json.load(open(p)).items()}
    R = [4, 8, 12, 16, 20, 24, 28, 32, 36, 38]          # noeuds de replanification (mc_final_vert2.py l. 329)
    f = lambda j, d: min(1 - B[j], 1 - d)
    pos = lambda x: max(x, 0.0)
    e1 = e2 = 0.0
    for d in np.linspace(-0.05, 0.10, 1501):
        for a, b in zip(R[:-1], R[1:]):
            e1 = max(e1, abs((1 - d - f(b, d)) - pos(B[b] - d)))                          # reserve restante, formule 1 (si d<=beta... valable partout)
            e2 = max(e2, abs((f(b, d) - f(a, d)) - (pos(B[a] - d) - pos(B[b] - d))))     # marge liberee
    print(p[-60:], 'ecart max reserve %.1e, marge %.1e' % (e1, e2))
    for d in (0.0, 0.005, 0.008, 0.0081, 0.02):
        print('  dhat %.2f %% : 36->38 %.3f %% ; 32->36 %.3f %% ; reserve apres 24 (beta24 - max(dhat,0))^+ %.3f %%' % (100 * d, 100 * (f(38, d) - f(36, d)), 100 * (f(36, d) - f(32, d)), 100 * pos(max(B[24], d) - max(d, 0))))
