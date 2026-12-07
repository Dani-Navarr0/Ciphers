"""Mechanical decryption of the ads read in cluster mixed-1876-1886 (Le Figaro).
Each enciphered token is decrypted with its key; clear words, numbers and headings are kept.
Run: C:\\Python314\\python.exe final_decode.py"""
import string, sys
sys.stdout.reconfigure(encoding="utf-8")
AZ = string.ascii_uppercase

# --- One writer (1881-1887), plain -> cipher; 1881 variant: O also 9 or l, U also i
ONE = dict(zip("7 1 3 4 6 2 a m 5 n d 0 8 c r b s e t f p j h l g k".split(), AZ))
ONE_1881 = dict(ONE); ONE_1881.update({"9": "O", "l": "O", "i": "U", "G": "Y", "O": "L"})  # G = capital g, O = letter O for digit 0

# --- Louis family (1884-1885): A=o, B-K = 9..0, L-V = m..c, X = b (this ad), Z = q
LOUIS = {"o": "A", "q": "Z", "b": "X"}
LOUIS.update(dict(zip("9876543210", "BCDEFGHIJK")))
LOUIS.update(dict(zip("mlkjihgfedc", "LMNOPQRSTUV")))

# --- 18841009-K4: digits 0=N 2=U 3=O 4=I 5=E 6=A 7=M 8=R; any letter = the letter before it
K4 = dict(zip("02345678", "NUOIEAMR"))
for i, c in enumerate(AZ):
    K4[c.lower()] = AZ[i - 1]
    K4[c] = AZ[i - 1]

# --- 18840407-K2K: 3=A 5=E 2=I 4=O 7=U, letters in clear
K2K = dict(zip("35247", "AEIOU"))
for c in AZ:
    K2K[c.lower()] = c; K2K[c] = c

# --- 18810818 (Rab): 1=A 2=E 3=I 4=O 5=U 7=M 8=N 9=R, letters in clear
RAB = dict(zip("12345789", "AEIOUMNR"))
for c in AZ:
    RAB[c.lower()] = c

# --- 18810618-83 (Italian): one-off mixed alphabet; o = letter o set for digit 0
IT83 = dict(zip("8 0 o 7 2 4 1 6 3 5 b c g d e f h x".split(), "A B B C D E F G I L M N O P R S T U".split()))


def dec(tokens, key):
    out = []
    for t in tokens:
        out.append("".join(key.get(ch, ch) for ch in t))
    return " ".join(out)


ADS = [
    ("18810607-8", ONE_1881, "8 —", "46cf5tf 2e547G f6c 08j6 Gli 467e0G 0m.ff06 h526 t78645 tl 27e."),
    ("18810517", ONE_1881, "", "O9i5t. b6ct75 f6 m75e 6c e6j6 f75n6 6c39e.", "znoxu."),
    ("18860127-U", ONE, "U —", "8r je 35 10 6tf 87 tl 87 mod s.sw sp6 n74re6."),
    ("18850115-LEON", LOUIS, "LEON. — Désespé. p. silence. Oublierais-tu?", "16eo2l 6lodc6e676f2g6og76ll6ke6ee6c6db68g2f."),
    ("18841009-K4", K4, "K. 4. —", "t675e4 6 m'i5285 r 25 u2 5d8486t e5w6ou n5", "10", "e2 c32m5w68e e5t 40w6m4e5t 50 w34u285 g587.55. U30 h538h5t."),
    ("18840407-K2K", K2K, "", "K2K: q72n3s g3n3s t2nch D d5v4r3rt5... h333m! K f57? EEer27 3mb42s5 2 X."),
    ("18810818", RAB, "Rab", "c48f318c2 1372 t45j459s."),
    ("18810618-83", IT83, "83.", "78d3hg. o4c4. b38. 82ge8h8. 5x738. 7gbde8. f4bde4. 1368eg. f808hg.4. b8eh423. h3. b8c2g. xc. 0873g. h."),
]

if __name__ == "__main__":
    for ad in ADS:
        ref, key, head, *parts = ad
        out = [head] if head else []
        for i, p in enumerate(parts):
            # parts at odd index > 0 that are pure clear (like the number 10 or the signature) stay as printed
            if (ref == "18841009-K4" and p == "10") or (ref == "18810517" and p == "znoxu."):
                out.append(p)
            else:
                out.append(dec(p.split(" "), key))
        print(ref, "::", " ".join(out))
