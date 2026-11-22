"""Construit un dossier W factice pour fig_conf3.py : pilote du 21 (2800-2859) reetiquete.
PIL_N -> CONF3_L2 (3100-3159) et CONF3_P3 (3500-3559, orb='Halo P3 L1') ; PIL_0 -> CONF3_A2 (3100-3159). Copie DELTAS_v3.csv.
Usage : python3 -I mk_test_W.py <dossier pilote> <DELTAS_v3.csv> <W>"""
import json, os, sys, shutil
P, T, W = sys.argv[1:4]; os.makedirs(W, exist_ok=True); shutil.copy(T, os.path.join(W, 'DELTAS_v3.csv'))
def rel(src, dst, off, orb=None):
    with open(os.path.join(W, dst), 'w') as f:
        for l in open(os.path.join(P, src)):
            r = json.loads(l); r['i'] = r['i'] - 2800 + off
            if orb: r['orb'] = orb
            f.write(json.dumps(r) + '\n')
rel('PIL_N.jsonl', 'CONF3_L2.jsonl', 3100); rel('PIL_N.jsonl', 'CONF3_P3.jsonl', 3500, 'Halo P3 L1'); rel('PIL_0.jsonl', 'CONF3_A2.jsonl', 3100)
print('W factice :', sorted(os.listdir(W)))
