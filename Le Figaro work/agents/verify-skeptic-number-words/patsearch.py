"""Skeptic test for the 'Souci' number table (18750923-5, 18750826-Souci).

1. Mechanical decode with the claimed table.
2. Dictionary pattern search: all injective number->letter keys under which EVERY enciphered word of
   18750923-5 is a French word (or a word with its final S dropped, or an elided T'/L'/D'/J'/M'/N'/S'/C'/QU'
   form). Count such keys for the real ad and for shuffled controls (same word lengths, symbols permuted).
"""
import random
import re
import sys
import time
import unicodedata

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

DICT = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\french.txt"
TOPN = int(sys.argv[1]) if len(sys.argv) > 1 else 40000
NSHUF = int(sys.argv[2]) if len(sys.argv) > 2 else 30


def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


base = []
for i, line in enumerate(open(DICT, encoding="utf-8")):
    if i >= TOPN:
        break
    w = strip(line.strip()).upper()
    if re.fullmatch(r"[A-Z]+", w):
        base.append(w)
base = set(base)
cands = set(base)
for w in base:
    if w.endswith("S") and len(w) >= 3:
        cands.add(w[:-1])                      # silent final S dropped (ECRI, SUI, PARI)
    if w[0] in "AEIOUH":
        for p in ("T", "L", "D", "J", "M", "N", "S", "C", "QU"):
            cands.add(p + w)                  # elision T'AIME
by_pat = {}


def pattern(seq):
    m = {}
    return tuple(m.setdefault(x, len(m)) for x in seq)


for w in cands:
    by_pat.setdefault(pattern(w), []).append(w)

TABLE = {0: "R", 1: "E", 2: "M", 3: "U", 4: "A", 5: "S", 7: "I", 8: "T", 9: "N",
         11: "P", 13: "V", 17: "Q", 20: "C", 24: "D"}

AD5 = "5.1.0.4.7 — 11.4.0.7 — 13.1.9.24.0.1.24.7 — 1.20.0.7 — 5.3.7 — 7.9.17.3.7.1.8 — 24.3.9.1 — 57.1 — 8.4.7.2.1"
WORDS = [[int(x) for x in g.split(".")] for g in re.findall(r"\d+(?:\.\d+)*", AD5)]


def decode(ws, key):
    return " ".join("".join(key.get(n, "?") for n in w) for w in ws)


def fits(w, c, key, used):
    new = {}
    for n, ch in zip(w, c):
        if n in key:
            if key[n] != ch:
                return None
        elif n in new:
            if new[n] != ch:
                return None
        else:
            if ch in used or ch in new.values():
                return None
            new[n] = ch
    return new


def search(ws, limit=200000, deadline=20.0):
    """All injective keys making every word a candidate; returns (decodings capped, timed_out)."""
    sols = []
    t0 = time.time()
    state = {"to": False}

    def rec(left, key, used):
        if len(sols) >= limit:
            return
        if time.time() - t0 > deadline:
            state["to"] = True
            return
        if not left:
            sols.append(decode(ws, key))
            return
        # dynamic ordering: the word with the fewest consistent candidates
        best = None
        for i in left:
            opts = []
            for c in by_pat.get(pattern(ws[i]), ()):
                nw = fits(ws[i], c, key, used)
                if nw is not None:
                    opts.append(nw)
            if best is None or len(opts) < len(best[1]):
                best = (i, opts)
            if not opts:
                return
        i, opts = best
        rest = [j for j in left if j != i]
        seen = set()
        for nw in opts:
            sig = tuple(sorted(nw.items()))
            if sig in seen:
                continue
            seen.add(sig)
            for n, ch in nw.items():
                key[n] = ch
                used.add(ch)
            rec(rest, key, used)
            for n, ch in nw.items():
                del key[n]
                used.discard(ch)

    rec(list(range(len(ws))), {}, set())
    return sols, state["to"]


print("candidates:", len(cands), "top", TOPN)
print("claimed decode:", decode(WORDS, TABLE))
t = time.time()
sols, to = search(WORDS, deadline=40)
print(f"real ad: {len(sols)} full readings ({time.time()-t:.1f}s) timeout={to}", flush=True)
for s in sorted(sols)[:40]:
    print("   ", s)
# without the 57.1 group
w2 = [w for w in WORDS if w != [57, 1]]
sols2, to2 = search(w2, deadline=40)
print(f"real ad without 57.1: {len(sols2)} full readings timeout={to2}", flush=True)

# shuffled controls: permute the multiset of symbols over the same word lengths
flat = [n for w in WORDS for n in w]
lens = [len(w) for w in WORDS]
rng = random.Random(1)
counts = []
examples = []
for s in range(NSHUF):
    f = flat[:]
    rng.shuffle(f)
    ws, i = [], 0
    for L in lens:
        ws.append(f[i:i + L])
        i += L
    r, to = search(ws, limit=5000, deadline=8)
    counts.append((len(r), to))
    print(s, ws, len(r), to, r[:2], flush=True)
    if r:
        examples.append(r[:3])
print("shuffled controls: full readings per shuffle:", counts)
print("shuffles with >=1 full reading:", sum(1 for c in counts if c[0]), "/", NSHUF)
for e in examples[:8]:
    print("   ", e)
