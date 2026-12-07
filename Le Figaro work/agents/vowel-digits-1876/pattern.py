"""Isomorph search: python pattern.py TOKEN [TOKEN...] -> French/English words with the same letter pattern.
Option --vowels D=...: require digits to map to vowels (AEIOUY)."""
import sys
from common import load_words

W = sorted(load_words())


def pat(s):
    m = {}
    return tuple(m.setdefault(c, len(m)) for c in s)


args = [a for a in sys.argv[1:] if not a.startswith("--")]
vow = "--vowels" in sys.argv
cons = "--cons" in sys.argv  # letters must map to consonants
for tok in args:
    p = pat(tok if "--case" in sys.argv else tok.lower())
    hits = []
    for w in W:
        if len(w) == len(tok) and pat(w) == p:
            ok = True
            if vow:
                for c, x in zip(tok, w):
                    if c.isdigit() and x not in "AEIOUY":
                        ok = False
            if cons:
                for c, x in zip(tok, w):
                    if c.isalpha() and x in "AEIOU":
                        ok = False
            if ok:
                hits.append(w)
    print(tok, len(hits), " ".join(hits[:300]))
