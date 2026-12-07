"""Jane family (Le Figaro, 6 and 8 Sept 1886): mechanical decoder.

Rule (found by hand, see notes):
  1..24  -> letter at that position with A=0 (B=1, C=2, ... Y=24)
  25..39 -> A        (observed: 25 30 31 32 33 34 35 36 37 38 39)
  40..49 -> E        (observed: 40 41 42 43 44 45 46 47 48 49)
  50..59 -> I        (observed: 52 53 55 59)
  60..69 -> O        (observed: 62 63)
  70..79 -> U        (observed: 70 71 72 73 74)
Doubled letters are written once (SOUFRE, SUFIRE, CARESES, ENVELOPER, PENSE for PENSEE).
Word breaks: 18860906 dashes (spaces/dots inside a word are line-wraps); 18860908 spaces (a few
spaces/hyphens fall inside words: JOURN AL, SUF IRE, ENVEL. OP ER).
"""
import re
import sys
from collections import defaultdict

sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def num2letter(n):
    if 1 <= n <= 24:
        return ALPHA[n]
    for lo, hi, v in ((25, 39, "A"), (40, 49, "E"), (50, 59, "I"), (60, 69, "O"), (70, 79, "U")):
        if lo <= n <= hi:
            return v
    return None


# Transcriptions as printed (corpus.json), with only the drop-cap fix for 18860908:
# the scan shows a drop-cap "1" immediately followed by "1.46." -> the first number is 11.
ads = {a["ref"]: a["ct"] for a in F.ads(["18860906-Jane", "18860908-Jane"])}
ct06 = ads["18860906-Jane"]
ct08 = ads["18860908-Jane"].replace("1 1.46.", "11.46.", 1)

CLEAR = {"1925"}  # printed as one undotted block at the end of 18860906 -> kept in clear


def decode(ct):
    body, _, sig = ct.rpartition("—")  # signature "— Jane."
    out = []
    uses = defaultdict(set)
    for tok in re.split(r"(\d+)", body):
        if tok.isdigit():
            if tok in CLEAR:
                out.append(tok)
                continue
            L = num2letter(int(tok))
            out.append(L if L else f"<{tok}>")
            uses[L].add(int(tok))
        else:
            out.append(tok)
    return "".join(out) + "—" + sig, uses


for ref, ct in (("18860906-Jane", ct06), ("18860908-Jane", ct08)):
    lay, uses = decode(ct)
    print("==", ref)
    print(ct)
    print(lay)
    # compact: remove dots and spaces inside numbers-words
    if ref == "18860906-Jane":
        words = [re.sub(r"[^A-Z0-9]", "", w) for w in re.split(r"[-—|]", lay.rpartition("—")[0])]
    else:
        words = [re.sub(r"[^A-Z0-9]", "", w) for w in re.split(r"[ \-]+", lay.rpartition("—")[0])]
    words = [w for w in words if w]
    print(" ".join(words))
    print({k: sorted(v) for k, v in sorted(uses.items())})
    print()

# all numbers per letter over both ads
allu = defaultdict(lambda: defaultdict(int))
for ct in (ct06, ct08):
    body = ct.rpartition("—")[0]
    for tok in re.findall(r"\d+", body):
        if tok in CLEAR:
            continue
        allu[num2letter(int(tok))][int(tok)] += 1
for L in sorted(allu):
    print(L, dict(sorted(allu[L].items())))
print("symbols enciphered:", sum(sum(d.values()) for d in allu.values()),
      "distinct numbers:", sum(len(d) for d in allu.values()))
