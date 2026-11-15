"""L2 : test du lemme P25 sur les traces du Reviewer. Pour chaque replanification tracee (j, innov, err_v, nu) :
T = (40 - j) * 45 s ; mu_j = (beta_prev - beta_j) rho, rho = 0,178 m/s^2, beta_j = 0,03 (1 - j/40) (ou constant : mu = 0) ;
saut : dr_inf ~ 1000 * innov m (innov = ||Sx^-1 (xh - xref)||_inf, Sx = 1 km / 0,1 km/s : BORNE SUPERIEURE de dr_inf),
dv_inf : variante A = 0 (optimiste), variante B = err_v (erreur d'estime courante, proxy [SUPPOSE]).
Predit faisable si 4 (dr - wr)_+ / T^2 + 3 (dv - wv)_+ / T <= mu / sqrt(3). Observe infaisable si nu > 1e-3.
Usage : python l2_test.py"""
import json, numpy as np
S = '/tmp/claude-0/-home-claude-enceladus-project/e89ea745-2d3d-51f9-b6ec-eebdc71bcc62/scratchpad/cycle2/reviewer/'
F = {'E_orb (porte dure)': ('/home/claude/enceladus-project/docs/recherche/scripts/2026-11-15/cycle1/reviewer/E_orb.jsonl', 0, 0, False),
     'R1 (boite, w_v=0)': (S + 'R1.jsonl', 30, 0.0, False), 'R2 (boite + repli, w_v=0)': (S + 'R2.jsonl', 30, 0.0, False), 'R1B (boite, beta const, w_v=0)': (S + 'R1B.jsonl', 30, 0.0, True)}
rho = 0.178; beta = lambda j: 0.03 * (1 - j / 40)
def prev(j): return 36 if j == 38 else j - 4
for name, (f, wr, wv, bconst) in F.items():
    M = {v: np.zeros((2, 2), int) for v in 'AB'}; ex = []; nn = 0
    for l in open(f):
        r = json.loads(l)
        for q in r.get('trace', []):
            j = q['j']; nu = q.get('nu'); 
            if nu is None or j < 8: continue
            T = (40 - j) * 45.0; mu = 0.0 if bconst else (beta(prev(j)) - beta(j)) * rho
            dr = 1000 * q['innov']; nn += 1
            for v, dv in (('A', 0.0), ('B', q['err_v'])):
                g = 4 * max(dr - wr, 0) / T ** 2 + 3 * max(dv - wv, 0) / T
                pf = g <= mu / np.sqrt(3) + 1e-15; oi = nu > 1e-3
                M[v][int(pf), int(oi)] += 1
                if pf and oi and v == 'B': ex.append((r['i'], j, round(dr, 1), dv, nu))
    print(f'== {name} : {nn} replanifications (j >= 8)')
    for v in 'AB':
        m = M[v]; print(f'  variante {v} : [predit faisable & obs. faisable {m[1,0]}, predit faisable & obs. INFAISABLE {m[1,1]}, non garanti & obs. faisable {m[0,0]}, non garanti & obs. infaisable {m[0,1]}]')
    print('  contre-exemples (variante B) :', ex[:8])
