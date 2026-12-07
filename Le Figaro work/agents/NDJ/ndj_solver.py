"""N. D. J. family (Le Figaro 1879-1883): polyphonic substitution, 13 symbols for 26 letters.

Cipher symbols: the digits 1-9, 0 and the letters n, d, j (capital D / J are the same symbols).
Each symbol stands for one or two letters; the reader picks the one that makes French:
    1 = E|V   2 = L|T   3 = N|H   4 = C   5 = I   6 = U|F   7 = D|P   8 = O|J   9 = B|Q
    0 = R     n = A     d = M     j = S
G, K, W, X, Y, Z are not attested. Spaces, commas, full stops, semicolons, apostrophes,
'!' '?' and '...' are put in at random and carry no information (they are kept in the raw
decryption only to show the layout). Parts in {braces} are printed in clear.
Printer errors read as documented: lowercase 'o' = digit 0 (18820407-2).

This script checks, symbol by symbol, that every letter of each claimed reading belongs to
the letter set of its cipher symbol ('?' = unread), and prints the raw decryption.
Run:  python ndj_solver.py
"""

KEY = {"1": "EV", "2": "LT", "3": "NH", "4": "C", "5": "I", "6": "UF", "7": "DP", "8": "OJ",
       "9": "BQ", "0": "R", "n": "A", "d": "M", "j": "S"}
PRINTER = {"o": "0"}   # lowercase o set for the digit 0

# ref: (transcription with clear parts in {braces}, reading: one letter per cipher symbol)
ADS = {
    "18790603-NDJ": ("{N. D. J. —} 7n021 9. 205j21, 1405j n 4nd90n5, 061 J. 8,1n3 dn075 12, 1,7075. 8,1 2,n7801.",
                     "PARLEBTRISTEECRISACAMBRAIRUESJEANMARDIETVDRDIJETADORE"),
    "18790606-NDJ": ("{N. D. J.} 0513. 9 6,86 1, n5d10n53j5 9, d869251i.",
                     "RIENB????AIMERAINSIBMOUBLIE?"),
    "18800322": ("Dn5d1j26 9? d858. 1j65j2862n6, n526, 8671dn{DJA}.",
                 "MAIMESTUBMOIJESUISTOUTAFAITFOUDEMA"),
    "18810414": ("48dd1j58, 12n1, n5j2, n, dn78, n, 211, 85j 2n7 219n5j1.",
                 "COMMESIJETAVAISLAMADJATEVOISTADTEBAISE"),
    "18810424": ("9, 612, 121d7, j7601 2, 85371dn8, n78011! n 2, 75 {6h}.",
                 "QUELETEMPSDURELOINDEMAJADOREEALDI"),
    "18820211": ("{M} 1045712n2; 12 d85n6jj58; n7 128, 19n5j1dn78, n.",
                 "ERCIDELALETMOIAUSSIJADETJEBAISEMADJA"),
    "18820405": ("261j 2868, dn78, n 212, n5 8, 1 7, nj 95137, 0861, 1 8, 1675.",
                 "TUESTOUJMADJATELAIJEPASBIENPROUVEJEUDI"),
    "18820407-2": ("2 n 7, 125216, 1d. 2'n 7. 12 4861, o1 2n 7, 53. n5d11 7'no7. 9n5j.",
                   "TAPETITEFEMTADETCOUVRETA???AIMEEDARDBAIS"),
    "18820415": ("8, 19062, 171212, 17, 0861, 10134 n4867, j719n5j.",
                 "JEBRULEDETELEPROUVERENCACOUPSDEBAIS"),
    "18820812": ("8, 11, n5j95138, 1. 2'n...2087, 2171j5017, 2, 6j1334801.",
                 "JEVAISBIENJETATROPTEDESIREPLUSENNCORE"),
    "18830327": ("7, n025n01eo jn3j21011, dn075 3 7 3, d52, 2, 19n5j.",
                 "PARTIARE??SANSTEREVMARDI???MILLEBAIS"),
    "18831115": ("8, 19062, 17121011, 850 n3, 9, 618, 12n5d1 96n37 1405j.",
                 "JEBRULEDETEREVOIRAHQUEJETAIMEQUANDECRIS"),
}


def cipher_symbols(marked):
    """[(index_in_text, symbol)] for the enciphered characters (clear {...} parts skipped)."""
    out, clear = [], False
    for i, ch in enumerate(marked):
        if ch == "{":
            clear = True
        elif ch == "}":
            clear = False
        elif not clear and ch.isalnum():
            out.append((i, ch))
    return out


def check(ref, marked, reading):
    syms = cipher_symbols(marked)
    assert len(syms) == len(reading), f"{ref}: {len(syms)} symbols vs {len(reading)} letters"
    raw = list(marked)
    bad = []
    for (i, ch), p in zip(syms, reading):
        s = ch.lower()
        s = PRINTER.get(s, s)
        raw[i] = p
        if p == "?":
            continue
        if s not in KEY or p not in KEY[s]:
            bad.append((ch, p))
    text = "".join(c for c in raw if c not in "{}")
    return text, bad


if __name__ == "__main__":
    usage = {}
    for ref, (marked, reading) in ADS.items():
        text, bad = check(ref, marked, reading)
        print(f"{ref:13s} {'OK' if not bad else 'MISMATCH ' + str(bad)}")
        print(f"   {marked}")
        print(f"   {text}")
        for (i, ch), p in zip(cipher_symbols(marked), reading):
            s = PRINTER.get(ch.lower(), ch.lower())
            if p != "?" and s in KEY:
                usage.setdefault(s, {}).setdefault(p, 0)
                usage[s][p] += 1
    print("letter use per symbol:", {s: usage[s] for s in sorted(usage)})
