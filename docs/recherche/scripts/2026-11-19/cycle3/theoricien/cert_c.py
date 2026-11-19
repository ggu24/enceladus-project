"""Theoricien c3 : couverture du certificat P25 (test L du 17 : m_j <= rho~_j) pour des profils de reserve et des regles de borne differents.
regle 'A2' (A'') : beta_eff = max(beta_j, dhat_pl_j) ; regle 'C' (proposition C, additive) : beta_eff = 1-(1-beta_j)(1-dhat_pl_j),
dhat_pl non croissant : dhat_pl_0 = dprior, dhat_pl_j = min(dhat_pl_j', dhat_j + ks) (ks = 3 sigma_eps = 0.0024).
rho~_j = max(rho_j - (beta_eff_j - beta_old_j), beta_eff_j' - beta_eff_j) (reference A'' = reference du 17 ecretee). m_j, rho_j : CERT_L2.jsonl (17 nov.).
Modele de dhat (DIM_DHAT) : delta + b (b~N(0,7.4e-4) par graine) + bruit RLS g=0.3, sigma_w=4.4e-4/noeud. Gel a 38 (dhat_pl_38 = dhat_pl_36)."""
import json, numpy as np
R = [json.loads(l) for l in open('CERT_L2.jsonl')]
P17 = '/home/claude/enceladus-project/docs/recherche/scripts/2026-11-17/cycle2/theoricien/bstar.json'
ld = lambda f: {int(k): v for k, v in json.load(open(f)).items()}
BOLD = ld(P17)
J = [4, 8, 12, 16, 20, 24, 28, 32, 36, 38]; prev = {4: 0, 8: 4, 12: 8, 16: 12, 20: 16, 24: 20, 28: 24, 32: 28, 36: 32, 38: 36}
rows = [r for o in R for r in o['cert'] if r['m'] is not None]
NR, g, sw, sb, ks = 400, 0.3, 4.4e-4, 7.4e-4, 0.0024

def paths(delta, rng):
    b = rng.normal(0, sb, NR); d = delta + b; out = {0: d.copy()}; k = 0
    for j in J:
        for _ in range(j - k): d = (1 - g) * d + g * (delta + b + rng.normal(0, sw, NR))
        k = j; out[j] = d.copy()
    out[38] = out[36]; return out

def cover(B, rule, delta, dprior=0.0, seed=0):
    rng = np.random.default_rng(seed); D = paths(delta, rng)
    if rule == 'C':
        dp = {0: np.full(NR, dprior)}
        for j in J: dp[j] = np.minimum(dp[prev[j]], D[j] + ks)
        dp[38] = dp[36]; be = {j: 1 - (1 - B[j]) * (1 - dp[j]) for j in [0] + J}
    else:
        be = {j: np.maximum(B[j], D[j]) for j in [0] + J}
    c = {j: 0.0 for j in J}; n = {j: 0 for j in J}; rt = {}
    for r in rows:
        j = r['j']; rr = be[prev[j]] - be[j]; rt[j] = float(np.median(rr))
        c[j] += np.mean(r['m'] <= np.maximum(r['rho'] - (be[j] - BOLD[j]), rr) + 1e-12); n[j] += 1
    late = sum(c[j] for j in J[6:]) / sum(n[j] for j in J[6:])
    return c, rt, late

if __name__ == '__main__':
    A = '/tmp/claude-0/-home-claude-enceladus-project/12a8cc9d-7485-5b7b-9aa5-974b55b97991/scratchpad/cycle3/theoricien/alloc/'
    prof = {'beta*(B0=3%)': BOLD, 'B0=3,8%': ld(A + 'bstar_B0.038_j28.json'), 'B0=5%': ld(A + 'bstar_B0.05_j28.json')}
    print('couverture des 80 sauts 28-38 (20 graines L2 du 17) ; par noeud 28/32/36/38 sur 20 ; r~ median (%)')
    for name, B in prof.items():
        for delta in (0.0, 0.008, 0.02):
            c, rt, late = cover(B, 'A2', delta)
            print('A2 %-13s delta=%.3f : %5.1f %% | %s | r~ %s' % (name, delta, 100 * late, ' '.join('%4.1f' % c[j] for j in J[6:]), ' '.join('%.3f' % (100 * rt[j]) for j in J[6:])))
    for dpr in (0.008, 0.02):
        for delta in sorted({0.0, 0.008, dpr}):
            c, rt, late = cover(BOLD, 'C', delta, dpr)
            print('C  beta*, dprior=%.3f delta=%.3f : %5.1f %% | %s | r~ %s' % (dpr, delta, 100 * late, ' '.join('%4.1f' % c[j] for j in J[6:]), ' '.join('%.3f' % (100 * rt[j]) for j in J[6:])))
