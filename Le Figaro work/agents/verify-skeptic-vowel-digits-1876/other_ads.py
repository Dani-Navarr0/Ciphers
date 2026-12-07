"""Apply the VESPER and KY keys to every mixed digit+letter token of the corpus; report ads where most
mixed tokens become French words (exact) -- would show whether either key reaches beyond its own ad."""
import sys, re, json, unicodedata
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

W = F.words()
VESPER = dict(zip("123456789", "LANDRECIS"))
KY = {"0": "D", "2": "I", "3": "O", "4": "A", "5": "U", "6": "E", "8": "M"}
for name, key in (("VESPER", VESPER), ("KY", KY)):
    rows = []
    for ad in F.corpus():
        toks = [t for t in re.findall(r"[A-Za-z0-9]+", ad["ct"]) if re.search(r"\d", t) and re.search(r"[A-Za-z]", t)]
        if len(toks) < 2:
            continue
        if not all(c in key or c.isalpha() for t in toks for c in t):
            continue
        dec = ["".join(key.get(c, c.upper()) for c in t) for t in toks]
        hits = sum(F.strip_accents(d).upper() in W for d in dec)
        rows.append((hits / len(toks), hits, len(toks), ad["ref"], " ".join(dec)[:90]))
    rows.sort(reverse=True)
    print(name, "ads fully decodable with the key's digits:", len(rows))
    for r in rows[:8]:
        print("  %.2f %d/%d %s %s" % r)
