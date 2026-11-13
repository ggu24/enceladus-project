import math
# IM-1 contact (Karlgaard et al. NASA TM-20250010290, Sec. 5): |v|=7.80 m/s, gamma_ground=-44.46 deg
v=7.80; g=math.radians(44.46)
print(f"IM-1 contact: v_vert={v*math.sin(g):.2f} m/s, v_horiz={v*math.cos(g):.2f} m/s")
# NDL range noise model (TM Sec. 3.1): sigma_rho = 1.2e-4*rho + 0.16 m
for rho in [50,200,1000,2000,5000,10000]:
    print(f"NDL sigma_range at {rho:6d} m: {1.2e-4*rho+0.16:.2f} m")
# TSL altimetry precision (MSS 2026 slide 11): 1 m @50 km, 0.3 m @10 km
# Enceladus gravity
GM=7.211e9; R=252.1e3; ge=GM/R**2
print(f"g Enceladus = {ge:.4f} m/s^2")
# Free fall from cutoff h with v_c: impact speed; with height error dh
for hc in [2,5,10,20,50]:
    for vc in [0.0,0.3]:
        vi=math.sqrt(vc**2+2*ge*hc)
        print(f"h_c={hc:3d} m v_c={vc}: v_impact={vi:.2f} m/s")
# Gross failure like IM-2 (software believed ~400 m at touchdown, Aerospace America 22/07/2025):
# If lander follows a descent-rate schedule v(h) ~ k*h with gate, a 400 m bias means it hits at the speed planned for 400 m.
# Constant-deceleration terminal profile v^2 = 2 a h with a = 0.5 g_E... show speed scheduled at 400 m
for a in [0.05,0.1,0.2]:
    print(f"profile v^2=2*{a}*h: scheduled speed at 400 m = {math.sqrt(2*a*400):.1f} m/s")
# Time to detect inconsistency between IMU-propagated altitude and altimeter: IMU accel bias 3 mg (3sigma) -> 1sigma 1 mg
b=1e-3*9.80665
for t in [30,60,120,300]:
    print(f"IMU-only drift (1 mg bias) after {t:3d} s: {0.5*b*t*t:.1f} m, vel err {b*t:.2f} m/s")
