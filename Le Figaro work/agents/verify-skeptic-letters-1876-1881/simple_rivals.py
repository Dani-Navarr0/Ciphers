"""Skeptic test for the 'Simple keys' claim: rival simple keys on the enciphered tokens of
18790915-OR, 18801125-7, 18811016-J. Every Caesar shift and every reflected (Atbash-type)
alphabet, on 25 letters (no W) and on 26 letters = 102 keys. Tokens are taken AS PRINTED
(no correction of z/6/f). Score = share of tokens that are French/English words (figlib word set,
tokens of length >= 2 only) and mean French 5-gram score of the joined decryption."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

ADS = {
    "18790915-OR": "Fyec jfni myedn mn vyz Fnxni vj6mz ben djzdkyed jzbnc xyec vj6mz zyeb mnbxrnbn fyzc JUKnbd",
    "18801125-7": "nqs uf f hzhumulf zttuxf lu g'zxrufu j julgu z f zef j'zhf nelvq",
    "18811016-J": "zfkqfkepkehg",
}


def dec(tok, alpha, kind, k):
    n = len(alpha)
    out = []
    for c in tok.upper():
        if c in alpha:
            i = alpha.index(c)
            j = (i - k) % n if kind == "caesar" else (k - i) % n
            out.append(alpha[j])
        else:
            out.append(c)
    return "".join(out)


def keys():
    for name, alpha in (("A25", A25), ("A26", A26)):
        for kind in ("caesar", "reflect"):
            for k in range(len(alpha)):
                yield f"{name} {kind} {k}", alpha, kind, k


for ref, ct in ADS.items():
    toks = ct.split()
    rows = []
    for label, alpha, kind, k in keys():
        plain = [dec(t, alpha, kind, k) for t in toks]
        parts = [p.replace("'", " ").split() for p in plain]
        flat = [w for ws in parts for w in ws if sum(ch.isalpha() for ch in w) >= 2]
        hits = sum(F.is_word(w) for w in flat)
        joined = "".join(ch for ch in "".join(plain) if ch.isalpha())
        sc = F.score(joined) if len(joined) >= 5 else 0.0
        rows.append((hits, len(flat), sc, label, " ".join(plain)))
    rows.sort(key=lambda r: (-r[2]))
    print(f"\n=== {ref}  ({len(toks)} tokens) - top 5 by French 5-gram score, then word hits")
    for r in rows[:5]:
        print(f"  5g={r[2]:6.1f}  words {r[0]}/{r[1]}  {r[3]:18s} {r[4]}")
    sc_sorted = sorted(r[2] for r in rows)
    print(f"  median 5g over 102 keys = {sc_sorted[51]:.1f}; best word-hit count among the other keys = "
          f"{max(r[0] for r in rows[1:])}")
