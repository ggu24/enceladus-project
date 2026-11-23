# Previsions T/W (jouet, a ecrire AVANT les resultats de l'Ingenieur). Donnees : nominal L2 homotopie (fuel_deorb 5,439 kg, fuel_brake 211,335 kg),
# TB = 1800 s, Isp 370 s, g = 0,1135 m/s^2, sensibilite 2,5 kg / 60 s (QUESTIONS.md l. 74), beta 3 % (run_pil.sh), azc = 0,04 m/s^2 (mc_final_vert2.py l. 223).
import numpy as np
c = 370 * 9.80665; g = 0.1135; m0 = 3000 - 5.439; mb = 211.335; TB = 1800.0; beta = 0.02995
dv0 = c * np.log(m0 / (m0 - mb)); k = (2.5 / 60) * c / (m0 - mb)
print(f'dv freinage nominal 500 N = {dv0:.1f} m/s ; k = {k:.4f} m/s par s ({k/g:.2f} g)')
for T in (400, 500, 1000):
    N0 = T / (3000 * g); Nf = T / ((m0 - mb) * g); mdot = T / c
    mmax = mdot * TB
    print(f'\nT = {T} N : N0 = {N0:.2f} (fin {Nf:.2f}) ; 1-1/N0 = {1-1/N0:.3f} ; ergol max brulable en 1800 s = {mmax:.1f} kg (borne inf 500 N : {mb:.1f})')
    anet = T / (m0 - mb) - g; print(f'   a_max - g (fin) = {anet:.4f} ; a_net filet = min(azc, .) = {min(0.04, anet):.4f} ; v*(390 m) = {np.sqrt(1.5**2 + 2*min(0.04, anet)*390):.2f} m/s')
    for lab, Veq_t in (('perte sur TB', TB), ('perte sur t_eq', mb / (500 / c))):
        for kk in (k, 1.5 * k):
            Veq = dv0 - kk * Veq_t
            F = (1 - beta) * T; md = F / c
            ts = np.arange(600, 6000, 1.0); avail = c * np.log(m0 / (m0 - md * ts)); need = Veq + kk * ts
            ok = ts[avail >= need]
            if len(ok): tb = ok[0]; fuel = md * tb; print(f'   [{lab}, k={kk:.4f}] V_eq={Veq:.0f} m/s : t_b min (pleine poussee (1-beta)T) = {tb:.0f} s ({tb/45:.0f} intervalles de 45 s), ergol = {fuel:.0f} kg (+ deorb 5,4)')
