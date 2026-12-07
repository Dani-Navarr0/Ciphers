"""A B M ads: keys found on 2026-12-07 not tried by the 'reversed' cluster (N. D. J. polyphonic,
L. C. 15, R letters, R 1879 prefix code, Jane-free, 18800229 key), forward and reversed.
Polyphonic symbols: every combination is scored and the best kept."""
import itertools
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

ADS = {"18820304-ABM": "3an1821d10x42172u6329", "18830830-ABM": "n4r1umea18s8n861a61803y"}
KEYS = {
    "NDJ": {"1": "EV", "2": "LT", "3": "NH", "4": "C", "5": "I", "6": "UF", "7": "DP", "8": "OJ", "9": "BQ",
            "0": "R", "n": "A", "d": "M", "j": "S"},
    "LC15": {"3": "A", "s": "B", "h": "C", "p": "D", "m": "E", "4": "F", "b": "G", "r": "H", "7": "I", "u": "J",
             "2": "L", "y": "M", "g": "N", "t": "O", "8": "P", "a": "Q", "6": "R", "0": "S", "o": "S", "9": "T",
             "d": "U", "5": "V", "q": "X", "n": "Z", "i": "OU", "1": "EU"},
    "Rletters": dict(a="R", b="U", c="S", d="Y", f="V", g="T", h="H", i="I", j="P", k="P", l="N", m="O", n="L",
                     o="M", r="D", s="A", t="C", u="B", v="E", x="G"),
    "K0229": {"0": "N", "1": "E", "2": "C", "3": "G", "5": "A", "7": "I", "8": "O", "9": "T", "d": "U", "h": "R",
              "i": "V", "s": "M", "v": "H", "z": "B"},
}


def readings(ct, key, poly):
    if poly:
        opts = [key.get(c, "?") for c in ct]
        opts = [list(o) if len(o) == 2 and o != "OU" and o != "EU" else [o] for o in opts]
        best = None
        for combo in itertools.product(*opts):
            t = "".join(combo)
            s = F.score(t.replace("?", ""))
            if best is None or s > best[0]:
                best = (s, t)
        return best
    t = "".join(key.get(c, "?") for c in ct)
    return (F.score(t.replace("?", "")), t)


# R 1879 prefix code
R79 = {"1": "C", "2": "D", "3": "A", "5": "B", "6": "O", "7": "I", "8": "F", "9": "E", "01": "G", "02": "J",
       "03": "L", "04": "M", "05": "N", "06": "P", "07": "Q", "08": "R", "09": "S", "001": "T", "002": "U",
       "003": "V"}


def r79(ct):
    out, i = [], 0
    while i < len(ct):
        c = ct[i]
        if c == "0":
            j = i + 1
            while j < len(ct) and ct[j] == "0":
                j += 1
            tok = ct[i:j + 1]
            out.append(R79.get(tok, "?")); i = j + 1
        elif c.isdigit():
            out.append(R79.get(c, "?")); i += 1
        else:
            out.append(c.upper() if c in "hx" else "?"); i += 1
    t = "".join(out)
    return (F.score(t.replace("?", "")), t)


for ref, ct in ADS.items():
    for rev in (False, True):
        c = ct[::-1] if rev else ct
        for name, key in KEYS.items():
            s, t = readings(c, key, name == "NDJ")
            print(f"{ref} {'rev' if rev else 'fwd'} {name:9s} {s:6.1f} {t}")
        s, t = r79(c)
        print(f"{ref} {'rev' if rev else 'fwd'} R1879     {s:6.1f} {t}")
