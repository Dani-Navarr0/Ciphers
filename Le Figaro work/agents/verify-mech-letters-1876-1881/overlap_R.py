"""Which cipher->plain pairs are attested in which ads, and simple key-structure checks."""
import json, re
from collections import Counter

ads = {a["ref"]: a for a in json.load(open(r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json", encoding="utf-8"))}
heads = {"18771108-R": "R. 4. ", "18790814-R": "R, 2, ", "18801105-R": "R. 3, 8, 9, "}
base = dict(pair.split("=") for pair in "a=R b=U c=S d=Y f=V g=T h=H i=I l=N m=O n=L o=M s=A t=C u=B v=E".split())
keys = {"18771108-R": dict(base, k="P", x="G"), "18790814-R": dict(base, j="P", x="X", r="D"), "18801105-R": dict(base, r="D")}

use = {}
for ref, h in heads.items():
    body = re.sub(r"[^a-z]", "", ads[ref]["ct"][len(h):].lower())
    cnt = Counter(body)
    print(ref, "letters:", len(body), "distinct:", len(cnt), "freq:", dict(cnt.most_common()))
    for c in cnt:
        use.setdefault(c, []).append(ref[:4] + ":" + keys[ref].get(c, "?") + "x%d" % cnt[c])
print()
for c in sorted(use):
    print(c, use[c])

# union key consistency
print()
pairs = {}
for ref, k in keys.items():
    body = set(re.sub(r"[^a-z]", "", ads[ref]["ct"][len(heads[ref]):].lower()))
    for c in body:
        if c in k:
            pairs.setdefault(k[c], set()).add(c)
print("plain letters reached by >1 cipher letter across ads:", {p: s for p, s in pairs.items() if len(s) > 1})
cpl = {}
for ref, k in keys.items():
    for c, p in k.items():
        cpl.setdefault(c, set()).add(p)
print("cipher letters with >1 plain value across ads:", {c: s for c, s in cpl.items() if len(s) > 1})

# plain -> cipher table
inv = {}
for k in keys.values():
    for c, p in k.items():
        inv.setdefault(p, set()).add(c)
print("plain->cipher:", " ".join("%s=%s" % (p, "/".join(sorted(inv[p]))) for p in sorted(inv)))
# self-maps and reciprocal pairs in the base key
print("self:", [c for c, p in base.items() if c == p.lower()])
print("reciprocal:", sorted({tuple(sorted((c, p.lower()))) for c, p in base.items() if base.get(p.lower(), "").lower() == c and c != p.lower()}))
