import json,sys
a=[json.loads(l) for l in open(sys.argv[1])]; b=[json.loads(l) for l in open(sys.argv[2])]
a={d['i']:d for d in a}; b={d['i']:d for d in b}; s=int(sys.argv[3])
ign={'cpu','t_replan_med_s','trace_pkl'}
diff=[k for k in set(a[s])|set(b[s]) if k not in ign and a[s].get(k)!=b[s].get(k)]
print('seed',s,'champs differents (hors cpu/temps):',diff)
