"""Digit strings read as alphabet positions with every 1-/2-digit split (beam search, French 5-gram).
Rules: letter index = n - k (A = k), forward or backward numbering, 26 or 25 letters (no W),
optionally the digit string reversed. Usage: python digits_split.py DIGITS [beam]"""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
ds = sys.argv[1]
beam = int(sys.argv[2]) if len(sys.argv) > 2 else 400


def run(s, alpha, k, back):
    n = len(alpha)

    def letter(v):
        i = v - k
        if not 0 <= i < n:
            return None
        return alpha[n - 1 - i] if back else alpha[i]

    states = [(0.0, 0, "")]   # (score, pos, text)
    done = []
    while states:
        nxt = []
        for sc, p, t in states:
            if p == len(s):
                done.append((F.score(t) if len(t) >= 5 else 0, t))
                continue
            for L in (1, 2):
                if p + L > len(s):
                    continue
                tok = s[p:p + L]
                if L == 2 and tok[0] == "0":
                    continue
                ch = letter(int(tok))
                if ch is None:
                    continue
                t2 = t + ch
                nxt.append((F.score(t2) * len(t2) if len(t2) >= 5 else 0, p + L, t2))
        # keep beam per position
        nxt.sort(key=lambda r: -r[0] / max(1, len(r[2])))
        states = nxt[:beam]
    done.sort(reverse=True)
    return done[:3]


out = []
for rev in (False, True):
    s = ds[::-1] if rev else ds
    for alpha in (A26, A25):
        for k in range(-2, 4):
            for back in (False, True):
                for sc, t in run(s, alpha, k, back):
                    out.append((sc, rev, len(alpha), k, back, t))
out.sort(reverse=True)
for r in out[:25]:
    print(f"{r[0]:6.1f} rev={r[1]} n={r[2]} A={r[3]} back={r[4]} {r[5]}")
