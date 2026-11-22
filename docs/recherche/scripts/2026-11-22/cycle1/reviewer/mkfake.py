import json, sys, csv, copy
P, out, mode = sys.argv[1], sys.argv[2], sys.argv[3]
N = [json.loads(l) for l in open(P + '/PIL_N.jsonl')]; Z = [json.loads(l) for l in open(P + '/PIL_0.jsonl')]
dt = {int(r['graine']): float(r['delta']) for r in csv.DictReader(open(P + '/DELTAS_PIL.csv'))}
def rel(R, first):
    o = []
    for r in sorted(R, key=lambda r: r['i']):
        r = copy.deepcopy(r); r['i'] = first + (r['i'] - 2800); o.append(r)
    return o
L2, A2, P3 = rel(N, 3100), rel(Z, 3100), rel(N, 3500)
if mode == 'faute':
    # injections : echec A3 en 3105 (hmin 5 m), exception en 3110, doublon 3101, trou P3 en 3530, filet A3 en 3120, ligne illisible
    L2[5]['hmin_cont_m'] = 5.0
    L2[10] = {'i': 3110, 'exc': 'Boom'}
    L2[20]['fb38'] = [[38, 1]]
    L2.insert(2, copy.deepcopy(L2[1]))
    P3 = [r for r in P3 if r['i'] != 3530]
with open(out + '/DELTAS_v3.csv', 'w') as f:
    f.write('graine,bloc,delta\n')
    for k in range(60): f.write('%d,L2,%.6f\n' % (3100 + k, dt[2800 + k]))
    for k in range(60): f.write('%d,P3,%.6f\n' % (3500 + k, dt[2800 + k]))
for nm, R in (('CONF3_L2.jsonl', L2), ('CONF3_A2.jsonl', A2), ('CONF3_P3.jsonl', P3)):
    with open(out + '/' + nm, 'w') as f:
        for r in R: f.write(json.dumps(r) + '\n')
        if mode == 'faute' and nm == 'CONF3_L2.jsonl': f.write('{"i": 31\n')
