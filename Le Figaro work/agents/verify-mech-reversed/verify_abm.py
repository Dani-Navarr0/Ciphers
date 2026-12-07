"""Independent mechanical check of the claimed word-reversal reading of 19001002-ABM.
Written from scratch (does not import or read the solver's script)."""
import json, sys

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"
REF = "19001002-ABM"

data = json.load(open(CORPUS, encoding="utf-8"))
items = data if isinstance(data, list) else data.get("ads", data)
if isinstance(items, dict):
    items = list(items.values())
ad = next(a for a in items if a.get("ref") == REF)
ct = ad["ct"]
print("CT    :", ct)

# Claimed enciphered spans, left to right.
SPANS = ["eur", "etterol ed. d.n.", "serttel", "trofenarf"]

def rev_span(s):
    # Reverse the whole span character by character (spaces and full stops included).
    return s[::-1].upper()

out = ct
pos = 0
pieces = []
for sp in SPANS:
    i = out.find(sp, pos)
    assert i >= 0, sp
    pieces.append(out[pos:i])
    r = rev_span(sp)
    print(f"span {sp!r:22} -> reversed char-by-char {r!r}")
    pieces.append(r)
    pos = i + len(sp)
pieces.append(out[pos:])
mine = "".join(pieces)
print("MINE  :", mine)

claimed = "A. B. M. — Mon C. F. RUE N.D. DE LORETTE 65. LETTRES. 2. FRANEFORT. t.t. c.a. oppe."
print("CLAIM :", claimed)

# Token comparison after normalising whitespace and punctuation placement
import re
def toks(s):
    return re.findall(r"[A-Za-z0-9]+", s)
a, b = toks(mine), toks(claimed)
print("mine tokens :", a)
print("claim tokens:", b)
print("letters only equal:", "".join(a) == "".join(b))

# Also: what the unread tail and digits give reversed
for x in ["t.t. c.a. oppe", "65", "Mon C. F."]:
    print(f"{x!r} reversed -> {x[::-1]!r}")
