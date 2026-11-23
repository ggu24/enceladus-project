# Canal vertical 1-D du filet fb38=5 avec et sans fbv (mc_final_vert2.py du 23 c1, l. 240-252).
# s = vitesse de descente (>0). a_c = clip(kv*(s - vdz(h)), -azc, azu) ; azu = azc (fbv=0) ou max(azc, k*phi), phi=(s^2-v0^2)/(2 max(h-hf,1)) si s>v0.
# Realise : a = min(a_c, umax-g) - delta*(g + min(a_c,umax-g)) (deficit de poussee delta). Hypotheses : busy tout du long, pas d'erreur d'estime, m constante.
import numpy as np
kv, azc, umax, g = 0.3, 0.04, 0.1796, 0.1136   # umax = 500 N / 2784 kg ; g tel que umax-g = 0.066 (ana_fbv_sortie.txt : plafond net 0.0661)
amax = umax - g
def sim(h, s, fbv, k=1.5, v0=1.0, hf=20.0, delta=0.0, dt=0.05):
    while h > 0:
        vdz = np.clip((h - 40) / 40, 0, 2) if h >= 2 else 1.0
        azu = azc
        if fbv and s > v0: azu = max(azc, k * (s*s - v0*v0) / (2 * max(h - hf, 1.0)))
        ac = np.clip(kv * (s - vdz), -azc, azu); ac = min(ac, amax)
        a = ac - delta * (g + ac)
        s -= a * dt; h -= s * dt
        if h < 41 and abs(s) < 1e-3: return 0.0  # stationnaire : succes vertical
    return s
if __name__ == '__main__':
    print('amax = %.4f m/s2' % amax)
    for a in (0.04, 0.05, 0.055, 0.06, 0.066):
        print('a_net %.3f -> autorite horizontale sqrt(umax^2-(g+a)^2) = %.4f m/s2' % (a, np.sqrt(max(umax**2 - (g + a)**2, 0))))
    # 1) frontiere : pour h0 donne, plus grande s0 rattrapee (|s_td|<=1.5) par chaque loi, vs NSC physique sqrt(1.5^2+2 amax h0)
    for delta in (0.0, 0.02):
        am = amax - delta * (g + amax)
        print('delta', delta, 'amax_eff %.4f' % am)
        for h0 in (150, 250, 370, 410, 600):
            res = []
            for fbv in (0, 1):
                lo, hi = 0.5, 15.0
                for _ in range(30):
                    mid = (lo + hi) / 2
                    if sim(h0, mid, fbv, delta=delta) <= 1.5: lo = mid
                    else: hi = mid
                res.append(lo)
            an = azc - delta * (g + azc)
            print('  h0 %4d : s*_orig %.2f (NSC a_net %.2f) | s*_fbv %.2f (NSC phys %.2f ; CS fbv sqrt(1+2amax(h0-20)) %.2f)' % (
                h0, res[0], np.sqrt(2.25 + 2 * an * h0), res[1], np.sqrt(2.25 + 2 * am * h0), np.sqrt(1 + 2 * am * (h0 - 20))))
    # 2) invariant phi : a=k*phi => phi = phi0 (D/D0)^(k-1) ; verification numerique sur 3214 (370 m, 6.50 m/s)
    h, s, D0 = 370.0, 6.5, 350.0; phi0 = (s*s - 1) / (2 * D0); dt = 0.01
    while s > 2.3:
        phi = (s*s - 1) / (2 * (h - 20)); a = min(max(azc, 1.5 * phi), amax); s -= a * dt; h -= s * dt
    print('3214 jouet : phi0 %.4f, k*phi0 %.4f (> amax %.4f -> sature d abord) ; a s=2.3 : h %.1f m, phi %.4f' % (phi0, 1.5 * phi0, amax, h, (s*s-1)/(2*(h-20))))
