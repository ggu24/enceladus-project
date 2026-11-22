"""Q99 hors echantillon : regle post hoc 'filet echoue si vz <= -5,8 m/s au noeud 38' sur les filets du v3 ; precurseur dhat16."""
import json, csv, numpy as np
from scipy import stats
W = '/tmp/claude-0/-home-claude-enceladus-project/4053ea65-ef98-56bf-bc38-3304faf57b4d/scratchpad/run_v3/'
DT = {}
for f in ('DELTAS_v3.csv', 'DELTAS_v2.csv'):
    for r in csv.DictReader(open(W + f)): DT.setdefault(int(r['graine']), float(r['delta']))
contact = lambda r: r['td']['landed'] and abs(r['td']['vz']) <= 1.5 and r['td']['vh'] <= 0.5 and r['fuel'] <= 274
prim = lambda r: isinstance(r.get('td'), dict) and contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
tot = {'ok': [0, 0], 'fail': [0, 0]}
allF = []
for f, arm in (('CONF3_A2.jsonl', "A''"), ('CONF3_L2.jsonl', "A'''-L2"), ('CONF3_P3.jsonl', "A'''-P3")):
    R = [json.loads(l) for l in open(W + f)]
    F = [r for r in R if r.get('fb38')]
    print('== %s : %d tirages, %d filets, %d echecs (principal)' % (arm, len(R), len(F), sum(not prim(r) for r in R)))
    for r in sorted(F, key=lambda r: r['fb38']['vz']):
        b = r['fb38']; m = 3000 - r['fuel']; a = 500 / m - 0.1135; ok = prim(r); pred_fail = b['vz'] <= -5.8
        tot['fail' if not ok else 'ok'][int(pred_fail)] += 1
        allF.append((arm, r, ok))
        print('  %5d d %+5.2f%% j%2d h %6.1f vz %+6.2f vh %5.2f marge %+6.1f t_term %6.1f td.vz %s td.vh %s -> %s | regle %s %s'
              % (r['i'], 100 * DT.get(r['i'], np.nan), b['j'], b['h_m'], b['vz'], b['vh'], b['h_m'] - b['vz']**2 / (2 * a), r['td'].get('t_term', np.nan),
                 r['td'].get('vz'), r['td'].get('vh'), 'OK' if ok else 'ECHEC', 'echec' if pred_fail else 'ok', '' if pred_fail == (not ok) else '<< ERREUR'))
    nf = [r for r in R if (not prim(r)) and not r.get('fb38')]
    if nf: print('  echecs SANS filet :', [(r['i'], r['td']) for r in nf])
print('\nTable regle (lignes = issue vraie, colonnes = predit ok / predit echec) :', tot)
fo, ff = tot['ok'], tot['fail']
print('Fisher (predit echec vs issue) p = %.3g' % stats.fisher_exact([[ff[1], ff[0]], [fo[1], fo[0]]], alternative='greater').pvalue)
# precurseur dhat16
print('\n== Precurseur : erreur dhat_16 - delta (%), filets contre autres')
for f, arm in (('CONF3_A2.jsonl', "A''"), ('CONF3_L2.jsonl', "A'''-L2"), ('CONF3_P3.jsonl', "A'''-P3")):
    R = [json.loads(l) for l in open(W + f)]
    def e(r, j=16):
        d = {p[0]: p[1] for p in (r.get('dh_plan') or [])}; return 100 * (d.get(j, np.nan) - DT.get(r['i'], np.nan))
    F = [e(r) for r in R if r.get('fb38')]; O = [e(r) for r in R if not r.get('fb38')]
    O = np.array(O); O = O[~np.isnan(O)]
    if F:
        print('  %-8s filets n=%d med %.2f [%.2f ; %.2f] | autres n=%d med %.2f p5 %.2f | filets sous p5 des autres : %d/%d ; Mann-Whitney p = %.2g'
              % (arm, len(F), np.nanmedian(F), np.nanmin(F), np.nanmax(F), len(O), np.median(O), np.percentile(O, 5),
                 sum(x < np.percentile(O, 5) for x in F), len(F), stats.mannwhitneyu(F, O, alternative='less').pvalue))
        thr = -0.4; print('      regle du 21 (err16 <= -0,4 %%) : filets %d/%d, autres %d/%d' % (sum(x <= thr for x in F), len(F), sum(x <= thr for x in O), len(O)))
