import json,sys
for f in sys.argv[1:]:
    for l in open(f):
        r=json.loads(l)
        if 'i' not in r: continue
        acts=[(g['j'],g['act'],g.get('b_ref')) for g in r.get('gplan',[]) if g['act']]
        print(f.split('/')[-1], r['i'], 'ok',r['ok'], r['why'], 'hmin_cont',r['hmin_cont_m'], 'hmin_nodes',r.get('hmin_nodes_m'), 'rh_map',r['rh_map_m'],'fuel',r['fuel'],'fb',None if not r.get('fb38') else r['fb38']['j'],'nu_max','%.2g'%r['nu_max'],'dh_f',r.get('dh_final'),'gd',r['gd'],'acts',acts, 'cpu',r['cpu'])
