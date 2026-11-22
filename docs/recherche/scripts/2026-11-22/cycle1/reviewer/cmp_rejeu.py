# Reviewer cycle1 22 nov : comparaison independante feuille par feuille (hors cpu, t_replan_med_s)
import json, sys, math
EXCL = {"cpu", "t_replan_med_s"}
def leaves(o, p=""):
    if isinstance(o, dict):
        for k in sorted(o):
            yield from leaves(o[k], p + "/" + str(k))
    elif isinstance(o, list):
        if not o: yield p + "[]", "EMPTYLIST"
        for i, v in enumerate(o):
            yield from leaves(v, p + "[%d]" % i)
    else:
        yield p, o
def load(f, seed):
    rows = [json.loads(l) for l in open(f) if l.strip()]
    m = [r for r in rows if r.get("i") == seed]
    return m, len(rows)
chk, ref, seed = sys.argv[1], sys.argv[2], int(sys.argv[3])
a, na = load(chk, seed); b, nb = load(ref, seed)
print(chk.split("/")[-1], "vs", ref.split("/")[-1], "seed", seed, "| lignes chk", na, "match", len(a), "| ref", nb, "match", len(b))
a, b = a[0], b[0]
la = dict(leaves(a)); lb = dict(leaves(b))
def excl(k): return any(seg.split("[")[0] in EXCL for seg in k.split("/"))
excluded = sorted(k for k in set(la) | set(lb) if excl(k))
ka = {k for k in la if not excl(k)}; kb = {k for k in lb if not excl(k)}
only_a = sorted(ka - kb); only_b = sorted(kb - ka)
diff = [k for k in sorted(ka & kb) if not (la[k] == lb[k] or (isinstance(la[k], float) and isinstance(lb[k], float) and math.isnan(la[k]) and math.isnan(lb[k])))]
print("  feuilles chk %d ref %d (comparees %d, exclues %s)" % (len(la), len(lb), len(ka & kb), excluded))
print("  seulement chk:", only_a[:10], "seulement ref:", only_b[:10])
print("  differentes: %d" % len(diff), [(k, la[k], lb[k]) for k in diff[:10]])
print("  ok=%s why=%s fuel=%s hmin=%s" % (a.get("ok"), a.get("why"), a.get("fuel"), a.get("hmin_cont_m")))
print("  VERDICT:", "IDENTIQUE" if not (only_a or only_b or diff) else "DIFFERENT")
