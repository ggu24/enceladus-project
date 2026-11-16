"""Plans d'échantillonnage binomiaux (Hanson & Beard, NASA/TP-2010-216447, sec. 4.1, app. B-C)
appliqués au critère du cycle 1 (V1 >= 95 % sur >= 80 graines, borne de Wilson >= 88 %)."""
from math import comb, sqrt
def cdf(k, n, p): return sum(comb(n, j)*p**j*(1-p)**(n-j) for j in range(k+1))
def nmin(pf, k, cr=0.10):
    n = k+1
    while cdf(k, n, pf) > cr: n += 1
    return n
def wilson_lo(s, n, z=1.96):
    p = s/n; return (p+z*z/(2*n)-z*sqrt(p*(1-p)/n+z*z/(4*n*n)))/(1+z*z/n)
def cp_lo(s, n, cr=0.10):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        m = (lo+hi)/2
        if 1-cdf(s-1, n, m) < cr: lo = m
        else: hi = m
    return lo
if __name__ == "__main__":
    print("check Hanson Table 2 : pf=0.0027,k=1 ->", nmin(0.0027, 1), "(attendu 1440)")
    for pf in (0.05, 0.12):
        print("pf", pf, [(k, nmin(pf, k)) for k in range(6)])
    for s in (80, 78, 77, 76):
        print(f"{s}/80 Wilson95_lo={wilson_lo(s,80):.4f}  CP90_lo={cp_lo(s,80):.4f}")
