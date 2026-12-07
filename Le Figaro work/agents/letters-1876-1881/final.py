"""Mechanical decryption of every read ad of the letters-1876-1881 cluster (token by token).
Enciphered tokens are decrypted with the ad's key; clear tokens are printed unchanged."""
import re
from lib import *

# ---- keys (cipher -> plain) ----
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"


def caesar25_dec(shift_cipher_minus_plain):
    return {A25[(i + shift_cipher_minus_plain) % 25].lower(): A25[i] for i in range(25)}


def atbash25():
    return {A25[24 - i].lower(): A25[i] for i in range(25)}


def pairs(p):
    k = {c: c.upper() for c in "abcdefghijklmnopqrstuvwxyz"}
    for a, b in p:
        k[a.lower()], k[b.lower()] = b.upper(), a.upper()
    return k


KEYS = {
    "caesar25+9": caesar25_dec(9),
    "atbash25": atbash25(),
    "mageroliputy": pairs(["MA", "GE", "RO", "LI", "PU", "TY"]),
    "anonyme": dict(a="S", b="P", d="I", e="N", g="T", h="R", i="O", j="U", k="V", l="E", n="C", p="M",
                    r="A", s="L", t="D", v="G", x="J"),
    # R family, cipher -> plain; j=P (1879), k=P (1877); x=G (1877), x=X (1879); r=D (1879-1880)
    "R1877": dict(a="R", b="U", c="S", d="Y", f="V", g="T", k="P", l="N", m="O", n="L", s="A", t="C",
                  u="B", v="E", x="G"),
    "R1879": dict(a="R", b="U", c="S", g="T", i="I", j="P", l="N", m="O", n="L", o="M", r="D", s="A",
                  u="B", v="E", x="X"),
    "R1880": dict(a="R", b="U", c="S", g="T", h="H", i="I", m="O", n="L", o="M", r="D", s="A", u="B",
                  v="E"),
}

# ---- ads: (ref, key, list of enciphered token indexes or 'all-letters-tokens-except', clear tokens) ----
ADS = [
    ("18790915-OR", "caesar25+9", {"Fyec", "jfni", "myedn", "mn", "vyz", "Fnxni", "vj6mz", "ben", "djzdkyed",
                                    "jzbnc", "xyec", "zyeb", "mnbxrnbn", "fyzc", "JUKnbd"}),
    ("18801125-7", "atbash25", {"nqs", "uf", "f", "hzhumulf", "zttuxf", "lu", "g'zxrufu", "j", "julgu", "z",
                                "zef", "j'zhf", "nelvq"}),
    ("18811016-J", "atbash25", {"zfkqfkepkehg"}),
    ("18770621-LABUNOW", "mageroliputy", {"Urstima", "arjgj", "nmjdorzszgj", "zrngczcg", "dzlgclpira", "ur",
                                          "eromcta", "bpslmkp", "ilsyrw", "wtsimiga", "dr", "Clgblg", "szgsc"}),
    ("18810701-ANONYME", "anonyme", {"El", "bjd", "sjglh", "rkln", "kij", "br", "hlbieala", "tlpretl", "elnhd",
                                     "bsj", "pleaievl", "gijxijh", "rtdlj"}),
    ("18771108-R", "R1877", {"Uml", "lvclm", "bfvn", "nvcf", "mdsxvsf", "vt", "Bevc", "rygf", "vlsy",
                             "ckmagbxsn"}),
    ("18790814-R", "R1879", {"jaicr", "vbxus", "ilcui", "vljsc", "blsoi", "vlbio", "magvn"}),
    ("18801105-R", "R1880", {"cmbhs", "igevg", "sombac", "vgvoi", "nvusi", "cvac", "gsrmav"}),
]

if __name__ == "__main__":
    for ref, kname, enc in ADS:
        key = KEYS[kname]
        ct = F.ads([ref])[0]["ct"]

        def rep(m):
            t = m.group(0)
            if t not in enc:
                return t
            return "".join(key.get(c.lower(), "?") if c.isalpha() else c for c in t)

        out = re.sub(r"[A-Za-z0-9']+", rep, ct)
        print(ref, "|", kname)
        print("  CT :", ct)
        print("  DEC:", out)
