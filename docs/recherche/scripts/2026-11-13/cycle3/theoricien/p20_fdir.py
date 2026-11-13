"""P20 : coupure (P17) robuste a une panne franche d'altimetre. Jouet vertical 1-D, Monte Carlo vectorise.
Verite : h' = v, v' = T/m - g, m' = -T/(Isp g0) ; coupure a h_hat <= HC puis chute libre ; impact = |v| a h = 0.
Navigation : IMU (biais 1 mg, signe aleatoire) + recalage a gain fixe (K = 0.1 par pas de 0.2 s) sur les mesures acceptees.
Capteurs : A = lidar (sigma_h = 0.3 m + 0.2 %), B = radar dissemblable (0.5 m + 0.5 %), sigma_v = 0.05 m/s.
Pannes (sur A) : NOM ; IM1 = A muet des la porte ; IM2 = A biaise de +U(100,500) m + bruit 50 m (sigma_v 1 m/s) a partir
d'une altitude U(50, h0) ; IM2n = idem avec biais -U(20,200) m (lit trop bas) ; M1 = A sain mais erreur a priori de navigation : vrai = estime + U(200, 800) m (marche de terrain).
Logiques : BASE = A seul, porte d'innovation tau sur h ; CC = A + B, desaccord |hA - hB| > delta pendant 1 s sous h_check
-> stationnaire de confirmation 20 s, choix du capteur a residu le plus faible vs IMU (sinon le plus proche de l'a priori),
puis capteur unique ; capteur muet -> bascule immediate sur l'autre.
Guidage : v_ref = -min(v_desc, sqrt(VC^2 + 2 k a_net (h_hat - HC))), k = 0.5 ; coupure (h_c, v_c) = (5 m, 0.3 m/s) qui
satisfait la contrainte P17 (v_c + 3 sigma_v)^2 + 2 g (h_c + 3 sigma_h) <= 2^2 (sigma_h = 0.3 m, sigma_v = 0.05 m/s).
Succes : |v_impact| <= 2 m/s et ergols non epuises avant le contact (budget terminal ENCORE 54 kg, L4 30 kg [SUPPOSE]).
Variante : seuil programme en altitude delta_eff = max(delta, ksig * sigma_diff(h_hat)) (p20_sched.py).
Usage : python p20_fdir.py [N=200] -> p20_fdir.json"""
import sys, json, itertools, numpy as np
G = 0.1135; G0 = 9.80665; HC = 5.0; VC = 0.3; DT = 0.2; H0 = 1000.0; KPROF = 0.5; TCONF = 20.0; TMAX_SIM = 4000.0
LAND = dict(ENCORE=dict(m=2780.4, T=500., Tmin=150., isp=370., fuel=54.), L4=dict(m=700., T=500., Tmin=50., isp=320., fuel=30.))
SCEN = ['NOM', 'IM1', 'IM2', 'M1', 'IM2n']

