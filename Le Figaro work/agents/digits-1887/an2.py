import sys, re, collections
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
REFS = "18870814 18870821 18870904 18870912 18870920 18880809 18880817 18880824 18880901 18880914 18880921".split()
ads = F.ads(REFS)
toks = []
for a in ads:
    t = re.findall(r"[0-9g\[\]?]+", a["ct"])
    t = [w.replace("[?]", "?").replace("g", "9") for w in t]
    toks.append(t)


def parse(w, prefixes):
    out = []
    i = 0
    while i < len(w):
        if w[i] in prefixes and i + 1 < len(w):
            out.append(w[i:i+2]); i += 2
        else:
            out.append(w[i]); i += 1
    return out

for pref in sys.argv[1:]:
    print("=== prefixes", pref)
    c = collections.Counter()
    fin = collections.Counter(); ini = collections.Counter()
    bad = []
    for t in toks:
        line = []
        for w in t:
            p = parse(w, pref)
            if p[-1] in pref:
                bad.append(w)
            c.update(p); fin[p[-1]] += 1; ini[p[0]] += 1
            line.append(".".join(p))
        print("  ".join(line))
    n = sum(c.values())
    print("n", n, "distinct", len(c))
    print(" ".join("%s:%d" % kv for kv in c.most_common()))
    print("ini", ini.most_common(12)); print("fin", fin.most_common(12)); print("bad final prefix", bad)
