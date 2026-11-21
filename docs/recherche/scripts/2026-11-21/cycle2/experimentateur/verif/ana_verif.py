"""[Experimentateur c2] Analyse du plan de verification (ecrite AVANT les tirages). Usage : python ana_verif.py  (lit verif/code/V_*.jsonl)."""
import json, glob, os, csv
from scipy.stats import fisher_exact
V = os.path.dirname(os.path.abspath(__file__)); W = V + '/code'
REF = json.load(open(V + '/ref_conf.json'))   # lignes 1173 etc. extraites de CONF_L2 (voir ci-dessous)
D = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(V + '/VERIF_DELTAS.csv'))}
def lire(b): return {d['i']: d for d in (json.loads(l) for f in glob.glob(f'{W}/V_{b}.jsonl') + glob.glob(f'{V}/code_tk/V_{b}.jsonl') for l in open(f))}
def ligne(d):
    t = {x['j']: x for x in d.get('trace', [])}; dp = {p[0]: p[1] for p in d.get('dh_plan', [])}
    nu = lambda j: (t.get(j) or {}).get('nu'); de = d['vert']['dthr']
    return dict(filet=d.get('fb38') is not None, ok=d['ok'], nu24=nu(24), nu28=nu(28), h38=(t.get(38) or {}).get('h_m'),
                dh16=None if 16 not in dp else round(dp[16] - de, 5), dh20=None if 20 not in dp else round(dp[20] - de, 5))
r0 = lire('R0').get(1173)
if r0: print('R0 1173 identique a CONF_L2 :', all(r0[k] == REF['1173'][k] for k in ('fb38', 'trace', 'dh_plan', 'fuel', 'td')))
FIL = [1129, 1169, 1173, 1115, 1148]
for b in ('F1_sb31', 'F2_dmf0', 'F3_prior31', 'F4_vrai31', 'F5_delta0', 'F6_oracle', 'Tk'):
    R = lire(b)
    if not R: continue
    nf = sum(ligne(R[i])['filet'] for i in FIL if i in R); print(f'{b}: filets sur les graines-filet {nf}/{sum(i in R for i in FIL)}')
    for i, d in sorted(R.items()): print('   ', i, 'ref filet' if str(i) in REF and REF[str(i)]['fb38'] else 'ref -', ligne(d))
H, L_ = lire('N_H'), lire('N_L')
if H and L_:
    fh = sum(ligne(d)['filet'] for d in H.values()); fl = sum(ligne(d)['filet'] for d in L_.values())
    print(f'N_H {fh}/{len(H)} ; N_L {fl}/{len(L_)} ; Fisher unilateral', fisher_exact([[fh, len(H) - fh], [fl, len(L_) - fl]], alternative='greater'))
