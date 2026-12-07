"""Independent check: the separators (spaces, commas, stops...) were NOT used by the key fit.
Where do they fall relative to the word structure of the claimed reading?
Each inter-symbol gap is classed: B = word boundary, F = after the first letter of a word (len>=2),
I = other word-internal gap. Compare the classes of gaps that carry a separator with the classes of all
gaps (what uniformly random separators would give). Gaps next to unread letters ('?') are skipped."""
import random

# (marked ciphertext with clear parts in {}, claimed reading split into words)
ADS = {
    "18790603-NDJ": ("7n021 9. 205j21, 1405j n 4nd90n5, 061 J. 8,1n3 dn075 12, 1,7075. 8,1 2,n7801.",
                     "PARLE B TRISTE ECRIS A CAMBRAI RUE S JEAN MARDI ET VDRDI JE T ADORE"),
    "18790606-NDJ": ("0513. 9 6,86 1, n5d10n53j5 9, d869251",
                     "RIEN B ???? AIMER AINSI B M OUBLIE"),
    "18800322": ("Dn5d1j26 9? d858. 1j65j2862n6, n526, 8671dn",
                 "M AIMES TU B MOI JE SUIS TOUT A FAIT FOU DE MA"),
    "18810414": ("48dd1j58, 12n1, n5j2, n, dn78, n, 211, 85j 2n7 219n5j1.",
                 "COMME SI JE T AVAIS LA MA DJA TE VOIS T AD TE BAISE"),
    "18810424": ("9, 612, 121d7, j7601 2, 85371dn8, n78011! n 2, 75",
                 "QUE LE TEMPS DURE LOIN DE MA J ADOREE A LDI"),
    "18820211": ("M1045712n2; 12 d85n6jj58; n7 128, 19n5j1dn78, n.",
                 "MERCI DE LA LET MOI AUSSI J AD ET JE BAISE MA DJA"),
    "18820405": ("261j 2868, dn78, n 212, n5 8, 1 7, nj 95137, 0861, 1 8, 1675.",
                 "TU ES TOUJ MA DJA TE L AI JE PAS BIEN PROUVE JEUDI"),
    "18820407-2": ("n 7, 125216, 1d. 2'n 7. 12 4861, o1 2n 7, 53. n5d11 7'no7. 9n5j.",
                   "A PETITE FEM T AD ET COUVRE TA ??? AIMEE D ARD BAIS"),
    "18820415": ("8, 19062, 171212, 17, 0861, 10134 n4867, j719n5j.",
                 "JE BRULE DE TE LE PROUVER ENC A COUPS DE BAIS"),
    "18820812": ("8, 11, n5j95138, 1. 2'n...2087, 2171j5017, 2, 6j1334801.",
                 "JE VAIS BIEN JE T A TROP TE DESIRE PLUS ENNCORE"),
    "18830327": ("7, n025n01eo jn3j21011, dn075 3 7 3, d52, 2, 19n5j.",
                 "PARTI A RE?? SANS TE REV MARDI ??? MILLE BAIS"),
    "18831115": ("8, 19062, 17121011, 850 n3, 9, 618, 12n5d1 96n37 1405j.",
                 "JE BRULE DE TE REVOIR AH QUE JE T AIME QUAND ECRIS"),
}
# 18820407-2: the drop-cap '2' (T) is left out (its gap is a layout space); its word is 'TA' -> 'A' here.


def gaps(ct, words):
    syms = [i for i, c in enumerate(ct) if c.isalnum()]
    letters = "".join(words)
    assert len(syms) == len(letters), (ct, len(syms), len(letters))
    # position classes for gap after letter k (between k and k+1)
    cls = []
    k = 0
    for w in words:
        for j in range(len(w)):
            if k == len(letters) - 1:
                break
            if j == len(w) - 1:
                c = "B"
            elif j == 0:
                c = "F"
            else:
                c = "I"
            unread = letters[k] == "?" or letters[k + 1] == "?"
            sep = ct[syms[k] + 1:syms[k + 1]] != ""
            cls.append((c, sep, unread))
            k += 1
    return cls


if __name__ == "__main__":
    allg = []
    for ref, (ct, rd) in ADS.items():
        g = gaps(ct, rd.split())
        allg += [x for x in g if not x[2]]
    tot = {c: sum(1 for x in allg if x[0] == c) for c in "BFI"}
    sep = {c: sum(1 for x in allg if x[0] == c and x[1]) for c in "BFI"}
    n_all, n_sep = len(allg), sum(sep.values())
    print(f"gaps={n_all} with separator={n_sep}")
    for c, name in zip("BFI", ["word boundary", "after 1st letter", "other internal"]):
        print(f"  {name:17s} all gaps {tot[c]:4d} ({tot[c]/n_all:5.1%})   separators {sep[c]:4d} ({sep[c]/n_sep:5.1%})"
              f"   P(sep | class) = {sep[c]/tot[c]:.2f}")
    # permutation test: shuffle separator flags across gaps
    rng = random.Random(0)
    flags = [x[1] for x in allg]
    obsF = sep["F"]
    ge = 0
    N = 20000
    for _ in range(N):
        rng.shuffle(flags)
        f = sum(1 for x, s in zip(allg, flags) if x[0] == "F" and s)
        ge += f >= obsF
    print(f"P(separators after 1st letter >= {obsF} | random placement) = {ge/N:.5f} ({N} shuffles)")
