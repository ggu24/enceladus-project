import json, sys
a = json.loads(open(sys.argv[1]).readline()); b = [json.loads(l) for l in open(sys.argv[2]) if json.loads(l)['i'] == a['i']][0]
skip = {'cpu', 't_replan_med_s'}
com = [k for k in b if k in a and k not in skip]; diff = [k for k in com if a[k] != b[k]]
print('seed', a['i'], 'champs communs', len(com), '(hors cpu, t_replan_med_s) ; differents :', diff, '; champs ajoutes :', sorted(set(a) - set(b)), '; manquants :', sorted(set(b) - set(a)))
