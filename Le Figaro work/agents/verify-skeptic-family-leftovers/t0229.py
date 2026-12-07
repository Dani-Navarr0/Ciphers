"""Skeptic checks for 18800229.
mode 'mech'  : apply claimed key mechanically.
mode 'wild'  : strict bijective word-pattern search with NO wildcard, then ONE wildcard at EACH of the
               35 enciphered positions (not only the one the solver chose). Lists all readings.
mode 'null'  : same 'one wildcard anywhere' search on shuffled ciphertexts (symbols permuted across
               positions, word lengths kept); reports how many readings and the best ones.
"""
import math
import os
import random
import sys
import time

DICT = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\french.txt"
N = 30000
lex = {}
with open(DICT, encoding="utf-8", errors="replace") as f:
    for i, w in enumerate(f):
        if i >= N:
            break
        w = w.strip().upper()
        if w.isalpha() and w.isascii() and w not in lex:
            lex[w] = math.log(i + 20)
ONE = {"A": 3.0, "Y": 5.0, "O": 8.0}  # single-letter French words (a/à, y, ô)
for w, c in ONE.items():
    lex[w] = c
bylen = {}
for w in lex:
    if len(w) == 1 and w not in ONE:
        continue
    bylen.setdefault(len(w), []).append(w)

CT = "2v1h 5031, 98d9 s80 z80v1dh, s5 i71, 5 zv10989."
ORDER = ["2v1h", "5031", "98d9", "s80", "z80v1dh", "s5", "i71", "5", "zv10989"]


def cands(cw, wild):
    out = []
    for w in bylen.get(len(cw), []):
        f, r, ok = {}, {}, True
        for j, (c, p) in enumerate(zip(cw, w)):
            if j in wild:
                continue
            if f.setdefault(c, p) != p or r.setdefault(p, c) != c:
                ok = False
                break
        if ok:
            out.append(w)
    return out


def search(cws, wildpos, limit=100000):
    """cws: list of cipher words (strings). wildpos: set of (word index, char index)."""
    idx = sorted(range(len(cws)), key=lambda i: -len(cws[i]))
    cl = {i: cands(cws[i], {j for (k, j) in wildpos if k == i}) for i in idx}
    sols = []

    def rec(t, fwd, rev, acc):
        if len(sols) >= limit:
            return
        if t == len(idx):
            sols.append(dict(acc))
            return
        i = idx[t]
        cw = cws[i]
        for w in cl[i]:
            f2, r2, ok = dict(fwd), dict(rev), True
            for j, (c, p) in enumerate(zip(cw, w)):
                if (i, j) in wildpos:
                    continue
                if f2.setdefault(c, p) != p or r2.setdefault(p, c) != c:
                    ok = False
                    break
            if ok:
                acc[i] = w
                rec(t + 1, f2, r2, acc)
                del acc[i]
    rec(0, {}, {}, {})
    return [[s[i] for i in range(len(cws))] for s in sols]


def cost(reading):
    return sum(lex[w] for w in reading)


def positions(cws):
    return [(i, j) for i, cw in enumerate(cws) for j in range(len(cw))]


mode = sys.argv[1]
if mode == "mech":
    K = {"0": "N", "1": "E", "2": "C", "3": "G", "5": "A", "7": "I", "8": "O", "9": "T",
         "d": "U", "h": "R", "i": "V", "s": "M", "v": "H", "z": "B"}
    print("".join(K.get(c, c) for c in CT))
    from collections import Counter
    syms = "".join(ORDER)
    cnt = Counter(syms)
    print("enciphered symbols:", len(syms), "distinct:", len(cnt), dict(cnt))
    print("singletons:", [c for c, n in cnt.items() if n == 1])

elif mode == "wild":
    t0 = time.time()
    s0 = search(ORDER, set())
    print("strict (no wildcard):", len(s0))
    allr = {}
    for (i, j) in positions(ORDER):
        sols = search(ORDER, {(i, j)})
        best = sorted(sols, key=cost)[:3]
        print(f"wild {ORDER[i]}[{j}]={ORDER[i][j]}: {len(sols)} readings",
              *[" ".join(b) for b in best[:2]], sep=" | ")
        for s in sols:
            allr[" ".join(s)] = cost(s)
    print("distinct readings over all single wildcards:", len(allr), "time", round(time.time() - t0, 1))
    skel = {}
    for r in allr:
        w = r.split()
        k = (w[0], w[1], w[2], w[4], w[7], w[8])
        skel[k] = skel.get(k, 0) + 1
    print("distinct skeletons (words 2v1h 5031 98d9 z80v1dh 5 zv10989):", len(skel))
    for k, n in sorted(skel.items(), key=lambda x: -x[1])[:30]:
        print(n, k)
    print("best 25 overall:")
    for r, c in sorted(allr.items(), key=lambda x: x[1])[:25]:
        print(round(c, 1), r)

elif mode == "null":
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    rng = random.Random(seed)
    lens = [len(w) for w in ORDER]
    syms = list("".join(ORDER))
    t0 = time.time()
    for tr in range(trials):
        rng.shuffle(syms)
        cws, p = [], 0
        for L in lens:
            cws.append("".join(syms[p:p + L]))
            p += L
        strict = search(cws, set(), limit=20000)
        allr = {}
        for (i, j) in positions(cws):
            for s in search(cws, {(i, j)}, limit=20000):
                allr[" ".join(s)] = cost(s)
        best = sorted(allr.items(), key=lambda x: x[1])[:3]
        print(tr, " ".join(cws), "| strict", len(strict), "| 1-wild", len(allr), "|",
              " || ".join(f"{round(c,1)} {r}" for r, c in best), flush=True)
    print("time", round(time.time() - t0, 1))
