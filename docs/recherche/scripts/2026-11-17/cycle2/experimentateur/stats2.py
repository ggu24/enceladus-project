"""Experimentateur cycle 2 (17 nov. 2026) -- stats pre-enregistrees (PREREG2.txt).
python stats2.py fb  FB5F_L2.jsonl REF.jsonl 440 499          : (a) filet force, graines attendues 440..499 ; ergols vs REF (non apparie)
python stats2.py aim REF.jsonl 210 419 AIM1_L2_A.jsonl AIM1_L2_B.jsonl : (b) aimmap=1 apparie a REF (FINAL_L2) sur 210..419
python stats2.py qc  QC_*.jsonl                                  : tableau du balayage q_c (exploratoire)
Les lignes 'exc' (exception) comptent comme ECHEC au critere principal et au site vrai, et comme crash (prudent)."""
import json, sys, numpy as np
from scipy.stats import beta as B, wilcoxon, binomtest, mannwhitneyu

C = 0.90


def load(*ps):
    D, dup = {}, []
    for p in ps:
        for l in open(p):
            l = l.strip()
            if not l: continue
            try: r = json.loads(l)
            except Exception: continue      # ligne en cours d'ecriture
            if r['i'] in D: dup.append(r['i'])
            D[r['i']] = r
    return D, dup


def exc(r): return 'exc' in r
def contact(r):
    if exc(r): return False
    td = r['td']; return bool(td['landed'] and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['fuel'] <= 274.0)
def crash(r):
    if exc(r): return True
    td = r['td']; return bool((not td['landed']) or r['hmin_cont_m'] <= 0 or abs(td['vz']) > 1.5 or td['vh'] > 0.5)
def prim(r): return contact(r) and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100
def site(r): return contact(r) and r['hmin_cont_m'] > 10 and r['td']['rh'] < 100
def cp_lo(k, n): return 0.0 if k == 0 else B.ppf(1 - C, k, n - k + 1)
def cp_hi(k, n): return 1.0 if k == n else B.ppf(C, k + 1, n - k)
def hb(n): return (1 - C) ** (1 / n)
def nu(r, j):
    for t in r.get('trace', []):
        if t['j'] == j: return t['nu'] if t['nu'] is not None else 1.0
    return None


def contig(D, dup, a, b):
    ids = sorted(D); exp = set(range(a, b + 1))
    miss = sorted(exp - set(ids)); extra = sorted(set(ids) - exp)
    # tirages dans l'ordre : les graines presentes doivent former des blocs contigus depuis le debut de chaque bloc lance
    return (f'  CONTIGUITE : attendues {a}..{b} ({len(exp)}), presentes {len(ids)}, doublons {dup}, hors plage {extra}, '
            f'manquantes {len(miss)}' + (f' (premiere {miss[0]}, derniere {miss[-1]})' if miss else ''))


def basic(R, tag):
    n = len(R); o = []
    k = sum(prim(r) for r in R); ks = sum(site(r) for r in R); kc = sum(crash(r) for r in R); ke = sum(exc(r) for r in R)
    o.append(f'  [{tag}] n={n} | PRINCIPAL {k}/{n} | CP inf 90 % {100*cp_lo(k,n):.2f} %' + (f' | H&B R>={100*hb(n):.2f} %' if k == n and n else f' | echecs {[r["i"] for r in R if not prim(r)]}'))
    o.append(f'  [{tag}] site vrai {ks}/{n} ({100*ks/max(n,1):.1f} %) | crashs {kc} (CP sup 90 % {100*cp_hi(kc,n):.2f} %) {[r["i"] for r in R if crash(r)]} | exceptions {ke} {[r["i"] for r in R if exc(r)]}')
    G = [r for r in R if not exc(r)]
    if G:
        h = np.array([r['hmin_cont_m'] for r in G]); f = np.array([r['fuel'] for r in G])
        rm = np.array([r['rh_map_m'] for r in G]); rv = np.array([r['td']['rh'] for r in G])
        o.append(f'  [{tag}] h_min min {h.min():.2f} / q1 % {np.percentile(h,1):.2f} / med {np.median(h):.1f} m | ergols med {np.median(f):.2f} p99 {np.percentile(f,99):.2f} max {f.max():.2f} kg')
        o.append(f'  [{tag}] rh_map med/p99/max {np.median(rm):.1f}/{np.percentile(rm,99):.1f}/{rm.max():.1f} m | rh vrai {np.median(rv):.1f}/{np.percentile(rv,99):.1f}/{rv.max():.1f} m')
        n36 = [r['i'] for r in G if (nu(r, 36) or 0) > 1e-3]; n38 = [r['i'] for r in G if (nu(r, 38) or 0) > 1e-3]
        fb = [r['i'] for r in G if r.get('fb38')]
        o.append(f'  [{tag}] nu36>1e-3 : {len(n36)} {n36} | nu38>1e-3 : {len(n38)} | filet declenche : {len(fb)}/{len(G)}')
    return o


