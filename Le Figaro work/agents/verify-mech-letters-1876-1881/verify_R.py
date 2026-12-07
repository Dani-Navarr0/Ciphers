"""Independent verification of the claimed R-family key (1877-1880).
Written from key_spec only; does not use the solver's files."""
import json, re, sys

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"
ads = {a["ref"]: a for a in json.load(open(CORPUS, encoding="utf-8"))}

base = {}
for pair in "a=R b=U c=S d=Y f=V g=T h=H i=I l=N m=O n=L o=M s=A t=C u=B v=E".split():
    c, p = pair.split("=")
    base[c] = p
keys = {
    "18771108-R": dict(base, k="P", x="G"),
    "18790814-R": dict(base, j="P", x="X", r="D"),
    "18801105-R": dict(base, r="D"),
}
claims = {
    "18771108-R": "R. 4. BON, NESNO, UVEL, LESV, OYAGEAV, EC, U?ES, ??TV, ENA?, SPORTUGAL.",
    "18790814-R": "R, 2, PRISD, EUXBA, INSBI, ENPAS, UNAMI, ENUIM, ORTEL.",
    "18801105-R": "R. 3, 8, 9, SOUHA, IT?ET, AMOURS, ETEMI, LEBAI, SERS, TADORE.",
}
heads = {"18771108-R": "R. 4. ", "18790814-R": "R, 2, ", "18801105-R": "R. 3, 8, 9, "}


def dec(text, key):
    return "".join(key.get(ch.lower(), "?") if ch.isalpha() else ch for ch in text)


for ref in keys:
    ct = ads[ref]["ct"]
    h = heads[ref]
    assert ct.startswith(h), (ref, ct)
    body = ct[len(h):]
    out = h + dec(body, keys[ref])
    print(ref)
    print("  ct   :", ct)
    print("  mine :", out)
    print("  claim:", claims[ref])
    # token by token
    mt = re.findall(r"[^,\s.]+", out[len(h):])
    ctok = re.findall(r"[^,\s.]+", claims[ref][len(h):])
    ok = mt == ctok
    print("  tokens equal:", ok)
    if not ok:
        for i, (a, b) in enumerate(zip(mt, ctok)):
            if a != b:
                print("   diff token", i, a, b)
    print("  continuous:", "".join(mt))
    # cipher letter usage
    letters = sorted(set(ch.lower() for ch in body if ch.isalpha()))
    print("  cipher letters used:", "".join(letters))
    print("  unread:", "".join(l for l in letters if l not in keys[ref]))
    # check key is injective (plain side)
    used = {c: keys[ref][c] for c in letters if c in keys[ref]}
    inv = {}
    for c, p in used.items():
        inv.setdefault(p, []).append(c)
    print("  plain letters with >1 cipher letter:", {p: v for p, v in inv.items() if len(v) > 1})
    print()
