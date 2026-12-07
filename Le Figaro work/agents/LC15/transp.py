"""Joint simple-substitution solve of the 1881-82 LC15 ads after simple transpositions
(rail fence 2/3 undone, interleave, reversal), with ; and ? kept or dropped."""
import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

refs = ["18810816-LC15", "18810830-LC15", "18810918-LC15", "18810928-LC15", "18811018-LC15", "18820702-LC15"]
raw = [re.sub(r"^.*?15\.\s*(—\s*)?", "", a["ct"]).lower() for a in F.ads(refs)]


def clean(t, keep_punct):
    return "".join(c for c in t if c.isalnum() or (keep_punct and c in ";?"))


def rail_dec(s, r):
    n = len(s)
    pattern = []
    row, step = 0, 1
    for i in range(n):
        pattern.append(row)
        if r > 1:
            if row == 0:
                step = 1
            elif row == r - 1:
                step = -1
            row += step
    order = sorted(range(n), key=lambda i: (pattern[i], i))
    out = [""] * n
    for k, i in enumerate(order):
        out[i] = s[k]
    return "".join(out)


def interleave_dec(s):
    # ciphertext = odd positions then even positions
    h = (len(s) + 1) // 2
    a, b = s[:h], s[h:]
    return "".join(a[i] + (b[i] if i < len(b) else "") for i in range(h))


TRANS = {
    "rail2": lambda s: rail_dec(s, 2),
    "rail3": lambda s: rail_dec(s, 3),
    "inter": interleave_dec,
    "rev_inter": lambda s: interleave_dec(s)[::-1],
    "rev_rail2": lambda s: rail_dec(s, 2)[::-1],
}
for kp in (False, True):
    for name, fn in TRANS.items():
        texts = [fn(clean(t, kp)) for t in raw]
        # protect punctuation as symbols by mapping to unused characters
        texts = [t.replace(";", "x").replace("?", "j") for t in texts]
        best = F.solve(texts, language="french", homophonic=False, passes=3, steps=600_000)
        fit, key, plains, alphabet = best[0]
        print(round(fit, 1), name, "punct" if kp else "", " | ".join(plains), flush=True)
