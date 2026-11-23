"""Cycle 3, Theoricien : condition d'echec lateral (2-D) du filet a plafond fixe a_zc, testee sur
les 25 paires a filet du pilote FBV (cycle 2) et sur les 43 filets connus (21-22 nov.). Lecture seule.
Modele (LEMME_FILET.md par. 0) : freinage vertical sature a a (= a_zc corrige de delta - delta_hat),
autorite horizontale a_h = sqrt(u_max^2 - (g + a_zc)^2) pendant ce freinage, priorite verticale.
  - arret (stationnaire) au-dessus du sol ssi h_s = h0 - w0^2/(2a) >= H_G (= 2 m, code l. 240 : sous 2 m consigne V_G)
  - sinon contact pendant le freinage : w_td = sqrt(w0^2 - 2 a h0), t_td = (w0 - w_td)/a
  - v_h au contact : t_td < t_can : v_h0 - a_h t_td ; sinon min(a_h (t_td - t_can), k_pos r_td) (reciblage, consigne k_pos r_h)
  - echec lateral predit (forme predictive, sans r_td) : NH et |t_td - t_can| > v_tol/a_h
"""
import json, math, sys
S2 = '/tmp/claude-0/-home-claude-enceladus-project/5ce9621c-5781-5a2f-b8a1-fa31ea61210d/scratchpad/cycle2/ingenieur/code/'
S1 = '/home/claude/enceladus-project/docs/recherche/scripts/'
AZC, VTD, VHT, KPOS, HG, G = 0.04, 1.5, 0.5, 0.01, 2.0, 0.1133
contact = lambda r: r['td']['landed'] and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
prim = lambda r: isinstance(r.get('td'), dict) and contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100


def load(fs):
    out = {}
    for f in fs:
        for l in open(f):
            r = json.loads(l); out[(f.split('/')[-1], r['i'])] = r
    return out


def a_obs(r):
    """deceleration reellement realisee sur les 40 premieres s du filet (fbtrace), None sinon"""
    t = r.get('fbtrace')
    if not t: return None, None
    c = t['cols']; R = t['rows']; it, iv, iuz, iu = c.index('t'), c.index('vz'), c.index('uz_cmd'), c.index('u_cmd')
    r1 = [x for x in R if x[it] <= 40.0][-1]
    a = (r1[iv] - R[0][iv]) / r1[it]
    ah = math.sqrt(max(R[0][iu] ** 2 - R[0][iuz] ** 2, 0))
    return a, ah


def analyse(r, a_mode):
    b = r['fb38']; h0, w0, vh0 = b['h_m'], -b['vz'], b['vh']
    d = (r.get('vert') or {}).get('dthr', 0.0) or 0.0
    dh = r.get('dh_final'); dh = dh if isinstance(dh, (int, float)) else 0.0
    ao, aho = a_obs(r)
    if a_mode == 'azc': a = AZC
    elif a_mode == 'delta': a = (G + AZC) * (1 - d) / (1 - dh) - G
    elif a_mode == 'net': a = AZC - max(d, 0.0) * (G + AZC)   # wcmd l. 128-132 : u/(1-dh) plafonne en NORME a T_max -> delta>0 non compense quand |u| = u_max
    else: a = ao if ao is not None else (G + AZC) * (1 - d) / (1 - dh) - G
    ah = aho if aho else math.sqrt(0.1796 ** 2 - (G + AZC) ** 2)
    hs = h0 - w0 ** 2 / (2 * a); NH = hs < HG
    m15 = h0 - (w0 ** 2 - VTD ** 2) / (2 * a)
    if NH:
        wtd = math.sqrt(max(w0 ** 2 - 2 * a * h0, 0)); ttd = (w0 - wtd) / a
    else:
        wtd, ttd = None, None
    tcan = vh0 / ah
    D = None if ttd is None else ttd - tcan
    lat = NH and abs(D) > VHT / ah
    latm = lat and (D < 0 or KPOS * r.get('rh_map_m', 0.0) > VHT)   # forme diagnostique : consigne k_pos r_map au contact
    rtd = r['td'].get('rh', float('nan')); rmap = r.get('rh_map_m', float('nan'))
    if NH:
        vhp = vh0 - ah * ttd if D < 0 else min(ah * D, KPOS * rtd)
    else:
        vhp = None
    vzf = NH and wtd > VTD
    pred_ok = not (vzf or lat)
    return dict(i=r['i'], h0=h0, w0=w0, vh0=vh0, d=d, dh=dh, a=a, ao=ao, ah=ah, hs=hs, NH=NH, m15=m15, wtd=wtd, ttd=ttd,
                tcan=tcan, D=D, lat=lat, vzf=vzf, vhp=vhp, pred_ok=pred_ok, ok=prim(r), latm=latm, tdvz=-r['td']['vz'], tdvh=r['td']['vh'],
                tt=r['td'].get('t_term'), rtd=rtd, rmap=rmap, why='+'.join(r.get('why') or []) or '-')


