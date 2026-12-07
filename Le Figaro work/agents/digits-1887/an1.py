import sys, re, collections
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
REFS = "18870814 18870821 18870904 18870912 18870920 18880809 18880817 18880824 18880901 18880914 18880921".split()
ads = F.ads(REFS)
toks = []
for a in ads:
    print(a["ref"], a["date"], "|", a["ct"])
    t = re.findall(r"[0-9g\[\]?]+", a["ct"])
    toks.append(t)
allt = [w for t in toks for w in t]
digs = collections.Counter(c for w in allt for c in w if c.isdigit() or c == "g")
n = sum(digs.values())
print("digits", n, sorted(digs.items(), key=lambda x: -x[1]))
print("first", collections.Counter(w[0] for w in allt).most_common())
print("last", collections.Counter(w[-1] for w in allt).most_common())
print("tokens", collections.Counter(allt).most_common(30))
print("lengths", collections.Counter(len(w) for w in allt))
big = collections.Counter()
for w in allt:
    for i in range(len(w) - 1):
        big[w[i:i+2]] += 1
print("bigrams", big.most_common(40))
# bigram matrix
D = "0123456789"
print("   " + "  ".join(D))
for a in D:
    print(a, " ".join("%2d" % big[a+b] for b in D))
