"""Le Figaro 1878-1879 digit ads: the two keys found by the digits-1878 cluster (self-contained).

1. M. D. G. family (G. P. M., G. D. M. P., M. D. G., G. D. M.; June 1878 - May 1879):
   take all digits of the enciphered part (spaces, hyphens and stops are NOT symbol boundaries),
   split them into symbols with the regex [1-9]0* (a nonzero digit plus any zeros that follow) and map:
   1 R, 2 O, 3 S, 4 I, 5 T, 6 A, 7 U, 8 L, 9 N, 10 E, 30 D, 40 M, 50 V, 60 C, 70 F, 80 H, 90 P.
2. Gand family (signed 8471 / 4718 / 7184; Dec 1878 - Jan 1879): each letter = its position in the
   25-letter alphabet without W plus six (A=7 ... V=28, X=29, Y=30, Z=31); numbers run together inside a
   printed word; every word has exactly one segmentation into numbers 7-31. The signature is a tag.
"""
import functools
import re

MDG_KEY = {"1": "R", "2": "O", "3": "S", "4": "I", "5": "T", "6": "A", "7": "U", "8": "L", "9": "N",
           "10": "E", "30": "D", "40": "M", "50": "V", "60": "C", "70": "F", "80": "H", "90": "P"}
MDG_ADS = {
    "18780608-GPM": "105 70643404404",
    "18780707-GDMP": "9086930782750110",
    "18780928-MDG": "57 108810 30 1060109054 29-406 123 10 64 40 10 10",
    "18781109-MDG": "40101604 901054510 12310 6080101410 96 50 110 30 10 510 3650241 40863010 91039010 110 "
                    "90873 510 50 241 4604",
    # transcription '108 103' corrected to '103 103' from the scan
    "18790510-GDM": "96 50 110 10 40561 57 10 3 71 36 9 10 6 3 40 4 19 10 5 106 0 14 3 90235 10 11035 695 10 "
                    "64 40 10 4024 105 9 10 30 103 103 90 10 110",
}

A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
GAND_NUM = {i + 7: ch for i, ch in enumerate(A25)}
GAND_ADS = {
    "18781214": "71818 1930 141172426 71818 1930 18212811",
    "18781227": "1372010 2811201024 191518 87 72410",
    "18790115": "1372010 1611271015 222421878189 19 15 18 87",
}


def mdg_decrypt(ct):
    syms = re.findall(r"[1-9]0*", re.sub(r"\D", "", ct))
    return "".join(MDG_KEY[s] for s in syms)


def gand_segmentations(w):
    @functools.lru_cache(None)
    def go(i):
        if i == len(w):
            return [[]]
        out = []
        for L in (1, 2):
            p = w[i:i + L]
            if len(p) == L and p[0] != "0" and int(p) in GAND_NUM:
                out += [[int(p)] + r for r in go(i + L)]
        return out
    return go(0)


def gand_decrypt(ct):
    words = []
    for w in ct.split():
        segs = gand_segmentations(w)
        assert len(segs) == 1, (w, segs)
        words.append("".join(GAND_NUM[n] for n in segs[0]))
    return " ".join(words)


if __name__ == "__main__":
    for ref, ct in MDG_ADS.items():
        print(ref, mdg_decrypt(ct))
    for ref, ct in GAND_ADS.items():
        print(ref, gand_decrypt(ct))
