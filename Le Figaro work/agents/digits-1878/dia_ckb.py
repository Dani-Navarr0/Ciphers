"""DIA: straddling-checkerboard style tokenizations (escape digits as prefixes, or a
suffix digit), each solved as a simple substitution (French); prints best per tokenization.
The [?] digit in DIA1 is taken as 6 (also try 1 via argv)."""
import re, sys, itertools, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

q = sys.argv[1] if len(sys.argv) > 1 else "6"
lang = sys.argv[2] if len(sys.argv) > 2 else "french"
DIA1 = "811634951 0181633 821452390384 531847019 8090 163813709647346" + q[:0] + "4 035454197480370"
DIA1 = DIA1.replace("4734694", "47346" + "4") if False else DIA1
DIA1 = "811634951 0181633 821452390384 531847019 8090 163813709647" + "34" + q + "4 035454197480370"
DIA2 = ["824811", "64805273811"]
cat1 = re.sub(r"\D", "", DIA1)


def prefix_tok(s, esc):
    out, i = [], 0
    while i < len(s):
        if s[i] in esc:
            if i + 1 >= len(s):
                return None
            out.append(s[i:i + 2]); i += 2
        else:
            out.append(s[i]); i += 1
    return out


def suffix_tok(s, e):
    if s[0] == e:
        return None
    return re.findall(r"[^%s]%s*" % (e, e), s)


cands = []
for e in "0123456789":
    cands.append(("suffix", e))
for r in (1, 2):
    for esc in itertools.combinations("0123456789", r):
        cands.append(("prefix", "".join(esc)))
res = []
t0 = time.time()
for kind, e in cands:
    parts = []
    ok = True
    for w in [cat1] + DIA2:
        t = prefix_tok(w, e) if kind == "prefix" else suffix_tok(w, e)
        if not t:
            ok = False; break
        parts.append(" ".join(t))
    if not ok:
        continue
    nsym = len(set(" ".join(parts).split()))
    if nsym > 26:
        continue
    best = F.solve(parts, language=lang, passes=3, steps=300_000, digits="numbers")
    fit, key, plains, alphabet = best[0]
    n = sum(len(p) for p in plains)
    res.append((fit / n, kind, e, nsym, " | ".join(plains)))
res.sort(key=lambda r: -r[0])
print("time", round(time.time() - t0))
for r in res[:12]:
    print(round(r[0], 2), r[1:])
