"""Polyphonic decoder: each cipher symbol stands for one of several letters; the reading is the
5-gram Viterbi best path (CCT French 5-gram byte log-scores). Separators are ignored.
python poly.py KEY [ref ...]   KEY like "1=EV,2=LT,..." ('?' in a set = every letter not used elsewhere)"""
import sys, itertools
import numpy as np
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\NDJ")
from common import F, texts, REFS

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
_M = None


def model():
    global _M
    if _M is None:
        m = F.model("french", 5)
        _M = np.frombuffer(bytes(m.scores), dtype=np.uint8).astype(np.float32).reshape((26,) * 5)
    return _M


def parse_key(s):
    key = {}
    for part in s.split(","):
        sym, letters = part.split("=")
        key[sym] = letters
    used = set("".join(v for v in key.values()).replace("?", ""))
    free = "".join(c for c in A if c not in used)
    return {k: v.replace("?", free) for k, v in key.items()}


def symbols(ct):
    return [c.lower() for c in ct if c.isalnum()]


def viterbi(seq, key):
    M = model()
    opts = [[A.index(c) for c in key.get(s, "?")] if s in key else [] for s in seq]
    # states: tuple of last up to 4 letters -> (score, backpointer path)
    beams = {(): (0.0, [])}
    for t, o in enumerate(opts):
        if not o:
            o = list(range(26))
        nb = {}
        for st, (sc, path) in beams.items():
            for c in o:
                ns = st + (c,)
                add = 0.0
                if len(ns) == 5:
                    add = M[ns]
                    ns = ns[1:]
                v = sc + add
                if ns not in nb or nb[ns][0] < v:
                    nb[ns] = (v, path + [c])
        beams = nb
    sc, path = max(beams.values(), key=lambda x: x[0])
    n5 = max(1, len(seq) - 4)
    return "".join(A[i] for i in path), sc / n5


def lay(ct, plain):
    out, i = [], 0
    for ch in ct:
        if ch.isalnum():
            out.append(plain[i]); i += 1
        else:
            out.append(ch)
    return "".join(out)


if __name__ == "__main__":
    key = parse_key(sys.argv[1])
    refs = sys.argv[2:] or REFS
    for ref, ct in zip(refs, texts(refs)):
        p, s = viterbi(symbols(ct), key)
        print(f"{ref:12s} {s:6.1f}  {ct}")
        print(f"{'':12s} {'':6s}  {lay(ct, p)}")
