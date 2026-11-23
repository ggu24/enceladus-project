# Verifie numeriquement : (1) d a_req/dt = w/(h-hf) (a_req - a) ; (2) si a = k a_req : a_req = a_req0 ((h-hf)/(h0-hf))^(k-1).
# w = |v_z|, dw/dt = -a, dh/dt = -w. Integration RK4 fine, a quelconque (sinus) pour (1).
import numpy as np
hf, v0 = 20.0, 1.0
areq = lambda h, w: (w*w - v0*v0) / (2 * (h - hf))
# (1)
rng = np.random.default_rng(1); err = 0
for _ in range(200):
    h, w, a = rng.uniform(60, 400), rng.uniform(2, 7), rng.uniform(0.0, 0.07); e = 1e-6
    num = (areq(h - w*e, w - a*e) - areq(h + w*e, w + a*e)) / (2*e)
    err = max(err, abs(num - w / (h - hf) * (areq(h, w) - a)))
print('(1) ecart max derivee numerique / identite : %.2e' % err)
# (2)
for k in (1.0, 1.5, 2.0):
    h, w, dt = 370.0, 6.5, 1e-3; p0 = areq(h, w); D0 = h - hf; worst = 0
    f = lambda y: np.array([-y[1], -k * areq(y[0], y[1])])
    y = np.array([h, w])
    while y[1] > 1.2 and y[0] - hf > 1:
        k1 = f(y); k2 = f(y + dt/2*k1); k3 = f(y + dt/2*k2); k4 = f(y + dt*k3); y = y + dt/6*(k1 + 2*k2 + 2*k3 + k4)
        worst = max(worst, abs(areq(*y) - p0 * ((y[0]-hf)/D0)**(k-1)) / p0)
    print('(2) k=%.1f : ecart relatif max %.1e ; fin h=%.2f m, w=%.3f m/s' % (k, worst, y[0], y[1]))
