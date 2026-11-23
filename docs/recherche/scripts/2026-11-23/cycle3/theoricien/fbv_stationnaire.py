"""Cycle 3 : bras A''+fbv, 25 filets : arret vertical (Prop. 3), altitude du stationnaire, erreur d'estime e_vz, contact 'occupe'. Lecture seule."""
import json, math
S2 = '/tmp/claude-0/-home-claude-enceladus-project/5ce9621c-5781-5a2f-b8a1-fa31ea61210d/scratchpad/cycle2/ingenieur/code/'
VFB, HFB, AZC, G = 1.0, 20.0, 0.04, 0.1133
F = {}
for f in ('FBV_V_q1.jsonl', 'FBV_V_q2.jsonl'):
    for l in open(S2 + f):
        r = json.loads(l); F[r['i']] = r
print('%5s %6s %5s %7s %7s %7s %6s %6s %7s %6s %6s %5s %5s %4s' % ('i', 'h0', 'w0', 'aphys', 'areq0', 'ratio', 'h@vfb', 'h_hov', 'e_vz', 'thov', 'tterm', 'vz', 'vh', 'busy'))
out = []
for i, r in sorted(F.items()):
    if not r.get('fb38'): continue
    c = r['fbtrace']['cols']; R = r['fbtrace']['rows']; ix = {k: j for j, k in enumerate(c)}
    b = r['fb38']; h0, w0 = b['h_m'], -b['vz']
    # a_phys : u_max(1-delta) - g, delta de vert ; u_max de la trace
    d = (r.get('vert') or {}).get('dthr', 0.0) or 0.0
    aphys = R[0][ix['umax']] * (1 - d) - R[0][ix['gz_est']]
    areq = (w0 ** 2 - VFB ** 2) / (2 * (h0 - HFB))
    hv = next((x[ix['h']] for x in R if -x[ix['vz']] <= VFB), float('nan'))
    hov = [x for x in R if abs(x[ix['vz_est']]) < 0.02]
    hh = hov[0][ix['h']] if hov else float('nan')
    ev = sum(x[ix['vz_est']] - x[ix['vz']] for x in hov) / len(hov) if hov else float('nan')
    thov = (hov[-1][ix['t']] - hov[0][ix['t']]) if hov else 0
    last = R[-1]
    print('%5d %6.1f %5.2f %7.4f %7.4f %7.3f %6.1f %6.1f %+7.3f %6.0f %6.1f %5.2f %5.2f %4d' % (i, h0, w0, aphys, areq, areq / aphys, hv, hh, ev, thov, r['td']['t_term'], -r['td']['vz'], r['td']['vh'], last[ix['busy']]))
    out.append((i, areq / aphys, hv, hh, ev, last[ix['busy']], r['td']['vh']))
print('max a_req0/a_phys = %.3f ; min h(w=v_fb) = %.1f m ; min h_hov = %.1f m' % (max(o[1] for o in out), min(o[2] for o in out), min(o[3] for o in out)))
print('contacts occupes (busy=1 a la derniere ligne) :', [(o[0], o[6]) for o in out if o[5]])
