"""Skeptic test for the '2 (1898)' heading-shift claim on 18980917 and 18990223.
1) all 104 variants (26/25 letters, forward/backward, every offset) -> score + word hits, ranked
2) null: random number sequences with the same word-length pattern and value range, best-of-104 score
   distribution and how often the best variant has >= as many dictionary words (len>=2) as the claim.
"""
import random
import re
import sys

sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import figlib as F

A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"

ADS = {
    "18980917": "5. 24 : 19 25 6 : 17 9. 24 25 9. 13 17 20 : 26 : 13 18 23 13.",
    "18990223": "3. 18 14 7 23 20 7. 3 24 : 22 : 22 3. 5 10 7 20 11 22 : 21 17 23",
    # positive controls: solved 2-family ads
    "18981016-2": "2. 5 10 : 14 : 4 6. 18 : 21 22. 2 : 17 : 14 6. 7 2 10 : 21 : 20 16 22 7 :",
    "18981022-2": "2. 6 4 16 22 21 6, 20 22 17 19 : 17 19 10 6 19 6. 6 4 19 10.",
    "18980702-2": "2. 20 16 7 : 2 21 : 20 22 17 : 6 4 19 : 21 14 : 7 16 13",
}

# short French words likely in a telegraphic love note (for hit counting we use the big word set)
WORDS = F.words()


def words_of(ct):
    head, body = ct.split(".", 1)
    toks = [t.split() for t in re.split(r"[:.,]", body) if t.strip()]
    return int(head), [[int(n) for n in t] for t in toks]


def variants():
    for alph_name, alph in (("26", A26), ("25", A25)):
        L = len(alph)
        for direction in ("fwd", "bwd"):
            for k in range(L):
                yield alph_name, direction, k, alph


def dec(words, alph, direction, k):
    L = len(alph)
    out = []
    for w in words:
        s = ""
        for n in w:
            i = (n - k) % L if direction == "fwd" else (k - n) % L
            s += alph[i]
        out.append(s)
    return out


def hits(ws):
    return sum(1 for w in ws if len(w) >= 2 and w in WORDS)


def letters(ws):
    return sum(len(w) for w in ws if len(w) >= 2)


def hit_letters(ws):
    return sum(len(w) for w in ws if len(w) >= 2 and w in WORDS)


def rank_all(words):
    res = []
    for an, d, k, alph in variants():
        ws = dec(words, alph, d, k)
        sc = F.score("".join(ws))
        res.append((sc, an, d, k, ws, hits(ws), hit_letters(ws)))
    res.sort(key=lambda r: -r[0])
    return res


def main():
    rng = random.Random(1)
    for ref, ct in ADS.items():
        h, words = words_of(ct)
        res = rank_all(words)
        print(f"=== {ref}  heading {h}  numbers {sum(len(w) for w in words)}  range {min(min(w) for w in words)}-{max(max(w) for w in words)}")
        for i, (sc, an, d, k, ws, hh, hl) in enumerate(res[:8]):
            print(f"  #{i+1} score {sc:6.1f} alph{an} {d} A={k} hits={hh} hitletters={hl}  {' : '.join(ws)}")
        # where is the heading rule?
        for i, r in enumerate(res):
            if r[1] == "26" and r[2] == "fwd" and r[3] == h:
                print(f"  heading rule (alph26 fwd A={h}) rank {i+1} score {r[0]:.1f}")
        # rank by hit letters
        res2 = sorted(res, key=lambda r: (-r[6], -r[0]))
        print("  top by dictionary-hit letters:")
        for r in res2[:5]:
            print(f"    hitletters={r[6]} score {r[0]:6.1f} alph{r[1]} {r[2]} A={r[3]}  {' : '.join(r[4])}")
        print(f"  gap between #1 and #2 score: {res[0][0]-res[1][0]:.1f}")

    # Null model: random numbers in the same range and same word shapes
    print("\n=== NULL: random sequences, same word shapes, best-of-104 variant")
    for ref in ("18980917", "18990223"):
        h, words = words_of(ADS[ref])
        claimed = rank_all(words)
        cbest = claimed[0][0]
        lo, hi = min(min(w) for w in words), max(max(w) for w in words)
        bests, hl_counts = [], []
        N = 300
        for t in range(N):
            rw = [[rng.randint(lo, hi) for _ in w] for w in words]
            r = rank_all(rw)
            bests.append(r[0][0])
            hl_counts.append(max(x[6] for x in r))
        bests.sort()
        ge = sum(1 for b in bests if b >= cbest)
        chl = max(x[6] for x in claimed)
        geh = sum(1 for b in hl_counts if b >= chl)
        print(f"  {ref}: claimed best score {cbest:.1f}; null best-of-104: median {bests[N//2]:.1f}, "
              f"95% {bests[int(N*0.95)]:.1f}, max {bests[-1]:.1f}; null >= claimed: {ge}/{N}")
        print(f"  {ref}: claimed max hit-letters {chl}; null max hit-letters >= claimed: {geh}/{N}; "
              f"null median {sorted(hl_counts)[N//2]}")


if __name__ == "__main__":
    main()
