"""Nombres sans dimension du banc P19 (analytique, aucune simulation). Usage : python structure.py
 h*      : altitude sous laquelle un danger de 0,5 m est resolu (pixel <= delta_c) au nadir : h* = delta_c / IFOV
 Pi_cov  : D_s / (h* tan(FOV/2)) ; > 1 => le relevé nadir au milieu ne resout PAS les deux sites a la fois
 Pi_tilt : 2 IFOV D_s / delta_c (pixel minimal en visee oblique depuis le milieu, atteint a h = D_s) ; > 1 => meme incline, impossible
 A_free  : aire libre certifiable attendue dans l'empreinte resolue au nadir (m^2) = f * (2 h* tan(FOV/2))^2, f = P(disque libre)
 Pi_reach: a_max T(h)^2 / (4 * 2 D_s) a l'altitude h = min(h*, D_s/tan(FOV/2)) : >= 1 => on peut encore changer de site apres le releve
 drift   : derive laterale pendant un releve de 2 s incline de 30 deg au quasi-stationnaire : 0.5 g tan(30) tau^2"""
import numpy as np
G = 0.1135; VD = 2.5; HT = 20.; t5 = np.tan(np.deg2rad(5.5)); dc = 0.15
def free_frac(dens, sig, kmar, rL=2.0):
    s = np.linspace(0.5, 10, 2000); lam = 1000 * dens * (9.5 / 9.8) / 125 ** 2
    return np.exp(-lam * np.pi * np.mean((rL + s / 2 + kmar * sig) ** 2))
print('drift 30deg 2s = %.3f m ; tilt pour a_lat = 0.6 : %.1f deg ; 0.12 : %.1f deg' % (0.5 * G * np.tan(np.pi / 6) * 4, np.degrees(np.arctan(0.6 / G)), np.degrees(np.arctan(0.12 / G))))
for ifov in (8.3e-5, 1e-4, 4e-4):
    hs = dc / ifov
    for dens in (1.0, 0.25):
        for kmar in (2, 4):
            f = free_frac(dens, 0.5, kmar); A = f * (2 * min(hs, 500) * t5) ** 2
            print(f'IFOV={ifov:.1e} h*={hs:6.0f} m dens={dens} kmar={kmar} f={f:.4f} A_free(empreinte resolue, h<=500)={A:8.1f} m2')
for Ds in (10, 20, 30, 60):
    for ifov in (1e-4, 4e-4):
        hs = dc / ifov; h = min(hs, Ds / t5, 500)
        for a, nm in ((0.6, 'L4'), (0.12, 'ENCORE'), (0.065, 'ENCOREeff')):
            T = max(h - HT, 0) / VD
            print(f'D_s={Ds:3d} IFOV={ifov:.0e} Pi_cov={Ds / (hs * t5):5.2f} Pi_tilt={2 * ifov * Ds / dc:5.3f} h={h:5.0f} {nm:9s} Pi_reach={a * T * T / 4 / (2 * Ds):7.2f}')
