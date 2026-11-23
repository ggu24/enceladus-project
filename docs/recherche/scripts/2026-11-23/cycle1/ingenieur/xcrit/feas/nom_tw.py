"""Calcule (ou relit) le nominal pour des options T/W donnees, SANS tirage MC, et compare a un nominal de reference.
Usage (depuis la racine du depot) : nice -n 10 python <dossier>/nom_tw.py orb="NRHO L2" [tmax=..] [tb=..] [tlead=..] [ref=<pkl>]
Imprime : fichier cache, r (iters, cpu, feas, nu, fuel_brake, m_end), temps ; si ref : ecarts max |t|, |X|, |W|, |xi| et egalite exacte."""
import sys, os, time, pickle
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ref = [a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('ref=')]
sys.argv = [sys.argv[0]] + [a for a in sys.argv[1:] if not a.startswith('ref=')]
import mc_term_TR as M
t0 = time.time(); d = M.nominal()
print('T_max %.1f N, TB %.0f s, TLEAD %.0f s, cache %s, %.1f s' % (M.ld.T_max, M.TB, M.TLEAD, os.path.basename(M.NOM), time.time() - t0))
print('r :', {k: v for k, v in d['r'].items() if not hasattr(v, 'shape')}, 'fuel_deorb %.3f' % d['fuel_deorb'])
if ref:
    e = pickle.load(open(ref[0], 'rb')); same = True
    for k in ('t', 'X', 'W', 'xi'):
        a, b = np.asarray(d[k]), np.asarray(e[k]); df = float(np.abs(a - b).max()) if a.shape == b.shape else float('inf'); same &= bool(df == 0)
        print('  %s : forme %s, ecart max %.3e' % (k, a.shape, df))
    print('NOMINAL IDENTIQUE' if same else 'NOMINAL DIFFERENT'); sys.exit(0 if same else 1)
