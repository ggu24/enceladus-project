"""Raffine verif_sha.json : pour chaque ECHEC, teste (1) si une autre ligne du meme fichier SHA pour le meme nom est OK
(=> VERSION_ANTERIEURE : le fichier SHA garde l'historique), (2) si un PREFIXE du fichier (coupe a une fin de ligne) a le hash
attendu (=> OK_PREFIXE : amendement ajoute en bas). Ecrit un tableau Markdown par fichier SHA."""
import json, hashlib, os, sys, collections, re
R='/home/claude/enceladus-project'
data=json.load(open(sys.argv[1]))
# hash attendus : relire les fichiers SHA
def lines(sf):
    out=[]
    for ln in open(os.path.join(R,sf),errors='replace'):
        m=re.match(r'^\s*(?:SHA256\s*\((.+)\)\s*=\s*([0-9a-f]{64})|([0-9a-f]{64})\s+\*?(.+?))\s*$',ln.strip())
        if m: out.append((m.group(1),m.group(2)) if m.group(1) else (m.group(4),m.group(3)))
    return out
def prefix_ok(p,hx):
    b=open(p,'rb').read(); idx=[i+1 for i,c in enumerate(b) if c==10]
    for k in idx:
        if hashlib.sha256(b[:k]).hexdigest()==hx: return k,len(b)
    return None
tot=collections.Counter(); md=[]
for sf,rows in data:
    exp=lines(sf); new=[]
    okn={n for (st,n,w) in rows if st.startswith('OK')}
    for (st,n,w),(n2,hx) in zip(rows,exp):
        if st=='ECHEC':
            if n in okn: st='VERSION_ANTERIEURE'
            else:
                r=prefix_ok(w,hx)
                if r: st='OK_PREFIXE(%d/%d o)'%r
        new.append((st,n,w)); tot[st.split('(')[0]]+=1
    c=collections.Counter(s.split('(')[0] for s,_,_ in new)
    det='; '.join('%s `%s`'%(s,os.path.basename(n)) for s,n,_ in new if not s.startswith('OK') or s.startswith('OK_PREFIXE'))
    md.append('| `%s` | %d | %s | %s |'%(sf.replace('docs/recherche/scripts/',''),len(new),', '.join('%s %d'%kv for kv in sorted(c.items())),det or '—'))
print('| Fichier SHA (sous docs/recherche/scripts/) | lignes | statuts | détail hors OK |\n|---|---|---|---|')
print('\n'.join(md)); print('\nTOTAL', dict(tot))
