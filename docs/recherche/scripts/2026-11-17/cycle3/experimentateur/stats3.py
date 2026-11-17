"""Experimentateur cycle 3 (17 nov. 2026) -- stats pre-enregistrees (PREREG3.txt). Reprend stats2.py (cycle 2) : memes definitions.
python stats3.py c   C_L2.jsonl                         : (c) graines 440..499 sans forcage, appariees a FB5F_L2 (cycle 2) ; cumul avec FINAL_L2
python stats3.py b   V4_L2.jsonl [V4_L2_2.jsonl ...]    : (b) configuration corrigee, graines 500..729 ; ergols vs FINAL_L2 (non apparie)
python stats3.py a   P63_L2.jsonl                       : (a) loi P63 appariee a FINAL_L2 sur 190..229
Les lignes 'exc' (exception) comptent comme ECHEC au critere principal et au site vrai, et comme crash (prudent)."""
import json, sys, os, numpy as np
from scipy.stats import beta as B, wilcoxon, binomtest, mannwhitneyu

C = 0.90
S = '/tmp/claude-0/-home-claude-enceladus-project/16e21151-c461-50f7-acdc-0110782fe0ea/scratchpad'
FINAL = S + '/cycle1/experimentateur/FINAL_L2.jsonl'
FB5F = S + '/cycle2/experimentateur/FB5F_L2.jsonl'


def load(*ps):
    D, dup = {}, []
    for p in ps:
        if not os.path.exists(p): continue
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
def site(r): return contact(r) and r['td']['rh'] < 100 and r['hmin_cont_m'] > 10
def cp_lo(k, n): return 0.0 if k == 0 else B.ppf(1 - C, k, n - k + 1)
def cp_hi(k, n): return 1.0 if k == n else B.ppf(C, k + 1, n - k)
def hb(n): return (1 - C) ** (1 / n)
def nu(r, j):
    for t in r.get('trace', []) or []:
        if t['j'] == j: return t['nu'] if t['nu'] is not None else 1.0
    nj = r.get('nu_j')
    if isinstance(nj, dict) and str(j) in nj: return nj[str(j)] if nj[str(j)] is not None else 1.0
    return None


def e_infeas(r, j):
    """E_j infaisable (certificat sans nu, cycle 2 Theoricien). Champ ecrit par mc_final_v4.py einfo=1 ; la cle exacte est
    fixee dans l'amendement de PREREG3 avant le 1er tirage de (b). Renvoie None si le champ est absent."""
    v = r.get('E%d' % j)    # [amendement 1] cle exacte de mc_final_v4.py einfo=1 : 'E36' = 'faisable' ou statut CLARABEL
    if v is not None: return 'infeasible' in str(v).lower()
    for key in ('einfo', 'E_info', 'Einfo'):
        if key in r and r[key] is not None:
            E = r[key]
            if isinstance(E, dict):
                v = E.get(str(j), E.get(j))
                if isinstance(v, dict):
                    for kk in ('infeas', 'infeasible', 'feas'):
                        if kk in v: return (not v[kk]) if kk == 'feas' else bool(v[kk])
                if isinstance(v, (bool, int)): return bool(v)
                if isinstance(v, str): return v.lower().startswith('inf')
            if isinstance(E, list):
                for e in E:
                    if isinstance(e, dict) and e.get('j') == j:
                        for kk in ('infeas', 'infeasible'):
                            if kk in e: return bool(e[kk])
                        if 'feas' in e: return not e['feas']
                        if 'status' in e: return str(e['status']).lower().startswith('inf')
    for t in r.get('trace', []) or []:
        if t.get('j') == j:
            for kk in ('E_infeas', 'einfeas', 'E_feas'):
                if kk in t: return (not t[kk]) if kk == 'E_feas' else bool(t[kk])
    return None


