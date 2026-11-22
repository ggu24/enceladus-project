"""Jouet 1-D (vertical) de nurel global / local / doux (Theoricien, 22 nov. c1). Aucun lien avec mc_final_vert2.py (non lance).
Etat (h, v), pas dt, N noeuds ; u_k = acceleration de poussee REELLE planifiee (commande compensee u/(1-dhat), comme A'').
Plan j : min sum u dt + lam*(|nu_h|+|nu_v|) ; u_k <= c_k A ; h_N = nu_h, v_N = nu_v ; replanification tous les 4 noeuds (+ N-2).
Reserve beta_j : 3 % jusqu'au noeud 24, puis 2,31/1,60/0,81/0 aux noeuds 28/32/36/38 (bstar.json, NUREL_P25.md l.6), rapportee a N=40.
Verite : delta (deficit) ; dhat_j = delta - e_j, e_j = E0 pour j < 20 puis 0 (retard de dhat, cf. journal 21 nov. c3 sec.4) [SUPPOSE].
Execution : acceleration reelle = u_k (1-delta)/(1-dhat_j). Saut de navigation : l'estime de h est faux de +DH m jusqu'au noeud 28 (TRN), puis exact.
Variantes : A2 (A'') ; NG (nurel global : 1-dhat sur toute la queue) ; NL (local : 1-dhat sur [j, j+4), borne A'' au-dela) ;
NS (doux : 1-dhat partout, penalite exacte w_s*sum (u_k - c_k A)^+ au-dela de j+4, priorite sous nu).
(C) verifiee au replan suivant un declenchement : queue decalee du plan de recouvrement <= borne A'' restauree (s_r(k) >= reserve restauree)."""
import numpy as np, cvxpy as cp, sys
N, dt, A, g = 40, 10.0, 0.167, 0.113
def beta(j):
    return np.interp(j, [0, 24, 28, 32, 36, 38, 40], [0.03, 0.03, 0.0231, 0.0160, 0.0081, 0.0, 0.0])
RP = [0, 4, 8, 12, 16, 20, 24, 28, 32, 36, 38]
def solve(j, h, v, cap, soft=None, lam=1e3, ws=50.0):
    n = N - j; u = cp.Variable(n); H = cp.Variable(n + 1); V = cp.Variable(n + 1)
    cons = [H[0] == h, V[0] == v, u >= 0, u <= cap * A]
    cons += [H[1:] == H[:-1] + V[:-1] * dt + 0.5 * (u - g) * dt**2, V[1:] == V[:-1] + (u - g) * dt]
    nu = cp.abs(H[n]) + cp.abs(V[n]); wk = 1 + 0.01 * (N - j - np.arange(n)) / N   # preference faible pour la poussee tardive : plan en bang (coast puis pleine poussee) [SUPPOSE]
    obj = cp.sum(cp.multiply(wk, u)) * dt + lam * nu
    if soft is not None: obj += ws * dt * cp.sum(cp.pos(u - soft * A))
    pr = cp.Problem(cp.Minimize(obj), cons); pr.solve(solver=cp.CLARABEL)
    return u.value, float(nu.value)
def sim(h0, v0, delta, E0, DH, var, thr=1e-3):
    h, v = h0, v0; plan = None; trig = []; Cviol = 0; last = None; fuel = 0.0; nus = []
    for k in range(N):
        if k in RP:
            dhat = delta - (E0 if k < 20 else 0.0); hest = h + (DH if k < 28 else 0.0)
            a = min(1 - beta(k), 1 - dhat); cap = np.full(N - k, a)
            if last is not None:   # (C) : queue du plan de recouvrement sous la borne restauree
                jr, ur = last; tail = ur[k - jr:]
                if np.any(tail > a * A + 1e-9): Cviol += 1
                last = None
            u, nu = solve(k, hest, v, cap)
            if nu > thr and var != 'A2':
                trig.append(k); cap2 = np.full(N - k, 1 - dhat)
                if var == 'NG': u, nu = solve(k, hest, v, cap2)
                elif var == 'NL': cap2[4:] = a; u, nu = solve(k, hest, v, cap2)
                elif var == 'NS': soft = np.full(N - k, 10.0); soft[4:] = a; u, nu = solve(k, hest, v, cap2, soft=soft)
                last = (k, u.copy())
            nus.append(nu); plan = (k, u, dhat)
        jp, up, dh_ = plan; uk = up[k - jp] * (1 - delta) / (1 - dh_); fuel += uk * dt
        h, v = h + v * dt + 0.5 * (uk - g) * dt**2, v + (uk - g) * dt
    return dict(h=h, v=v, trig=trig, Cviol=Cviol, numax=max(nus), fuel=fuel)
if __name__ == '__main__':
    v0 = -15.0
    # h0 choisi pour que le nominal (delta=0, e=0) soit faisable mais serre sous 0,97 A
    for h0 in (2300.0, 2320.0, 2350.0, 2400.0, 2500.0):
        r = sim(h0, v0, 0.0, 0.0, 0.0, 'A2'); print(f'nominal h0={h0}: |h_N|={abs(r["h"]):.2f} m |v_N|={abs(r["v"]):.3f} nu_max={r["numax"]:.2e} fuel={r["fuel"]:.1f}')
    h0 = float(sys.argv[1]) if len(sys.argv) > 1 else 2300.0
    print(f'\nh0={h0}, v0={v0} ; succes = |h_N|<1 m et |v_N|<0,1 m/s')
    print(' delta  E0   DH |  A2              |  NG                         |  NL                         |  NS')
    for delta, E0, DH in [(0.0, 0.0, 0.0), (0.0, 0.0, 30.0), (0.02, 0.01, 0.0), (0.02, 0.01, 30.0), (0.02, 0.015, 0.0), (0.02, 0.015, 30.0), (0.02, 0.02, 30.0), (0.0, 0.01, 30.0), (0.02, 0.01, 60.0)]:
        line = f' {delta:.3f} {E0:+.3f} {DH:3.0f} |'
        for var in ('A2', 'NG', 'NL', 'NS'):
            r = sim(h0, v0, delta, E0, DH, var); ok = abs(r['h']) < 1 and abs(r['v']) < 0.1
            line += f' {"OK " if ok else "ECH"} nu{r["numax"]:.0e} trig{r["trig"]} C!{r["Cviol"]} |'
        print(line)
