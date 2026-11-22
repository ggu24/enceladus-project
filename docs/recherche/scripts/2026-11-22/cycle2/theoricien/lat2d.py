"""Jouet 2-D (x horizontal, h vertical) du filet du noeud 38 (Theoricien, 22 nov. c2).
Question : depuis h0 = 390 m, vitesse laterale vx0, vitesse verticale vz0, quelle fraction d'autorite c* (||u|| <= c * a_max)
faut-il pour atteindre la porte (h_G, |x - x_G| <= w_r, |v - v_G| <= w_v) au temps restant T ?  min c (SOCP, quasi-convexe -> bissection).
x_G est libre (porte = point visé decalable) [variante 'xfree'] ou fixe a x_G = x0 + vx0*T/2 (cible dans la direction du mouvement) [SUPPOSE].
a_max = 0,1755 m/s^2 (fin de freinage, obs6.py AB), g = 0,1135. Usage : nice -n 19 python lat2d.py"""
import numpy as np, cvxpy as cp
AM, g = 0.1755, 0.1135
def feasible(c, h0, vx0, vz0, T, xG, hG=30.0, wr=10.0, wv=0.5, n=20):
    dt = T / n; u = cp.Variable((n, 2)); x = cp.Variable((n + 1, 4))
    cons = [x[0] == np.array([0, h0, vx0, vz0])]
    for k in range(n):
        cons += [x[k+1, 0] == x[k, 0] + x[k, 2]*dt + 0.5*u[k, 0]*dt**2, x[k+1, 1] == x[k, 1] + x[k, 3]*dt + 0.5*(u[k, 1]-g)*dt**2,
                 x[k+1, 2] == x[k, 2] + u[k, 0]*dt, x[k+1, 3] == x[k, 3] + (u[k, 1]-g)*dt, cp.norm(u[k]) <= c*AM, x[k+1, 1] >= hG - 1e-6]
    cons += [cp.abs(x[n, 1]-hG) <= 1.0, cp.abs(x[n, 2]) <= wv, cp.abs(x[n, 3]+1.0) <= wv]
    if xG is not None: cons += [cp.abs(x[n, 0]-xG) <= wr]
    p = cp.Problem(cp.Minimize(0), cons)
    try: p.solve(solver=cp.CLARABEL)
    except Exception:
        try: p.solve(solver=cp.ECOS)
        except Exception: return False
    return p.status in ('optimal', 'optimal_inaccurate')
def cstar(*a, **k):
    lo, hi = 0.3, 1.5
    if not feasible(hi, *a, **k): return np.inf
    for _ in range(22):
        m = 0.5*(lo+hi); lo, hi = (lo, m) if feasible(m, *a, **k) else (m, hi)
    return hi
print('c* = fraction minimale de a_max (0,1755) ; disponible au noeud 36-38 : 1 - beta - (delta - dhat) ~ 0,99-0,98')
for T in (90.0, 135.0, 180.0):
    for vz0 in (-5.0,):
        row = f'T={T:4.0f} s vz0={vz0}: '
        for vx0 in (0.0, 2.0, 4.0, 6.0, 8.0):
            cf = cstar(390.0, vx0, vz0, T, None); cx = cstar(390.0, vx0, vz0, T, vx0*T/2)
            row += f'| vx {vx0:.0f}: libre {cf:.3f} fixe {cx:.3f} '
        print(row)
# sensibilite : marge d'autorite consommee par 1 % de vitesse laterale non prevue
print('\nderivee dc*/dvx autour de vx=6 (cible fixe x0 + vx_plan*T/2 avec vx_plan = 6 : ecart lateral non prevu dvx)')
for T in (90.0, 135.0):
    for dvx in (0.0, 0.5, 1.0):
        print(f' T={T:.0f} dvx={dvx}: c* = {cstar(390.0, 6.0+dvx, -5.0, T, 6.0*T/2):.3f}')
