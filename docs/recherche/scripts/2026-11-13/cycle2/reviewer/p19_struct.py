"""P19 -- semi-analytic check of 'inspect' vs 'hedge (DDTO)' vs 'nadir + single commit'.
Reviewer, cycle 2, 13 Nov 2026.  Exploratory, not tested.

Model (1-D lateral, two candidate sites at x = +D (A) and x = -D (B)):
- vertical: h(t) = h0 - vbar*t  (constant mean descent speed, no hover) -> t_go = h/vbar
- lateral: double integrator |u| <= a (lateral authority), start at rest at x = 0
- sensor: one map per dt; a site is 'seen' if it is in the pointable cone
    tilt allowed:  |x_site - x| <= h*tan(theta_max)
    nadir only:    |x_site - x| + rho <= h*tan(fov/2)
  detection prob of a hazard if present: P_c(r), r = slant range; best look counts
  (no false alarm).  Prior: each site unsafe with prob p, independent.
- decision rule: flagged -> other site; none flagged -> site with higher P_c (lower posterior)
- policies:
    H (DDTO + tilted looks): hold x=0, commit at last instant both sites reachable
    N (SPLICE-like): hold x=0, nadir looks only, commit at same instant
    I (inspect A): leave x=0 at t0 toward A (rest-to-rest bang-bang), decide at last
      instant B still reachable; t0 optimised on a grid.
Prediction (rest approx.): moving toward A lowers the slant range to A at the B-deadline
iff Pi = a*D/vbar^2 > 2; the gain is non-zero only if P_c varies between the hedge
range r_H = sqrt(h_R^2 + D^2), h_R = 2*vbar*sqrt(D/a), and the inspect range.
"""
import json, math, itertools, sys
import numpy as np

TAN_FOV2 = math.tan(math.radians(5.5))   # 11 deg full FOV (ELSA / TSL fine mode)
TAN_TMAX = math.tan(math.radians(45.0))  # TSL HDA at 45 deg
RHO = 5.0                                # landing-ellipse radius around site (m) [SUPPOSE]


def mintime(e, v, a):
    """min time to bring double integrator (pos error e, vel v) to (0,0) with |u|<=a"""
    s = e + v * abs(v) / (2 * a)
    if abs(s) < 1e-12:
        return abs(v) / a
    if s > 0:
        return (v + 2 * math.sqrt(a * e + v * v / 2)) / a
    return (-v + 2 * math.sqrt(-a * e + v * v / 2)) / a


def Pc_logistic(r, rq):
    return 1.0 / (1.0 + math.exp(min(50.0, (r - rq) / (0.1 * rq))))


def Pc_linear(r, rq):  # detection decays linearly to 0 at 2*rq
    return max(0.0, min(1.0, 1.0 - (r - 0.5 * rq) / (1.5 * rq)))


def success(qA, qB, p, reachB=True, reachA=True):
    """analytic success prob of the flag/posterior decision rule"""
    P = 0.0
    for uA, uB in itertools.product([0, 1], [0, 1]):
        pt = (p if uA else 1 - p) * (p if uB else 1 - p)
        # detection outcomes
        for fA, fB in itertools.product([0, 1], [0, 1]):
            if (fA and not uA) or (fB and not uB):
                continue
            pf = 1.0
            if uA:
                pf *= qA if fA else 1 - qA
            if uB:
                pf *= qB if fB else 1 - qB
            if fA and fB:
                choice = None
            elif fA:
                choice = 'B' if reachB else 'A'
            elif fB:
                choice = 'A' if reachA else 'B'
            else:
                choice = 'A' if (qA >= qB or not reachB) else 'B'
                if not reachA:
                    choice = 'B'
            ok = (choice == 'A' and not uA) or (choice == 'B' and not uB)
            P += pt * pf * ok
    return P


