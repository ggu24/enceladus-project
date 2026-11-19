"""Theoricien cycle 3 (19 nov. 2026) : certificat P25 pour A'' evalue sur les plans reels du 17 (CERT_L2.jsonl, 20 graines x 10 noeuds,
cert_run.py du 17 : m_j = correction minimale exacte, rho_j = marge de la reference sous la nouvelle borne).
A'' : borne min(1-beta_j, 1-dhat_j) Tmax  <=>  beta_eff_j = max(beta_j, dhat_j).
Marge effective : rho~_j = max(rho_j - (beta_eff_j - beta_j), beta_eff_j' - beta_eff_j)  [reference A'' = reference A ecretee a (1-beta_eff_j')]
                  variante rigoureuse sans hypothese d'ecretage : rho~_j = min(rho_j - (beta_eff_j-beta_j) , ...) -> on prend r~_j seul quand beta_eff_j>beta_j.
Test (test L du 17) : m_j <= rho~_j + 1e-12.
dhat_k (modele DIM_DHAT) : dhat = delta + b + bruit RLS ; b ~ N(0, 7.4e-4) constant par graine ; bruit blanc sigma_w = 4.4e-4 par noeud,
filtre g = 0.3 (plancher RLS), 4 noeuds entre deux plans (2 entre 36 et 38). Option gel : dhat_pl(38) = dhat_pl(36)."""
import json, numpy as np, sys
R = [json.loads(l) for l in open('CERT_L2.jsonl')]
B = {int(k): v for k, v in json.load(open('/home/claude/enceladus-project/docs/recherche/scripts/2026-11-17/cycle2/theoricien/bstar.json')).items()}
J = [4, 8, 12, 16, 20, 24, 28, 32, 36, 38]; prev = {4: 0, 8: 4, 12: 8, 16: 12, 20: 16, 24: 20, 28: 24, 32: 28, 36: 32, 38: 36}
rows = [(o['i'], r) for o in R for r in o['cert'] if r['m'] is not None]
rng = np.random.default_rng(0)
NR, g, sw, sb = 400, 0.3, 4.4e-4, 7.4e-4

def dhat_paths(delta, noise):
    """renvoie dict j -> dhat_pl(j) (NR realisations)"""
    if not noise: return {j: np.full(NR, delta) for j in [0] + J}
    b = rng.normal(0, sb, NR); d = np.full(NR, delta) + b  # regime converge (RLS : 1 noeud)
    out = {0: d.copy()}; k = 0
    for j in J:
        for _ in range(j - k): d = (1 - g) * d + g * (delta + b + rng.normal(0, sw, NR))
        k = j; out[j] = d.copy()
    return out

def run(delta, noise, gel, mode):
    P = dhat_paths(delta, noise)
    if gel: P[38] = P[36]
    be = {j: np.maximum(B[j], P[j]) for j in [0] + J}
    cert = {j: [] for j in J}
    for i, r in rows:
        j = r['j']; jp = prev[j]
        rt = be[jp] - be[j]
        rho_t = np.maximum(r['rho'] - (be[j] - B[j]), rt) if mode == 'clip' else np.where(be[j] > B[j], np.minimum(rt, r['rho']), r['rho'] - 0 * rt)
        cert[j].append(np.mean(r['m'] <= rho_t + 1e-12))
    return cert, {j: float(np.median(be[jp := prev[j]] - be[j])) for j in J}

print('n replanifications avec m :', len(rows))
for mode in ('clip', 'rig'):
  for noise in (False, True):
    for gel in (False, True):
      if not noise and gel: continue
      print('\n== mode=%s bruit_dhat=%s gel38=%s' % (mode, noise, gel))
      print('delta  | ' + ' '.join('j=%-5d' % j for j in J) + ' | total | 28-38')
      for delta in (0.0, 0.008, 0.02):
        c, rt = run(delta, noise, gel, mode)
        fr = [np.sum(c[j]) for j in J]; n = [len(c[j]) for j in J]
        tot = sum(fr) / sum(n); late = sum(fr[6:]) / sum(n[6:])
        print('%5.3f  | ' % delta + ' '.join('%5.1f ' % f for f in fr) + ' | %4.1f%% | %4.1f%%' % (100 * tot, 100 * late))
        if mode == 'clip' and noise is False or (mode == 'clip' and gel):
          print('   r~_j med (%%) : ' % () + ' '.join('%6.3f' % (100 * rt[j]) for j in J))
