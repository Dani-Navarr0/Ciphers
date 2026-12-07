"""Try 'alphabet through the digits' keys (like the Louis and MI families) on short ads:
plain A-Z (26, or 25 without W) mapped onto a window of a 36-symbol ring built from the
letters and digits in various orders/directions, any offset. Score: French 5-gram + words."""
import sys, re, string
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8")
import figlib as F

L = string.ascii_lowercase
Dg = "0123456789"
rings = {
    "L+D": L + Dg, "D+L": Dg + L, "L+Drev": L + Dg[::-1], "Drev+L": Dg[::-1] + L,
    "1-9,0+L": "1234567890" + L, "L+1-9,0": L + "1234567890",
}
plains = {"26": string.ascii_uppercase, "25": string.ascii_uppercase.replace("W", "")}
texts = {
    "Jean": "zaev 7q m46qn m646mvqvafv 7n 7nqfm 46qvaqscm5z",
    "JUIN": "3gr1347h51m1e34kr14b4m34gl7175304",
    "Favte": "1453cf 3m g3e3l",
    "V21": "42d8 fgcb4 da4",
    "83607": "65g6 7 3",
    "U": "8r je 35 10 6tf 87 tl 87 mod s sw sp6 n74re6",
}
for name, ct in texts.items():
    res = []
    for rn, ring in rings.items():
        for rdir in (1, -1):
            R = ring if rdir == 1 else ring[::-1]
            for pn, P in plains.items():
                for k in range(36):
                    key = {R[(i + k) % 36]: p for i, p in enumerate(P)}
                    out = "".join(key.get(c, c if not c.isalnum() else "?") for c in ct)
                    letters = re.sub("[^A-Z]", "", out)
                    if "?" in out:
                        continue
                    s = F.score(letters) if len(letters) >= 5 else 0
                    cov = sum(len(w) for w in out.split() if F.is_word(w))
                    res.append((s + 3 * cov, rn, rdir, pn, k, out))
    res.sort(key=lambda r: -r[0])
    print(name)
    for r in res[:4]:
        print("   ", r)
