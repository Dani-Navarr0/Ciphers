"""Decode the M. D. G. / G. D. M. / G. P. M. / G. D. M. P. ads with the suffix-0 code.

Code: a cipher symbol is a nonzero digit followed by zero or more 0s; printed spaces are
NOT word breaks of the code (a printed word may end in the middle of a symbol, e.g. '106 0 14').
"""
import re, sys
from freq import MDG, suffix_split

KEY = {"1": "R", "2": "O", "3": "S", "4": "I", "5": "T", "6": "A", "7": "U", "8": "L", "9": "N",
       "10": "E", "30": "D", "40": "M", "50": "V", "60": "C", "70": "F", "80": "H", "90": "P"}


def decode(ct):
    """Concatenate all digits (spaces/punctuation ignored), split into symbols, map."""
    cat = re.sub(r"\D", "", ct)
    syms = suffix_split(cat)
    return syms, "".join(KEY.get(s, "?") for s in syms)


def decode_words(ct):
    """Per printed word, with a symbol that spans a printed break kept with the word where it starts."""
    out = []
    words = re.findall(r"\d+", ct)
    carry = ""
    for i, w in enumerate(words):
        s = carry + w
        carry = ""
        # if next printed word starts with 0, the last symbol of this word continues there
        out.append(s)
    return out


if __name__ == "__main__":
    for ref, ct in MDG.items():
        syms, plain = decode(ct)
        print(ref)
        print("  ", " ".join(syms))
        print("  ", plain)
        # per printed word, naive (each printed word decoded alone; '!' if it starts with 0)
        pw = []
        for w in re.findall(r"\d+|[^\d\s]", ct):
            if w.isdigit():
                pw.append("".join(KEY.get(s, "?") for s in suffix_split(w)) if not w.startswith("0") else "!" + w)
            else:
                pw.append(w)
        print("   per printed word:", " ".join(pw))
