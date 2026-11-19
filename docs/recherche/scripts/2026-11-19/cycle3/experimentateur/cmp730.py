import json, sys
O = {json.loads(l)['i']: json.loads(l) for l in open(sys.argv[1])}
N = [json.loads(l) for l in open(sys.argv[2])]
for n in N:
    o = O[n['i']]; diff = []; skip = {'cpu', 't_replan'}
    for k in o:
        if k in skip: continue
        if k not in n: diff.append((k, 'ABSENT')); continue
        if o[k] != n[k]: diff.append((k, str(o[k])[:80], str(n[k])[:80]))
    print('graine', n['i'], 'champs origine', len(o), 'compares', len([k for k in o if k not in skip]), 'differents', len(diff), 'ajoutes', len(set(n) - set(o)))
    for d in diff: print('  ', d)
