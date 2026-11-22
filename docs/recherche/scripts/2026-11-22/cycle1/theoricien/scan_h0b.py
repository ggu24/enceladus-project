"""Balayage fin de h0 (2296-2400 m) pres de la limite d'autorite (jouet nurel_jouet.py)."""
import nurel_jouet as T
for (d, E0, DH) in [(0.02, 0.01, 0.0), (0.02, 0.02, 0.0), (0.02, 0.01, 10.0), (0.02, 0.02, 10.0)]:
    print(f'--- delta={d} E0={E0} DH={DH}')
    for h0 in (2298, 2302, 2306, 2310, 2320, 2335, 2350, 2370, 2390):
        row = f' h0={h0}:'
        for var in ('A2', 'NG', 'NL', 'NS'):
            r = T.sim(float(h0), -15.0, d, E0, DH, var); ok = abs(r['h']) < 1 and abs(r['v']) < 0.1
            row += f' {var} {"OK " if ok else "ECH"} t{r["trig"]} C!{r["Cviol"]} nu{r["numax"]:.0e};'
        print(row)
