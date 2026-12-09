"""Stem-level structure of the V ads: parse each token as code word (stem + consonant index + ending),
number word, date, clear word or +6 shifted word; print per-stem slot usage, positions and stem bigrams."""
import collections
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
CONS = "bcdfgjklmnprstvxz"
STEMS = ["lar", "dri", "fra", "fle", "gal", "des", "mi", "nu", "ru", "du", "er", "es", "ga", "to", "ce", "co", "da", "or", "ar"]


def parse(w):
    w = w.lower()
    if re.fullmatch(r"a[bcdfgjklmnprstvxz]o", w):
        return ("NUM", CONS.index(w[1]) + 1)
    m = re.fullmatch(r"b([aeio])([bcdfgjklmnprstvxz])([aeiou])", w)
    if m and (m.group(1), m.group(3)) in {("a", "o"), ("e", "a"), ("i", "u"), ("o", "i")}:
        return ("DATE", 18 + 17 * "aeio".index(m.group(1)) + CONS.index(m.group(2)))
    m = re.fullmatch(r"(ca|di)([bcdfgjklmnprstvxz])ro", w)
    if m:
        return (m.group(1) + "·r", CONS.index(m.group(2)) + 1)
    for s in sorted(STEMS, key=len, reverse=True):
        m = re.fullmatch(s + r"([bcdfgjklmnprstvxz])([aeiou])(s?)", w)
        if m:
            return (s, CONS.index(m.group(1)) + 1)
    return ("CLEAR", w)


ads = []
for line in open("v_ads.txt", encoding="utf-8"):
    ref, ct = line.rstrip("\n").split(" | ", 1)
    toks = [t for t in re.findall(r"[A-Za-zÀ-ÿ']+", ct) if t.lower() not in ("v",)]
    ads.append((ref, [(t, parse(t)) for t in toks]))

slots = collections.defaultdict(collections.Counter)
pos = collections.defaultdict(list)
big = collections.Counter()
for ref, toks in ads:
    n = len(toks)
    for i, (t, (s, v)) in enumerate(toks):
        if s not in ("CLEAR",):
            slots[s][v] += 1
            pos[s].append(i / max(1, n - 1))
    kinds = [s if s != "CLEAR" else "·" for _, (s, _) in toks]
    for a, b in zip(kinds, kinds[1:]):
        big[(a, b)] += 1

print("stem: uses | mean relative position | slot counts (1=b ... 17=z)")
for s in sorted(slots, key=lambda s: -sum(slots[s].values())):
    c = slots[s]
    if s in ("NUM", "DATE"):
        print(f"{s:6} {sum(c.values()):3} | {sum(pos[s]) / len(pos[s]):.2f} | {dict(sorted(c.items()))}")
        continue
    row = " ".join(f"{CONS[k - 1]}{c[k]}" for k in sorted(c))
    print(f"{s:6} {sum(c.values()):3} | {sum(pos[s]) / len(pos[s]):.2f} | {row}")
print()
print("stem bigrams (count >= 3):")
for (a, b), n in big.most_common():
    if n >= 3:
        print(f"  {a:>6} -> {b:<6} {n}")
