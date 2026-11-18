"""critere principal (PROTOCOLE A10) : contact doux (|vz|<=1,5, vh<=0,5) ET h_min>10 m ET rh carte<100 m ET ergols<=274 kg ; secondaire = ok (site vrai)."""
import json, sys, numpy as np
for f in sys.argv[1:]:
    R = [json.loads(l) for l in open(f)]
    P = []; S = []; fu = []; mg = []
    for r in R:
        td = r.get('td', {}); ex = 'exc' in r
        p = (not ex) and td.get('landed') and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100 and r['fuel'] <= 274
        P.append(bool(p)); S.append(bool(r.get('ok'))); 
        if not ex: fu.append(r['fuel']); mg.append(r['marge_recov_s'] if r['marge_recov_s'] is not None else np.nan)
    fu = np.array(fu); mg = np.array(mg, float)
    print(f, 'n', len(R), 'principal', sum(P), 'secondaire(site vrai)', sum(S), 'echecs principal', [r['i'] for r, p in zip(R, P) if not p],
          'ergols moy %.1f min %.1f max %.1f' % (fu.mean(), fu.min(), fu.max()), 'marge reprise min %.0f s' % np.nanmin(mg))
