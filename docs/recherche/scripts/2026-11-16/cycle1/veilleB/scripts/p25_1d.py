"""P25 en 1D (arc terminal saturé, structure coast + pleine poussée de Mahajan AAS 24-253, éq. 28-32).
Hypothèses : vertical, masse et g constants, correction tardive = décalage d'altitude dh (véhicule plus bas)."""
from math import sqrt
g, N0 = 0.113, 1.47            # Encelade, T/W ENCORE-like (500 N, 3 t)
an = (N0-1)*g                   # décélération nette disponible
for dh in (5, 10, 20, 40):
    print(f"dh={dh:2d} m sans réserve -> v_impact = sqrt(2 a dh) = {sqrt(2*an*dh):.2f} m/s")
for h in (100, 300, 1000):
    for dh in (10, 40):
        beta = (1-1/N0)*dh/h    # réserve libérable nécessaire si correction dh arrive à l'altitude h
        print(f"h={h:4d} m dh={dh} m -> beta = (1-1/N0) dh/h = {100*beta:.1f} % de Tmax")
# erreur de vitesse : distance d'arrêt équivalente dh_eq = v dv / a
for h in (100, 300):
    v = sqrt(2*an*h); print(f"h={h}: v_arc={v:.2f} m/s, dv=0.1 m/s -> dh_eq={v*0.1/an:.1f} m")
