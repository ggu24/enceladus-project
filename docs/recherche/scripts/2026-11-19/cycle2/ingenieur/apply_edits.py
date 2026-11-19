import sys
p = sys.argv[1] + '/mc_final_vert2.py'; s = open(p).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:60], s.count(a)); s = s.replace(a, b)
# --- dhat : options (dhat=1 compensation seule, dhat=2 borne de planification + compensation)
rep("DHAT = int(kw.get('dhat', 0)); DHG = float(kw.get('dhg', 0.5)); DH = [0.0]; DHT = []",
    "DHAT = int(kw.get('dhat', 0)); DHG = float(kw.get('dhg', 0.5)); DH = [0.0]; DHT = []\n"
    "DH0 = float(kw.get('dh0', 0.0)); DHM = float(kw.get('dhm', 0.0)); DHS = float(kw.get('dhs', 0.005))   # [Ingenieur 19 nov. c2, A'] init., marge ajoutee a delta_hat dans la borne, seuil de replanification SCvx\n"
    "DHP = [0.0]; DHLOG = []   # [c2] delta_hat utilise par le dernier plan ; journal (j, delta_hat, borne, mode)")
# --- garde-fou : tfloor dans le filet et la phase terminale (copie terminal_v)
rep("        u = Ci @ (uz * UH + uhv); nu_ = np.linalg.norm(u)\n        w = np.r_[u, nu_]; p = np.exp(x[6]) * wtrue(w, x)",
    "        u = Ci @ (uz * UH + uhv); nu_ = np.linalg.norm(u)\n        u, nu_ = M.tfloor(u, umax)   # [19 c1, Q70] T_min dans le filet\n        w = np.r_[u, nu_]; p = np.exp(x[6]) * wtrue(w, x)")
rep("        if nu_ > umax: u = u * umax / nu_; nu_ = umax\n        w = np.r_[u, nu_]; p = np.exp(x[6]) * wtrue(w, x)",
    "        if nu_ > umax: u = u * umax / nu_; nu_ = umax\n        u, nu_ = M.tfloor(u, umax)   # [19 c1]\n        w = np.r_[u, nu_]; p = np.exp(x[6]) * wtrue(w, x)")
