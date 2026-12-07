"""Vigenere / Beaufort / variant on the letters of the enciphered tokens, digits read as vowels
(A1 E2 I3 O4 U5) and not advancing (or advancing) the key. Key restarts per ad, per word, or runs on.
Score: French 5-gram mean (figlib.score) of the concatenated plaintext. Key lengths 1-3 exhaustive."""
import itertools
import sys
from common import FAM, F

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
V = {"1": "A", "2": "E", "3": "I", "4": "O", "5": "U"}
ADS = {
    "2S": [["e4slno2sns2"], ["Vezslel21", "i21214vl354"], ["Ll2epbl3p", "e213a2", "el2", "sn2", "cglps", "Begn"],
           ["dp", "egece3", "a2gee3s4e"], ["be3ps3"]],
    "24J": [["Uege", "pl3e4e4e", "l", "Al3n2ger", "Blep"], ["Epa2ge", "Ulge3r", "E4lpa2er"],
            ["Blep", "Ra2", "Rln2de", "n2g"], ["Erue3l3p", "S2e", "ubgr"]],
    "MA": [["Uhoe2", "gt3ge2", "oc2"], ["Tlc2e2"], ["gc2", "e2oa3e2e2g"], ["lngc2chc2"]],
}


def dec(ads, key, kind, restart, digit_adv):
    out = []
    for ad in ads:
        i = 0
        for w in ad:
            if restart == "word":
                i = 0
            s = []
            for c in w:
                if c.isdigit():
                    s.append(V.get(c, "?"))
                    if digit_adv:
                        i += 1
                    continue
                k = key[i % len(key)]
                x = A.index(c.upper())
                if kind == "vig":
                    p = (x - k) % 26
                elif kind == "beau":
                    p = (k - x) % 26
                else:
                    p = (x + k) % 26
                s.append(A[p])
                i += 1
            out.append("".join(s))
    return out


fam = sys.argv[1]
ads = ADS[fam]
res = []
for L in (1, 2, 3):
    for key in itertools.product(range(26), repeat=L):
        for kind in ("vig", "beau"):
            for restart in ("word", "ad"):
                for adv in (0, 1):
                    if L == 1 and (restart == "ad" or adv):
                        continue
                    out = dec(ads, key, kind, restart, adv)
                    sc = F.score("".join(out))
                    res.append((sc, "".join(A[k] for k in key), kind, restart, adv, " ".join(out)))
res.sort(key=lambda r: -r[0])
for r in res[:15]:
    print(round(r[0], 1), r[1:])
