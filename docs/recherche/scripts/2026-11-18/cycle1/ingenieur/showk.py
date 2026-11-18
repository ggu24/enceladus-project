import json,sys
for f in sys.argv[1:]:
  for l in open(f):
    r=json.loads(l)
    if 'exc' in r: print(f, r['exc'], r['tb'][-600:]); continue
    td=r['td']; print(f, r['i'], 'ok' if r['ok'] else r['why'], 'gate %.0fm %.2fm/s'%(r['gate_err_m'],r['gate_err_v']), 'fuel %.1f'%r['fuel'], 'hmin %.1f'%r['hmin_cont_m'], 'rec',r.get('t_recov_s'),'gate',r.get('t_gate_s'),'marge',r.get('marge_recov_s'),'rhmap',r['rh_map_m'],'vz',td.get('vz'),'vh',td.get('vh'), 'cpu',r['cpu'])
    if len(sys.argv)==2:
      for x in r.get('trace',[])[::8]: print('  ',x)
      print('  thr', r.get('thr',[])[::6])
