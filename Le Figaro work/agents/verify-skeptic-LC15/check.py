"""Skeptic check of the L. C. 15 key: mechanical decode, symbol counts, attestations per symbol."""
import json, re, collections, sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

KEY = {"0": "S", "1": "EU", "l": "EU", "2": "L", "3": "A", "4": "F", "5": "V", "6": "R", "7": "I", "8": "P", "9": "T",
       "a": "Q", "b": "G", "d": "U", "g": "N", "h": "C", "i": "OU", "m": "E", "n": "Z", "o": "S", "p": "D",
       "q": "X", "r": "H", "s": "B", "t": "O", "u": "J", "y": "M"}
REFS = ["18790809-LC15", "18790917-LC15", "18790924-LC15", "18791007-LC15", "18791015-LC15", "18791021-LC15",
        "18800828-LC15", "18800905-LC15", "18800912-LC15", "18800919-LC15", "18800926-LC15", "18801003-LC15",
        "18801010-LC15", "18801019-LC15", "18801026-LC15", "18810424-LC15"]
CLAIM = json.load(open(sys.argv[1], encoding="utf-8")) if len(sys.argv) > 1 else None
HEAD = re.compile(r"^\s*L\.?\s*[CG]\.?\s*15\.\s*(—\s*)?")
corpus = {a["ref"]: a for a in F.corpus()}
tot = 0
cnt = collections.Counter()
bodies = {}
for ref in REFS:
    ct = corpus[ref]["ct"]
    m = HEAD.match(ct)
    body = ct[m.end():]
    bodies[ref] = body
    out = ""
    for ch in body:
        c = ch.lower()
        if c in KEY:
            out += KEY[c]; cnt[c] += 1; tot += 1
        elif ch.isalnum():
            out += "<" + ch + ">"
        else:
            out += ch
    print(ref, "|", ct)
    print(" " * 13, "|", ct[:m.end()] + out)
    if CLAIM:
        cl = [a for a in CLAIM["ads"] if a["ref"] == ref][0]["raw_decryption"]
        mine = ct[:m.end()] + out
        print(" " * 13, "| match claim:", re.sub(r"[^A-Z]", "", mine.upper()[8:]) == re.sub(r"[^A-Z]", "", cl.upper()[8:]))
print("total enciphered symbols", tot, "distinct", len(cnt))
for c, n in sorted(cnt.items(), key=lambda x: -x[1]):
    print(c, KEY[c], n)
json.dump(bodies, open(r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-skeptic-LC15\bodies.json", "w"), indent=0)
