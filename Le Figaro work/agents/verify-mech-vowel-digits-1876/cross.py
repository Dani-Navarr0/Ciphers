"""Cross checks: n-gram score of the VESPER reading, and both keys applied to every other mixed digit+letter token."""
import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

V = dict(zip("123456789", "LANDRECIS"))
K = {"0": "D", "2": "I", "3": "O", "4": "A", "5": "U", "6": "E", "8": "M"}
print("score VESPER reading:", round(F.score("REVIENSDESUITECESTLAFIN"), 1))
print("score KY reading:", round(F.score("AMOUSAMEDIPALROYGALVITR"), 1))
print("score ordinary sentence:", round(F.score("JE VOUS ATTENDRAI DEMAIN SOIR A LA GARE DU NORD"), 1))

mixed = re.compile(r"(?=\w*\d)(?=\w*[a-zA-Z])[0-9A-Za-z]{4,}")
res = []
for a in F.corpus():
    if a["ref"] in ("18780201-VESPER", "18780223-KY"):
        continue
    toks = [t for t in mixed.findall(a["ct"]) if sum(c.isdigit() for c in t) >= 2]
    if not toks:
        continue
    for name, key in (("V", V), ("K", K)):
        out = "".join("".join(key.get(c, c.upper() if not c.isdigit() else "?") for c in t) for t in toks)
        if "?" in out or len(out) < 6:
            continue
        res.append((F.score(out), name, a["ref"], out))
res.sort(reverse=True)
print("ads with mixed tokens decodable without unknown digits:", len(res))
for r in res[:12]:
    print("  %.1f %s %s %s" % r)