def mode_fb(p, ref, a, b):
    D, dup = load(p); R = [D[i] for i in sorted(D)]; o = [f'== (a) filet fb38=5 FORCE (fbth=-1) {p}', contig(D, dup, a, b)]
    o += basic(R, 'FB5F')
    nt = [r['i'] for r in R if not exc(r) and not r.get('fb38')]
    o.append(f'  tirages ou le filet ne s\'est PAS declenche (noeud 38 non atteint ?) : {len(nt)} {nt}')
    Dr, _ = load(ref); fr = np.array([r['fuel'] for r in Dr.values() if not exc(r)])
    f = np.array([r['fuel'] for r in R if not exc(r)])
    if len(f):
        u = mannwhitneyu(f, fr, alternative='two-sided')
        o.append(f'  ERGOLS vs {ref.split("/")[-1]} (NON apparie, graines differentes) : med {np.median(f):.2f} vs {np.median(fr):.2f} kg -> +{np.median(f)-np.median(fr):.2f} kg ; '
                 f'moy +{f.mean()-fr.mean():.2f} kg ; p99 {np.percentile(f,99):.2f} vs {np.percentile(fr,99):.2f} ; max {f.max():.2f} vs {fr.max():.2f} ; Mann-Whitney p={u.pvalue:.2g}')
    k = sum(prim(r) for r in R); kc = sum(crash(r) for r in R)
    o.append(f'  VERDICT PRE-ENREGISTRE (provisoire si n<{b-a+1}) : filet ' + ('VALIDE (0 crash, n>=50)' if kc == 0 and len(R) >= 50 else ('NON VALIDE (crash)' if kc else 'en cours / n<50')))
    return '\n'.join(o)


