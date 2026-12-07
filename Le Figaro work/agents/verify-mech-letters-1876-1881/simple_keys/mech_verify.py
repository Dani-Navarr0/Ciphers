# Independent mechanical verifier for the "Simple keys" family (1877-1881).
# Written from scratch: does not import or reuse the solver's scripts.
import json, re, sys, io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"
ads = {a["ref"]: a for a in json.load(open(CORPUS, encoding="utf-8"))}

ALPHA25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"   # W removed
assert len(ALPHA25) == 25


def shift25(tok, k):
    """plain = ALPHA25[(pos(c) - k) mod 25]; non-letters pass through and are reported."""
    out = []
    for ch in tok:
        u = ch.upper()
        if u in ALPHA25:
            out.append(ALPHA25[(ALPHA25.index(u) - k) % 25])
        else:
            out.append(ch if not ch.isalpha() else "<" + ch + ">")
    return "".join(out)


def mirror25(tok):
    out = []
    for ch in tok:
        u = ch.upper()
        if u in ALPHA25:
            out.append(ALPHA25[24 - ALPHA25.index(u)])
        else:
            out.append(ch if not ch.isalpha() else "<" + ch + ">")
    return "".join(out)


# Reciprocal pairs taken from syllables of the signature
SIG = "MAGEROLIPUTY"
SWAP = {}
for i in range(0, len(SIG), 2):
    a, b = SIG[i], SIG[i + 1]
    SWAP[a] = b
    SWAP[b] = a
assert len(SWAP) == 12


def pairswap(tok):
    return "".join(SWAP.get(ch.upper(), ch.upper()) if ch.isalpha() else ch for ch in tok)


def words(ct):
    return ct.split()


def strip_punct(t):
    return re.sub(r"[.,;:!?]+$", "", t)


print("=" * 70)
# ---------------- 18790915-OR ----------------
ref = "18790915-OR"
ct = ads[ref]["ct"]
print(ref, "\nCT:", ct)
enc = ["Fyec", "jfni", "myedn", "mn", "vyz", "Fnxni", "vj6mz", "ben", "djzdkyed",
       "jzbnc", "xyec", "vj6mz", "zyeb", "mnbxrnbn", "fyzc", "JUKnbd"]
# confirm they are in the ct (in order)
pos = 0
for w in enc:
    j = ct.find(w, pos)
    print(f"  {w:10s} found_at={j:4d}  shift9 -> {shift25(w, 9)}")
    pos = j + len(w) if j >= 0 else pos
# heading
print("  heading OR ->", shift25("OR", 9))
# all 25 shifts of a few tokens, to check there is no better shift
print("  shift scan of 'Fyec jfni myedn':")
for k in range(25):
    print("   k=%2d" % k, " ".join(shift25(w, k) for w in ["Fyec", "jfni", "myedn", "ben", "JUKnbd"]))
# alternatives: z->r, 6->b
print("  with z->r in vyz,vj6mz,djzdkyed,fyzc and 6->b:")
for w in ["vyz", "vj6mz", "djzdkyed", "fyzc"]:
    w2 = w.replace("6", "b")
    w2 = w2.replace("z", "r")
    print("   ", w, "->", w2, "->", shift25(w2, 9))
# z elsewhere
print("  letters z elsewhere: jzbnc ->", shift25("jzbnc", 9), " zyeb ->", shift25("zyeb", 9))
# letter-frequency of the enciphered tokens
from collections import Counter
cnt = Counter("".join(enc).lower())
print("  cipher letter counts:", sorted(cnt.items(), key=lambda x: -x[1]))

print("=" * 70)
# ---------------- 18801125-7 ----------------
ref = "18801125-7"
ct = ads[ref]["ct"]
print(ref, "\nCT:", ct)
for t in words(ct):
    print(f"  {t:12s} mirror25 -> {mirror25(strip_punct(t))}")

print("=" * 70)
ref = "18811016-J"
ct = ads[ref]["ct"]
print(ref, "\nCT:", ct)
for t in words(ct):
    print(f"  {t:22s} mirror25 -> {mirror25(strip_punct(t))}")
# compare with 26-letter atbash
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
tok = "zfkqfkepkehg"
print("  26-letter atbash:", "".join(A26[25 - A26.index(c.upper())] for c in tok))

print("=" * 70)
ref = "18770621-LABUNOW"
ct = ads[ref]["ct"]
print(ref, "\nCT:", ct)
for t in words(ct):
    print(f"  {t:16s} pairswap -> {pairswap(strip_punct(t))}")
# digit 1 as l
print("  '1' read as 'l' ->", pairswap("l"))
