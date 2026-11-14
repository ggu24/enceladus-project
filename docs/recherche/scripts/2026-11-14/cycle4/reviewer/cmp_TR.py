"""Comparaison tirage par tirage : cas principal avec regle TR (kappa=1,5) contre les 97/100 du Reviewer (cycles 2-3, Delta = 0,5)."""
import json, numpy as np
B = '/tmp/claude-0/-home-claude-enceladus-project/387a63e6-74bb-5ad4-9017-f0e439f6e9e6/scratchpad/'
L = lambda *fs: {r['i']: r for f in fs for r in map(json.loads, open(f))}
ref = L(B + 'cycle2/reviewer/T_B_TRN5km_gate.jsonl', B + 'cycle3/reviewer/M_main_i40.jsonl'); new = L('TR_main.jsonl')
ids = sorted(set(ref) & set(new))
def wil(k, n, z=1.96):
    p = k/n; c = (p + z*z/(2*n))/(1 + z*z/n); h = z*np.sqrt(p*(1-p)/n + z*z/(4*n*n))/(1 + z*z/n); return round(100*(c-h), 1), round(100*(c+h), 1)
a = sum(ref[i]['ok'] for i in ids); b = sum(new[i]['ok'] for i in ids)
print(f"n = {len(ids)} ; Delta 0,5 : {a} {wil(a, len(ids))} ; regle TR : {b} {wil(b, len(ids))}")
print("gagnes :", [i for i in ids if new[i]['ok'] and not ref[i]['ok']], " perdus :", [(i, new[i]['why'], new[i]['gate_err_m'], round(new[i]['nu_max'], 3)) for i in ids if ref[i]['ok'] and not new[i]['ok']])
print("echecs restants :", [(i, new[i]['why'], new[i]['gate_err_m'], round(new[i]['nu_max'], 3), new[i]['fuel']) for i in ids if not new[i]['ok']])
d = [new[i]['fuel'] - ref[i]['fuel'] for i in ids]
print("ergols : regle p50/p99", np.percentile([new[i]['fuel'] for i in ids], [50, 99]).round(2).tolist(), "; delta par tirage p50/min/max", np.round([np.median(d), min(d), max(d)], 2).tolist())
print("temps de replanification med/max (s) :", round(np.median([new[i]['t_replan_med_s'] for i in ids]), 3), max(new[i]['t_replan_max_s'] for i in ids), "; innovation max p50/max", round(np.median([new[i]['innov_max'] for i in ids]), 3), max(new[i]['innov_max'] for i in ids))
