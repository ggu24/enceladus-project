"""T/W du lander ENCORE tel que code (simulation/descent.py), aux gravites terrestre, lunaire, d'Encelade."""
import sys; sys.path.insert(0, '/home/claude/enceladus-project')
import numpy as np
from simulation.descent import Lander, G0
from simulation.saturn_enceladus import saturn_enceladus_cr3bp
from simulation import perturbations as pt
ld = Lander(); p = pt.SystemParams.from_cr3bp(saturn_enceladus_cr3bp())
gE = p.g0 * 1e3  # km/s^2 -> m/s^2
R = p.R * 1e3; GM = gE * R**2
print('Lander : m0 %.0f kg, m_dry %.0f kg, Isp %.0f s, T_max %.0f N, T_min %.0f N' % (ld.m0, ld.m_dry, ld.isp, ld.T_max, ld.T_min))
print('g_Encelade (GM/R^2, code) = %.4f m/s^2 ; R = %.1f km' % (gE, R / 1e3))
# pole Sud : maree de Saturne le long de z (k=1, comprime) et J2 ; ordre de grandeur
n = p.n
J2 = 0.0025
g_pole = gE * (1 + 1.5 * J2 * 2) + n**2 * R * 1e0  # J2 au pole : g(1+3 J2) ; maree hors plan : +n^2 z (rappel)
print('n = %.3e rad/s ; terme de maree au pole n^2 R = %.2e m/s^2 (%.3f %% de g)' % (n, n**2 * R, 100 * n**2 * R / gE))
print('g au pole avec J2 (1+3J2) et maree : %.4f m/s^2' % g_pole)
for nm, g in [('Terre 9,80665', G0), ('Lune 1,625', 1.625), ('Encelade GM/R^2', gE), ('Encelade pole (J2+maree)', g_pole)]:
    print('  T/W a %-26s : m0 %.4f | fin freinage 2783 kg %.4f | m_dry %.4f' % (nm, ld.T_max / (ld.m0 * g), ld.T_max / (2783 * g), ld.T_max / (ld.m_dry * g)))
for beta, m in [(0.03, 3000), (0.03, 2783), (0.0, 3000), (0.0, 2783)]:
    print('  n_eff = (1-beta) T/(m g_E), beta=%.2f, m=%d : %.3f' % (beta, m, (1 - beta) * ld.T_max / (m * gE)))
print('Poussee pour T/W = 1,5 a m0 (Encelade) : %.1f N ; a T/W terrestre 1,5 : %.0f N' % (1.5 * 3000 * gE, 1.5 * 3000 * G0))
print('Acceleration de poussee T/m0 = %.4f m/s^2 = %.2f mg_terre' % (ld.T_max / ld.m0, 1e3 * ld.T_max / ld.m0 / G0))
print('Debit max T/(Isp g0) = %.4f kg/s ; 274 kg a pleine poussee : %.0f s' % (ld.T_max / (ld.isp * G0), 274 / (ld.T_max / (ld.isp * G0))))
print('Erreur de la consigne : 500/(3000*0,113) = %.3f (et non 1475)' % (500 / (3000 * 0.113)))
