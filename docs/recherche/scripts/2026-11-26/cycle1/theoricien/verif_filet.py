"""Relecture numerique du lemme du filet (Appendice A du papier v0.4 ; LEMME_FILET.md du 23 nov., cycle 2).
Canal vertical 1-D de la loi codee (LEMME_FILET.md l. 10-19), etat parfait. Theoricien, 26 nov. 2026.
Verifie : (a) seuil de la couche limite du Lemma 2 (a_net/k_v ecrit, a_zc/k_v reel) ;
(b) Prop. 3 (i) sous deficit : a_realise >= a_req le long de l'arc ? epsilon effectif = delta (g + abar)/abar ;
(c) borne d'arret w_td^2 = w0^2 - 2 a h0 contre l'integration ; (d) identite (*).
"""
import numpy as np
g = 0.113; m = 2784.0; Tmax = 500.0; umax = Tmax / m
kv, azc, VG = 0.3, 0.04, 1.0
kfb, vfb, hfb = 1.5, 1.0, 20.0

def vdz(h):
    # 1-D : on suppose le recalage horizontal termine (non 'busy') sous 40 m -> consigne V_G
    return max(min(max((h - 40) / 40, 0), 2), VG)

def run(h0, w0, delta, fbv, dt=0.01, log=False):
    h, w = h0, w0; aphys = (1 - delta) * umax - g
    worst = np.inf; nsat_bl = 0; rows = []
    t = 0.0
    while h > 0 and w > -5 and t < 3000:
        t += dt
        abar = azc
        areq = None
        if fbv and w > vfb:
            areq = (w**2 - vfb**2) / (2 * max(h - hfb, 1))
            abar = max(azc, kfb * areq)
        ac = min(max(kv * (w - vdz(h)), -azc), abar)
        a = (1 - delta) * min(g + ac, umax) - g
        if areq is not None and h > hfb + 1 and areq <= aphys and ac >= abar - 1e-12:
            worst = min(worst, a - areq)   # seulement sur les instants satures (hypothese de Prop. 3 (i))
        if areq is not None and h > hfb + 1 and ac < abar - 1e-12:
            nsat_bl += 1
        if int(t / dt) % 10 == 0: rows.append((h, w, ac, abar, a))
        w -= a * dt; h -= w * dt
        if w < 0.05 and h > 1 and not fbv:
            pass
    return w, worst, rows, nsat_bl*dt

# (a) couche limite : a delta = 2 %, a_net = a_zc - delta (g + a_zc)
for delta in (0.0, 0.02):
    anet = min(azc - delta * (g + azc), (1 - delta) * umax - g)
    print(f"(a) delta={delta:.2f} : a_net={anet:.4f}, a_net/k_v={anet/kv:.3f} m/s, a_zc/k_v={azc/kv:.3f} m/s ; "
          f"pour w - v_dz dans ]{anet/kv:.3f}, {azc/kv:.3f}[ la commande k_v(w - v_dz) < a_zc : non saturee")

# (c) borne d'arret, loi a plafond fixe saturee depuis haut : comparer w_td integre a sqrt(w0^2 - 2 a_net h0)
for (h0, w0, delta) in ((150, 5.0, 0.0), (150, 5.0, 0.02), (370, 7.0, 0.02)):
    anet = min(azc - delta * (g + azc), (1 - delta) * umax - g)
    wtd, _, rows, _ = run(h0, w0, delta, fbv=False)
    pred = np.sqrt(max(w0**2 - 2 * anet * h0, 0))
    print(f"(c) h0={h0} w0={w0} delta={delta}: w_td integre={wtd:.3f}, borne sqrt(w0^2-2 a_net h0)={pred:.3f}")

# (b) Prop. 3 (i) avec fbv, deficit 0 / 2 / 5 %, etat de 3214 (370 m, 6,5 m/s) et quelques autres
for delta in (0.0, 0.02, 0.05):
    for (h0, w0) in ((370, 6.5), (300, 5.0), (500, 7.0), (200, 4.5)):
        aphys = (1 - delta) * umax - g
        areq0 = (w0**2 - vfb**2) / (2 * (h0 - hfb))
        wtd, worst, rows, tbl = run(h0, w0, delta, fbv=True)
        # altitude ou w atteint v_fb
        hstop = next((r[0] for r in rows if r[1] <= vfb + 0.05), None)
        eps_eff = max(delta * (g + r[3]) / r[3] for r in rows)
        print(f"(b) delta={delta:.2f} h0={h0} w0={w0}: a_req0={areq0:.4f} (a_phys={aphys:.4f}) "
              f"min(a - a_req) sature={worst:+.4f}, temps non sature (couche limite) au-dessus de h_fb={tbl:.0f} s, w<=v_fb+0,05 a h={hstop if hstop is None else round(hstop,1)} m, "
              f"w_td={wtd:.3f}, eps_eff max={eps_eff:.3f} (<= 1/3 ?)")

# (d) identite (*) : d a_req/dt = (w/D)(a_req - a), difference finie
h, w, a = 250.0, 6.0, 0.05; dt = 1e-6
areq = lambda h, w: (w**2 - vfb**2) / (2 * (h - hfb))
num = (areq(h - w * dt, w - a * dt) - areq(h, w)) / dt
print(f"(d) identite (*) : numerique {num:.6e}, formule {(w/(h-hfb))*(areq(h,w)-a):.6e}")

# (e) condition de Prop. 3 (ii) sous deficit : bar a >= u_max - g  <=>  (k_fb - 1) a_phys >= delta u_max
for delta in (0.02, 0.05, 0.10, 0.2):
    aphys = (1 - delta) * umax - g
    print(f"(e) delta={delta:.2f}: (k_fb-1) a_phys = {(kfb-1)*aphys:.4f} >= delta u_max = {delta*umax:.4f} ? {(kfb-1)*aphys >= delta*umax}")
