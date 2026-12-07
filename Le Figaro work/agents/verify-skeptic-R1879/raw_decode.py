"""Skeptic check 1: decode the ORIGINAL corpus transcriptions mechanically (no scan corrections, no joins),
to see exactly which edits the claimed readings depend on."""
import json, re, sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

TAB = {**dict(zip("12356789", "CDABOIFE")), "4": "?",
       **{"0" + d: c for d, c in zip("123456789", "GJLMNPQRS")},
       "001": "T", "002": "U", "003": "V"}


def word(g):
    out, i = "", 0
    while i < len(g):
        c = g[i]
        if not c.isdigit():
            out += c.upper(); i += 1; continue
        if c != "0":
            n = 1
        elif i + 1 < len(g) and g[i + 1] != "0":
            n = 2
        else:
            n = 3
        code = g[i:i + n]
        out += TAB.get(code, "<%s>" % code); i += n
    return out


REFS = ["18790123-11", "18790130", "18790213", "18790227-9", "18790304", "18790306", "18790311a", "18790313",
        "18790320", "18790328", "18790406", "18790424", "18790502", "18790516", "18790625", "18790727",
        "18790812-SigneR", "18790829-SigneR", "18791005-SigneR"]
for a in F.ads(REFS):
    toks = a["ct"].split()
    out = []
    for t in toks:
        core = t.strip(".,;—-")
        if core and re.fullmatch(r"[0-9hx\[\]?]+", core) and re.search(r"0", core) or (core.isdigit() and len(set(core)) > 1):
            out.append(word(core.replace("[?]", "?")))
        else:
            out.append(t)
    print(a["ref"], "|", a["ct"])
    print(" " * len(a["ref"]), "|", " ".join(out))
