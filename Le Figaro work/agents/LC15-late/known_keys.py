"""Decode the six late L. C. 15 ads with every family key found so far (symbol -> plain)."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
from tele import NEW


def inv(plain, cipher_list):
    d = {}
    for p, c in zip(plain, cipher_list):
        for s in c.split("/"):
            if s and s != "·":
                d.setdefault(s, p)
    return d


AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
KEYS = {
    "one writer": inv(AZ, "7 1 3 4 6 2 a m 5 n d 0 8 c r b s e t f p j h l g k".split()),
    "47/2F": inv(AZ, "4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q".split()),
    "Berthe": inv("ABCDEFGHIJLMNOPQRSTUVYZ", "l k n f h j o p q e x u g i v y c d b s r t z".split()),
    "VTA": inv("ABCDEFGHIKLMNOPQRSTUVWXY", "m n o/0 p 8/7 q/9 r s t/u z/u v/g + 5/6 x y a l/c/1 4/3/9/a 2/1 d e f g h".split()),
    "LC15old": {"3": "A", "s": "B", "h": "C", "p": "D", "m": "E", "4": "F", "b": "G", "r": "H", "7": "I", "u": "J",
                "2": "L", "y": "M", "g": "N", "t": "O", "8": "P", "a": "Q", "6": "R", "0": "S", "o": "S", "9": "T",
                "d": "U", "5": "V", "q": "X", "n": "Z", "i": "OU", "1": "EU"},
    "Rletters": inv("ABCDEGHILMNOPRSTUVXY", "s u t r v x h i n o l m k/j a c g b f x d".split()),
    "NDJ": {"1": "E", "2": "L", "3": "N", "4": "C", "5": "I", "6": "U", "7": "D", "8": "O", "9": "B", "0": "R", "n": "A",
            "d": "M", "j": "S"},
    "B": {"1": "L", "2": "M", "3": "N", "4": "R", "5": "S", "6": "A", "7": "E", "8": "I", "9": "O", "0": "U"},
    "LRG": {"0": "L", "1": "T", "2": "I", "3": "S", "4": "A", "5": "N", "6": "E", "7": "R", "8": "O", "9": "U"},
    "222": {"1": "A", "2": "E", "3": "I", "4": "O", "5": "U"},
    "Lili": {"1": "A", "2": "E", "3": "I", "4": "O", "5": "U", "0": "N"},
    "Bonjour": {"1": "A", "2": "E", "3": "I", "4": "O", "5": "U", "6": "B", "7": "C", "8": "D", "9": "F", "a": "R",
                "b": "S", "c": "T", "d": "V", "e": "P"},
}
# letters unchanged (B, LRG) / shifted (222: other letters -> previous; Lili: -> next)
for name, k in KEYS.items():
    out = []
    for t in NEW.values():
        s = ""
        for c in t:
            if c in k:
                s += k[c]
            elif name in ("B", "LRG", "Bonjour") and c.isalpha():
                s += c.upper()
            elif name == "222" and c.isalpha():
                s += AZ[(AZ.index(c.upper()) + 1) % 26]
            elif name == "Lili" and c.isalpha():
                s += AZ[(AZ.index(c.upper()) - 1) % 26]
            else:
                s += "."
        out.append(s)
    sc = sum(F.score(o.replace(".", "")) for o in out) / len(out)
    print(f"{name:10s} {sc:6.1f}  " + " | ".join(out))
