"""Alice family, Le Figaro 2 and 7 April 1882 (refs 18820402, 18820407-G). Standalone, Python 3.

Key: a key phrase written over the alphabet. The plain letter at alphabet position k (A=1) is replaced by the
k-th letter of the phrase. A letter that occurs several times in the phrase is ambiguous, so the writer puts a
superscript n over it for its n-th occurrence (counting from A; no mark = 1st occurrence).
Phrase positions 1-21 (A-U): ALICE EST BIEN MON GENTIL. Positions 22-26 (V W X Y Z) are not attested,
except that MOYEN (o with superscript 2) suggests Y = second O.
18820407-G prints the superscripts; 18820402 prints none, so each repeated letter there is chosen by context
(the script lists every option and checks the reading against them)."""
import re

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
PHRASE = "ALICEESTBIENMONGENTIL"        # A..U
EXTRA = {"O": ["Y"]}                     # Y = 2nd o (inferred from MOYEN, uncertain)


def options(c):
    occ = [A[i] for i, x in enumerate(PHRASE) if x == c.upper()]
    return occ + EXTRA.get(c.upper(), [])


def decode_marked(token):
    """token like 'c2 n3 a o i t2' (digit = superscript printed over the preceding letter)."""
    out = ""
    for m in re.finditer(r"([A-Za-z])(\d?)", token.replace(" ", "")):
        occ = options(m.group(1))
        n = int(m.group(2) or 1)
        out += occ[n - 1] if n <= len(occ) else "?"
    return out


def encrypt(word):
    res = []
    for ch in word.upper():
        k = A.index(ch)
        if k < len(PHRASE):
            c = PHRASE[k]
            n = PHRASE[:k + 1].count(c)
        elif ch == "Y":
            c, n = "O", 2
        else:
            res.append("?")
            continue
        res.append(c.lower() + (str(n) if n > 1 else ""))
    return " ".join(res)


# 18820407-G with its superscripts (positions checked on the scan)
AD_0407 = ["G a t2", "m n2 o2 e v", "e i n3 b n3 e", "i n2 l2 i3 e", "t l2 b i3", "c2 n3 a o i t2", "n b s o e", "A n b i e"]
# 18820402, no superscripts; accented letters (é, è) are in clear and left out here
AD_0402 = "Teonb ic iabmenab inlinlnt ei ie tenab ebcne ie gnelne ie oab gat ne tnl macame lnaci eo cemaoce ngnoct mnb ce tlbie Anbie".split()
READ_0402 = "HENRI JE TAIMERAI TOUJOURS ET JE SERAI FIDLE JE PLEURE JE NAI PAS LE SOU MADAME ? EN DEMANDE RPONDS MOI DE SUITE ALICE".split()

if __name__ == "__main__":
    print("18820407-G:", " ".join(decode_marked(t) for t in AD_0407))
    print("  printed c2 has no 2nd c in the phrase; e2 = F (FRANCS); printed final v of mnoev should be o (N)")
    print("  re-encryption:", {w: encrypt(w) for w in ["PAS", "MOYEN", "ECRIRE", "COUTE", "HUIT", "FRANCS", "LIGNE", "ALICE"]})
    print("18820402 (each letter: all phrase options):")
    for w, r in zip(AD_0402, READ_0402):
        opts = ["".join(options(c)) or "?" for c in w]
        ok = "-" if r == "?" else ("ok" if len(r) == len(w) and all(x in o for x, o in zip(r, opts)) else "PRINT ERROR")
        print(f"  {w:9s} {'/'.join(opts):38s} {r:9s} {ok}")
