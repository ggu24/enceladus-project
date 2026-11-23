"""Diagnostic fbtrace (FBV_T400) : relevement de la borne azu et marge de poussee. Usage : python3 -I diag_fbv.py <FBV_T400.jsonl>"""
import json, sys
for l in open(sys.argv[1]):
    r = json.loads(l); c = r['fbtrace']['cols']; R = r['fbtrace']['rows']; ix = {k: i for i, k in enumerate(c)}
    up = [x for x in R if x[ix['azu']] > 0.04 + 1e-9]
    marge = [x[ix['umax']] - x[ix['gz_est']] for x in R]
    clip = sum(x[ix['uz_cmd']] < x[ix['uz_azc']] - 1e-9 for x in up)
    print(r['i'], 'pas', len(R), '| pas azu>azc :', len(up), '| dont uz ecrete par T_max (uz_cmd<uz_azc) :', clip,
          '| marge umax-g [m/s2] min %.4f max %.4f' % (min(marge), max(marge)), '| vz_est min', min(x[ix['vz_est']] for x in R))
