"""F7 : mecanisme du residu et regle de liberation (Experimentateur, 24 nov. 2026, cycle 1). Lecture seule des jsonl du repo.
Plan : 2026-11-22/cycle1/experimentateur/PLAN_FIGURES.md l. 15 (F7 = dhat16 - delta, filets ; nu par noeud avec et sans nurel)
       + VERDICT_ET_SUITE_v3.md l. 57 (panneau A''' : nu par noeud, avec et sans nurel, sur les 7 graines discordantes).
(a) erreur signee dhat_16 - delta (dh_plan au noeud 16, comme fig_nuit21.py l. 69-71) contre delta, chaine A'' :
    C1 (L2 1100-1201 + P3 1500-1729, DELTAS_v2.csv) et C2 bras A'' (3100-3299, DELTAS_v3.csv) ; activations du filet en noir.
(b) ||nu||_inf apres chaque replanification (champ trace[].nu) pour les 7 graines discordantes de C2 (A'' echec, A''' succes) :
    A'' trait plein, A''' tirets ; losanges creux = nu avant liberation de beta_j (champ nurel.rel[k][1]).
Noir et blanc : marqueurs et styles de trait. Usage : python3 -I fig_F7_mechanism.py <sortie.png> > sortie.txt"""
import json, os, sys, csv
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
R0 = '/home/claude/enceladus-project/docs/recherche/scripts'
out = sys.argv[1] if len(sys.argv) > 1 else 'fig_F7_mechanism.png'
def L(f): return {r['i']: r for r in (json.loads(l) for l in open(os.path.join(R0, f)))}
def DT(f): return {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(os.path.join(R0, f)))}
exc = lambda r: 'exc' in r or 'td' not in r
def contact(r): return (not exc(r)) and bool(r['td']['landed']) and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
filet = lambda r: bool(r.get('fb38'))
def dh16(r):
    for e in r.get('dh_plan') or []:
        if e[0] == 16: return float(e[1])
D2, D3 = DT('2026-11-21/confirmatoire/DELTAS_v2.csv'), DT('2026-11-22/confirmatoire/DELTAS_v3.csv')
C1 = {**L('2026-11-21/confirmatoire/res_L2A/CONF_L2.jsonl'), **L('2026-11-21/confirmatoire/res_all/CONF_P3.jsonl')}
C2a = L('2026-11-22/confirmatoire/res/CONF3_A2.jsonl'); C2n = L('2026-11-22/confirmatoire/res/CONF3_L2.jsonl')
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8})
fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.6, 4.3))
for lab, B, DTx, mk in (('C1, A$^{\\prime\\prime}$ (L2+P3)', C1, D2, 'o'), ('C2, A$^{\\prime\\prime}$ arm (L2)', C2a, D3, 's')):
    rs = [r for r in B.values() if not exc(r) and dh16(r) is not None]
    nf = [r for r in rs if not filet(r)]; fl = [r for r in rs if filet(r)]
    e = lambda r: 100 * (dh16(r) - DTx[r['i']])
    a1.scatter([100 * DTx[r['i']] for r in nf], [e(r) for r in nf], s=8, marker=mk, facecolors='none', edgecolors='0.55', lw=0.6, label='%s, no net (n=%d)' % (lab, len(nf)))
    a1.scatter([100 * DTx[r['i']] for r in fl], [e(r) for r in fl], s=26, marker=mk, c='black', label='%s, net (n=%d)' % (lab, len(fl)))
    ef = sorted(e(r) for r in fl); en = np.array([e(r) for r in nf])
    print('%s : dhat16-delta (%%) sans filet mediane %+.3f [%+.3f ; %+.3f] ; filets n=%d, negatifs %d, valeurs %s' % (lab, np.median(en), en.min(), en.max(), len(fl), sum(v < 0 for v in ef), ['%+.2f' % v for v in ef]))
a1.axhline(0, color='black', lw=0.7)
a1.set_xlabel(r'true thrust deficit $\delta$ (%)'); a1.set_ylabel(r'$\hat\delta_{16}-\delta$ (%)   (< 0: deficit under-estimated)')
a1.set_title('(a) Deficit estimate at node 16, chain A$^{\\prime\\prime}$', fontsize=8.5); a1.legend(fontsize=6, loc='upper center', bbox_to_anchor=(0.5, -0.17), ncol=2, frameon=False)
FL = 1e-13
disc = [k for k in sorted(C2a) if prim(C2n[k]) and not prim(C2a[k])]
print('graines discordantes C2 (A\'\'\' seul) :', disc)
lss = ['-', '--']
for k in disc:
    for r, ls, mk in ((C2a[k], '-', 'o'), (C2n[k], '--', None)):
        js = [t['j'] for t in r['trace']]; nu = [max(t['nu'] if t['nu'] is not None else FL, FL) for t in r['trace']]
        a2.semilogy(js, nu, ls=ls, color='black' if ls == '-' else '0.45', lw=0.9, marker=mk, ms=2.5)
    rel = (C2n[k].get('nurel') or {}).get('rel') or []
    a2.scatter([e[0] for e in rel], [max(e[1] or FL, FL) for e in rel], marker='D', s=20, facecolors='none', edgecolors='black', zorder=5)
    print('%d delta %+.3f %% : A\'\' nu %s filet %s ; A\'\'\' liberations %s, nu max apres %.1e' % (k, 100 * D3[k], ['%d:%.0e' % (t['j'], t['nu'] or 0) for t in C2a[k]['trace']], bool(C2a[k].get('fb38')),
          [(e[0], '%.1e' % e[1]) for e in rel], max(t['nu'] or 0 for t in C2n[k]['trace'])))
a2.axhline(1e-3, color='black', lw=0.8, ls=':'); a2.text(4, 2.5e-4, r'threshold $10^{-3}$ (net at node 38; release rule)', fontsize=6.2)
a2.plot([], [], '-', color='black', marker='o', ms=2.5, label='A$^{\\prime\\prime}$ (all 7: net, failure)'); a2.plot([], [], '--', color='0.45', label='A$^{\\prime\\prime\\prime}$ (all 7: success)')
a2.scatter([], [], marker='D', facecolors='none', edgecolors='black', label=r'A$^{\prime\prime\prime}$:$\nu$ before releasing $\beta_j$')
a2.set_ylim(FL / 3, 1); a2.set_xlabel('replan node $j$'); a2.set_ylabel(r'$\|\nu\|_\infty$ after replan')
a2.set_title('(b) Virtual control, %d discordant seeds of C2' % len(disc), fontsize=8.5); a2.legend(fontsize=6, loc='upper center', bbox_to_anchor=(0.5, -0.17), ncol=2, frameon=False)
fig.tight_layout(); fig.savefig(out, dpi=140); print('ecrit', out, os.path.getsize(out), 'octets')
