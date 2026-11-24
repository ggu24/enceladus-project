"""Theoricien 24 nov. c1 : marge liberee mu_j/min(a_bar) sous A'' (borne min(1-beta_j, 1-dhat)), dhat constant.
Formule : mu_j/a = max(beta_j', dhat) - max(beta_j, dhat) ; reserve restante apres j : (max(beta_j, dhat) - max(0, dhat)).
Verification par force brute de la formule fermee contre la definition f_j = min(1-beta_j, 1-dhat).
Profil beta* : bstar.json du code fige (2026-11-21/cycle4/pilote/code/bstar.json)."""
import json, numpy as np
B = {int(k): v for k, v in json.load(open('/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21/cycle4/pilote/code/bstar.json')).items()}
nodes = sorted(B)
f = lambda j, d: min(1 - B[j], 1 - d)
print('beta* (%):', {j: round(100 * B[j], 3) for j in nodes})
# verification de la formule fermee sur une grille
err = 0.0
for d in np.linspace(-0.05, 0.10, 301):
    for a, b in zip(nodes[:-1], nodes[1:]):
        mu_def = f(b, d) - f(a, d); mu_cl = max(B[a], d) - max(B[b], d); err = max(err, abs(mu_def - mu_cl))
print('ecart max formule fermee / definition :', err)
print('\nmarge liberee mu_j / min a_bar (% de T_max), par noeud de replanification (j\' -> j) :')
print('dhat(%)  ' + '  '.join('%2d->%2d' % (a, b) for a, b in zip(nodes[:-1], nodes[1:]) if B[a] != B[b]) + '   reserve totale restante au noeud 24')
for d in (-0.02, 0.0, 0.005, 0.008, 0.01, 0.015, 0.02, 0.025, 0.03):
    row = [100 * (f(b, d) - f(a, d)) for a, b in zip(nodes[:-1], nodes[1:]) if B[a] != B[b]]
    print('%5.1f   ' % (100 * d) + '  '.join('%6.3f' % v for v in row) + '   %6.3f' % (100 * (max(B[24], d) - max(0.0, d))))
