"""Mechanical decryptions for the letters-1882-1885 cluster (run: C:\\Python314\\python.exe final.py).

1) ALICE family (18820402, 18820407-G): key phrase written over the alphabet.
   P = "ALICEESTBIENMONGENTIL" + 5 unknown letters (positions 22-26 = V W X Y Z; Y = O suggested by MOYEN).
   Encryption: plain letter X (alphabet position k, A=1) -> P[k] (lower case). A phrase letter that occurs
   several times in P is ambiguous; the n-th occurrence (counting from A) is marked with a superscript n
   (no mark = 1st). Decryption: cipher c with mark n -> plain letter at the n-th occurrence of c in P.
   18820407-G prints the marks; 18820402 prints none, so every reading of a repeated letter is listed.
2) Atbash on the 25-letter alphabet without W (18820406, 18820413, 18820418).
3) Caesar on the 25-letter alphabet without W: 18840520-AZ15 plain = cipher + 8; 18840806-ArH and
   18830725 plain = cipher - 1 / cipher - 4.
"""
import itertools
import re

A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"

# ---------------------------------------------------------------- Alice
PHRASE = "ALICEESTBIENMONGENTIL"          # positions 1-21 (A-U); 22-26 unknown


def alice_options(c, mark=None):
    """Plain letters for cipher letter c (with optional occurrence mark)."""
    occ = [A26[i] for i, x in enumerate(PHRASE) if x == c.upper()]
    if mark is None:
        return occ
    return [occ[mark - 1]] if mark - 1 < len(occ) else []


def alice_encrypt(word):
    out = []
    for ch in word.upper():
        k = A26.index(ch)
        if k >= len(PHRASE):
            out.append("?")
            continue
        c = PHRASE[k]
        n = PHRASE[:k + 1].count(c)
        out.append(c.lower() + ("" if n == 1 else str(n)))
    return " ".join(out)


# 18820407-G with the printed marks: letter followed by digit = superscript
AD2 = ["Ga t2", "m n2 o2 e v", "e i n3 b n3 e", "i n2 l2 i3 e", "t l2 b i3", "c2 n3 a o i t2", "n b s o e", "A n b i e"]


def decode_marked(tok):
    out = ""
    for m in re.finditer(r"([A-Za-z])(\d?)", tok.replace(" ", "")):
        c, d = m.group(1), m.group(2)
        o = alice_options(c, int(d) if d else 1)
        out += o[0] if o else "?"
    return out


AD1 = "Teonb ic iabmenab inlinlnt ei ie tenab ebcne ie gnelne ie oab gat ne tnl macame lnaci eo cemaoce ngnoct mnb ce tlbie Anbie"
AD1_READ = ["HENRI", "JE", "TAIMERAI", "TOUJOURS", "ET", "JE", "SERAI", "FIDLE", "JE", "PLEURE", "JE", "NAI",
            "PAS", "LE", "SOU", "MADAME", None, "EN", "DEMANDE", "RPONDS", "MOI", "DE", "SUITE", "ALICE"]


def check_ad1():
    words = AD1.split()
    for w, r in zip(words, AD1_READ):
        opts = [alice_options(c) or ["?"] for c in w]
        n = 1
        for o in opts:
            n *= len(o)
        ok = ""
        if r is not None:
            ok = "OK" if len(r) == len(w) and all(rc in o for rc, o in zip(r, opts)) else "MISMATCH"
        print(f"  {w:10s} options={'/'.join(''.join(o) for o in opts):40s} n={n:3d} read={r} {ok}")


# ---------------------------------------------------------------- simple keys
def atbash25(w):
    return "".join(A25[24 - A25.index(c)] if c in A25 else c for c in w.upper())


def caesar25(w, s):
    """plain = cipher + s on the 25-letter alphabet."""
    return "".join(A25[(A25.index(c) + s) % 25] if c in A25 else c for c in w.upper())


def show(ref, ct, enc_tokens, f):
    out = ct
    for t in enc_tokens:
        out = re.sub(r"(?<![A-Za-zéè])" + re.escape(t) + r"(?![A-Za-zéè])", f(t), out, count=1)
    print(f"{ref}: {ct}\n   -> {out}")


if __name__ == "__main__":
    print("ALICE 18820407-G with marks:", " ".join(decode_marked(t) for t in AD2))
    print("ALICE re-encryption check:", {w: alice_encrypt(w) for w in ["PAS", "MOYEN", "ECRIRE", "COUTE", "HUIT", "FRANCS", "LIGNE", "ALICE"]})
    print("ALICE 18820402 (no marks), options per letter:")
    check_ad1()
    print()
    show("18820406", "Pensée. Rap. vs lett. 25 nov. chan. jam. jqfqu lux. j.!", ["jqfqu", "lux", "j"], atbash25)
    show("18820413", "Etes s. pitié souff. aff. m. ne chang. pas, qlef. uxhqh.", ["qlef", "uxhqh"], atbash25)
    show("18820418", "21 ke 28 jz 5 lq 12 jnefk zdzl 5 rue. A. X.", ["ke", "jz", "lq", "jnefk", "zdzl"], atbash25)
    show("18840520-AZ15", "A. Z. 15. 25. Ct dvlj. R. Navff hgmj. Egkrjl. a. z. 15.", ["dvlj", "R", "Navff", "hgmj", "Egkrjl"], lambda w: caesar25(w, 8))
    show("18840806-ArH", "Reç. jol. souv. reg, p. gpvx. bmmfs v. remer. nfsdsf. AH", ["gpvx", "bmmfs", "nfsdsf"], lambda w: caesar25(w, -1))
    show("18840806-ArH (g read q)", "Reç. jol. souv. reg, p. qpvx. bmmfs v. remer. nfsdsf. AH", ["qpvx"], lambda w: caesar25(w, -1))
    show("18830725", "Alberti: calme, prudence. Aszhvemx ehvixxi azkzi.", ["Aszhvemx", "ehvixxi", "azkzi"], lambda w: caesar25(w, -4))
    import datetime
    for d in [(1882, 4, 21), (1882, 4, 28), (1882, 5, 5), (1882, 5, 12), (1882, 4, 18)]:
        print(d, datetime.date(*d).strftime("%A"))
