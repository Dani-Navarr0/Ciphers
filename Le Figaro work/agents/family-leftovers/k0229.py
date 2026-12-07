"""18800229: test the key found by hand (CHER ANGE, TOUT MON BONHEUR, MA VIE, A BIENTOT)
and scan the whole corpus for other ads that read with it."""
import re
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\family-leftovers")
import figlib as F
import seg

KEY = {"0": "N", "1": "E", "2": "C", "3": "G", "5": "A", "7": "I", "8": "O", "9": "T",
       "d": "U", "h": "R", "i": "V", "s": "M", "v": "H", "z": "B"}
ct = "2v1h 5031, 98d9 s80 z80v1dh, s5 i71, 5 zv10989. T7jj."


def dec(text, key, alt=None):
    out = []
    for ch in text:
        if ch in key:
            out.append(key[ch])
        else:
            out.append(ch)
    return "".join(out)


print(dec(ct, KEY))
# corpus scan: ads that use mostly these symbols
lex = seg.lexicon()
rows = []
for ad in F.corpus():
    t = ad["ct"]
    toks = re.findall(r"[0-9a-z]+", t)
    toks = [x for x in toks if re.search(r"\d", x)]
    if len(toks) < 2:
        continue
    syms = "".join(toks)
    cover = sum(1 for c in syms if c in KEY) / len(syms)
    if cover < 0.85:
        continue
    words = [dec(x, KEY) for x in toks]
    good = sum(len(w) for w in words if w in lex and len(w) > 1)
    tot = sum(len(w) for w in words)
    rows.append((good / tot, ad["ref"], " ".join(words)[:120]))
rows.sort(reverse=True)
for r in rows[:25]:
    print(f"{r[0]:.2f} {r[1]} {r[2]}")
