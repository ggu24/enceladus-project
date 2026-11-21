"""[Experimentateur c4] Analyse complementaire du pilote nurel (liste close : PREVISIONS_PILOTE.md, sha ea4b229f...)."""
import json, csv, numpy as np
S = '/tmp/claude-0/-home-claude-enceladus-project/dfd3a9e4-a1f8-586b-ab9e-41fef5afc2b1/scratchpad/cycle4/pilote'
DT = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(S + '/DELTAS_PIL.csv'))}
L = lambda f: {d['i']: d for d in (json.loads(l) for l in open(f'{S}/code/{f}'))}
N, Z = L('PIL_N.jsonl'), L('PIL_0.jsonl'); G = 9.80665e-6
strate = lambda d: 'D' if d >= 0.005 else ('N' if d <= -0.005 else 'B')   # [SUPPOSE] D : delta >= 0,5 % (plan) ; N : <= -0,5 % ; B : entre (convention de stats_conf a verifier)
def tr(d): return {t['j']: t for t in d['trace']}
def e16(d):
    p = {x[0]: x[1] for x in d['dh_plan']}; return p.get(16, np.nan) - d['vert']['dthr']
def bias(i):
    z = np.random.default_rng(7000000 + 1000 + i).standard_normal(9); b = 9.80665e-4 * z[6:9]; bz = -b[2]
    return bz / G, np.hypot(b[0], b[1]) / G
print('== filets par strate')
for nm, A in (('N', N), ('0', Z)):
    c = {}
    for i, d in A.items(): s = strate(DT[i]); c.setdefault(s, [0, 0]); c[s][1] += 1; c[s][0] += bool(d.get('fb38'))
    h = sorted(d['hmin_cont_m'] for d in A.values()); print(nm, {k: f'{v[0]}/{v[1]}' for k, v in sorted(c.items())}, 'hmin min %.1f 1er centile %.1f' % (h[0], np.percentile(h, 1)))
print('== filets du bras 0 (diagnostic du cycle 2)')
for i, d in sorted(Z.items()):
    if d.get('fb38'):
        t = tr(d); bz, bh = bias(i)
        print(f"  {i} delta {DT[i]:+.4f} e16 {e16(d):+.4f} nu24 {t[24]['nu']:.1e} nu28 {t[28]['nu']:.1e} bz {bz:+.0f} bh {bh:.0f} fb38 j={d['fb38']['j']} | N: nurel {N[i]['nurel']['rel']} filet {bool(N[i].get('fb38'))}")
fz = [i for i in Z if Z[i].get('fb38')]; x = [e16(Z[i]) < -0.004 for i in fz]; print(f'  P-c (e16<-0,4 %) chez les filets : {sum(x)}/{len(x)} ; chez les non-filets : {sum(e16(Z[i]) < -0.004 for i in Z if i not in fz)}/{len(Z) - len(fz)}')
print('== declenchements de nurel (bras N)')
trig = [i for i in N if N[i]['nurel']['rel']]
nod = [r[0] for i in trig for r in N[i]['nurel']['rel']]; print(f'  {len(trig)}/60 graines ; {len(nod)} liberations ; noeuds {sorted(nod)}')
fac = [r[1] / max(r[2], 1e-30) for i in trig for r in N[i]['nurel']['rel']]; print('  nu avant/apres : facteur median %.1e, min %.1e ; nu apres > 1e-3 : %d' % (np.median(fac), min(fac), sum(r[2] > 1e-3 for i in trig for r in N[i]['nurel']['rel'])))
print('  graine | rel (j, nu av, nu ap) | 1er noeud TRN | innov max apres 1re liberation N / 0 | nu max 28-36 N / 0 | filet 0 | ergols N-0')
hi = 0
for i in sorted(trig):
    rel = N[i]['nurel']['rel']; j0 = rel[0][0]
    jt = min((r['j'] for r in N[i]['diag']['replan'] if r['h'] < 30000), default=None)
    tn, tz = tr(N[i]), tr(Z[i])
    inN = max(t['innov'] for j, t in tn.items() if j > j0); inZ = max(t['innov'] for j, t in tz.items() if j > j0)
    nN = max((tn[j]['nu'] or 0) for j in (28, 32, 36) if j in tn); nZ = max((tz[j]['nu'] or 0) for j in (28, 32, 36) if j in tz); hi += nN > nZ
    print(f"  {i} {[(r[0], f'{r[1]:.1e}', f'{r[2]:.0e}') for r in rel]} | {jt} | {inN:.3f} / {inZ:.3f} | {nN:.1e} / {nZ:.1e} | {bool(Z[i].get('fb38'))} | {N[i]['fuel'] - Z[i]['fuel']:+.2f}")
print(f'  nu 28-36 plus grand dans N que dans 0 : {hi}/{len(trig)}')
