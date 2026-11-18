"""[Ingenieur, cycle 2, 03:28] Controle 'allumage oracle' (EXPLORATOIRE, FUITE VOLONTAIRE : le critere est juge sur la VERITE).
Pour chaque graine : (0) K FIGE (mc_klumpp.py, allumage a bord p63igm=demand eta>=0,88) -> t_ign_K ;
(1) mc_klumpp_c2.py p63igm=fixed p63ign = t_ign_K + d, d = 2, 4, ... jusqu'au premier echec, puis d_fail - 1 ;
garde le plus grand d qui pose au critere principal (contact |vz|<=1,5, vh<=0,5, hmin_cont_m>10, rh_map_m<100, ergols<=274).
Hypothese : succes monotone en d (pas de balayage au-dela du premier echec) [SUPPOSE].
Usage : python oracle.py <options K figees> ids=930,931,... out=ORACLE.jsonl   (un seul processus, modele charge une fois)."""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mc_klumpp as KF      # fige
import mc_klumpp_c2 as K2   # options c2 (meme mc_final_v4 / mc_term_TR importes)
kw = KF.kw


def principal(r):
    td = r.get('td', {})
    return bool('exc' not in r and td.get('landed') and abs(td['vz']) <= 1.5 and td['vh'] <= 0.5 and r['hmin_cont_m'] > 10 and r['rh_map_m'] < 100 and r['fuel'] <= 274)


def slim(r):
    return {k: r.get(k) for k in ('i', 'fuel', 'fuel_brk', 'rh_map_m', 'hmin_cont_m', 'marge_recov_s', 'n_noroot', 'gate_err_v')} | dict(t_ign_s=r['cfg']['t_ign_s'], vz=r['td'].get('vz'), vh=r['td'].get('vh'), P=principal(r))


nom = KF.M.nominal()
f = open(os.path.join(HERE, kw.get('out', 'ORACLE.jsonl')), 'a')
for i in [int(s) for s in kw['ids'].split(',')]:
    tic = time.time()
    kw['p63igm'] = 'demand'   # kw est le MEME dict pour KF et K2 (F.kw)
    r0 = KF.run_p63(i, nom); s0 = slim(r0); tK = r0['cfg']['t_ign_s']; runs = [dict(d=0.0, **s0)]
    assert K2.kw is kw; kw['p63igm'] = 'fixed'
    def at(d):
        K2.P63IGN = tK + d; r = K2.run_p63(i, nom); s = slim(r); runs.append(dict(d=d, **s)); return s['P']
    best = 0.0 if s0['P'] else None
    if s0['P']:
        d = 2.0
        while d <= 40 and at(d): best = d; d += 2.0
        if d <= 40 and at(d - 1.0): best = d - 1.0
    ob = next((x for x in runs if x['d'] == best), None) if best is not None else None
    out = dict(i=i, t_ign_K=tK, K=s0, d_oracle=best, oracle=ob, runs=runs, cpu=round(time.time() - tic, 1))
    print(json.dumps(dict(i=i, tK=tK, PK=s0['P'], fuelK=s0['fuel'], d=best, fuelO=None if ob is None else ob['fuel'], n=len(runs), cpu=out['cpu'])), flush=True)
    f.write(json.dumps(out) + '\n'); f.flush()