def run(Ld, vdesc, logic, par, N, seed=0):
    rng = np.random.default_rng(seed)
    S = np.repeat(np.arange(5), N); n = len(S)
    m = np.full(n, Ld['m']); fuel0 = Ld['fuel']; an = Ld['T'] / Ld['m'] - G; ad = KPROF * an
    v0 = -min(vdesc, np.sqrt(VC ** 2 + 2 * ad * (H0 - HC)))
    h = np.full(n, H0); v = np.full(n, v0)
    hh = h + rng.normal(0, 10, n); vh = v + rng.normal(0, 0.1, n)
    hh[S == 3] = h[S == 3] - rng.uniform(200, 800, (S == 3).sum())
    bias = 9.80665e-3 * rng.choice([-1, 1], n)
    honset = np.where((S == 2) | (S == 4), rng.uniform(50, H0, n), np.where(S == 1, 2 * H0, -1.0))
    beta = np.where(S == 4, -rng.uniform(20, 200, n), rng.uniform(100, 500, n))
    alive = np.ones(n, bool); vimp = np.full(n, np.nan); burned = np.zeros(n); cut = np.zeros(n, bool); t = 0.0
    mode = np.zeros(n, int)          # 0 fusion A+B (ou A seul en BASE), 1 confirmation, 2 A seul, 3 B seul
    tconf = np.zeros(n); persist = np.zeros(n); hdet = np.zeros(n); accA = np.zeros((n, 3)); accB = np.zeros((n, 3))
    yA0 = np.zeros(n); yB0 = np.zeros(n); hprior = np.zeros(n); nalarm = np.zeros(n); thov = np.zeros(n)
    while alive.any() and t < TMAX_SIM:
        # --- mesures
        faultA = (S == 1) | (((S == 2) | (S == 4)) & (h <= honset))
        sA = 0.3 + 0.002 * h; sB = 0.5 + 0.005 * h
        yA = h + sA * rng.standard_normal(n); yAv = v + 0.05 * rng.standard_normal(n)
        m2 = ((S == 2) | (S == 4)) & faultA; yA[m2] = h[m2] + beta[m2] + 50 * rng.standard_normal(m2.sum()); yAv[m2] = v[m2] + rng.standard_normal(m2.sum())
        okA = ~(S == 1)
        yB = h + sB * rng.standard_normal(n); yBv = v + 0.05 * rng.standard_normal(n)
        # --- logique
        use_h = np.full(n, np.nan); use_v = np.full(n, np.nan)
        if logic == 'BASE':
            acc = okA & (np.abs(yA - hh) < par['tau'])
            use_h[acc] = yA[acc]; use_v[acc] = yAv[acc]
        else:
            # capteur muet -> B seul
            mode[(mode == 0) & ~okA] = 3
            dis = np.abs(yA - yB) > np.maximum(par['delta'], par.get('ksig', 0.0) * np.sqrt((0.3 + 0.002 * hh) ** 2 + (0.5 + 0.005 * hh) ** 2))
            act = (mode == 0) & (hh <= par['hcheck'])
            persist = np.where(act & dis, persist + DT, 0.0)
            trig = act & (persist >= 1.0)
            mode[trig] = 1; tconf[trig] = 0; hdet[trig] = hh[trig]; yA0[trig] = yA[trig]; yB0[trig] = yB[trig]; accA[trig] = 0; accB[trig] = 0
            hprior[trig] = hh[trig]; nalarm[trig] += 1
            f = mode == 0
            use_h[f] = 0.5 * (yA[f] + yB[f]); use_v[f] = 0.5 * (yAv[f] + yBv[f])
            c = mode == 1
            rA = (yA - yA0) - (hh - hdet); rB = (yB - yB0) - (hh - hdet)
            accA[c, 0] += 1; accA[c, 1] += rA[c]; accA[c, 2] += rA[c] ** 2
            accB[c, 1] += rB[c]; accB[c, 2] += rB[c] ** 2
            tconf[c] += DT
            done = c & (tconf >= TCONF)
            if done.any():
                k = accA[:, 0].clip(1)
                varA = accA[:, 2] / k - (accA[:, 1] / k) ** 2; varB = accB[:, 2] / k - (accB[:, 1] / k) ** 2
                pickA = np.where(varA * 4 < varB, True, np.where(varB * 4 < varA, False, np.abs(yA0 - hprior) <= np.abs(yB0 - hprior)))
                mode[done & pickA] = 2; mode[done & ~pickA] = 3
            a2 = mode == 2; use_h[a2] = yA[a2]; use_v[a2] = yAv[a2]
            b3 = mode == 3; use_h[b3] = yB[b3]; use_v[b3] = yBv[b3]
        # --- navigation (prediction IMU puis recalage)
        upd = ~np.isnan(use_h)
        # --- guidage
        vref = -np.minimum(vdesc, np.sqrt(VC ** 2 + 2 * ad * np.maximum(hh - HC, 0)))
        if logic == 'CC': vref = np.where(mode == 1, 0.0, vref)
        cut |= hh <= HC
        Tc = np.clip(m * (G + 0.5 * (vref - vh)), Ld['Tmin'], Ld['T'])
        Tc[cut | (burned >= fuel0)] = 0.0
        thov += DT * ((mode == 1) & alive)
        acc_true = Tc / m - G
        h_new = h + v * DT + 0.5 * acc_true * DT ** 2; v_new = v + acc_true * DT
        dm = Tc / (Ld['isp'] * G0) * DT
        hh = hh + vh * DT + 0.5 * (acc_true + bias) * DT ** 2; vh = vh + (acc_true + bias) * DT
        hh[upd] += 0.1 * (use_h[upd] - hh[upd]); vh[upd] += 0.1 * (use_v[upd] - vh[upd])
        hit = alive & (h_new <= 0)
        if hit.any():   # vitesse au contact (interpolation dans le pas)
            vimp[hit] = np.sqrt(np.maximum(v[hit] ** 2 - 2 * acc_true[hit] * h[hit], 0))
        h = np.where(alive, h_new, h); v = np.where(alive, v_new, v); m = np.where(alive, m - dm, m); burned += np.where(alive, dm, 0)
        alive &= ~hit; t += DT
    res = {}
    for i, sc in enumerate(SCEN):
        k = S == i; vi = vimp[k]
        okk = (vi <= 2.0) & (burned[k] < fuel0)
        res[sc] = dict(success=round(float(np.mean(okk)), 3), v_imp_med=round(float(np.nanmedian(vi)), 2) if np.isfinite(vi).any() else None,
                       v_imp_p95=round(float(np.nanpercentile(vi, 95)), 2) if np.isfinite(vi).any() else None, no_contact=float(np.mean(np.isnan(vi))),
                       fuel_mean=round(float(burned[k].mean()), 2), alarm_rate=round(float(np.mean(nalarm[k] > 0)), 3), hover_s=round(float(thov[k].mean()), 1))
    return res

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    out = []
    for name, Ld in LAND.items():
        for vd in (1.5, 3.0, 6.0):
            for tau in (5., 20., 50., 150., 500., 5000.):
                r = run(Ld, vd, 'BASE', dict(tau=tau), N); rec = dict(lander=name, logic='BASE', vdesc=vd, tau=tau, res=r); out.append(rec); print(json.dumps(rec), flush=True)
            for delta, hcheck in itertools.product((5., 20., 50., 150.), (150., 400., 1000.)):
                r = run(Ld, vd, 'CC', dict(delta=delta, hcheck=hcheck), N); rec = dict(lander=name, logic='CC', vdesc=vd, delta=delta, hcheck=hcheck, res=r); out.append(rec); print(json.dumps(rec), flush=True)
    json.dump(out, open(__file__.replace('.py', '.json'), 'w'), indent=1)