def contig(D, dup, a, b):
    ids = sorted(D); exp = set(range(a, b + 1))
    miss = sorted(exp - set(ids)); extra = sorted(set(ids) - exp)
    # contiguite : les graines presentes doivent etre un prefixe de chaque bloc de 10 lance dans l'ordre (pas de trou interne)
    holes = [m for m in miss if any(i > m and (i - a) // 10 == (m - a) // 10 for i in ids)]
    return (f'  CONTIGUITE : attendues {a}..{b} ({len(exp)}), presentes {len(ids)}, doublons {dup}, hors plage {extra}, '
            f'manquantes {len(miss)}' + (f' (premiere {miss[0]}, derniere {miss[-1]})' if miss else '') + f', trous internes a un bloc {holes}')


def basic(R, tag):
    n = len(R); o = []
    k = sum(prim(r) for r in R); ks = sum(site(r) for r in R); kc = sum(crash(r) for r in R); ke = sum(exc(r) for r in R)
    o.append(f'  [{tag}] n={n} | PRINCIPAL {k}/{n} | CP inf 90 % {100*cp_lo(k,n):.2f} %' + (f' | H&B R>={100*hb(n):.2f} %' if k == n and n else f' | echecs {[r["i"] for r in R if not prim(r)]}'))
    o.append(f'  [{tag}] site vrai {ks}/{n} ({100*ks/max(n,1):.1f} %) | crashs {kc} (CP sup 90 % {100*cp_hi(kc,n):.2f} %) {[r["i"] for r in R if crash(r)]} | exceptions {ke} {[r["i"] for r in R if exc(r)]}')
    G = [r for r in R if not exc(r)]
    if G:
        h = np.array([r['hmin_cont_m'] for r in G]); f = np.array([r['fuel'] for r in G])
        rm = np.array([r['rh_map_m'] for r in G]); rv = np.array([r['td']['rh'] for r in G])
        o.append(f'  [{tag}] h_min min {h.min():.2f} / q1 % {np.percentile(h,1):.2f} / med {np.median(h):.1f} m | ergols med {np.median(f):.2f} moy {f.mean():.2f} p99 {np.percentile(f,99):.2f} max {f.max():.2f} kg')
        o.append(f'  [{tag}] rh_map med/p99/max {np.median(rm):.1f}/{np.percentile(rm,99):.1f}/{rm.max():.1f} m | rh vrai {np.median(rv):.1f}/{np.percentile(rv,99):.1f}/{rv.max():.1f} m')
        n36 = [r['i'] for r in G if (nu(r, 36) or 0) > 1e-3]; n38 = [r['i'] for r in G if (nu(r, 38) or 0) > 1e-3]
        fb = [r['i'] for r in G if r.get('fb38')]
        o.append(f'  [{tag}] nu36>1e-3 : {len(n36)} {n36} | nu38>1e-3 : {len(n38)} | filet declenche : {len(fb)}/{len(G)} {fb if len(fb) < 15 else ""}')
    return o


def paired(G0, G1, keys, lab0, lab1):
    o = []
    if not G0: return ['  (aucune paire)']
    for k, lab in keys:
        g = (lambda r: r['td']['rh']) if k == 'rh' else ((lambda r: nu(r, 36) or 0.0) if k == 'nu36' else (lambda r, k=k: r[k]))
        x0 = np.array([g(r) for r in G0], float); x1 = np.array([g(r) for r in G1], float); d = x1 - x0; nz = d[d != 0]
        try: pw = wilcoxon(x1, x0).pvalue if len(nz) else 1.0
        except Exception: pw = float('nan')
        ps = binomtest(int((nz < 0).sum()), len(nz)).pvalue if len(nz) else 1.0
        o.append(f'  {lab:22s} {lab0} med/p99/max {np.median(x0):.4g}/{np.percentile(x0,99):.4g}/{x0.max():.4g} | {lab1} {np.median(x1):.4g}/{np.percentile(x1,99):.4g}/{x1.max():.4g} | '
                 f'diff ({lab1}-{lab0}) moy {d.mean():+.4g} med {np.median(d):+.4g} p99 {np.percentile(d,99):+.4g} max {d.max():+.4g} | {lab1}<{lab0} {int((d<0).sum())}/{len(nz)} | Wilcoxon p={pw:.3g} | signe p={ps:.3g}')
    return o


def mode_c(p):
    D, dup = load(p); R = [D[i] for i in sorted(D)]
    o = [f'== (c) configuration finale SANS forcage (mc_final_v2.py, fbth=1e-3 par defaut) {p}', contig(D, dup, 440, 499)]
    o += basic(R, 'C sans forcage')
    Df, _ = load(FB5F); ids = [i for i in sorted(D) if i in Df]
    G = [(Df[i], D[i]) for i in ids if not exc(D[i]) and not exc(Df[i])]
    o.append(f'  APPARIE a FB5F_L2 (cycle 2, filet force fbth=-1) : {len(ids)} paires, {len(G)} sans exception')
    o += paired([a for a, _ in G], [b for _, b in G], (('fuel', 'ERGOLS (kg)'), ('hmin_cont_m', 'h_min (m)'), ('rh_map_m', 'r_h carte (m)'), ('rh', 'r_h vrai (m)')), 'FB5F', 'C')
    if G:
        d = np.array([a['fuel'] - b['fuel'] for a, b in G])
        o.append(f'  COUT APPARIE DU FILET (FB5F - C) : moy {d.mean():+.3f} kg, med {np.median(d):+.3f}, IC 90 % moy (t) [{d.mean()-1.671*d.std(ddof=1)/np.sqrt(len(d)):+.3f}, {d.mean()+1.671*d.std(ddof=1)/np.sqrt(len(d)):+.3f}] kg, min {d.min():+.3f} max {d.max():+.3f}')
    Dr, _ = load(FINAL); Rr = [Dr[i] for i in sorted(Dr)]
    o.append(f'  CUMUL CONFIRMATOIRE configuration finale L2 : FINAL_L2 (190..419) + C (440..499)')
    o += basic(Rr + R, 'cumul')
    return '\n'.join(o)


def mode_b(ps):
    D, dup = load(*ps); R = [D[i] for i in sorted(D)]
    o = [f'== (b) configuration finale CORRIGEE (mc_final_v4.py nuwk=1 einfo=1) {ps}', contig(D, dup, 500, 729)]
    o += basic(R, 'V4')
    G = [r for r in R if not exc(r)]
    n36 = [r['i'] for r in G if (nu(r, 36) or 0) > 1e-3]
    o.append(f'  SECONDAIRE nu36>1e-3 : {len(n36)}/{len(R)} (prevision <= 2 sur 230 ; reference confirmatoire cycle 1 : 10/230) -> '
             + ('prevision TENUE' if len(n36) <= 2 else 'prevision ECHOUEE') + ('' if len(R) >= 230 else ' (PROVISOIRE)'))
    nuall = [r['i'] for r in G if any((t.get('nu') or 0) > 1e-3 for t in (r.get('trace') or []))]
    o.append(f'  descriptif : tirages avec un nu_j>1e-3 a un noeud quelconque : {len(nuall)} {nuall[:20]}')
    E = [e_infeas(r, 36) for r in G]; known = [e for e in E if e is not None]
    nf = [(r['i'], r.get('E36')) for r in G if r.get('E36') is not None and r.get('E36') != 'faisable']
    o.append(f'  E36 statut != faisable (tous statuts) : {len(nf)} {nf[:20]} | E38 != faisable : {[(r["i"], r.get("E38")) for r in G if r.get("E38") not in (None, "faisable")][:20]}')
    o.append(f'  SECONDAIRE E_36 infaisable : {sum(known)}/{len(known)} renseignes ({len(E)-len(known)} sans champ) {[r["i"] for r, e in zip(G, E) if e]}')
    Dr, _ = load(FINAL); fr = np.array([r['fuel'] for r in Dr.values() if not exc(r)]); hr = np.array([r['hmin_cont_m'] for r in Dr.values() if not exc(r)])
    if G:
        f = np.array([r['fuel'] for r in G]); h = np.array([r['hmin_cont_m'] for r in G])
        u = mannwhitneyu(f, fr, alternative='two-sided'); uh = mannwhitneyu(h, hr, alternative='two-sided')
        o.append(f'  ERGOLS vs FINAL_L2 (NON apparie) : med {np.median(f):.2f} vs {np.median(fr):.2f} ({np.median(f)-np.median(fr):+.2f} kg) ; moy {f.mean()-fr.mean():+.2f} ; p99 {np.percentile(f,99):.2f} vs {np.percentile(fr,99):.2f} ; Mann-Whitney p={u.pvalue:.2g}')
        o.append(f'  h_min vs FINAL_L2 (NON apparie) : min {h.min():.2f} vs {hr.min():.2f} ; q1 % {np.percentile(h,1):.2f} vs {np.percentile(hr,1):.2f} ; med {np.median(h):.1f} vs {np.median(hr):.1f} ; Mann-Whitney p={uh.pvalue:.2g}')
    k = sum(prim(r) for r in R); n = len(R)
    o.append(f'  VERDICT PRINCIPAL ' + ('(FINAL)' if n >= 230 else f'(PROVISOIRE n={n})') + f' : {k}/{n}, CP inf 90 % {100*cp_lo(k,n):.2f} %'
             + (' -> fiabilite >= 99 % a 90 % ATTEINTE' if n >= 230 and k == n else (' -> NON atteinte' if k < n else '')))
    return '\n'.join(o)


def mode_a(p, gate_key=None):
    D, dup = load(p); Dr, _ = load(FINAL)
    o = [f'== (a) loi classique guid=p63 appariee a FINAL_L2 (190..229) {p}', contig(D, dup, 190, 229)]
    ids = [i for i in sorted(D) if 190 <= i <= 229 and i in Dr]
    R1 = [D[i] for i in ids]; R0 = [Dr[i] for i in ids]
    o += basic(R0, 'cvx FINAL'); o += basic(R1, 'P63')
    p0 = np.array([prim(r) for r in R0], dtype=bool); p1 = np.array([prim(r) for r in R1], dtype=bool)
    b_, c_ = int((p0 & ~p1).sum()), int((~p0 & p1).sum())
    o.append(f'  principal discordants : cvx seul {b_}, P63 seul {c_} (McNemar exact p={binomtest(b_, max(b_+c_,1)).pvalue:.3g})')
    G = [(r0, r1) for r0, r1 in zip(R0, R1) if not exc(r0) and not exc(r1)]
    o += paired([a for a, _ in G], [b for _, b in G], (('fuel', 'ERGOLS (kg)'), ('gate_err_m', 'erreur porte r (m)'), ('gate_err_v', 'erreur porte v (m/s)'),
                                                       ('hmin_cont_m', 'h_min (m)'), ('rh_map_m', 'r_h carte (m)'), ('rh', 'r_h vrai (m)')), 'cvx', 'P63')
    if G:
        x = np.array([(b['fuel'] - a['fuel']) / a['fuel'] * 100 for a, b in G])
        o.append(f'  SURCOUT RELATIF P63 vs cvx (%, apparie) : med {np.median(x):+.2f} moy {x.mean():+.2f} min {x.min():+.2f} max {x.max():+.2f} ; dans [+5, +25] % : {int(((x>=5)&(x<=25)).sum())}/{len(x)}')
        gm = max(r['gate_err_m'] for r in Dr.values() if not exc(r)); gv = max(r['gate_err_v'] for r in Dr.values() if not exc(r))
        if gate_key:
            pa = [bool(b.get(gate_key)) for _, b in G]
            o.append(f'  PORTE ATTEINTE (champ {gate_key}) : {sum(pa)}/{len(pa)}')
        pe = [(b['gate_err_m'] <= gm and b['gate_err_v'] <= gv) for _, b in G]
        o.append(f'  PORTE ATTEINTE (enveloppe convexe FINAL_L2 : erreur r <= {gm:.1f} m ET v <= {gv:.3f} m/s) : {sum(pe)}/{len(pe)}')
    return '\n'.join(o)


if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'c': print(mode_c(sys.argv[2]))
    elif m == 'b': print(mode_b(sys.argv[2:]))
    elif m == 'a': print(mode_a(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None))
