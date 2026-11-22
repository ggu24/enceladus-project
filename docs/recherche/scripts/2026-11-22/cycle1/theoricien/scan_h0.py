"""Balayage de h0 pres du seuil (jouet nurel_jouet.py) : cherche les cas ou NG rattrape et compare NL, NS ; (C) au replan suivant."""
import nurel_jouet as T
for (d, E0, DH) in [(0.02, 0.02, 30.0), (0.02, 0.015, 60.0), (0.0, 0.01, 60.0)]:
    print(f'--- delta={d} E0={E0} DH={DH}')
    for h0 in range(2400, 2600, 15):
        row = f' h0={h0}:'
        for var in ('A2', 'NG', 'NL', 'NS'):
            r = T.sim(float(h0), -15.0, d, E0, DH, var); ok = abs(r['h']) < 1 and abs(r['v']) < 0.1
            row += f' {var} {"OK " if ok else "ECH"} trig{r["trig"]} C!{r["Cviol"]} f{r["fuel"]:.2f};'
        print(row)
