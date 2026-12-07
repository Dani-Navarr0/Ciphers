"""Apply known Polish scout syllable keys (pair swaps) to the unread ads; score French/Polish."""
from lib import *
from enc import ENC

KEYS = ["MAGEROLIPUTY", "GADERYPOLUKI", "MALINOWEBUTY", "POLITYKARENU", "KACEMINUTOWY", "KONIECMATURY",
        "NOWEBUTYLISA", "BAWELNIANYKOT", "PIWOMALEDZIK", "RAKIETOWYSZYB"]


def keymap(k):
    m = {}
    k = "".join(ch for ch in k if ch.isalpha())
    for i in range(0, len(k) - 1, 2):
        a, b = k[i], k[i + 1]
        if a in m or b in m:
            continue
        m[a], m[b] = b, a
    return m


for ref, txt in ENC.items():
    print("==", ref)
    res = []
    for k in KEYS:
        m = keymap(k)
        dec = "".join(m.get(c, c) for c in txt.upper())
        for lang in ("french", "polish"):
            res.append((F.score(dec.replace(" ", ""), lang), k, lang, dec))
    res.sort(key=lambda r: -r[0])
    for r in res[:2]:
        print(f"  {r[0]:5.1f} {r[1]:14s} {r[2]:7s} {r[3]}")
