"""Polyphonic substitution solver (one cipher letter may stand for several plain letters, as in a key
phrase written over the alphabet). Key = map plain letter -> cipher symbol; decryption by exact Viterbi
with the CCT French+spaces 5-gram model (word breaks of the ciphertext are kept).
python polysolve.py "cipher words" [restarts] [iters] [maxper] [lang] [fixed c=P,...]"""
import sys, re, math, random
import numpy as np
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
from spsolve import load

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SPACE = 26


def main():
    ct = sys.argv[1]
    restarts = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    iters = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    maxper = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    lang = sys.argv[5] if len(sys.argv) > 5 else "french"
    fixed = {}
    if len(sys.argv) > 6 and sys.argv[6]:
        for kv in sys.argv[6].split(","):
            c, p = kv.split("=")
            fixed[A.index(p.upper())] = c.lower()
    T = load(lang)
    T5 = T.reshape(27, 27, 27, 27, 27)
    words = [F.strip_accents(w).lower() for w in re.findall(r"[A-Za-zÀ-ÿ]+", ct)]
    syms = sorted(set("".join(words)))
    S = len(syms)
    sidx = {c: i for i, c in enumerate(syms)}
    seq = [None]
    for w in words:
        seq += [sidx[c] for c in w] + [None]

    def viterbi(P):
        opts = [[] for _ in range(S)]
        for p in range(26):
            if P[p] is not None:
                opts[P[p]].append(p)
        states = {(SPACE, SPACE, SPACE, SPACE): (0.0, None)}
        back = []
        for s in seq:
            o = [SPACE] if s is None else opts[s]
            new = {}
            for st, (sc, _) in states.items():
                for c in o:
                    v = sc + float(T5[st[0], st[1], st[2], st[3], c])
                    ns = (st[1], st[2], st[3], c)
                    if ns not in new or v > new[ns][0]:
                        new[ns] = (v, st)
            back.append(new)
            states = new
        best = max(states.items(), key=lambda kv: kv[1][0])
        score = best[1][0]
        # backtrack
        out = []
        st = best[0]
        for layer in reversed(back):
            out.append(st[3])
            st = layer[st][1]
        out.reverse()
        return score / len(seq), "".join(" " if c == SPACE else A[c] for c in out)

    rnd = random.Random(11)
    # frequency-based init: assign plain letters by French frequency order to symbols by count
    from collections import Counter
    cnt = Counter("".join(words))
    order_s = [sidx[c] for c, _ in cnt.most_common()]
    fr = "ESAITNRULODCMPVQFBGHJXYZKW"
    results = []
    for r in range(restarts):
        P = [None] * 26
        letters = list(fr)
        if r > 0:
            rnd.shuffle(letters)
        # each symbol gets one letter first
        for i, s in enumerate(order_s):
            P[A.index(letters[i])] = s
        for p, c in fixed.items():
            if c in sidx:
                P[p] = sidx[c]
        cur, txt = viterbi(P)
        best = (cur, P[:], txt)
        for it in range(iters):
            t = 2.0 * (1 - it / iters) + 0.02
            P2 = P[:]
            p = rnd.randrange(26)
            if p in fixed:
                continue
            mv = rnd.random()
            if mv < 0.5:
                q = rnd.randrange(26)
                if q in fixed:
                    continue
                P2[p], P2[q] = P2[q], P2[p]
            else:
                P2[p] = rnd.randrange(S) if rnd.random() < 0.85 else None
            # constraints: every symbol has >=1 and <= maxper plain letters
            c = Counter(x for x in P2 if x is not None)
            if len(c) < S or max(c.values()) > maxper:
                continue
            s2, t2 = viterbi(P2)
            if s2 >= cur or rnd.random() < math.exp((s2 - cur) / t):
                P, cur, txt = P2, s2, t2
                if cur > best[0]:
                    best = (cur, P[:], txt)
        results.append(best)
        print(f"restart {r}: {best[0]:.2f} {best[2]}", flush=True)
    results.sort(key=lambda x: -x[0])
    for sc, P, txt in results[:3]:
        groups = {}
        for p in range(26):
            if P[p] is not None:
                groups.setdefault(syms[P[p]], []).append(A[p])
        print(round(sc, 2), txt)
        print("    ", " ".join(f"{c}={'/'.join(v)}" for c, v in sorted(groups.items())))


if __name__ == "__main__":
    main()
