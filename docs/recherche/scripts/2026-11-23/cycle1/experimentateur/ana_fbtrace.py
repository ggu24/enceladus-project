"""Q99 (23 nov.) : resume des traces du filet (fbtrace) : saturation azc, ||T||/T_max, autorite verticale inutilisee."""
import json, sys, numpy as np
REF = {json.loads(l)['i']: json.loads(l) for l in open('/home/claude/enceladus-project/docs/recherche/scripts/2026-11-22/confirmatoire/res/CONF3_A2.jsonl')}
for f in sys.argv[1:]:
    print('==', f)
    for l in open(f):
        r = json.loads(l); c = r['fbtrace']['cols']; A = np.array([[float(v) for v in row] for row in r['fbtrace']['rows']]); k = {n: A[:, j] for j, n in enumerate(c)}
        ref = REF[r['i']]; same = (ref['td'] == r['td'] and ref['fuel'] == r['fuel'])
        net_c = k['uz_cmd'] - k['gz_est']; net_r = k['uz_reel'] - k['gz_est']; dispo = k['umax'] - k['gz_est']   # m/s^2 ; dispo = plafond net vertical (T_max tout vertical)
        sat = np.abs(k['uz_azc'] - k['uz_kv']) > 1e-6   # l'ecretage azc a agi
        brake = k['vz'] < -1.5
        tb = k['t'][brake]; j1 = int(np.argmax(~brake)) if (~brake).any() else len(brake)
        print('  %d  td vz %+.3f vh %.3f fuel %.3f | identique CONF3_A2 (td, fuel) : %s | fbv : %s' % (r['i'], r['td']['vz'], r['td']['vh'], r['fuel'], same, r.get('fbv')))
        print('     h0 %.1f vz0 %+.2f vh0 %.2f | phase vz<-1,5 : %d pas (%.0f s) | ecretage azc actif sur %d/%d pas de cette phase' % (k['h'][0], k['vz'][0], k['vh'][0], brake.sum(), brake.sum() * 0.5, (sat & brake).sum(), brake.sum()))
        if brake.any():
            print('     phase de freinage : a_net cmd med %.4f [%.4f ; %.4f] m/s2, a_net reel med %.4f, plafond net (T_max vertical) med %.4f -> fraction utilisee %.2f'
                  % (np.median(net_c[brake]), net_c[brake].min(), net_c[brake].max(), np.median(net_r[brake]), np.median(dispo[brake]), np.median(net_c[brake] / dispo[brake])))
            print('     ||T||/T_max cmd med %.3f [%.3f ; %.3f] ; uz_cmd/umax med %.3f ; commande kv (avant azc) med %.3f m/s2 net'
                  % (np.median(k['u_umax'][brake]), k['u_umax'][brake].min(), k['u_umax'][brake].max(), np.median(k['uz_cmd'][brake] / k['umax'][brake]), np.median(k['uz_kv'][brake] - k['gz_est'][brake])))
        for hh in (300, 200, 100, 50, 20, 5):
            m = k['h'] <= hh
            if m.any(): j = int(np.argmax(m)); print('     h<=%3d m : t %6.1f vz %+6.2f vh %5.2f a_net_cmd %.4f ||T||/Tmax %.3f busy %d' % (hh, k['t'][j], k['vz'][j], k['vh'][j], net_c[j], k['u_umax'][j], k['busy'][j]))
