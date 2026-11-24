"""Q104 : compare A'' (ref FBV_A2), A''+wvp (Q104_W), fbv (ref FBV_V), fbv+wvp (Q104_FW) par graine : issue, why, |vz|, vh, rh, ergols,
marge d'arret a l'entree du filet m = h0 - (vz0^2 - 1,5^2)/(2 a_net), a_net = moyenne(uz_reel - gz) sur les pas satures en descente (u_umax >= 0,999)."""
import json, sys, os, numpy as np
D = sys.argv[1]
def load(*fs):
    o = {}
    for f in fs:
        p = os.path.join(D, f)
        if os.path.exists(p):
            for l in open(p): r = json.loads(l); o[r['i']] = r
    return o
A2 = load('FBV_A2_p1.jsonl', 'FBV_A2_p2.jsonl'); W = load('code/Q104_W.jsonl'); FV = load('FBV_V_q1.jsonl', 'FBV_V_q2.jsonl'); FW = load('code/Q104_FW.jsonl')
def marge(r):
    c = r['fbtrace']['cols']; X = np.array([[float(v) for v in row[:15]] for row in r['fbtrace']['rows']]); k = {n: j for j, n in enumerate(c)}
    s = X[:, k['u_umax']] >= 0.999; an = float(np.mean(X[s, k['uz_reel']] - X[s, k['gz_est']])) if s.any() else float('nan')
    fb = r['fb38']; h0 = fb['h_m']; v0 = fb['vz']
    return an, h0 - (v0 ** 2 - 1.5 ** 2) / (2 * an), int(s.sum())
def okp(r):   # critere principal pre-enregistre (Q103) : meme test que mc_final_vert2.py l. 503 mais rh_map < 100 (site de la carte)
    td = r['td']; return bool(td['landed'] and r['why'] != ['surface_freinage'] and 'surface_freinage' not in r['why'] and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['rh_map_m'] < 100 and r['fuel'] <= 274.0)
def row(tag, r):
    td = r['td']; an, m, ns = marge(r)
    return '%-8s okP=%-5s okV=%-5s why=%-22s |vz|=%.3f vh=%.3f rh=%.1f rh_map=%.1f ergols=%.3f t_term=%.1f | a_net_sat=%.5f (%d pas) marge_arret=%+.1f m' % (tag, okp(r), r['ok'], ','.join(r['why']) or '-', abs(td['vz']), td['vh'], td['rh'], r['rh_map_m'], r['fuel'], td['t_term'], an, ns, m)
for g in sorted(set(W) | set(FW)):
    print('graine %d (dh_final %.4f, entree filet h %.1f m vz %.3f vh %.3f)' % (g, A2[g]['dh_final'], A2[g]['fb38']['h_m'], A2[g]['fb38']['vz'], A2[g]['fb38']['vh']))
    for tag, S in (("A''", A2), ("A''+wvp", W), ('fbv', FV), ('fbv+wvp', FW)):
        if g in S: print('  ' + row(tag, S[g]))
if 0: print('BILAN fbv -> fbv+wvp sur %d graines : %d -> %d succes' % (len(FW), sum(FV[g]['ok'] for g in FW), sum(FW[g]['ok'] for g in FW)))
for nm, f in (('principal (site carte, rh_map<100)', okp), ('site vrai (champ ok)', lambda r: r['ok'])):
    print("BILAN %s : A'' %d -> A''+wvp %d sur %d graines ; fbv %d -> fbv+wvp %d sur %d" % (nm, sum(f(A2[g]) for g in W), sum(f(W[g]) for g in W), len(W), sum(f(FV[g]) for g in FW), sum(f(FW[g]) for g in FW), len(FW)))
dE = [W[g]['fuel'] - A2[g]['fuel'] for g in W]; print('ergols A\'\'+wvp - A\'\' : med %+.3f kg, min %+.3f, max %+.3f' % (float(np.median(dE)), min(dE), max(dE)))
dF = [FW[g]['fuel'] - FV[g]['fuel'] for g in FW]; print('ergols fbv+wvp - fbv : med %+.3f kg, min %+.3f, max %+.3f (n=%d)' % (float(np.median(dF)), min(dF), max(dF), len(dF)))