# --- garde-fou : allumage
rep("""    TF = M.TF; BETA = M.BETA; TF[0] = 1.0 - BETA
    tic = time.time()
    X, W, it0, nu0 = M.scvx(t, xh0, nom['X'], nom['W'], iters=int(kwm.get('it0', 12)))
    fuel_plan0 = float(ld.m0 - np.exp(X[-1, 6]))
    replan = set(range(4, N - 3, 4)) | ({N - 2} if not NO38 else set())
""", """    TF = M.TF; BETA = M.BETA; TF[0] = 1.0 - BETA
    EXE = []; del M.GAPS[:]
    del M.GTR[:]; del M.TTR[:]; GD = dict(n_check=0, n_bad=0, a=0, b=0, c=0, c_nodes=0); GPL = []   # [19 c1] garde-fou : compteurs, max varsigma par plan
    DH[0] = DH0; DHP[0] = DH0 if DHAT == 2 else 0.0; del DHLOG[:]; NSCV = [0]   # [c2] delta_hat initial (dh0) ; borne d'allumage (1-beta)(1-dh0)
    if DHAT == 2: TF[0] = (1.0 - BETA) * (1.0 - min(DH0 + DHM, 0.2)); M.DHF[0] = 1.0 - min(DH0 + DHM, 0.2)
    else: M.DHF[0] = 1.0
    tic = time.time()
    M.CTX[0] = 0
    X, W, it0, nu0 = M.scvx(t, xh0, nom['X'], nom['W'], iters=int(kwm.get('it0', 12)))
    replan = set(range(4, N - 3, 4)) | ({N - 2} if not NO38 else set())
    nxt = lambda j: min([q for q in replan if q > j] + [N]) - j   # nombre de commandes executees avant la prochaine replanification

    def guard(j, X, W, x0, Dj=None, prev=None):
        \"\"\"[19 c1, Q69] refuse d'executer un plan dont max varsigma > gthr sur la fenetre executee ; replis (a) SCvx/RTI prolonge,
        (b) plan precedent (decale) s'il est exact sur la fenetre, (c) projection M.project (declaree).\"\"\"
        nw = nxt(j); g0 = M.gap_win(X, W, nw); GD['n_check'] += 1; rec = dict(j=j, g=g0, act=None)
        if g0 > M.GTHR and M.GUARD:
            GD['n_bad'] += 1
            if Dj is None: Xa, Wa, _, _ = M.scvx(t, x0, X, W, iters=M.GEXTRA)
            else:
                Xa, Wa = X, W
                for _ in range(M.GEXTRA):
                    st_, Xn_, Wn_, nu_, _ = M.sub(t[j:], x0, Xa, Wa, Dj)
                    if Xn_ is None: break
                    Xa, Wa = Xn_, Wn_
                    if M.gap_win(Xa, Wa, nw) <= M.GTHR and nu_ < 1e-6: break
            if M.gap_win(Xa, Wa, nw) <= M.GTHR: X, W = Xa, Wa; GD['a'] += 1; rec['act'] = 'a'
            elif prev is not None and M.gap_win(prev[0], prev[1], nw) <= M.GTHR: X, W = prev; GD['b'] += 1; rec['act'] = 'b'
            else: W, nm = M.project(X, W, nw); GD['c'] += 1; GD['c_nodes'] += nm; rec['act'] = 'c'
            rec['g_after'] = M.gap_win(X, W, nw)
        GPL.append(rec); return X, W
    X0G = (X.copy(), W.copy()); X, W = guard(0, X, W, xh0)
    fuel_plan0 = float(ld.m0 - np.exp(X[-1, 6]))
""")
# --- borne de planification avec delta_hat aux replanifications
rep("""            if BPROF is not None: TF[0] = 1.0 - BPROF[j]
            xhj = est(xt, j) if NAV == 'gm' else xh.copy()""",
"""            if BPROF is not None: TF[0] = 1.0 - BPROF[j]
            MODE = 'rti'
            if DHAT == 2:   # [c2, A'] borne (1-beta_j)(1-delta_hat)T_max (et T_min (1-delta_hat)) : plan en poussee REELLE, commande u/(1-delta_hat)
                dpl = float(min(DH[0] + DHM, 0.2)); TF[0] = TF[0] * (1.0 - dpl); M.DHF[0] = 1.0 - dpl
                if abs(dpl - DHP[0]) > DHS: MODE = 'scvx'   # saut de borne > DHS : nominal replanifie (SCvx complet) au lieu de l'iteration RTI
                DHP[0] = dpl; DHLOG.append((j, round(dpl, 5), round(TF[0], 5), MODE))
            xhj = est(xt, j) if NAV == 'gm' else xh.copy()""")
rep("""            Xo, Wo = X.copy(), W.copy()   # plan precedent (decale), pour le repli R2
            KM = int(kwm.get('kmaxl', kwm.get('kmax', 3))) if j >= N - 4 else int(kwm.get('kmax', 3))   # R3 : SCvx (kmaxl iterations) aux 2 dernieres replanifications (36, 38)
            for k_ in range(KM):""",
"""            Xo, Wo = X.copy(), W.copy()   # plan precedent (decale), pour le repli R2
            M.CTX[0] = j
            KM = int(kwm.get('kmaxl', kwm.get('kmax', 3))) if j >= N - 4 else int(kwm.get('kmax', 3))   # R3 : SCvx (kmaxl iterations) aux 2 dernieres replanifications (36, 38)
            if MODE == 'scvx':   # [c2] nominal replanifie : SCvx converge sur t[j:] depuis le plan courant (meme logique que l'allumage)
                Xn, Wn, kk, nuv = M.scvx(t[j:], xhj, Xs, W, iters=int(kwm.get('it0', 12))); X, W = Xn, Wn; nrti += kk; NSCV[0] += 1; KM = 0
            for k_ in range(KM):""")
