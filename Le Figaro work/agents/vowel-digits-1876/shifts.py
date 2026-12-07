"""Systematic test: digits 1-5 (or 0-9) -> vowels (all permutations), letters -> letters by a
shift k (full alphabet), a reversed alphabet + k, or a shift on the consonant-only alphabet.
Counts dictionary words among the decrypted tokens of each family."""
import itertools
from common import FAM, load_words, F

W = load_words()
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
CONS = "BCDFGHJKLMNPQRSTVWXZ"  # 20, Y treated apart
VOW = "AEIOU"


def letter_maps():
    for k in range(26):
        yield f"shift{k:+d}", {c.lower(): A[(i + k) % 26] for i, c in enumerate(A)}
    for k in range(26):
        yield f"rev{k}", {c.lower(): A[(k - i) % 26] for i, c in enumerate(A)}
    # consonant-only shift: cipher consonant -> plain consonant k further; cipher vowels a,e,i,o,u kept?
    for k in range(20):
        m = {c.lower(): CONS[(i + k) % 20] for i, c in enumerate(CONS)}
        for v in "AEIOUY":
            m[v.lower()] = v
        yield f"cshift{k}", m


def run(fam, top=8):
    toks = [t.replace(".", "") for t in FAM[fam]]
    digits = sorted({c for t in toks for c in t if c.isdigit()})
    res = []
    for name, lm in letter_maps():
        for perm in itertools.permutations(VOW, min(5, len(digits))) if len(digits) <= 5 else [None]:
            dm = dict(zip(digits, perm)) if perm else {}
            outs = []
            for t in toks:
                s = "".join(dm.get(c, lm.get(c.lower(), "?")) for c in t)
                outs.append(s)
            sc = sum(len(o) for o in outs if o in W and len(o) > 1)
            res.append((sc, name, "".join(perm) if perm else "", " ".join(outs)))
    res.sort(key=lambda r: -r[0])
    for r in res[:top]:
        print(fam, r)


if __name__ == "__main__":
    for fam in ["bonjour", "2S", "24J", "MA", "KY"]:
        run(fam)
