import sys,json
for f in sys.argv[1:]:
  for l in open(f):
    d=json.loads(l); nj={k:('%.1e'%v if v else v) for k,v in (d.get('nu_j') or {}).items()}
    if not nj and d.get('trace'): nj={t['j']:('%.1e'%t['nu'] if t['nu'] else t['nu']) for t in d['trace']}
    print(f,d['i'],d['ok'],d['why'],d['fuel'],d['hmin_cont_m'],'%.2e'%d['nu_max'],'map',d.get('rh_map_m'),'rh',d['td']['rh'],d.get('E36'),d.get('E38'),nj, 'fb',d.get('fb38'),d['cpu'])
