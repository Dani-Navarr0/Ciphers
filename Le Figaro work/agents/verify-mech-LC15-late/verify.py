"""Independent mechanical check of the two late L. C. 15 ads (verifier's own code)."""
import json, re, sys

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"

# Key built from the encryption direction (plain -> cipher) given in key_summary,
# then inverted, so a typo in either direction would show up as a mismatch.
ENC = {
    "A": "3", "B": "s", "C": "h", "D": "p", "E": "m", "F": "4", "G": "b", "H": "r", "I": "7",
    "J": "u", "L": "2", "M": "y", "N": "g", "O": "t", "P": "8", "Q": "a", "R": "6", "S": "0o",
    "T": "9", "U": "d", "V": "5", "X": "q", "Z": "n", "OU": "i", "EU": "1",
}
DEC = {}
for p, cs in ENC.items():
    for c in cs:
        assert c not in DEC, c
        DEC[c] = p

CLAIMS = {
    "18801010-LC15": "REVPARVBBMALHSVOUSMBBTENDTADTOUJ",
    "18791021-LC15": "MERCCHERADORQUBONHREVFMREVENMILB",
}

data = json.load(open(CORPUS, encoding="utf-8"))
recs = data if isinstance(data, list) else data.get("ads", data)
byref = {}
for r in recs:
    if isinstance(r, dict):
        byref[r["ref"]] = r

for ref, claim in CLAIMS.items():
    rec = byref[ref]
    ct_full = rec["ct"]
    print(ref, "| corpus ct:", repr(ct_full))
    # strip heading "L. C. 15." and optional dash, and final full stop
    body = re.sub(r"^\s*L\.\s*C\.\s*15\.\s*(—|-)?\s*", "", ct_full)
    body = body.rstrip().rstrip(".")
    print("  body:", body, "len", len(body))
    units = []
    unknown = []
    for ch in body:
        k = ch.lower()
        if k in DEC:
            units.append(DEC[k])
        else:
            unknown.append(ch)
            units.append("<" + ch + ">")
    out = "".join(units)
    print("  mine :", out)
    print("  claim:", claim)
    print("  match:", out == claim, "| unknown symbols:", unknown)
    print("  units:", " ".join(f"{c}={u}" for c, u in zip(body, units)))
    # symbols in the body that are NOT in the key at all
    print()
