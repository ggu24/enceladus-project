# Predictive (calcul jouet, pas de simulateur) pour le pilote A'' vs A''+fbv, graines 5000-5399.
# Bases : CONF3_A2.jsonl (v3, bras A'') : 15 filets / 200, 7 echecs de filet (vz/vh), 9 echecs 'rh' sans filet / 185.
# Filets recuperes toutes chaines : 2 echecs 'rh' / 36 (1583, 3311) -> p_rh ~ 0.05 (taux sans filet 9/185, 19/389, 12/227 ~ 0.05).
import numpy as np
from scipy.stats import binomtest
rng = np.random.default_rng(20261123)
N = 200000; n = 400
pf = rng.beta(15 + .5, 185 + .5, N); F = rng.binomial(n, pf)                 # filets
pe = rng.beta(7 + .5, 8 + .5, N); E = rng.binomial(F, pe)                     # echecs du filet d'origine (vz/vh)
pr = rng.beta(9 + .5, 176 + .5, N); R = rng.binomial(n - F, pr)               # echecs rh sans filet
# bras fbv sur les filets : rh (concordant) 0.05 ; nouveaux echecs propres a fbv (vz 0.01, vh/temps 0.01, ergols 0.004)
Rf = rng.binomial(F, 0.05); Gf = rng.binomial(F, 0.024)
# rh concordant : une graine rh-echec echoue dans les 2 bras -> b = echecs A'' non-rh rattrapes ; c = echecs propres fbv parmi succes A''
Erh = rng.binomial(E, 0.05)
b = E - Erh - rng.binomial(E - Erh, 0.024)
c = rng.binomial(np.maximum(F - E - Rf, 0), 0.024)
def q(x): return np.percentile(x, [5, 10, 50, 90, 95])
print('filets      ', q(F), 'moy %.1f' % F.mean())
print('echecs filet', q(E))
print('echecs A2 tot', q(E + R))
print('echecs fbv  ', q(Rf + Gf), 'P(0)=%.2f' % np.mean(Rf + Gf == 0))
# H3 : McNemar exact unilateral sur (b,c) avec b>=5
idx = rng.choice(N, 20000, replace=False)
h3 = np.mean([(b[i] >= 5) and binomtest(int(b[i]), int(b[i] + c[i]), 0.5, alternative='greater').pvalue < 0.05 for i in idx])
print('P(H3 | run valide) = %.3f' % h3)
# ergols : fbv = 251.0 +- 6.6 (9 rejeux) ; queue : melange 90 % N(251,6.6) + 10 % N(262,6) (type 1148/1513, rh0 grand)
k = F[:50000]
mx = np.array([np.max(np.where(rng.random(kk) < .9, rng.normal(251, 6.6, kk), rng.normal(262, 6, kk))) if kk else 0 for kk in k])
print('ergols max fbv', q(mx), 'P(>274) = %.3f' % np.mean(mx > 274))
