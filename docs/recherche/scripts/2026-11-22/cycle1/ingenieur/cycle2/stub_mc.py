"""Bouchon de mc_final_vert2.py pour l'essai a blanc (DRY=1) de run_c2.sh : ecrit n lignes factices {i, args} dans <son dossier>/<out>.
FAILAT=<graine> : simule un plantage (code 1) a cette graine ; SHORT=<graine> : ecrit une ligne de moins dans le bloc contenant cette graine."""
import sys, os, json
kw = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a)
i0, n = int(kw['i0']), int(kw['n']); F = os.environ.get('FAILAT'); S = os.environ.get('SHORT')
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), kw['out']), 'a') as f:
    for i in range(i0, i0 + n):
        if F and int(F) == i: sys.exit(1)
        if S and int(S) == i: continue
        f.write(json.dumps(dict(i=i, dry=1, args=kw)) + '\n')
