"""Analyse du diagnostic S4 (PLAN_DIAG.txt)."""
import json, numpy as np, subprocess
D = '/tmp/claude-0/-home-claude-enceladus-project/504a4e4c-b0b9-51ef-93e4-89a69cc2e0cb/scratchpad/cycle2/experimentateur'
for r in map(json.loads, open(f'{D}/diag/DIAG_S4.jsonl')):
    g = {d['j']: d for d in r['diag']}; u4 = np.array(g[4]['u'])
    ang = lambda j: float(np.degrees(np.arccos(np.clip(np.dot(u4, g[j]['u']), -1, 1)))) if j in g else None
    up = lambda j: float(np.degrees(np.arccos(np.clip(np.dot(np.array([0, 0, 1.0]), g[j]['u']), -1, 1)))) if j in g else None
    print(f"graine {r['i']} ok={r['ok']} why={r['why']} hmin={r['hmin_cont_m']} : rotation u4->u20 {ang(20):.1f} deg, ->u32 {ang(32):.1f}, ->u38 {ang(38) if ang(38) is None else round(ang(38),1)}")
    for j in (1, 4, 8, 12, 16, 20, 24, 28, 32, 36, 38):
        if j in g: d = g[j]; print(f"   j={j:2d} angle/u4 {ang(j):5.1f} deg | epar {d['epar_ug']:8.1f} ug  eperp {d['eperp_ug']:7.1f} ug  sig_par {d['sig_par_ug']:6.1f} ug  bh.u {d['bh_par_ug']:7.1f}  dh {d['dh']:.4f}  a {d['a']:.4f}")
    jmax = max(g); print(f"   dernier noeud journalise {jmax}")
