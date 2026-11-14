"""Synthese des sorties navcov.py : rapports max/min de sigma sur les variables de decision. Usage : python analyse.py out_*.jsonl"""
import sys, json, itertools
rows = [json.loads(l) for f in sys.argv[1:] for l in open(f) if l.startswith('{')]
K = ['sig_r_m', 'sig_v_cms', 'sig_h_ign_m', 'sig_hp_m', 'sig_tp_s']
def sel(**kw): return [r for r in rows if all(r[k] == v for k, v in kw.items())]
def rat(rs, k): v = [r[k] for r in rs]; return max(v) / max(min(v), 1e-12), min(v), max(v)
orbits = sorted(set(r['orbit'] for r in rows)); sens = list(dict.fromkeys(r['sens'] for r in rows))
print('== Tableau de base : cad 60 s, qa 0, pas de TCM, hp 2 km')
for o in orbits:
    for s in sens:
        for r in sel(orbit=o, sens=s, cad=60.0, qa=0.0, tcm=None, hp=2.0):
            print(f"{o:11s} {s:11s} tlead {r['t_lead']:6.0f}  " + '  '.join(f"{k}={r[k]}" for k in K))
print('\n== Rapports max/min a capteur fixe, sur (t_lead in {600..4000}, hp in {2,5}) [cout ~ +-1 kg : arrivee fixe, cf. API.md] cad 60, qa 0')
for o in orbits:
    for s in sens:
        if s == 'none': continue
        rs = sel(orbit=o, sens=s, cad=60.0, qa=0.0, tcm=None)
        rs2 = [r for r in rs if r['t_lead'] <= 1500]   # plage t_lead 600-1500 s
        print(f"{o:11s} {s:11s} " + '  '.join(f"{k}: x{rat(rs, k)[0]:.2f} ({rat(rs,k)[1]}-{rat(rs,k)[2]})" for k in K) +
              f"  | t_lead<=1500 : sig_hp x{rat(rs2,'sig_hp_m')[0]:.2f}, sig_r x{rat(rs2,'sig_r_m')[0]:.2f}")
print('\n== Rapports a t_lead, hp fixes (990, 2) sur l\'orbite de depart (cad 60, qa 0)')
for s in sens:
    rs = sel(sens=s, cad=60.0, qa=0.0, tcm=None, hp=2.0, t_lead=990.0)
    print(f"{s:11s} " + '  '.join(f"{k}: x{rat(rs, k)[0]:.2f}" for k in K) + '   ' + ', '.join(f"{r['orbit']}:{r['sig_hp_m']}" for r in rs))
print('\n== Cadence 60 -> 600 s, TCM, bruit de processus (NRHO L2/L1, hp 2, tlead 990)')
for o in orbits:
    for s in ('opt1mrad', 'rf10m_1cms', 'opt0.1mrad'):
        for q in (0.0, 1e-11):
            for c in (60.0, 600.0):
                for r in sel(orbit=o, sens=s, cad=c, qa=q, hp=2.0, t_lead=990.0):
                    print(f"{o:11s} {s:11s} qa={q:g} cad={c:4.0f} tcm={r['tcm']}  " + '  '.join(f"{k}={r[k]}" for k in K))
cpu = [r['cpu_kf'] for r in rows]; stm = [r['cpu_stm'] for r in rows]
print(f"\nCPU : KF 12 etats {min(cpu):.3f}-{max(cpu):.3f} s/cas ; STM (2 arcs) {min(stm):.2f}-{max(stm):.2f} s ; deorbit {sorted(set(r['cpu_deorbit'] for r in rows))} s ; N lignes {len(rows)}")