def table(rows, titre, a_mode):
    print('\n== %s ; a = %s' % (titre, a_mode))
    print('%6s %6s %5s %5s %7s %7s %6s %6s %3s | %5s %5s %6s %6s %6s | %5s %5s %5s %5s | %-4s %-4s %s' % (
        'i', 'h0', 'w0', 'vh0', 'a', 'h_s', 'm15', 'ah', 'NH', 'wtd', 'obs', 'ttd', 'obs', 'tcan', 'vh_p', 'obs', 'rtd', 'rmap', 'pred', 'obs', 'why'))
    tab = {}; err = []
    for x in sorted(rows, key=lambda x: x['hs']):
        f = lambda v, p='%5.2f': (p % v) if v is not None else '  -  '
        print('%6d %6.1f %5.2f %5.2f %7.4f %+7.1f %+6.1f %6.4f %3s | %s %5.2f %s %6.1f %6.1f | %s %5.2f %5.0f %5.0f | %-4s %-4s %s' % (
            x['i'], x['h0'], x['w0'], x['vh0'], x['a'], x['hs'], x['m15'], x['ah'], 'oui' if x['NH'] else 'non', f(x['wtd']), x['tdvz'],
            f(x['ttd'], '%6.1f'), x['tt'] or float('nan'), x['tcan'], f(x['vhp']), x['tdvh'], x['rtd'], x['rmap'],
            ('OK' if x['pred_ok'] else ('VZ' if x['vzf'] else 'VH')), 'OK' if x['ok'] else 'ECH', x['why']))
        tab[(x['pred_ok'], x['ok'])] = tab.get((x['pred_ok'], x['ok']), 0) + 1
        if x['pred_ok'] != x['ok']: err.append(x['i'])
    print('  (prediction OK, observe OK) :', tab, '; erreurs :', err)
    # canal : echec lateral observe = vh > 0,5 au contact
    lt = {}
    for x in rows:
        k = (bool(x['lat']), x['tdvh'] > VHT); lt[k] = lt.get(k, 0) + 1
    print('  canal lateral (predit, observe vh>0,5) :', lt, '; erreurs :', [x['i'] for x in rows if bool(x['lat']) != (x['tdvh'] > VHT)])
    lm = {}
    for x in rows:
        k = (bool(x['latm']), x['tdvh'] > VHT); lm[k] = lm.get(k, 0) + 1
    print('  canal lateral, forme diagnostique avec r_map au contact (predit, observe) :', lm, '; erreurs :', [x['i'] for x in rows if bool(x['latm']) != (x['tdvh'] > VHT)])
    vz = {}
    for x in rows:
        k = (bool(x['vzf']), x['tdvz'] > VTD); vz[k] = vz.get(k, 0) + 1
    print('  canal vertical (predit, observe |vz|>1,5) :', vz, '; erreurs :', [x['i'] for x in rows if bool(x['vzf']) != (x['tdvz'] > VTD)])
    return err


if __name__ == '__main__':
    A = load([S2 + 'FBV_A2_p1.jsonl', S2 + 'FBV_A2_p2.jsonl'])
    F = load([S2 + 'FBV_V_q1.jsonl', S2 + 'FBV_V_q2.jsonl'])
    pairs = [r for k, r in A.items() if r.get('fb38')]
    print('paires a filet A\'\' :', len(pairs))
    for m in ('azc', 'net', 'obs'):
        table([analyse(r, m) for r in pairs], 'A\'\' pilote FBV (25 paires)', m)
    FS = [S1 + '2026-11-21/confirmatoire/res_L2A/CONF_L2.jsonl', S1 + '2026-11-21/confirmatoire/res_all/CONF_P3.jsonl'] + \
         [S1 + '2026-11-22/confirmatoire/res/CONF3_%s.jsonl' % a for a in ('A2', 'L2', 'P3')]
    K = load(FS); nets = [r for r in K.values() if r.get('fb38')]
    print('\nfilets connus :', len(nets))
    for m in ('azc', 'net'):
        table([analyse(r, m) for r in nets], '43 filets connus (21-22 nov.)', m)
    # verification de a_obs vs modele delta sur les 25 paires
    print('\n== a realise (fbtrace, 40 s) contre modele (g+a_zc)(1-delta)/(1-delta_hat) - g')
    for r in sorted(pairs, key=lambda r: r['i']):
        x = analyse(r, 'obs'); y = analyse(r, 'delta')
        print('  %d delta %+.4f dh %+.4f a_obs %.4f a_mod %.4f a_h %.4f' % (x['i'], x['d'], x['dh'], x['ao'], y['a'], x['ah']))
