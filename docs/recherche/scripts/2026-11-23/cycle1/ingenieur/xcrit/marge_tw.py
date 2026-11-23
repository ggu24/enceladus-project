"""Marge verticale du filet (Theoricien/Experimentateur, Q99) au declenchement : m = h - (vz^2 - 1,5^2)/(2 a), a = azc = 0,04 m/s^2 et a = T_max/m - g (autorite physique, m ~ m0 - fuel_brk).
Usage : python3 -I marge_tw.py <jsonl> <T_max N>"""
import json, sys
T = float(sys.argv[2]); g = 0.1135
for l in open(sys.argv[1]):
    r = json.loads(l); f = r.get('fb38')
    if not f: continue
    m = 3000 - r['fuel_brk']; ap = T / m - g
    mg = lambda a: f['h_m'] - (f['vz'] ** 2 - 1.5 ** 2) / (2 * a)
    print('graine %d : h %.1f m, vz %.2f, vh %.2f m/s ; marge(azc=0,04) %+.0f m ; marge(T/m-g=%.3f) %+.0f m ; issue vz_td %.2f vh_td %.2f why %s' % (r['i'], f['h_m'], f['vz'], f['vh'], mg(0.04), ap, mg(ap), r['td']['vz'], r['td']['vh'], r['why']))