rep("""            if j in fbn and (Xn is None or not (nuv <= FBTH)): TRIG[0] = j
""", """            if j in fbn and (Xn is None or not (nuv <= FBTH)): TRIG[0] = j
            if TRIG[0] is None: X, W = guard(j, X, W, xhj, Dj, (Xo, Wo))   # [19 c1] (si le filet se declenche, le plan n'est pas execute)
""")
rep("""        wj = W[0].copy()
        if NAV == 'ekf' and SUB > 1:""", """        wj = W[0].copy()
        if True:   # [19 c1] commande executee (plan) : fraction de poussee ||T||/T_max et ecart de relaxation
            EXE.append((float(np.linalg.norm(wj[:3]) / (ld.T_max / L * np.exp(-xt[6]))), float((wj[3] - np.linalg.norm(wj[:3])) / (ld.T_max / L * np.exp(-xt[6])))))
        if NAV == 'ekf' and SUB > 1:""")
rep("""    if DHAT: out.update(dhat=1, dh_final=DH[0], dh_trace=DHT[::4])
""", """    if DHAT: out.update(dhat=DHAT, dh_final=DH[0], dh_trace=DHT[::4], dh_all=DHT, dh_plan=DHLOG, n_scvx_replan=NSCV[0], dhg=DHG, dh0=DH0, dhm=DHM)
    # [19 c1, Q69/Q70] champs du garde-fou (les champs d'origine sont inchanges)
    gt = M.GTR
    out.update(guard=M.GUARD, gthr=M.GTHR, tterm=M.TTERM, gd=GD, gplan=[dict(r, g=float('%.3g' % r['g'])) for r in GPL],
               gap_sub_max=max(g[2] for g in gt), gap_sub_n=len(gt), gap_it1_max=max([g[2] for g in gt if g[0] == 0 and g[1] == 0] or [None]),
               gap_scvx0_final=float(M.relax_gap(*X0G).max()),
               gap_exe_max=float(max(e[1] for e in EXE)), thr_exe_min=float(min(e[0] for e in EXE)), n_exe_gap=int(sum(e[1] > M.GTHR for e in EXE)),
               thr_exe_max=float(max(e[0] for e in EXE)),
               thr_term=dict(n=len(M.TTR), min=round(min(M.TTR), 4), max=round(max(M.TTR), 4)) if M.TTR else None)
""")
open(p, 'w').write(s)
# --- mc_term_TR : facteur (1-delta_hat) sur la borne basse T_min
p = sys.argv[1] + '/mc_term_TR.py'; s = open(p).read()
rep("            cons += [sg[k] >= TMIN * ld.T_max / L * np.exp(-zr) * (1 - dz + (0 if TMINLIN else 0.5 * cp.square(dz)))]",
    "            cons += [sg[k] >= DHF[0] * TMIN * ld.T_max / L * np.exp(-zr) * (1 - dz + (0 if TMINLIN else 0.5 * cp.square(dz)))]   # [19 c2] DHF = 1 - delta_hat (dhat=2), 1 sinon")
rep("GTR = []; CTX = ['?']; LASTG = [None]", "GTR = []; CTX = ['?']; LASTG = [None]\nDHF = [1.0]   # [Ingenieur 19 nov. c2, A'] facteur (1 - delta_hat) de la borne basse T_min (fixe par mc_final_vert2.py, dhat=2)")
rep("        if nu_ >= TMIN * a or nu_ < 1e-15: W[k, 3] = nu_", "        if nu_ >= DHF[0] * TMIN * a or nu_ < 1e-15: W[k, 3] = nu_")
open(p, 'w').write(s)
print('ok')
