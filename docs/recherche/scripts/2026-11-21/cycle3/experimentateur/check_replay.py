"""Verifie le rejeu du flux rn : |e0[:3]| et |e0[3:6]| doivent egaler e_ign_r_m et e_ign_v enregistres (meme appel standard_normal(9) que b = e0[6:9])."""
import json, sys, numpy as np
for fn in sys.argv[1:]:
    m = 0; mv = 0; n = 0
    for l in open(fn):
        d = json.loads(l); z = np.random.default_rng(7000000 + 1000 + d['i']).standard_normal(9)
        m = max(m, abs(491.1 * np.linalg.norm(z[:3]) - d['e_ign_r_m'])); mv = max(mv, abs(0.2291 * np.linalg.norm(z[3:6]) - d['e_ign_v'])); n += 1
    print(fn.split('/')[-1], 'n', n, 'max ecart r %.3f m, v %.4f m/s' % (m, mv))
