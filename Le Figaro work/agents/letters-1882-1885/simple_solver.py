"""Simple keys in the letters-1882-1885 cluster. Standalone, Python 3.
All keys work on the 25-letter alphabet without W (ABCDEFGHIJKLMNOPQRSTUVXYZ); only the tokens listed
for each ad are enciphered, everything else is printed in clear."""
import re

A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"


def atbash25(w):
    return "".join(A25[24 - A25.index(c)] if c in A25 else c for c in w.upper())


def shift25(w, s):
    """plain = cipher + s (mod 25)."""
    return "".join(A25[(A25.index(c) + s) % 25] if c in A25 else c for c in w.upper())


ADS = [
    ("18820406", "Pensée. Rap. vs lett. 25 nov. chan. jam. jqfqu lux. j.!", ["jqfqu", "lux", "j"], atbash25),
    ("18820413", "Etes s. pitié souff. aff. m. ne chang. pas, qlef. uxhqh.", ["qlef", "uxhqh"], atbash25),
    ("18820418", "21 ke 28 jz 5 lq 12 jnefk zdzl 5 rue. A. X.", ["ke", "jz", "lq", "jnefk", "zdzl"], atbash25),
    ("18840520-AZ15", "A. Z. 15. 25. Ct dvlj. R. Navff hgmj. Egkrjl. a. z. 15.",
     ["dvlj", "R", "Navff", "hgmj", "Egkrjl"], lambda w: shift25(w, 8)),        # cipher = plain - 8
    ("18840806-ArH", "Reç. jol. souv. reg, p. gpvx. bmmfs v. remer. nfsdsf. AH",
     ["gpvx", "bmmfs", "nfsdsf"], lambda w: shift25(w, -1)),                   # cipher = plain + 1
    ("18830725", "Alberti: calme, prudence. Aszhvemx ehvixxi azkzi.",
     ["Aszhvemx", "ehvixxi", "azkzi"], lambda w: shift25(w, -4)),              # cipher = plain + 4
]

if __name__ == "__main__":
    for ref, ct, toks, f in ADS:
        out = ct
        for t in toks:
            out = re.sub(r"(?<![\wéè])" + re.escape(t) + r"(?![\wéè])", f(t), out, count=1)
        print(ref, "|", out)
    print("18840806-ArH with printed g read as q:", shift25("qpvx", -1))
