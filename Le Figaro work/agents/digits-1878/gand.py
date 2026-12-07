"""Gand family (ads signed 8471 / 4718 / 7184, Dec 1878 - Jan 1879): every letter is written as
its position in the 25-letter alphabet without W, plus six (A=7, B=8, ..., V=28, X=29, Y=30, Z=31).
Numbers are run together inside a word; printed spaces and stops are the word breaks.
This script lists EVERY valid segmentation of each word (numbers 7-31, no leading zero)."""
import functools

A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
NUM = {i + 7: ch for i, ch in enumerate(A25)}
ADS = {
    "18781214": ("71818 1930 141172426 71818 1930 18212811", "8471"),
    "18781227": ("1372010 2811201024 191518 87 72410", "4718"),
    "18790115": ("1372010 1611271015 222421878189 19 15 18 87", "7184"),
}


def segs(w):
    @functools.lru_cache(None)
    def go(i):
        if i == len(w):
            return [[]]
        out = []
        for L in (1, 2):
            p = w[i:i + L]
            if len(p) == L and p[0] != "0" and int(p) in NUM:
                out += [[int(p)] + r for r in go(i + L)]
        return out
    return go(0)


if __name__ == "__main__":
    for ref, (ct, sig) in ADS.items():
        words = []
        for w in ct.split():
            ss = segs(w)
            reads = ["".join(NUM[n] for n in s) for s in ss]
            words.append(reads[0] if len(reads) == 1 else "/".join(reads))
            print(ref, w, [" ".join(map(str, s)) for s in ss], reads)
        print(ref, "->", " ".join(words), "| signature", sig, "(not decodable with this key: 1-6 unused)")
