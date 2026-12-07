"""Undo simple per-word transpositions, then simple substitution (CCT engine) on the result.
python wordtrans.py lang "text" """
import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F


def rev(w):
    return w[::-1]


def oddeven_inv(w):
    # cipher = letters at even idx then odd idx; invert
    n = len(w)
    h = (n + 1) // 2
    a, b = w[:h], w[h:]
    return "".join(a[i // 2] if i % 2 == 0 else b[i // 2] for i in range(n))


def oddeven_fwd(w):
    return w[0::2] + w[1::2]


def swap_pairs(w):
    l = list(w)
    for i in range(0, len(l) - 1, 2):
        l[i], l[i + 1] = l[i + 1], l[i]
    return "".join(l)


def rot1(w):
    return w[1:] + w[:1]


def rotm1(w):
    return w[-1:] + w[:-1]


def outside_in(w):
    # cipher = first,last,second,second-last...; invert
    n = len(w)
    out = [None] * n
    lo, hi = 0, n - 1
    for i, c in enumerate(w):
        if i % 2 == 0:
            out[lo] = c; lo += 1
        else:
            out[hi] = c; hi -= 1
    return "".join(out)


lang = sys.argv[1]
words = re.findall(r"[A-Za-z]+", sys.argv[2].lower())
for name, f in [("rev", rev), ("oddeven_inv", oddeven_inv), ("oddeven_fwd", oddeven_fwd), ("swap", swap_pairs),
                ("rot1", rot1), ("rotm1", rotm1), ("outside_in", outside_in)]:
    t = " ".join(f(w) for w in words)
    best = F.solve([t], language=lang, passes=3, steps=500000, letters_only=True)
    fit, key, pl, al = best[0]
    # put spaces back
    it = iter(pl[0])
    out = "".join(next(it) if c.isalpha() else c for c in t)
    print(f"{name:12s} {fit:6.1f} {out}")
