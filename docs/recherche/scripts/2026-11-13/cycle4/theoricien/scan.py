"""S2 : recherche 1-D sur l'instant d'allumage (t_lead) a h_p fixe, et meme balayage sur l'arc du joint.
python scan.py "NRHO L2" L2  -> scan_L2.jsonl"""
import sys, json, time, numpy as np
sys.argv = [sys.argv[0]] + sys.argv[1:3]
src = open(sys.argv[0].rsplit('/', 1)[0] + '/o9.py' if '/' in sys.argv[0] else 'o9.py').read().split('tic = time.time()')[0]
exec(src)
log = open(f'scan_{tag}.jsonl', 'w')
def emit(d): print(json.dumps(d), flush=True); log.write(json.dumps(d) + '\n'); log.flush()
d = np.load(f'joint_{tag}.npz'); tj, Xj = d['t'], d['X']
for dl in (-120.0, -90.0, -60.0, -30.0, 30.0):     # arc du joint, allumage tc + dl
    ti = tj[2] + dl; xi = seq.ball(Xj[1], tj[1], ti); r, _, _ = seq.brake(xi, np.linspace(ti, ti + 1800, 41), iters=40)
    emit(dict(label='jointarc', dl=dl, fuel_total=round(ld.m0 - r['m_end'], 3), feas=r['feas'], iters=r['iters'], cpu=r['cpu']))
yw = np.r_[0, 0, 0, tp]
for hp in (2.0, 5.0):
    y, err = target(hp, 0.0, yw); yw = y
    dv = float(np.linalg.norm(y[:3]) * L); m1 = ld.m0 * np.exp(-dv / (ld.isp * G0)); x1 = x0.copy(); x1[3:6] += y[:3]; x1[6] = np.log(m1)
    for tl in (930.0, 960.0, 990.0, 1020.0):
        ti = y[3] - tl; xi = seq.ball(x1, 0, ti); r, _, _ = seq.brake(xi, np.linspace(ti, ti + 1800, 41), iters=40)
        emit(dict(label='seq', hp=hp, t_lead=tl, dv_deorb_ms=round(dv, 3), fuel_total=round(ld.m0 - r['m_end'], 3), feas=r['feas'], iters=r['iters'], cpu=r['cpu'], nu=r['nu']))