def run_case(D, a, vbar, rq, p=0.3, h0=1500.0, dt=0.25, Pc=Pc_logistic):
    T = h0 / vbar
    ts = np.arange(0.0, T, dt)
    hs = h0 - vbar * ts
    # ---- hedge / nadir: hold x=0, deadline both reachable
    tdead = T - 2 * math.sqrt(D / a)
    if tdead <= 0:
        return None
    mask = ts <= tdead
    h_ok = hs[mask]
    rH = math.sqrt(h_ok[-1] ** 2 + D ** 2) if np.any(D <= h_ok * TAN_TMAX) else math.inf
    vis_n = h_ok[(D + RHO) <= h_ok * TAN_FOV2]
    rN = math.sqrt(vis_n[-1] ** 2 + D ** 2) if vis_n.size else math.inf
    qH = Pc(rH, rq) if rH < math.inf else 0.0
    qN = Pc(rN, rq) if rN < math.inf else 0.0
    PH = success(qH, qH, p)
    PN = success(qN, qN, p)
    # ---- inspect A: depart at t0, rest-to-rest bang-bang to x=D
    tau = 2 * math.sqrt(D / a)   # transfer duration
    best = (PH, None, rH, rH)
    bestN = PN
    def mt(e, v):  # vectorised mintime
        sw = e + v * np.abs(v) / (2 * a)
        t1 = (v + 2 * np.sqrt(np.maximum(a * e + v * v / 2, 0))) / a
        t2 = (-v + 2 * np.sqrt(np.maximum(-a * e + v * v / 2, 0))) / a
        return np.where(sw > 0, t1, t2)
    tgo = hs / vbar
    for t0 in np.linspace(0.0, tdead, 120):
        s = ts - t0
        x = np.where(s <= 0, 0.0, np.where(s <= tau / 2, 0.5 * a * s * s,
             np.where(s <= tau, D - 0.5 * a * (tau - s) ** 2, D)))
        v = np.where(s <= 0, 0.0, np.where(s <= tau / 2, a * s, np.where(s <= tau, a * (tau - s), 0.0)))
        bad = mt(x + D, v) > tgo
        if not bad.any():
            continue
        k = int(np.argmax(bad))
        if k == 0:
            continue
        hh, xx = hs[:k], x[:k]
        mA = np.abs(D - xx) <= hh * TAN_TMAX
        mB = np.abs(-D - xx) <= hh * TAN_TMAX
        rA = float(np.min(np.hypot(hh[mA], D - xx[mA]))) if mA.any() else math.inf
        rB = float(np.min(np.hypot(hh[mB], D + xx[mB]))) if mB.any() else math.inf
        qA = Pc(rA, rq) if rA < math.inf else 0.0
        qB = Pc(rB, rq) if rB < math.inf else 0.0
        PI = success(qA, qB, p)
        if PI > best[0] + 1e-12:
            best = (PI, float(t0), rA, rB)
        nA = np.abs(D - xx) + RHO <= hh * TAN_FOV2
        nB = np.abs(-D - xx) + RHO <= hh * TAN_FOV2
        rAn = float(np.min(np.hypot(hh[nA], D - xx[nA]))) if nA.any() else math.inf
        rBn = float(np.min(np.hypot(hh[nB], D + xx[nB]))) if nB.any() else math.inf
        PIn = success(Pc(rAn, rq) if rAn < math.inf else 0.0, Pc(rBn, rq) if rBn < math.inf else 0.0, p)
        bestN = max(bestN, PIn)
    PI, t0, rA, rB = best
    hR = 2 * vbar * math.sqrt(D / a)
    Pi = a * D / vbar ** 2
    return dict(D=D, a=a, vbar=vbar, rq=rq, p=p, Pi=Pi, hR=hR, rH=rH, rN=rN,
                rA=rA, rB=rB, PH=PH, PN=PN, PI=PI, t0=t0,
                gain_I_vs_H=PI - PH, gain_I_vs_N=PI - PN, PIn=bestN, gain_In_vs_N=bestN - PN,
                Phi=(D + RHO) / (rq * TAN_FOV2),
                pred_inspect_helps=bool(Pi > 2))


if __name__ == '__main__':
    law = sys.argv[1] if len(sys.argv) > 1 else 'logistic'
    Pc = Pc_logistic if law == 'logistic' else Pc_linear
    out = []
    for a in [0.12, 0.45, 0.8]:
        for vbar in [1.0, 2.0, 4.0]:
            for D in [10, 30, 60, 100, 200, 400]:
                for rq in [30, 60, 100, 200, 500, 1300]:
                    r = run_case(D, a, vbar, rq, Pc=Pc)
                    if r:
                        out.append(r)
    json.dump(out, open(f'p19_struct_{law}.json', 'w'), indent=1)
    # summary
    print('law', law, 'cases', len(out))
    print(' a    vb   D    rq    Pi    hR    rH    rA    PN    PH    PI   gain(I-H)')
    for r in out:
        if r['gain_I_vs_H'] > 0.005 or (r['rq'] in (500, 1300) and r['D'] in (30, 60)):
            print(f"{r['a']:.2f} {r['vbar']:.0f} {r['D']:4d} {r['rq']:5d} {r['Pi']:6.1f} {r['hR']:5.0f} "
                  f"{r['rH']:5.0f} {r['rA']:5.0f} {r['PN']:.3f} {r['PH']:.3f} {r['PI']:.3f} {r['gain_I_vs_H']:+.3f}")
    # check of prediction
    pos = [r for r in out if r['gain_I_vs_H'] > 1e-3]
    viol = [r for r in pos if not r['pred_inspect_helps']]
    print('cases with gain>0.1pt:', len(pos), ' of which Pi<=2 (prediction violated):', len(viol))
    real = [r for r in out if r['rq'] >= 500 and r['D'] <= 60]
    print('realistic (rq>=500, D<=60): max gain I-H =', max(r['gain_I_vs_H'] for r in real),
          ' max gain I-N =', max(r['gain_I_vs_N'] for r in real),
          ' min PH =', min(r['PH'] for r in real), ' min PN =', min(r['PN'] for r in real),
          ' max gain Inadir-N =', max(r['gain_In_vs_N'] for r in real))
    print('NADIR-ONLY sensor (3-DoF body-fixed, no tilt): gain of nadir-inspect over nadir-hedge')
    print(' a    vb   D    rq   Phi   PN    PIn   gain')
    for r in out:
        if r['rq'] in (100, 500, 1300) and r['D'] in (10, 30, 60, 100):
            print(f"{r['a']:.2f} {r['vbar']:.0f} {r['D']:4d} {r['rq']:5d} {r['Phi']:5.2f} {r['PN']:.3f} {r['PIn']:.3f} {r['gain_In_vs_N']:+.3f}")
    pos = [r for r in out if r['gain_In_vs_N'] > 1e-3]
    print('nadir: cases gain>0.1pt', len(pos), ' with Phi<=1:', sum(r['Phi'] <= 1 for r in pos))
