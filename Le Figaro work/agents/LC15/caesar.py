import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

refs = ["18810816-LC15", "18810830-LC15", "18810918-LC15", "18810928-LC15", "18811018-LC15", "18820702-LC15"]
A26 = "abcdefghijklmnopqrstuvwxyz"
A25 = "abcdefghijklmnopqrstuvxyz"
res = []
for a in F.ads(refs):
    t = re.sub(r"^.*?15\.\s*(—\s*)?", "", a["ct"]).lower()
    t = re.sub(r"[^a-z]", "", t)
    for name, al in (("26", A26), ("25", A25)):
        for k in range(len(al)):
            for mode in ("shift", "atbash"):
                out = []
                for ch in t:
                    if ch not in al:
                        out.append("")
                        continue
                    i = al.index(ch)
                    j = (i + k) % len(al) if mode == "shift" else (len(al) - 1 - i + k) % len(al)
                    out.append(al[j])
                p = "".join(out).upper()
                for rv in (False, True):
                    q = p[::-1] if rv else p
                    res.append((F.score(q), a["ref"], name, mode, k, rv, q))
res.sort(reverse=True)
for r in res[:25]:
    print(r)
