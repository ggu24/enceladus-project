import sys,json
for f in sys.argv[1:]:
  for l in open(f):
    if not l.startswith('{'): continue
    d=json.loads(l)
    if 'exc' in d: print(f,'EXC',d['exc']); continue
    c=d['cfg']; print(f,d['i'],d['ok'],d['why'],'fuel',d['fuel'],'gate',d['gate_err_m'],d['gate_err_v'],'hmin',d['hmin_cont_m'],'burn',d['t_burn_s'],'sw',d['t_switch_s'],'noroot',d['n_noroot'],'map',d['rh_map_m'],'td',{k:(round(v,2) if isinstance(v,float) else v) for k,v in d['td'].items()}, 'cfg',c['p63root'],c['p63ign'],c['p63h'],c['p63d'],c['p63vz'],c['p63vh'])
