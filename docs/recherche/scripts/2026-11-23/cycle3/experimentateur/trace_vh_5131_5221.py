"""Profils du filet (fbtrace) pour 5131 et 5221 : echecs v_h d'A'' a marge verticale positive (cycle 3, Experimentateur, 23 nov. 2026).
Colonnes fbtrace (mc_final_vert2.py l. 259-261) : accelerations en m/s^2. Composante horizontale deduite : a_h = sqrt(|u|^2 - u_z^2).
  autorite horizontale dispo  = sqrt(umax^2 - uz_cmd^2) (borne apres priorite verticale, l. 252-253)
  horizontale commandee       = sqrt(u_cmd^2 - uz_cmd^2) ; reelle = sqrt(u_reel^2 - uz_reel^2)
Usage (depuis ce dossier) : python3 -I trace_vh_5131_5221.py [--code ../../cycle2/ingenieur/code] [--out trace_vh_5131_5221.png]"""
import json, os, argparse, math
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser(); ap.add_argument('--code', default=os.path.join('..', '..', 'cycle2', 'ingenieur', 'code'))
ap.add_argument('--out', default='trace_vh_5131_5221.png'); a = ap.parse_args()
rel = lambda p: p if os.path.isabs(p) else os.path.join(HERE, p)
SEEDS = (5131, 5221); D = {}
for fn, bras in (('FBV_A2_p1.jsonl', 'A'), ('FBV_A2_p2.jsonl', 'A'), ('FBV_V_q1.jsonl', 'F'), ('FBV_V_q2.jsonl', 'F')):
    for l in open(os.path.join(rel(a.code), fn)):
        r = json.loads(l)
        if r['i'] in SEEDS and r.get('fbtrace'): D.setdefault((r['i'], bras), r)
sq = lambda x, y: math.sqrt(max(x * x - y * y, 0.0))
C_A, C_F, INK2, GRID = '#2a78d6', '#eb6834', '#52514e', '#d9d8d4'
fig, axs = plt.subplots(3, 2, figsize=(7.2, 6.4), dpi=150, sharex='col')
for c, s in enumerate(SEEDS):
    for bras, col in (('A', C_A), ('F', C_F)):
        r = D.get((s, bras))
        if r is None: print('graine %d bras %s : pas de fbtrace' % (s, bras)); continue
        K = r['fbtrace']['cols']; T = [dict(zip(K, row)) for row in r['fbtrace']['rows']]
        t = [q['t'] for q in T]
        hav = [sq(q['umax'], q['uz_cmd']) for q in T]; hcm = [sq(q['u_cmd'], q['uz_cmd']) for q in T]; hre = [sq(q['u_reel'], q['uz_reel']) for q in T]
        lab = "A''" if bras == 'A' else "A''+fbv"
        axs[0, c].plot(t, [q['h'] for q in T], color=col, lw=1, label=lab)
        axs[1, c].plot(t, [q['vh'] for q in T], color=col, lw=1, label=lab + ' $v_h$')
        axs[1, c].plot(t, [-q['vz'] for q in T], color=col, lw=0.8, ls='--', label=lab + ' $-v_z$')
        axs[2, c].plot(t, hav, color=col, lw=1, ls=':', label=lab + ' dispo')
        axs[2, c].plot(t, hre, color=col, lw=1, label=lab + ' reelle')
        # resume chiffre
        i_end = len(T) - 1; i_d = next((k for k, q in enumerate(T) if not q['avant_desc']), None)
        sat = sum(q['u_umax'] >= 0.999 for q in T) / len(T)
        dv = T[0]['vh'] - T[-1]['vh']; tt = T[-1]['t'] - T[0]['t']
        print('graine %d %-8s : duree %.1f s, vh %.2f -> %.2f (decel moy %.4f m/s^2), |vz| %.2f -> %.2f ; a_h dispo t0 %.4f, a_h reelle t0 %.4f / fin %.4f ; '
              'frac. saturee %.2f ; azu max %.4f ; phase descente (avant_desc False) des t = %s s (h = %s m) ; td %s'
              % (s, lab, tt, T[0]['vh'], T[-1]['vh'], dv / tt, -T[0]['vz'], -T[-1]['vz'], hav[0], hre[0], hre[-1], sat, max(q['azu'] for q in T),
                 None if i_d is None else T[i_d]['t'], None if i_d is None else T[i_d]['h'], {k: r['td'][k] for k in ('vz', 'vh', 'rh', 'h_desc', 't_hover')}))
        # moments ou vh croise 0,5 et ou l'autorite commandee < dispo (non saturee horizontalement)
        k05 = next((k for k, q in enumerate(T) if q['vh'] <= 0.5), None)
        knot = next((k for k in range(len(T)) if hcm[k] < 0.98 * hav[k]), None)
        print('      vh <= 0,5 des t = %s s (h = %s m) ; horizontale commandee < 98 %% du dispo des t = %s s (h = %s m, vh = %s)'
              % (None if k05 is None else T[k05]['t'], None if k05 is None else T[k05]['h'], None if knot is None else T[knot]['t'],
                 None if knot is None else T[knot]['h'], None if knot is None else T[knot]['vh']))
    axs[0, c].set_title('graine %d' % s, fontsize=9, loc='left')
    axs[0, c].set_ylabel('h [m]'); axs[1, c].set_ylabel('[m/s]'); axs[2, c].set_ylabel('$a_h$ [m/s$^2$]'); axs[2, c].set_xlabel('t depuis le declenchement [s]')
    axs[1, c].axhline(0.5, color=INK2, lw=0.7, ls='--')
    for z in axs[:, c]:
        z.grid(True, color=GRID, lw=0.5); z.legend(fontsize=6, frameon=False)
fig.tight_layout(); out = rel(a.out); fig.savefig(out, facecolor='white'); print(a.out, os.path.getsize(out) // 1024, 'Ko')
