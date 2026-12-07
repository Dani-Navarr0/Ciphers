"""Apply the claimed R keys to every corpus ad; list the ads whose decryption scores best (other ads of the writer?)."""
import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
import ngram_scoring as ng

R = dict(a="R", b="U", c="S", d="Y", f="V", g="T", h="H", i="I", l="N", m="O", n="L", o="M", s="A", t="C", u="B", v="E")
KEYS = {"k77": dict(R, k="P", x="G"), "k79": dict(R, j="P", x="X", r="D")}
M = F.model("french")

def tscore(s):
    tot, n = 0, 0
    for i in range(len(s) - 4):
        w = s[i:i + 5]
        if "?" in w:
            continue
        tot += ng.ngram_total(ng.text_to_codes(w), M.scores, 5); n += 1
    return (tot / n if n else 0.0), n

rows = []
for ad in F.corpus():
    ct = ad["ct"]
    L = "".join(c.lower() for c in ct if c.isalpha())
    if len(L) < 20:
        continue
    for kn, k in KEYS.items():
        p = "".join(k.get(c, "?") for c in L)
        sc, n = tscore(p)
        if n >= 8:
            rows.append((sc, n, ad["ref"], kn, p[:70]))
rows.sort(reverse=True)
for r in rows[:20]:
    print("%.1f %3d %-18s %s %s" % r)
