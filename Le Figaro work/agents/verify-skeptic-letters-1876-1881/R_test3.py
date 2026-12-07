"""R family skeptic test 3: same-metric comparison of the claimed key vs the annealer's rival readings
(mean French 5-gram log score over all windows of all texts), and an exhaustive fill of the 1877 gap."""
import sys, itertools
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
import ngram_scoring as ng
import numpy as np

M = F.model("french")

def mean_score(texts):
    tot, n = 0, 0
    for s in texts:
        codes = ng.text_to_codes(s)
        tot += ng.ngram_total(codes, M.scores, 5); n += len(s) - 4
    return tot / n

def show(label, texts):
    print("%-38s %.1f  %s" % (label, mean_score(texts), " | ".join(texts)))

# 1879+1880 jointly. In the claimed key cipher e (1880) has no reading; give it each free letter, keep best.
c79 = "PRISDEUXBAINSBIENPASUNAMIENUIMORTEL"
used = set("ABCDEHILMNOPRSTUX")
best = max(((mean_score([c79, "SOUHAIT%sETAMOURSETEMILEBAISERSTADORE" % L]), L) for L in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" if L not in used))
print("claimed 1879+1880, best free e =", best[1])
show("claimed (e=%s)" % best[1], [c79, "SOUHAIT%sETAMOURSETEMILEBAISERSTADORE" % best[1]])
show("claimed with e=S (homophone/misprint)", [c79, "SOUHAITSETAMOURSETEMILEBAISERSTADORE"])
show("annealer 1879+1880 optimum", ["PRISFEUXMAINSMIENPASUNACIENUICORLET", "SOUVAILDELACOURSELECITEMAISERSLAFORE"])
show("1879 claimed alone", [c79])
show("1879 annealer optimum", ["CUEILSVONTEAINESACTIVATRESAVERDUPSG"])
show("1880 annealer optimum", ["SOUVAILDELACOURSELECINEMAISERSLAFORE"])
show("1880 claimed (e=S)", ["SOUHAITSETAMOURSETEMILEBAISERSTADORE"])

# Exhaustive fill of the 1877 gap: cipher e, r, y free (26^3), other letters from the 1877 key.
ct = "umllvclmbfvnnvcfmdsxvsfvtbevcrygfvlsyckmagbxsn"
known = dict(u="B", m="O", l="N", v="E", c="S", b="U", f="V", n="L", d="Y", s="A", x="G", t="C", g="T", k="P", a="R")
seg = ct[ct.index("bevc") - 8:]  # local window around the gap
print("\nfill window:", seg)
cands = []
for e, r, y in itertools.product("ABCDEFGHIJKLMNOPQRSTUVWXYZ", repeat=3):
    k = dict(known, e=e, r=r, y=y)
    p = "".join(k[c] for c in seg)
    cands.append((mean_score([p]), e, r, y, p))
cands.sort(reverse=True)
W = F.words()
for sc, e, r, y, p in cands[:25]:
    print("%.1f e=%s r=%s y=%s %s" % (sc, e, r, y, p))