def mode_aim(ref, a, b, ps):
    D, dup = load(*ps); Dr, _ = load(ref)
    o = [f'== (b) aimmap=1 apparie a {ref.split("/")[-1]}', contig(D, dup, a, b)]
    ids = [i for i in sorted(D) if a <= i <= b and i in Dr]
    R1 = [D[i] for i in ids]; R0 = [Dr[i] for i in ids]
    o += basic(R0, 'aim0 ref'); o += basic(R1, 'aim1')
    p0 = np.array([prim(r) for r in R0]); p1 = np.array([prim(r) for r in R1])
    o.append(f'  principal discordants : aim0 seul {int((p0&~p1).sum())}, aim1 seul {int((~p0&p1).sum())} (McNemar exact p={binomtest(int((p0&~p1).sum()), max(int((p0^p1).sum()),1)).pvalue:.3g})')
    s0 = np.array([site(r) for r in R0]); s1 = np.array([site(r) for r in R1])
    o.append(f'  site vrai discordants : aim0 seul {int((s0&~s1).sum())}, aim1 seul {int((~s0&s1).sum())} (McNemar exact p={binomtest(int((s0&~s1).sum()), max(int((s0^s1).sum()),1)).pvalue:.3g})')
    G = [(r0, r1) for r0, r1 in zip(R0, R1) if not exc(r0) and not exc(r1)]
    def get(r, k):
        if k == 'rh': return r['td']['rh']
        if k == 'nu36': return nu(r, 36) or 0.0
        return r[k]
    for k, lab in (('rh_map_m', 'SECONDAIRE PRINCIPAL r_h carte'), ('rh', 'r_h site vrai'), ('hmin_cont_m', 'h_min'), ('fuel', 'ergols'), ('innov_max', 'innov_max'), ('nu36', 'nu36')):
        x0 = np.array([get(r0, k) for r0, _ in G]); x1 = np.array([get(r1, k) for _, r1 in G]); d = x1 - x0
        nz = d[d != 0]
        try: pw = wilcoxon(x1, x0).pvalue if len(nz) else 1.0
        except Exception: pw = float('nan')
        ps = binomtest(int((nz < 0).sum()), len(nz)).pvalue if len(nz) else 1.0
        o.append(f'  {lab:31s} aim0 med/p99/max {np.median(x0):.4g}/{np.percentile(x0,99):.4g}/{x0.max():.4g} | aim1 {np.median(x1):.4g}/{np.percentile(x1,99):.4g}/{x1.max():.4g} | '
                 f'diff moy {d.mean():+.4g} med {np.median(d):+.4g} | aim1<aim0 {int((d<0).sum())}/{len(nz)} non nuls | Wilcoxon p={pw:.3g} | signe p={ps:.3g}')
    o.append(f'  n apparies {len(ids)} (dont {len(G)} sans exception des deux cotes)')
    return '\n'.join(o)


def mode_qc(ps):
    o = ['== balayage q_c (EXPLORATOIRE, NRHO L2, graines 420..439, apparie entre couples)',
         f'  {"qm":>6s} {"ebs":>4s} {"n":>3s} {"prim":>5s} {"site":>5s} {"crash":>5s} {"exc":>3s} {"hmin_min":>8s} {"rhmap_med":>9s} {"rhmap_max":>9s} {"rh_med":>7s} {"rh_max":>7s} {"fuel_med":>8s} {"NEES12_porte":>12s} {"NEES12_maxnoeud":>15s}']
    rows = []
    for p in ps:
        D, _ = load(p); R = [D[i] for i in sorted(D)]; n = len(R)
        nm = p.split('/')[-1].replace('.jsonl', ''); qm = nm.split('_')[1][2:]; ebs = nm.split('_')[2][3:]
        G = [r for r in R if not exc(r)]
        A = [r['nees12'] for r in G if r.get('nees12')]; L = min(len(a) for a in A); M = np.array([a[:L] for a in A])
        rm = np.array([r['rh_map_m'] for r in G]); rv = np.array([r['td']['rh'] for r in G])
        rows.append((float(qm), float(ebs), f'  {qm:>6s} {ebs:>4s} {n:3d} {sum(prim(r) for r in R):5d} {sum(site(r) for r in R):5d} {sum(crash(r) for r in R):5d} {sum(exc(r) for r in R):3d} '
                     f'{min(r["hmin_cont_m"] for r in G):8.2f} {np.median(rm):9.1f} {rm.max():9.1f} {np.median(rv):7.1f} {rv.max():7.1f} {np.median([r["fuel"] for r in G]):8.2f} {M[:,-1].mean():12.2f} {M.mean(0).max():15.2f}'
                     + ('' if n == 20 else f'  (INCOMPLET n={n})')))
    o += [r[2] for r in sorted(rows)]
    o.append('  NEES12 : dimension 12 attendue pour un filtre coherent ; moyenne sur les tirages, au dernier noeud (porte) et max sur les noeuds de la moyenne.')
    return '\n'.join(o)


if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'fb': print(mode_fb(sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])))
    elif m == 'aim': print(mode_aim(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5:]))
    elif m == 'qc': print(mode_qc(sys.argv[2:]))
