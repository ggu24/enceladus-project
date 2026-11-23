# Canal vertical 1-D de la loi du filet fb38=5 (mc_final_vert2.py l. 223-256, desc=True, retarget=True) :
# v_dot = clip(kv*(-vdz(h) - v), -a_net, +a_net), a_net = min(azc, Tmax/m - g) ; vdz(h)=clip((h-40)/40,0,2) m/s tant que 'busy'.
# Hypotheses : busy tout le long (vh >= 0.2 m/s), biais d'estime et deficit delta negliges, g constant. Lecture : q99_sortie.txt.
import re, numpy as np, sys
kv, azc = 0.3, 0.04
def sim(h, v, anet=azc, dt=0.05):
    t = 0.0
    while h > 0 and t < 700:
        vdz = np.clip((h - 40) / 40, 0, 2)
        if h < 2: vdz = 1.0
        a = np.clip(kv * (-vdz - v), -anet, anet); v += a * dt; h += v * dt; t += dt
        if h > 0 and abs(v + 0) < 1e-3 and h < 41: return t, None  # stationnaire atteint -> succes vertical (descente ensuite a -VG)
    return t, v
src = sys.argv[1]
print('graine   h0     vz0  | t_term obs  vz_td obs | t_pred  vz_td pred | v*(h0)=sqrt(1.5^2+2 azc h0) | issue obs | pred')
for L in open(src):
    m = re.match(r'\s+(\d+) d .*? h\s+([\d.]+) vz\s+([-\d.]+) vh\s+([\d.]+) .*? t_term\s+([\d.]+) td.vz ([-\d.]+) td.vh ([\d.]+) -> (\w+)', L)
    if not m: continue
    s, h, vz, vh, tt, tdv, tdh, iss = m.groups(); h, vz = float(h), float(vz)
    tp, vp = sim(h, vz); vs = np.sqrt(1.5**2 + 2 * azc * h)
    pred = 'ECHEC_vz' if (vp is not None and abs(vp) > 1.5) else 'OK_vz'
    print(f'{s} {h:6.1f} {vz:6.2f} | {float(tt):7.1f} {float(tdv):7.2f} | {tp:7.1f} {"%.2f"%vp if vp is not None else "stat.":>7} | {vs:5.2f} | {iss:5} (td.vh {tdh}) | {pred}')
