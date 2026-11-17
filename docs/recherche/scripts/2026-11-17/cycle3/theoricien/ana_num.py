import json, sys, numpy as np
for l in open(sys.argv[1]):
    d = json.loads(l); print('graine', d['i'], 'ok', d['ok'], 'fuel', d['fuel'], 'appels sub', len(d['rec']))
    it_u, it_w, ts_u, ts_w = [], [], [], []
    for r in d['rec']:
        a, b = r['uni'], r['wk']
        it_u.append(a.get('it', np.nan)); it_w.append(b.get('it', np.nan)); ts_u.append(a.get('ts', np.nan)); ts_w.append(b.get('ts', np.nan))
        if r['caller'] == 'run' or a.get('nu', 0) > 1e-6 or b.get('nu', 0) > 1e-6:
            print('  %-6s j=%3s kk=%2s N=%2d | uni %s it=%s nu=%.1e@k%s fuel=%.3f gr=%.1fm gv=%.3f | wk %s it=%s nu=%.1e@k%s fuel=%.3f gr=%.1fm gv=%.3f' % (
                r['caller'], r['j'], r['kk'], r['N'], a['st'][:7], a.get('it'), a.get('nu', np.nan), a.get('kmax'), a.get('fuel', np.nan), a.get('gr_m', np.nan), a.get('gv', np.nan),
                b['st'][:7], b.get('it'), b.get('nu', np.nan), b.get('kmax'), b.get('fuel', np.nan), b.get('gr_m', np.nan), b.get('gv', np.nan)))
    print('  iterations Clarabel med uni %.0f / wk %.0f ; max %.0f / %.0f ; temps med %.3f / %.3f s' % (np.nanmedian(it_u), np.nanmedian(it_w), np.nanmax(it_u), np.nanmax(it_w), np.nanmedian(ts_u), np.nanmedian(ts_w)))
