import json, sys
a = json.loads(open(sys.argv[1]).readline()); b = json.loads(open(sys.argv[2]).readline())
d = [k for k in a if k not in ('cpu', 't_replan_med_s') and a[k] != b.get(k, '<absent>')]
print('graine', a['i'], ': champs d\'origine', len(a), '; differents (hors cpu/temps):', d, '; champs ajoutes:', sorted(set(b) - set(a)))
