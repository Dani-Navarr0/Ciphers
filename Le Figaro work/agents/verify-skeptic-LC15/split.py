"""(1) Split-half: solve the 1879 ads and the 1880-81 ads separately, blind; compare keys with the claim.
(2) Local optimality of the claimed key: every single swap / reassignment, scored with F.score on all ads."""
import json, sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

HERE = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-skeptic-LC15"
bodies = json.load(open(HERE + r"\bodies.json"))
refs = list(bodies)
texts = [bodies[r].lower().replace("l", "1") for r in refs]
KEY = {"0": "S", "1": "E", "2": "L", "3": "A", "4": "F", "5": "V", "6": "R", "7": "I", "8": "P", "9": "T",
       "a": "Q", "b": "G", "d": "U", "g": "N", "h": "C", "i": "O", "m": "E", "n": "Z", "o": "S", "p": "D",
       "q": "X", "r": "H", "s": "B", "t": "O", "u": "J", "y": "M"}


def dec(key, ts):
    return ["".join(key[c] for c in t if c in key) for t in ts]


def keyof(alpha, key):
    return {s.lower(): F.ALPHA[k] for s, k in zip(alpha, key)}


for name, idx in (("1879 (6 ads)", range(0, 6)), ("1880-81 (10 ads)", range(6, 16))):
    ts = [texts[i] for i in idx]
    best = F.solve(ts, language="french", passes=4, steps=1_000_000)
    fit, key, plains, alpha = best[0]
    k = keyof(alpha, key)
    same = [s for s in k if KEY.get(s) == k[s]]
    diff = [(s, KEY.get(s), k[s]) for s in k if KEY.get(s) != k[s]]
    print(name, "fit", round(fit, 2), "symbols agreeing", len(same), "/", len(k), "differ:", diff)
    for p in plains:
        print("  ", p)

base = F.score("".join(dec(KEY, texts)))
print("claimed key score", round(base, 3))
syms = sorted(KEY)
better = []
for i, a in enumerate(syms):
    for b in syms[i + 1:]:
        if KEY[a] == KEY[b]:
            continue
        k = dict(KEY); k[a], k[b] = KEY[b], KEY[a]
        s = F.score("".join(dec(k, texts)))
        if s > base:
            better.append((round(s - base, 3), "swap", a, b))
    for L in F.ALPHA:
        if L == KEY[a]:
            continue
        k = dict(KEY); k[a] = L
        s = F.score("".join(dec(k, texts)))
        if s > base:
            better.append((round(s - base, 3), "set", a, KEY[a], "->", L))
better.sort(reverse=True)
print("single changes that raise the score:", len(better))
for b in better[:25]:
    print("  ", b)
