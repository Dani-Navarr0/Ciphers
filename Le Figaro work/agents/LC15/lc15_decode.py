"""L. C. 15 family (Le Figaro, Aug 1879 - Apr 1881): decode the 16 ads with the one fixed key.

Cipher: monoalphabetic substitution of plaintext letters by digits and lower-case letters, words run
together, no spaces. Two symbols stand for the French digraphs OU and EU. S has two symbols (0 and o).
Usage: C:\\Python314\\python.exe lc15_decode.py   (reads corpus.json of the Figaro work folder)
"""
import json
import os
import re

# cipher symbol -> plaintext (upper case). 'l' is the printed form of the digit 1 in this typeface.
KEY = {
    "0": "S", "1": "EU", "l": "EU", "2": "L", "3": "A", "4": "F", "5": "V", "6": "R", "7": "I", "8": "P", "9": "T",
    "a": "Q", "b": "G", "d": "U", "g": "N", "h": "C", "i": "OU", "m": "E", "n": "Z", "o": "S", "p": "D",
    "q": "X", "r": "H", "s": "B", "t": "O", "u": "J", "y": "M",
}

REFS = ["18790809-LC15", "18790917-LC15", "18790924-LC15", "18791007-LC15", "18791015-LC15", "18791021-LC15",
        "18800828-LC15", "18800905-LC15", "18800912-LC15", "18800919-LC15", "18800926-LC15", "18801003-LC15",
        "18801010-LC15", "18801019-LC15", "18801026-LC15", "18810424-LC15"]

HEAD = re.compile(r"^\s*L\.?\s*[CG]\.?\s*15\.\s*(—\s*)?")


def decode(body):
    """Replace every cipher symbol by its plaintext; keep spaces and punctuation as printed."""
    out = []
    for ch in body:
        c = ch.lower()
        if c in KEY:
            out.append(KEY[c])
        elif ch.isalnum():
            raise ValueError("symbol not in key: %r" % ch)
        else:
            out.append(ch)
    return "".join(out)


def main():
    here = r"C:\Users\daniel.navarro\Documents\Figaro_work"
    corpus = {a["ref"]: a for a in json.load(open(os.path.join(here, "corpus.json"), encoding="utf-8"))}
    for ref in REFS:
        ct = corpus[ref]["ct"]
        m = HEAD.match(ct)
        head, body = ct[:m.end()], ct[m.end():]
        print(ref, "|", ct)
        print(" " * len(ref), "|", head + decode(body))


if __name__ == "__main__":
    main()
