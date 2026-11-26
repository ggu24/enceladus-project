"""Vérifie tous les fichiers SHA*/ *.sha256 des scripts 2026-11-1*/2* (lecture seule du repo).
Statuts par ligne: OK (chemin tel quel, relatif au dossier du fichier SHA), OK_RACINE (relatif à la racine repo),
OK_RELOC (chemin absent mais un fichier de même nom ailleurs dans docs/recherche/scripts a le hash attendu),
ECHEC (fichier trouvé au chemin déclaré mais hash différent, aucune copie conforme), ABSENT (introuvable)."""
import hashlib, os, re, sys, glob, json, collections
R='/home/claude/enceladus-project'; S=os.path.join(R,'docs/recherche/scripts')
files=sorted(set(f for pat in ('2026-11-1*','2026-11-2*') for f in glob.glob(os.path.join(S,pat,'**','*'),recursive=True)
   if os.path.isfile(f) and (re.search(r'sha',os.path.basename(f),re.I))))
def h(p):
    d=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): d.update(b)
    return d.hexdigest()
byname=collections.defaultdict(list)
for root,_,fs in os.walk(S):
    for f in fs: byname[f].append(os.path.join(root,f))
cache={}
def hc(p):
    if p not in cache: cache[p]=h(p)
    return cache[p]
out=[]; tot=collections.Counter()
for sf in files:
    d=os.path.dirname(sf); rows=[]
    for ln in open(sf,errors='replace'):
        m=re.match(r'^\s*(?:SHA256\s*\((.+)\)\s*=\s*([0-9a-f]{64})|([0-9a-f]{64})\s+\*?(.+?))\s*$',ln.strip())
        if not m: continue
        if m.group(1): name,hx=m.group(1),m.group(2)
        else: hx,name=m.group(3),m.group(4)
        cands=[os.path.normpath(os.path.join(d,name))] if not os.path.isabs(name) else [name]
        cands.append(os.path.normpath(os.path.join(R,name)))
        st=None; where=None; found_wrong=None
        for i,c in enumerate(cands):
            if os.path.isfile(c):
                if hc(c)==hx: st='OK' if i==0 else 'OK_RACINE'; where=c; break
                else: found_wrong=found_wrong or c
        if not st:
            for c in byname.get(os.path.basename(name),[]):
                if hc(c)==hx: st='OK_RELOC'; where=c; break
        if not st: st='ECHEC' if found_wrong else 'ABSENT'; where=found_wrong
        rows.append((st,name,where)); tot[st]+=1
    out.append((os.path.relpath(sf,R),rows))
json.dump(out,open(sys.argv[1],'w'),indent=1,ensure_ascii=False)
for sf,rows in out:
    c=collections.Counter(r[0] for r in rows)
    print(sf, dict(c) if rows else 'AUCUNE LIGNE HASH')
    for st,n,w in rows:
        if st not in('OK','OK_RACINE'): print('   ',st,n,'->',os.path.relpath(w,R) if w and w.startswith(R) else w)
print('TOTAL',dict(tot))
