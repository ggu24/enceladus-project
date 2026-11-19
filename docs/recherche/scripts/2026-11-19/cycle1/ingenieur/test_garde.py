"""[Ingenieur 19 nov. 2026 c1, Q69/Q70] Test du garde-fou de relaxation et de T_min terminal.
python test_garde.py <dossier contenant mc_final.py, mc_term_TR.py, seq.py, bstar.json, nominal_NRHO_L2_tmin0.6.pkl>  (depuis la racine du repo)
Un tirage (graine 1060, configuration A + tmin=0.6) avec it0=1 : le SCvx d'allumage est TRONQUE au 1er itere, cas jouet ou la
relaxation n'est pas exacte (Q69 : varsigma 0,6-0,95 au 1er itere). Mesure INDEPENDANTE du code teste (enveloppes autour de
M.step_dense et de scipy.integrate.solve_ivp) :
  (1) max varsigma_k sur toutes les commandes EXECUTEES (step_dense) <= 1e-4 ;
  (2) ||T||/T_max >= chi = 0,6 a chaque pas de la phase terminale / du filet (appels solve_ivp avec events).
Attendu : echec sur la copie du 18 (cycle3/ingenieur), succes sur la copie patchee."""
import sys, os, numpy as np
D = os.path.abspath(sys.argv[1]); sys.path.insert(0, D); MODE = sys.argv[2] if len(sys.argv) > 2 else 'run'
# MODE 'term' : cas jouet court (sans tirage) : M.terminal depuis 50 m a v_z = -0,3 m/s (plus lent que la consigne -1 m/s : la loi
# demande moins que le poids) et F.terminal_pv (filet, fb38=5) depuis 200 m, v_z = -2 m/s puis v_z = 0, 30 m de decalage horizontal ; masse 2772 kg.
CHI = 0.6; THR = 1e-4
sys.argv = ['x', 'scen=B', 'kappa=1.5', 'nav=ekf', 'soft=1', 'br=0.030', 'bv=0.0005', 'wg=0.1', 'htrn=30', 'ptrn=0.005', 'kp=0',
            'smap=40', 'smapz=60', 'orb=NRHO L2', 'beta=0.02995', 'bprof=' + D + '/bstar.json', 'ebias=1', 'fb38=5', 'tmin=%g' % CHI, 'it0=1']
import scipy.integrate as SI
import mc_final as F
M = F.M; ld, L, model = M.ld, M.L, M.model
EXE = []; TERM = []
_sd = M.step_dense


def sd(x, w, t0, t1, ns=90):
    a = ld.T_max / L * np.exp(-x[6]); EXE.append(((w[3] - np.linalg.norm(w[:3])) / a, np.linalg.norm(w[:3]) / a))
    return _sd(x, w, t0, t1, ns)


M.step_dense = sd
_si = SI.solve_ivp


def si(fun, span, y0, *a, **k):
    if 'events' in k:   # pas de M.terminal ou de F.terminal_pv
        y0 = np.asarray(y0, float); acc = fun(span[0], y0)[3:6] - model.f(y0, np.zeros(4))[3:6]
        TERM.append(np.linalg.norm(acc) / (ld.T_max / L * np.exp(-y0[6])))
    return _si(fun, span, y0, *a, **k)


SI.solve_ivp = si; F.solve_ivp = si   # mc_final importe solve_ivp au niveau du module (terminal_pv)
nom = M.nominal()
if MODE == 'term':
    Ci = np.linalg.inv(model.C); UH = M.UH; e1 = np.cross(UH, [1.0, 0, 0]); e1 /= np.linalg.norm(e1); fails = []
    for nm, h, vz, dh in (('terminal (<50 m)', 0.050, -0.3e-3, 0.0), ('filet terminal_pv', 0.200, -2e-3, 0.030), ('filet terminal_pv (v_z=0)', 0.200, 0.0, 0.030)):
        x = np.r_[Ci @ (h * UH + dh * e1), Ci @ (vz * UH), np.log(2772.0)]; del TERM[:]
        xf, td = (M.terminal(x, nom['t'][-1], np.zeros(6), kp=0.0) if nm.startswith('terminal') else
                  F.terminal_pv(x, nom['t'][-1], np.zeros(6), tmax=700.0, retarget=True, desc=True))
        th = np.array(TERM)
        print('%s : pose=%s t=%.1f s v_z=%s v_h=%s ; %d pas ; ||T||/T_max min %.4f max %.4f ; pas < chi : %d'
              % (nm, td['landed'], td['t_term'], td['vz'], td['vh'], len(th), th.min(), th.max(), int((th < CHI - 1e-6).sum())))
        if th.min() < CHI - 1e-6: fails.append('%s : ||T||/T_max = %.4f < chi' % (nm, th.min()))
        if not (td['landed'] and abs(td['vz']) <= 1.5): fails.append('%s : contact non conforme %s' % (nm, td))
    assert not fails, ' ; '.join(fails)
    print('OK'); sys.exit(0)
r = F.run(1060, nom)
g = np.array([e[0] for e in EXE]); th = np.array(TERM)
print('ok=%s why=%s fuel=%.3f vz=%s' % (r['ok'], r['why'], r['fuel'], r['td']['vz']))
print('commandes executees : %d ; max varsigma = %.3e ; noeuds > %g : %s' % (len(g), g.max(), THR, list(np.where(g > THR)[0])))
print('phase terminale/filet : %d pas ; min ||T||/T_max = %.4f ; pas < chi : %d' % (len(th), th.min() if len(th) else np.nan, int((th < CHI - 1e-6).sum())))
if 'gd' in r: print('garde-fou :', r['gd'], [p for p in r['gplan'] if p['act']])
fails = []
if g.max() > THR: fails.append('(1) commande executee avec varsigma = %.3e > %g' % (g.max(), THR))
if len(th) and th.min() < CHI - 1e-6: fails.append('(2) phase terminale : ||T||/T_max = %.4f < chi = %g' % (th.min(), CHI))
assert not fails, ' ; '.join(fails)
print('OK')
